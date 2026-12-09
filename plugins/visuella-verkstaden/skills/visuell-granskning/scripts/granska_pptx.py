#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Strukturell och visuell granskning av en PowerPoint-presentation (pptx).

Kontrollerar med python-pptx, utan att PowerPoint behövs:
  - geometri: överlappande text, text som inte ryms, former utanför bilden, nästan-linjerade kanter
  - typografi: minsta teckenstorlek, antal typsnitt och storlekar, versaler, radlängd, textmängd
  - kontrast: text mot underliggande färg (temafärger löses upp) enligt WCAG 2.2
  - tillgänglighet: rubriker, alt-text, läsordning (formordning mot visuell placering), tabellhuvud
  - konsekvens: rubrikens position och storlek mellan bilder, grafisk profil (typsnitt, färger)
  - diagram: trunkerad värdeaxel i stapeldiagram, 3D, cirkeldiagram med många delar, färger som
    kan förväxlas, källa saknas
  - siffror: alla tal med sammanhang (och jämförelse mot källunderlag med --kalla)

Användning:
    python granska_pptx.py deck.pptx --json rapport.json --md rapport.md
    python granska_pptx.py deck.pptx --html rapport.html --forhandsvisning forhandsvisning/ [--png]
    python granska_pptx.py deck.pptx --profil profil.json --kalla underlag.csv --min-pt 12

Prioriteringar: kritiskt (fel, oläsligt eller vilseledande), viktigt (brister mot krav eller
tydlig kvalitetsbrist), förbättring (rekommendation). Gränsvärden som inte är krav i WCAG är
Skillverkets rekommendationer och kan ändras med flaggor.

Inga nätverksanrop. Skriver bara till de filer och den mapp som anges.
Källa: Skillverket, skills/visual-communication/visuell-granskning. Licens Apache-2.0.
"""
from __future__ import annotations

import argparse
import base64
import html
import json
import math
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
for extra in (HERE.parent.parent.parent.parent / "shared" / "scripts",):
    if extra.exists() and str(extra) not in sys.path:
        sys.path.append(str(extra))

try:
    from pptx import Presentation
    from lxml import etree
except ImportError:  # pragma: no cover
    print("Fel: python-pptx krävs (pip install python-pptx).", file=sys.stderr)
    sys.exit(2)

import pptx_forhandsvisning as pf  # noqa: E402  (delad: shared/scripts)
from skillverket_design import confusable_pairs, contrast_ratio, hex_to_rgb  # noqa: E402
from siffror import compare, extract_numbers, read_expected  # noqa: E402

EMU = pf.EMU_PT
PRIO = {"kritiskt": 0, "viktigt": 1, "förbättring": 2}


# ------------------------------------------------------------------ insamling

class Elem:
    def __init__(self, **kw):
        self.__dict__.update(kw)


def _name(el):
    c = el.find(".//" + pf.q("p:cNvPr"))
    return (c.get("name", "") if c is not None else ""), (c.get("descr", "") if c is not None else ""), c


def _decorative(cnv) -> bool:
    if cnv is None:
        return False
    for e in cnv.iter():
        if isinstance(e.tag, str) and e.tag.endswith("}decorative") and e.get("val") in ("1", "true"):
            return True
    return False


def solid_fill_of(el, ctx, rnd):
    """Fyllnadsfärg (hex) för en form eller None. Hanterar p:style och ärvd platshållarfyllning."""
    spPr = pf.kid(el, "p:spPr")
    p = pf.paint_from(spPr, ctx)
    if p is None:
        for ph in rnd.inherited_sppr(el, "slide"):
            p = pf.paint_from(pf.kid(ph, "p:spPr"), ctx)
            if p is not None:
                break
    if p is None and pf.kid(el, "p:style") is not None and pf.ln(el) == "sp":
        p = pf.shape_fill(None, pf.kid(el, "p:style"), ctx)
    if p is None:
        return None
    if p["type"] == "solid" and p.get("alpha", 1) > 0.5:
        return p["color"]
    if p["type"] == "grad":
        cols = [hex_to_rgb(c) for _, c, _ in p["stops"]]
        return "#{:02X}{:02X}{:02X}".format(*(round(sum(c[i] for c in cols) / len(cols)) for i in range(3)))
    if p["type"] == "blip":
        return "bild"
    return None


def bg_color(ctx):
    for src in (ctx.slide._element, ctx.layout._element, ctx.master._element):
        bg = src.find(pf.q("p:cSld") + "/" + pf.q("p:bg"))
        if bg is None:
            continue
        bgPr = pf.kid(bg, "p:bgPr")
        if bgPr is not None:
            p = pf.paint_from(bgPr, ctx)
            if p is not None:
                if p["type"] == "solid":
                    return p["color"]
                if p["type"] == "grad":
                    return p["stops"][0][1]
                if p["type"] == "blip":
                    return "bild"
        ref = pf.kid(bg, "p:bgRef")
        if ref is not None:
            c = ctx.color(ref)
            if c:
                return c[0]
    return ctx.scheme("bg1")


def text_info(el, ctx, rnd, w, h):
    """Stycken, körningar och uppskattad texthöjd för en form med textram."""
    tb = pf.kid(el, "p:txBody")
    if tb is None:
        return None
    chain = rnd.chain_for(el, tb, "slide", pf.kid(el, "p:style"))
    li = pf.num(chain.body_attr("lIns", 91440)) / EMU
    ti = pf.num(chain.body_attr("tIns", 45720)) / EMU
    ri = pf.num(chain.body_attr("rIns", 91440)) / EMU
    bi = pf.num(chain.body_attr("bIns", 45720)) / EMU
    nowrap = chain.body_attr("wrap", "square") == "none"
    fscale, _ = chain.autofit_scale()
    bodies = chain.bodies[0] if chain.bodies else None
    spauto = bodies is not None and pf.kid(bodies, "a:spAutoFit") is not None
    anchor = chain.body_attr("anchor", "t")
    avail = max(w - li - ri, 1)
    paras, need, maxw, maxchars, last_aft = [], 0.0, 0.0, 0, 0.0
    for p in pf.kids(tb, "a:p"):
        ppr = pf.kid(p, "a:pPr")
        lvl = int(pf.num(ppr.get("lvl"), 0)) if ppr is not None else 0
        pp = pf.para_props(p, lvl, chain)
        runs = []
        for r in p:
            if pf.ln(r) in ("r", "fld"):
                st = pf.run_props([pf.kid(r, "a:rPr")] + pp["defRPr"], chain)
                t = "".join(x.text or "" for x in pf.kids(r, "a:t"))
                if t:
                    runs.append({"text": t, "size": st["size"] * fscale, "bold": st["b"], "font": st["font"],
                                 "color": st["color"][0], "caps": st["caps"] == "all"})
            elif pf.ln(r) == "br":
                runs.append({"text": "\n", "size": 0, "bold": False, "font": None, "color": None, "caps": False})
        text = "".join(r["text"] for r in runs)
        end = pf.run_props([pf.kid(p, "a:endParaRPr")] + pp["defRPr"], chain)
        size = max((r["size"] for r in runs if r["text"].strip()), default=end["size"] * fscale)
        font = next((r["font"] for r in runs if r["text"].strip()), end["font"])
        bold = any(r["bold"] for r in runs)
        width = avail - pp["marL"]
        lines = []
        for seg in (text.split("\n") if text else [""]):
            if nowrap:
                lines.append(seg)
                continue
            cur = ""
            for word in seg.split():
                cand = (cur + " " + word).strip()
                if cur and pf.measure(cand, size, font, bold) > width:
                    lines.append(cur)
                    cur = word
                else:
                    cur = cand
            lines.append(cur)
        kind, val = pp["lnSpc"]
        lh = size * 1.2 * val if kind == "pct" else val
        bef = pp["spcBef"][1] * size * 1.2 if pp["spcBef"][0] == "pct" else pp["spcBef"][1]
        aft = pp["spcAft"][1] * size * 1.2 if pp["spcAft"][0] == "pct" else pp["spcAft"][1]
        need += lh * len(lines) + (bef if paras else 0) + aft
        last_aft = aft
        for ln_ in lines:
            maxw = max(maxw, pf.measure(ln_, size, font, bold) + pp["marL"])
            maxchars = max(maxchars, len(ln_))
        paras.append({"text": text, "runs": runs, "level": lvl, "bullet": pp["bullet"] is not None and bool(text.strip()),
                      "align": pp["algn"], "lines": len(lines)})
    if not any(p["text"].strip() for p in paras):
        return None
    need -= last_aft  # avstånd efter sista stycket syns inte som överflöd
    return {"paras": paras, "need": need, "avail_h": h - ti - bi, "avail_w": avail, "maxw": min(maxw, avail),
            "maxchars": maxchars, "insets": (li, ti, ri, bi), "anchor": anchor, "nowrap": nowrap, "fscale": fscale,
            "spauto": spauto}


def collect(prs, slide, idx):
    ctx = pf.Ctx(prs, slide, Counter())
    rnd = pf.Renderer(ctx)
    elems = []
    order = [0]

    def walk(tree, ox, oy, sx, sy, top_order=None, group_name=""):
        for el in tree:
            t = pf.ln(el)
            if t in ("nvGrpSpPr", "grpSpPr", "extLst"):
                continue
            if t == "AlternateContent":
                fb = pf.kid(el, "mc:Fallback") if pf.kid(el, "mc:Choice") is None else pf.kid(el, "mc:Choice")
                if fb is not None:
                    walk(fb, ox, oy, sx, sy, top_order, group_name)
                continue
            if top_order is None:
                order[0] += 1
            my_order = order[0] if top_order is None else top_order
            xf = pf.xfrm_of(el)
            if xf is None and pf.ph_info(el) is not None:
                for ph in rnd.inherited_sppr(el, "slide"):
                    xf = pf.xfrm_of(ph)
                    if xf:
                        break
            name, descr, cnv = _name(el)
            if t == "grpSp":
                if xf is None:
                    walk(el, ox, oy, sx, sy, my_order, name)
                    continue
                x, y, w, h, rot, fh, fv, xel = xf
                cho, che = pf.kid(xel, "a:chOff"), pf.kid(xel, "a:chExt")
                cx = pf.num(cho.get("x")) / EMU if cho is not None else x
                cy = pf.num(cho.get("y")) / EMU if cho is not None else y
                cw = pf.num(che.get("cx")) / EMU if che is not None else w
                chh = pf.num(che.get("cy")) / EMU if che is not None else h
                gx, gy = ox + x * sx, oy + y * sy
                nsx = sx * (w / cw if cw else 1)
                nsy = sy * (h / chh if chh else 1)
                elems.append(Elem(kind="grupp", name=name, descr=descr, decorative=_decorative(cnv), el=el,
                                  x=gx, y=gy, w=w * sx, h=h * sy, rot=rot, order=my_order, group=group_name,
                                  ph=None, text=None, fill=None))
                walk(el, gx - cx * nsx, gy - cy * nsy, nsx, nsy, my_order, name)
                continue
            if xf is None:
                continue
            x, y, w, h, rot = xf[:5]
            X, Y, W, H = ox + x * sx, oy + y * sy, w * sx, h * sy
            if rot and abs(math.sin(math.radians(rot))) > 0.01:
                c, s_ = abs(math.cos(math.radians(rot))), abs(math.sin(math.radians(rot)))
                nw, nh = W * c + H * s_, W * s_ + H * c
                X, Y, W, H = X + W / 2 - nw / 2, Y + H / 2 - nh / 2, nw, nh
            info = pf.ph_info(el)
            kind = {"sp": "form", "cxnSp": "linje", "pic": "bild", "graphicFrame": "grafik"}.get(t, t)
            gd = el.find(".//" + pf.q("a:graphicData"))
            chart_root = None
            if t == "graphicFrame" and gd is not None:
                uri = gd.get("uri", "")
                if uri.endswith("/chart"):
                    kind = "diagram"
                    c = pf.kid(gd, "c:chart")
                    try:
                        chart_root = etree.fromstring(slide.part.rels[c.get(pf.q("r:id"))].target_part.blob)
                    except Exception:
                        chart_root = None
                elif uri.endswith("/table"):
                    kind = "tabell"
                elif "diagram" in uri:
                    kind = "smartart"
            if t == "sp":
                geom = el.find(".//" + pf.q("a:prstGeom"))
                if geom is not None and geom.get("prst") in pf.LINE_PRESETS:
                    kind = "linje"
            ti = text_info(el, ctx, rnd, W, H) if t == "sp" else None
            fill = solid_fill_of(el, ctx, rnd) if t in ("sp",) else ("bild" if t == "pic" else None)
            elems.append(Elem(kind=kind, name=name, descr=descr, decorative=_decorative(cnv), el=el,
                              x=X, y=Y, w=W, h=H, rot=rot, order=my_order, group=group_name,
                              ph=(info or {}).get("type") if info else None, is_ph=info is not None,
                              text=ti, fill=fill, chart=chart_root))

    # mall- och layoutformer (för underliggande färger), sedan bildens former
    under = []
    for cont in (ctx.master, ctx.layout):
        tree = cont._element.find(pf.q("p:cSld") + "/" + pf.q("p:spTree"))
        for el in tree.iter(pf.q("p:sp")):
            if pf.ph_info(el) is None:
                xf = pf.xfrm_of(el)
                fill = None
                try:
                    p = pf.paint_from(pf.kid(el, "p:spPr"), ctx) or pf.shape_fill(None, pf.kid(el, "p:style"), ctx)
                    fill = p["color"] if p and p["type"] == "solid" else None
                except Exception:
                    pass
                if xf and fill:
                    under.append(Elem(kind="mallform", x=xf[0], y=xf[1], w=xf[2], h=xf[3], fill=fill, name="(mall)"))
    walk(slide._element.find(pf.q("p:cSld") + "/" + pf.q("p:spTree")), 0, 0, 1, 1)
    return ctx, elems, under, bg_color(ctx)


# ------------------------------------------------------------------ geometrihjälp

def inter(a, b):
    x0, y0 = max(a[0], b[0]), max(a[1], b[1])
    x1, y1 = min(a[2], b[2]), min(a[3], b[3])
    return (x1 - x0, y1 - y0) if x1 > x0 and y1 > y0 else (0, 0)


def box(e):
    return (e.x, e.y, e.x + e.w, e.y + e.h)


def text_extent(e):
    """Uppskattad yta som texten faktiskt upptar (inte hela rutan)."""
    t = e.text
    li, ti, ri, bi = t["insets"]
    need = min(t["need"], max(t["need"], 0))
    width = t["maxw"]
    algn = t["paras"][0]["align"] if t["paras"] else "l"
    x0 = e.x + li
    if algn == "ctr":
        x0 = e.x + li + (t["avail_w"] - width) / 2
    elif algn == "r":
        x0 = e.x + e.w - ri - width
    if t["anchor"] == "ctr":
        y0 = e.y + ti + (t["avail_h"] - need) / 2
    elif t["anchor"] == "b":
        y0 = e.y + e.h - bi - need
    else:
        y0 = e.y + ti
    return (x0, y0, x0 + width, y0 + need)


def fmt(v, d=1):
    return f"{v:.{d}f}".replace(".", ",")


def contains(outer, inner, tol=1.0):
    return outer[0] - tol <= inner[0] and outer[1] - tol <= inner[1] and outer[2] + tol >= inner[2] and outer[3] + tol >= inner[3]


# ------------------------------------------------------------------ granskning

class Review:
    def __init__(self, a):
        self.a = a
        self.findings = []
        self.numbers = []

    def add(self, prio, kat, bild, element, problem, atgard, kriterium=None, matt=None):
        self.findings.append({"prioritet": prio, "kategori": kat, "bild": bild, "element": element, "problem": problem,
                              "atgard": atgard, **({"kriterium": kriterium} if kriterium else {}),
                              **({"matvarde": matt} if matt is not None else {})})

    def run(self, path: Path):
        prs = Presentation(str(path))
        self.prs = prs
        W, H = prs.slide_width / EMU, prs.slide_height / EMU
        self.W, self.H = W, H
        fonts, sizes = Counter(), Counter()
        titles = []
        profile = json.loads(Path(self.a.profil).read_text(encoding="utf-8")) if self.a.profil else None
        self.slide_stats = []
        for n, slide in enumerate(prs.slides, 1):
            try:
                ctx, elems, under, bg = collect(prs, slide, n)
            except Exception as e:
                self.add("viktigt", "teknik", n, None, f"Bilden kunde inte analyseras ({type(e).__name__}).",
                         "Kontrollera bilden manuellt i PowerPoint.")
                continue
            if slide._element.get("show") in ("0", "false"):
                self.add("förbättring", "struktur", n, None, "Bilden är dold.",
                         "Ta bort den eller visa den – dolda bilder följer med när filen delas.")
            self.check_slide(n, slide, ctx, elems, under, bg, fonts, sizes, titles, profile)
        self.check_deck(fonts, sizes, titles, profile)
        if self.a.kalla:
            self.check_sources()
        self.findings.sort(key=lambda f: (PRIO[f["prioritet"]], f["bild"] or 0))
        for i, f in enumerate(self.findings, 1):
            f["id"] = f"F{i:03d}"
        return self

    # -- per bild
    def check_slide(self, n, slide, ctx, elems, under, bg, fonts, sizes, titles, profile):
        a = self.a
        texts = [e for e in elems if e.text]
        title = next((e for e in elems if e.ph in ("title", "ctrTitle")), None)
        title_text = " ".join(p["text"] for p in title.text["paras"]) if title is not None and title.text else ""
        words = sum(len(re.findall(r"\w+", p["text"])) for e in texts for p in e.text["paras"])
        bullets = sum(1 for e in texts for p in e.text["paras"] if p["bullet"])
        self.slide_stats.append({"bild": n, "rubrik": title_text, "ord": words, "punkter": bullets,
                                 "former": len(elems)})
        # rubrik
        if not title_text.strip():
            self.add("viktigt", "tillgänglighet", n, None,
                     "Bilden saknar rubrik i rubrikplatshållaren." if title is None or not title.text else "Rubriken är tom.",
                     "Ge varje bild en unik, beskrivande rubrik i rubrikplatshållaren (kan döljas visuellt vid behov). "
                     "Skärmläsare och navigering använder den.", "WCAG 2.2 2.4.2/2.4.6 (tillämpat på bilder)")
        else:
            titles.append((n, title_text.strip(), title, slide.slide_layout.name))
        # alt-text
        for e in elems:
            if e.kind in ("bild", "diagram", "smartart", "grupp") and not e.decorative and not e.group:
                if e.kind == "grupp" and not any(x.kind in ("bild", "diagram") for x in elems if x.group == e.name):
                    continue
                if not (e.descr or "").strip():
                    self.add("viktigt", "tillgänglighet", n, e.name, f"{e.kind.capitalize()} saknar alternativtext.",
                             "Skriv alt-text som återger budskapet (för diagram: huvudslutsatsen och var data finns), "
                             "eller markera som dekorativ.", "WCAG 2.2 1.1.1")
                elif len(e.descr) < 15 or e.descr.lower().startswith(("bild", "picture", "chart", "diagram ")):
                    self.add("förbättring", "tillgänglighet", n, e.name, f"Alt-texten är kort eller generisk: \"{e.descr}\".",
                             "Beskriv vad bilden visar och varför den finns på bilden.", "WCAG 2.2 1.1.1")
        # utanför bilden
        for e in elems:
            if e.group:
                continue
            b = box(e)
            if b[2] < 0 or b[3] < 0 or b[0] > self.W or b[1] > self.H:
                self.add("förbättring", "geometri", n, e.name, "Elementet ligger helt utanför bildytan.",
                         "Ta bort det eller flytta in det – dolt innehåll kan läsas av skärmläsare och följer med filen.")
            elif b[0] < -1 or b[1] < -1 or b[2] > self.W + 1 or b[3] > self.H + 1:
                if e.kind in ("form", "bild") and not e.text and (e.w > self.W * 0.9 or e.h > self.H * 0.9):
                    continue  # utfallande bakgrundsytor är avsiktliga
                self.add("viktigt", "geometri", n, e.name, "Elementet sticker delvis utanför bildytan.",
                         "Flytta eller förminska elementet så att det ligger innanför bildens kanter och marginaler.",
                         matt={"x": round(b[0], 1), "y": round(b[1], 1), "x2": round(b[2], 1), "y2": round(b[3], 1)})
        # text som inte ryms
        for e in texts:
            t = e.text
            if t["fscale"] < 0.85:
                self.add("viktigt", "typografi", n, e.name,
                         f"Autopassning har krympt texten till {round(t['fscale'] * 100)} %.",
                         "Korta texten eller dela upp på flera bilder i stället för att låta PowerPoint krympa den.")
            if not t["spauto"] and t["need"] > t["avail_h"] * 1.08 + 4 and t["fscale"] >= 0.999:
                self.add("viktigt", "geometri", n, e.name,
                         f"Texten ryms troligen inte i rutan (behöver ca {fmt(t['need'], 0)} pt, har {fmt(t['avail_h'], 0)} pt).",
                         "Korta texten, förstora rutan eller minska antalet punkter. Kontrollera i förhandsvisningen.",
                         matt={"behov_pt": round(t["need"], 1), "hojd_pt": round(t["avail_h"], 1)})
        # överlapp
        tol = a.tolerans
        ext = {id(e): text_extent(e) for e in texts}
        for i, e1 in enumerate(texts):
            for e2 in texts[i + 1:]:
                b1, b2 = ext[id(e1)], ext[id(e2)]
                dw, dh = inter(b1, b2)
                if dw > tol and dh > tol:
                    small = min((b1[2] - b1[0]) * (b1[3] - b1[1]), (b2[2] - b2[0]) * (b2[3] - b2[1])) or 1
                    share = dw * dh / small
                    prio = "kritiskt" if share > 0.25 else "viktigt"
                    self.add(prio, "geometri", n, f"{e1.name} / {e2.name}",
                             f"Texter överlappar (ca {round(share * 100)} % av den mindre textytan).",
                             "Flytta isär rutorna eller korta texten så att de inte ligger på varandra.",
                             matt={"overlapp_pt": [round(dw, 1), round(dh, 1)]})
        for e in texts:
            for o in elems:
                if o.kind in ("diagram", "tabell", "bild") and o is not e and not o.group:
                    b1, b2 = ext[id(e)], box(o)
                    dw, dh = inter(b1, b2)
                    if dw > tol and dh > tol and not contains(box(e), b2) and e.ph not in ("dt", "ftr", "sldNum", "hdr"):
                        self.add("förbättring", "geometri", n, f"{e.name} / {o.name}",
                                 f"Text ligger ovanpå {o.kind}.",
                                 "Kontrollera att det är avsiktligt och läsbart; annars flytta texten. Text på bild kräver kontrollerad kontrast.")
        # linjering (nästan lika vänsterkanter / överkanter)
        content = [e for e in elems if not e.group and e.kind in ("form", "bild", "diagram", "tabell", "smartart")
                   and (e.text or e.kind != "form") and e.w < self.W * 0.95]
        for attr, label in (("x", "vänsterkant"), ("y", "överkant")):
            vals = sorted(content, key=lambda e: getattr(e, attr))
            seen = set()
            for i, e1 in enumerate(vals):
                for e2 in vals[i + 1:]:
                    d = abs(getattr(e2, attr) - getattr(e1, attr))
                    if d > a.linjering:
                        break
                    if d >= 1.0 and (e1.name, e2.name) not in seen:
                        seen.add((e1.name, e2.name))
                        self.add("förbättring", "layout", n, f"{e1.name} / {e2.name}",
                                 f"Nästan samma {label} men inte exakt ({fmt(d)} pt skillnad).",
                                 f"Linjera elementen mot samma {label} eller stödlinje i gridet.",
                                 matt={"skillnad_pt": round(d, 2)})
        # läsordning
        content_ro = [e for e in elems if not e.group and (e.text or e.kind in ("bild", "diagram", "tabell", "smartart"))
                      and not e.decorative and e.ph not in ("dt", "ftr", "sldNum", "hdr")]
        if len(content_ro) >= 2:
            spt = sorted(content_ro, key=lambda e: e.order)
            vis = visual_order(content_ro)
            vis_cols = column_order(content_ro)
            if title is not None and title in content_ro and spt[0] is not title:
                self.add("viktigt", "tillgänglighet", n, title.name,
                         f"Rubriken läses inte först av skärmläsare (först kommer \"{spt[0].name}\").",
                         "Ändra ordningen i Markeringsfönstret/Läsordning så att rubriken kommer först.",
                         "WCAG 2.2 1.3.2")
            if [e.name for e in spt] not in ([e.name for e in vis], [e.name for e in vis_cols]):
                self.add("förbättring", "tillgänglighet", n, None,
                         "Läsordningen följer inte den visuella ordningen (uppifrån och ned, vänster till höger).",
                         "Kontrollera läsordningen. Föreslagen ordning: " + " → ".join(e.name for e in vis[:8]),
                         "WCAG 2.2 1.3.2", matt={"nu": [e.name for e in spt], "visuellt": [e.name for e in vis]})
        # typografi och kontrast per textelement
        for e in texts:
            under_fill = background_for(e, elems, under, bg)
            worst = None
            small = []
            for p in e.text["paras"]:
                letters = [c for c in p["text"] if c.isalpha()]
                if len(re.findall(r"\w+", p["text"])) >= 4 and letters and (all(c.isupper() for c in letters)
                                                                           or any(r["caps"] for r in p["runs"])):
                    self.add("förbättring", "typografi", n, e.name, f"Stycke i versaler: \"{p['text'][:50]}\".",
                             "Använd gemener med versal inledning – versaler är svårare att läsa i längre text.")
                for r in p["runs"]:
                    if not r["text"].strip():
                        continue
                    fonts[r["font"]] += len(r["text"])
                    sizes[round(r["size"] * 2) / 2] += len(r["text"])
                    if r["size"] < a.min_pt:
                        small.append((r["size"], e.ph in ("dt", "ftr", "sldNum", "hdr")))
                    if under_fill and under_fill != "bild" and r["color"]:
                        cr = contrast_ratio(r["color"], under_fill)
                        large = r["size"] >= 18 or (r["bold"] and r["size"] >= 14)
                        need = 3.0 if large else 4.5
                        if cr < need and (worst is None or cr < worst[0]):
                            worst = (cr, need, r["color"], under_fill, r["text"][:40], large)
            if small:
                m = min(x for x, _ in small)
                footer = all(f for _, f in small)
                self.add("kritiskt" if m < 8 else ("förbättring" if footer else "viktigt"), "typografi", n, e.name,
                         f"Text i {fmt(m)} pt (under {fmt(a.min_pt, 0)} pt).",
                         "Öka teckenstorleken. Riktvärde: brödtext minst 18 pt, källor och fotnoter minst 12 pt.",
                         matt={"min_pt": m})
            if worst:
                cr, need, fg, bgc, sample, large = worst
                prio = "kritiskt" if cr < 3 else "viktigt"
                self.add(prio, "kontrast", n, e.name,
                         f"Kontrast {fmt(cr, 2)}:1 mellan text {fg} och bakgrund {bgc} (krav {fmt(need)}:1"
                         f"{' för stor text' if large else ''}) – \"{sample}\".",
                         "Mörka texten eller ljusa bakgrunden (eller tvärtom) tills kravet nås. Kontrollera med kontrast.py.",
                         "WCAG 2.2 1.4.3", matt={"kontrast": cr})
            if under_fill == "bild":
                self.add("förbättring", "kontrast", n, e.name, "Text ligger på en bild – kontrasten kan inte beräknas.",
                         "Kontrollera visuellt i förhandsvisningen; lägg vid behov en enfärgad platta bakom texten.",
                         "WCAG 2.2 1.4.3")
            if e.text["maxchars"] > a.radlangd and e.text["avail_w"] > 200:
                self.add("förbättring", "typografi", n, e.name,
                         f"Långa rader (upp till ca {e.text['maxchars']} tecken).",
                         "Sikta på högst 60–80 tecken per rad: smalna av textrutan eller dela i spalter.")
        # textmängd
        if words > a.max_ord:
            self.add("viktigt", "textmängd", n, None, f"Mycket text på bilden ({words} ord).",
                     "Dela upp bilden, flytta detaljer till talaranteckningar eller en bilaga.", matt={"ord": words})
        elif words > a.max_ord * 0.65:
            self.add("förbättring", "textmängd", n, None, f"Mycket text på bilden ({words} ord).",
                     "Överväg att korta eller dela upp.", matt={"ord": words})
        if bullets > 6:
            self.add("förbättring", "textmängd", n, None, f"{bullets} punkter på samma bild.",
                     "Högst 5–6 punkter per bild; gruppera eller dela upp.")
        # diagram och tabeller
        slide_text = " ".join(p["text"] for e in texts for p in e.text["paras"]).lower()
        for e in elems:
            if e.kind == "diagram" and e.chart is not None:
                self.check_chart(n, e, ctx, slide_text, title_text)
            if e.kind == "tabell":
                tbl = e.el.find(".//" + pf.q("a:tbl"))
                tp = pf.kid(tbl, "a:tblPr")
                if tp is None or tp.get("firstRow") not in ("1", "true"):
                    self.add("viktigt", "tillgänglighet", n, e.name, "Tabellen har ingen markerad rubrikrad.",
                             "Markera första raden som rubrikrad (Tabelldesign › Rubrikrad).", "WCAG 2.2 1.3.1")
                rows = tbl.findall(pf.q("a:tr"))
                for ri, tr in enumerate(rows):
                    cells = ["".join(t.text or "" for t in tc.iter(pf.q("a:t"))) for tc in tr.findall(pf.q("a:tc"))]
                    self.numbers += extract_numbers(" | ".join(cells), f"bild {n}, {e.name} (tabellrad {ri + 1})",
                                                    context_chars=200)
        # siffror ur texter
        for e in texts:
            for p in e.text["paras"]:
                self.numbers += extract_numbers(p["text"], f"bild {n}, {e.name}")
        # profil
        if profile:
            pal = [c.upper() for c in (list((profile.get("colors") or {}).values()) + (profile.get("palette") or []))
                   if isinstance(c, str) and c.startswith("#")]
            used = {e.fill for e in elems if e.fill and e.fill != "bild"}
            used |= {r["color"] for e in texts for p in e.text["paras"] for r in p["runs"] if r["color"]}
            off = [c for c in used if not near_any(c, pal) and not is_neutral(c)]
            if off:
                self.add("förbättring", "grafisk profil", n, None,
                         "Färger utanför profilens palett: " + ", ".join(sorted(off)[:8]),
                         "Byt till profilens färger (eller lägg till dem i profilen om de är godkända).")

    def check_chart(self, n, e, ctx, slide_text, title_text):
        root = e.chart
        plot = root.find(".//" + pf.q("c:plotArea"))
        types = [pf.ln(c) for c in plot if pf.ln(c).endswith("Chart")]
        name = e.name
        if any("3D" in t for t in types) or root.find(".//" + pf.q("c:view3D")) is not None and any("3D" in t for t in types):
            self.add("viktigt", "diagram", n, name, "Tredimensionellt diagram.",
                     "Använd 2D – perspektiv förvränger storlekar och gör värden svåra att avläsa.")
        va = plot.find(pf.q("c:valAx"))
        mn = va.find(pf.q("c:scaling") + "/" + pf.q("c:min")) if va is not None else None
        if mn is not None and pf.num(mn.get("val")) > 0:
            if any(t.startswith(("bar", "area")) for t in types):
                self.add("kritiskt", "diagram", n, name,
                         f"Värdeaxeln börjar på {fmt(pf.num(mn.get('val')), 0)} i ett stapel-/ytdiagram (trunkerad axel).",
                         "Låt axeln börja på noll – stapelns längd tolkas som värdet. Vill du visa små skillnader: "
                         "använd linje- eller prickdiagram och markera axelbrytningen.",
                         "UK Analysis Function: Data visualisation: charts", {"axel_min": pf.num(mn.get("val"))})
            else:
                self.add("förbättring", "diagram", n, name, "Värdeaxeln börjar inte på noll.",
                         "Det kan vara rimligt i linjediagram, men gör det tydligt (axelbrytning, text) för läsaren.")
        for t in types:
            ct = plot.find(pf.q("c:" + t))
            sers = ct.findall(pf.q("c:ser"))
            if t in ("pieChart", "doughnutChart", "pie3DChart") and sers:
                vals = [pf.num(v.text) for v in sers[0].iter(pf.q("c:v")) if v.getparent().tag == pf.q("c:pt")
                        and v.getparent().getparent().tag == pf.q("c:numCache")]
                if len(vals) > 6:
                    self.add("förbättring", "diagram", n, name, f"Cirkeldiagram med {len(vals)} delar.",
                             "Använd ett sorterat stapeldiagram när delarna är fler än 5–6.")
                tot = sum(vals)
                fc = sers[0].find(".//" + pf.q("c:formatCode"))
                if vals and fc is not None and "%" in (fc.text or "") and abs(tot - 1) > 0.015:
                    self.add("kritiskt", "statistik", n, name,
                             f"Andelarna i cirkeldiagrammet summerar till {fmt(tot * 100)} %.",
                             "Kontrollera data – delarna i ett cirkeldiagram ska utgöra en helhet (100 %).")
            # färger
            cols = []
            for i, s in enumerate(sers):
                p = pf.paint_from(s.find(pf.q("c:spPr")), ctx)
                cols.append(p["color"] if p and p["type"] == "solid" else ctx.scheme(f"accent{i % 6 + 1}"))
            if t in ("pieChart", "doughnutChart") and sers:
                ncat = len(sers[0].findall(".//" + pf.q("c:val") + "//" + pf.q("c:pt")))
                cols = []
                for i in range(ncat):
                    dp = [d for d in sers[0].findall(pf.q("c:dPt")) if pf.num(d.find(pf.q("c:idx")).get("val")) == i]
                    p = pf.paint_from(dp[0].find(pf.q("c:spPr")), ctx) if dp else None
                    cols.append(p["color"] if p and p["type"] == "solid" else ctx.scheme(f"accent{i % 6 + 1}"))
            if len(set(cols)) >= 2:
                bad = confusable_pairs(list(dict.fromkeys(cols)))
                if bad:
                    sv = {"deutan": "deuteranopi", "protan": "protanopi"}
                    self.add("viktigt", "tillgänglighet", n, name,
                             "Seriefärger som kan förväxlas vid nedsatt färgseende: "
                             + ", ".join(f"{x}/{y} ({sv.get(k, k)}, ΔE {fmt(d)})" for x, y, k, d in bad),
                             "Byt till en färgblindsäker palett (t.ex. Okabe–Ito) och använd direktetiketter.",
                             "WCAG 2.2 1.4.1, 1.4.11")
                lowc = [c for c in set(cols) if contrast_ratio(c, "#FFFFFF") < 3 and contrast_ratio(c, "#FFFFFF") < 3]
                if lowc and t not in ("pieChart", "doughnutChart"):
                    self.add("förbättring", "kontrast", n, name,
                             "Seriefärg med låg kontrast mot vit bakgrund: " + ", ".join(sorted(lowc)),
                             "Grafiska objekt behöver minst 3:1 mot bakgrunden, eller en kontur.", "WCAG 2.2 1.4.11")
            legend = root.find(".//" + pf.q("c:legend"))
            dl = ct.find(".//" + pf.q("c:showVal"))
            if len(sers) > 1 and legend is not None and (dl is None or dl.get("val") not in ("1", "true")):
                self.add("förbättring", "diagram", n, name, "Serierna skiljs bara åt med färg och förklaring.",
                         "Överväg direktetiketter vid linjerna/staplarna – det minskar ögonrörelser och beroende av färg.",
                         "WCAG 2.2 1.4.1")
            # siffror i diagrammet
            for s in sers:
                sname = s.find(".//" + pf.q("c:tx") + "//" + pf.q("c:v"))
                for pt in s.findall(".//" + pf.q("c:val") + "//" + pf.q("c:pt")):
                    v = pt.find(pf.q("c:v"))
                    if v is not None and v.text:
                        self.numbers.append({"text": v.text, "varde": pf.num(v.text), "visat_varde": pf.num(v.text),
                                             "enhet": "", "typ": "diagramvärde",
                                             "plats": f"bild {n}, {name} (diagram)",
                                             "sammanhang": (sname.text if sname is not None else "serie")})
        has_title = root.find(".//" + pf.q("c:title")) is not None
        if not has_title and not title_text:
            self.add("viktigt", "diagram", n, name, "Diagrammet saknar rubrik och bilden saknar rubrik.",
                     "Ge diagrammet en budskapsrubrik som säger vad läsaren ska se, med mått, enhet och period.")
        if "källa" not in slide_text and "kalla" not in slide_text and "source" not in slide_text:
            self.add("viktigt", "statistik", n, name, "Ingen källangivelse hittades på bilden med diagrammet.",
                     "Ange källa (producent, tabell, uttagsdatum) i en rad under diagrammet.",
                     "Statistikvisualisering: källa och fotnoter")

    # -- hela presentationen
    def check_deck(self, fonts, sizes, titles, profile):
        real = [f for f in fonts if f and f not in ("Symbol", "Wingdings")]
        if len(real) > 3:
            self.add("viktigt", "typografi", None, None, f"{len(real)} typsnitt används: {', '.join(real)}.",
                     "Begränsa till ett eller två typsnitt (rubrik och brödtext).")
        elif len(real) > 2:
            self.add("förbättring", "typografi", None, None, f"Tre typsnitt används: {', '.join(real)}.",
                     "Två typsnitt räcker oftast (rubrik och brödtext).")
        if len(sizes) > 7:
            self.add("förbättring", "typografi", None, None,
                     f"{len(sizes)} olika teckenstorlekar: " + ", ".join(fmt(s, 1).replace(",0", "") for s in sorted(sizes)),
                     "Använd en typskala med få steg (t.ex. 40/28/20/14 pt).")
        if profile:
            allowed = {v for v in (profile.get("fonts") or {}).values() if isinstance(v, str)}
            off = [f for f in real if allowed and f not in allowed]
            if off:
                self.add("viktigt", "grafisk profil", None, None, "Typsnitt utanför profilen: " + ", ".join(off),
                         "Byt till profilens typsnitt: " + ", ".join(sorted(allowed)))
        # rubrikposition
        by_layout = defaultdict(list)
        for n, t, e, lay in titles:
            by_layout[lay].append((n, t, e))
        for lay, group in by_layout.items():
            if len(group) < 3:
                continue
            xs = Counter(round(e.x) for _, _, e in group)
            ys = Counter(round(e.y) for _, _, e in group)
            mx, my = xs.most_common(1)[0][0], ys.most_common(1)[0][0]
            for n, t, e in group:
                dx, dy = abs(e.x - mx), abs(e.y - my)
                if (1.5 < dx <= 30) or (1.5 < dy <= 30):
                    self.add("förbättring", "konsekvens", n, e.name,
                             f"Rubriken ligger {fmt(dx)} pt / {fmt(dy)} pt från rubrikpositionen på övriga bilder "
                             f"med layouten \"{lay}\".",
                             "Använd layoutens rubrikplatshållare utan att flytta den (Återställ bild).",
                             matt={"dx": round(dx, 1), "dy": round(dy, 1)})
        if len(titles) >= 3:
            norm = [(n, t, e) for n, t, e, _ in titles if e is not None]
            sz = Counter()
            for n, t, e in norm:
                s_ = max((r["size"] for p in e.text["paras"] for r in p["runs"] if r["text"].strip()), default=0)
                sz[round(s_)] += 1
            if len(sz) > 2:
                self.add("förbättring", "konsekvens", None, None,
                         "Rubrikerna har olika storlek: " + ", ".join(f"{k} pt ({v})" for k, v in sorted(sz.items())),
                         "Använd samma rubrikstorlek på bilder av samma typ.")
            dup = Counter(t.lower() for _, t, _, _ in titles)
            for t, c in dup.items():
                if c > 1:
                    self.add("förbättring", "tillgänglighet", None, None,
                             f"Rubriken \"{t[:60]}\" används på {c} bilder.",
                             "Gör rubrikerna unika (t.ex. \"… (forts.)\" eller mer specifika).", "WCAG 2.2 2.4.6")

    def check_sources(self):
        exp = read_expected(Path(self.a.kalla))
        res = compare(self.numbers, exp)
        self.source_comparison = res
        for r in res["jamforelser"]:
            e = r["forvantat"]
            if r["status"] == "avviker":
                found = "; ".join(f"\"{h['text']}\" ({h['plats']})" for h in r["hittat"][:3])
                self.add("kritiskt", "siffror", None, None,
                         f"{e['etikett']}: underlaget anger {pf_num(e['varde'])} {e['enhet']}".rstrip()
                         + f", presentationen visar {found}.",
                         f"Rätta siffran eller ange varför den skiljer sig. Källa: {e['kalla'] or 'underlaget'}.")
            elif r["status"] == "hittas inte":
                self.add("förbättring", "siffror", None, None, f"{e['etikett']} ({pf_num(e['varde'])}) finns inte i presentationen.",
                         "Kontrollera om uppgiften ska vara med.")
        uns = [x for x in res["utan_kalla"] if x["typ"] != "diagramvärde"]
        if uns:
            self.add("viktigt", "siffror", None, None,
                     f"{len(uns)} tal saknar motsvarighet i källunderlaget, t.ex. "
                     + ", ".join(f"\"{x['text']}\" ({x['plats']})" for x in uns[:4]) + ".",
                     "Kontrollera varje tal mot källan (se faktagranskning) eller lägg till det i underlaget.")


def pf_num(v):
    return f"{v:,.2f}".rstrip("0").rstrip(".").replace(",", " ").replace(".", ",")


def visual_order(items):
    rest = sorted(items, key=lambda e: (e.y, e.x))
    rows = []
    for e in rest:
        for row in rows:
            r0 = row[0]
            ov = min(r0.y + r0.h, e.y + e.h) - max(r0.y, e.y)
            if ov > 0.5 * min(r0.h, e.h):
                row.append(e)
                break
        else:
            rows.append([e])
    out = []
    for row in rows:
        out += sorted(row, key=lambda e: e.x)
    return out


def column_order(items):
    """Spalt för spalt: element som överlappar horisontellt bildar en spalt."""
    cols = []
    for e in sorted(items, key=lambda e: (e.x, e.y)):
        for col in cols:
            c0 = col[0]
            ov = min(c0.x + c0.w, e.x + e.w) - max(c0.x, e.x)
            if ov > 0.5 * min(c0.w, e.w):
                col.append(e)
                break
        else:
            cols.append([e])
    out = []
    for col in cols:
        out += sorted(col, key=lambda e: e.y)
    return out


def background_for(e, elems, under, bg):
    if e.fill:
        return e.fill
    cx, cy = e.x + e.w / 2, e.y + e.h / 2
    best = None
    for o in under + [x for x in elems if x.order < e.order or (x.order == e.order and x is not e and x.group)]:
        if o is e or not getattr(o, "fill", None):
            continue
        if o.x <= cx <= o.x + o.w and o.y <= cy <= o.y + o.h:
            best = o.fill
    return best or bg


def near_any(c, pal, tol=18):
    r = hex_to_rgb(c)
    return any(math.dist(r, hex_to_rgb(p)) <= tol for p in pal)


def is_neutral(c):
    r, g, b = hex_to_rgb(c)
    return max(r, g, b) - min(r, g, b) < 14


# ------------------------------------------------------------------ rapporter

def to_markdown(rv, path):
    lines = [f"# Visuell granskning: {path.name}", "",
             f"Granskat {len(rv.slide_stats)} bilder med `granska_pptx.py` (strukturell kontroll med python-pptx). "
             "Visuell kontroll av förhandsvisningen behövs för det som inte går att mäta.", ""]
    c = Counter(f["prioritet"] for f in rv.findings)
    lines += [f"**Sammanfattning:** {c.get('kritiskt', 0)} kritiska, {c.get('viktigt', 0)} viktiga, "
              f"{c.get('förbättring', 0)} förbättringar.", ""]
    for prio in ("kritiskt", "viktigt", "förbättring"):
        fs = [f for f in rv.findings if f["prioritet"] == prio]
        if not fs:
            continue
        lines += [f"## {prio.capitalize()} ({len(fs)})", "", "| Id | Bild | Element | Problem | Åtgärd | Kriterium |",
                  "|---|---|---|---|---|---|"]
        for f in fs:
            cell = [f["id"], str(f["bild"] or "alla"), f["element"] or "–", f["problem"], f["atgard"], f.get("kriterium", "")]
            lines.append("| " + " | ".join(x.replace("|", "/").replace("\n", " ") for x in cell) + " |")
        lines.append("")
    lines += ["## Siffror i presentationen", "",
              f"{len([x for x in rv.numbers if x['typ'] != 'årtal'])} tal hittades (årtal undantagna). "
              "Kontrollera dem mot källan, se `faktagranskning`.", ""]
    for x in [x for x in rv.numbers if x["typ"] not in ("årtal", "diagramvärde")][:40]:
        lines.append(f"- {x['plats']}: **{x['text']}** – …{x['sammanhang'][:80]}…")
    return "\n".join(lines) + "\n"


def to_html(rv, path, prev_dir: Path | None, html_path: Path):
    c = Counter(f["prioritet"] for f in rv.findings)
    by_slide = defaultdict(list)
    for f in rv.findings:
        by_slide[f["bild"]].append(f)
    cards = []
    for st in rv.slide_stats:
        n = st["bild"]
        img = ""
        if prev_dir:
            for ext_ in ("png", "svg"):
                p = prev_dir / f"slide-{n:02d}.{ext_}"
                if p.exists():  # bäddas in så att rapporten är fristående
                    mime = "image/png" if ext_ == "png" else "image/svg+xml"
                    uri = f"data:{mime};base64," + base64.b64encode(p.read_bytes()).decode("ascii")
                    img = f'<img src="{uri}" alt="Förhandsvisning av bild {n}">'
                    break
        items = "".join(
            f'<li class="{f["prioritet"][:4]}"><b>{html.escape(f["prioritet"])}</b> · {html.escape(f["kategori"])}'
            f'{" · " + html.escape(f["element"]) if f["element"] else ""}<br>{html.escape(f["problem"])}'
            f'<br><span class="atg">Åtgärd: {html.escape(f["atgard"])}</span></li>' for f in by_slide.get(n, []))
        cards.append(f'<section class="kort"><div class="bild">{img}</div><div class="fynd"><h2>Bild {n}'
                     f'{": " + html.escape(st["rubrik"]) if st["rubrik"] else ""}</h2><p class="meta">{st["ord"]} ord · '
                     f'{st["punkter"]} punkter</p><ul>{items or "<li class=ok>Inga fynd</li>"}</ul></div></section>')
    deck_items = "".join(f'<li class="{f["prioritet"][:4]}"><b>{html.escape(f["prioritet"])}</b> · '
                         f'{html.escape(f["kategori"])}<br>{html.escape(f["problem"])}<br><span class="atg">Åtgärd: '
                         f'{html.escape(f["atgard"])}</span></li>' for f in by_slide.get(None, []))
    return f"""<!DOCTYPE html><html lang="sv"><head><meta charset="utf-8"><title>Visuell granskning – {html.escape(path.name)}</title>
<style>
body{{font-family:system-ui,'Segoe UI',Arial,sans-serif;margin:0;background:#F4F4F2;color:#1A1A1A}}
header{{background:#16202A;color:#fff;padding:28px 40px}} h1{{margin:0 0 8px;font-size:26px}}
.sum span{{display:inline-block;margin-right:10px;padding:4px 10px;border-radius:3px;font-weight:600;font-size:14px}}
.k{{background:#B3261E;color:#fff}} .v{{background:#E07A1F;color:#1A1A1A}} .f{{background:#D9E2EC;color:#1A1A1A}}
main{{padding:24px 40px;max-width:1500px}} .kort{{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:24px;background:#fff;
border:1px solid #DDD;border-radius:6px;padding:16px;margin-bottom:20px}} .bild img{{width:100%;border:1px solid #CCC;display:block}}
h2{{font-size:17px;margin:0 0 4px}} .meta{{color:#5B6B7A;font-size:13px;margin:0 0 10px}} ul{{list-style:none;padding:0;margin:0}}
li{{font-size:13.5px;line-height:1.4;padding:8px 10px;margin-bottom:6px;border-left:5px solid #ccc;background:#FAFAFA}}
li.krit{{border-color:#B3261E}} li.vikt{{border-color:#E07A1F}} li.förb{{border-color:#8FA3B8}} li.ok{{border-color:#2E7D32}}
.atg{{color:#33414E}} .hela{{background:#fff;border:1px solid #DDD;border-radius:6px;padding:16px;margin-bottom:20px}}
.note{{font-size:13px;color:#C9D3DD;margin-top:8px}}
</style></head><body><header><h1>Visuell granskning: {html.escape(path.name)}</h1>
<div class="sum"><span class="k">{c.get('kritiskt', 0)} kritiska</span><span class="v">{c.get('viktigt', 0)} viktiga</span>
<span class="f">{c.get('förbättring', 0)} förbättringar</span></div>
<p class="note">Strukturell kontroll med granska_pptx.py. Bilderna är en förhandsvisning (approximativ) – inte PowerPoints egen rendering.</p></header>
<main>{f'<section class="hela"><h2>Hela presentationen</h2><ul>{deck_items}</ul></section>' if deck_items else ''}
{''.join(cards)}</main></body></html>"""


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Granskar en pptx: geometri, typografi, kontrast, tillgänglighet, "
                                             "konsekvens, diagram och siffror. Skriver prioriterade fynd på svenska.")
    ap.add_argument("pptx")
    ap.add_argument("--json", help="rapport i JSON")
    ap.add_argument("--md", help="rapport i Markdown")
    ap.add_argument("--html", help="rapport i HTML (med förhandsvisningar om --forhandsvisning anges)")
    ap.add_argument("--forhandsvisning", help="mapp där förhandsvisningar (SVG, ev. PNG) skapas med pptx_forhandsvisning.py")
    ap.add_argument("--png", action="store_true", help="skapa även PNG (kräver lokal Chrome)")
    ap.add_argument("--profil", help="grafisk profil (JSON med colors, palette, fonts)")
    ap.add_argument("--kalla", help="källunderlag (CSV/JSON) för sifferkontroll, se siffror.py")
    ap.add_argument("--min-pt", type=float, default=12.0, help="minsta teckenstorlek (standard 12)")
    ap.add_argument("--max-ord", type=int, default=90, help="ord per bild innan 'viktigt' (standard 90)")
    ap.add_argument("--radlangd", type=int, default=90, help="tecken per rad innan förbättringsförslag (standard 90)")
    ap.add_argument("--tolerans", type=float, default=2.0, help="överlapp i pt som tolereras (standard 2)")
    ap.add_argument("--linjering", type=float, default=6.0, help="största avvikelse i pt som räknas som nästan linjerat")
    a = ap.parse_args(argv)
    path = Path(a.pptx)
    if not path.exists():
        print(f"Fel: hittar inte {path}", file=sys.stderr)
        return 2
    prev = None
    if a.forhandsvisning:
        prev = Path(a.forhandsvisning)
        args = [str(path), "--out", str(prev)] + (["--png"] if a.png else [])
        pf.main(args)
    try:
        rv = Review(a).run(path)
    except Exception as e:
        print(f"Fel: kunde inte granska {path.name} ({type(e).__name__}: {e})", file=sys.stderr)
        return 2
    c = Counter(f["prioritet"] for f in rv.findings)
    report = {"fil": path.name, "verktyg": "granska_pptx.py", "bildstorlek_pt": [round(rv.W, 1), round(rv.H, 1)],
              "sammanfattning": {"kritiskt": c.get("kritiskt", 0), "viktigt": c.get("viktigt", 0),
                                 "förbättring": c.get("förbättring", 0), "bilder": len(rv.slide_stats)},
              "bilder": rv.slide_stats, "fynd": rv.findings,
              "siffror": [x for x in rv.numbers if x["typ"] != "årtal"]}
    if getattr(rv, "source_comparison", None):
        report["kalljamforelse"] = rv.source_comparison
    if a.json:
        Path(a.json).write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    if a.md:
        Path(a.md).write_text(to_markdown(rv, path), encoding="utf-8")
    if a.html:
        Path(a.html).write_text(to_html(rv, path, prev, Path(a.html)), encoding="utf-8")
    print(f"{path.name}: {len(rv.slide_stats)} bilder granskade – {c.get('kritiskt', 0)} kritiska, "
          f"{c.get('viktigt', 0)} viktiga, {c.get('förbättring', 0)} förbättringar.")
    for f in rv.findings[:12]:
        print(f"  [{f['prioritet']}] bild {f['bild'] or 'alla'}: {f['problem']}")
    if len(rv.findings) > 12:
        print(f"  … och {len(rv.findings) - 12} till (se rapporten).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
