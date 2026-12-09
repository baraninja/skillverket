#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Ritar visuella diagram från en JSON-specifikation med automatisk layout.

Diagramtyper (fältet "typ"):
  flode         flödesschema (skiktad layout uppifrån och ned)
  simbana       processkarta med simbanor (BPMN-lite)
  hierarki      organisationsschema eller annan hierarki
  beslutstrad   beslutsträd (vänster till höger)
  matris        makt/intresse-matris eller annan 2 × 2-matris
  ekosystem     ekosystemkarta med ringar runt en central aktör
  kundresa      kundresa (customer journey) med faser och känslokurva
  tjanstekarta  tjänstekarta (service blueprint) med synlighetslinjer
  orsakslopp    orsaksloopdiagram (causal loop diagram) med + och −
  gantt         gantt-schema med svenska datum och veckonummer
  fardplan      färdplan (roadmap) med spår och kvartal
  beroenden     beroendenätverk (skiktad layout vänster till höger)
  raci          RACI-matris

Utformat: SVG (--out), draw.io (--drawio), Mermaid (--mermaid, där typen har en motsvarighet)
och PowerPoint med redigerbara former och kopplingar (--pptx). Skriptet kontrollerar att
etiketter och figurer inte överlappar och skriver ut vad som behöver åtgärdas.

Exempel:
  python diagram.py spec.json --out diagram.svg --pptx diagram.pptx --drawio diagram.drawio --mermaid diagram.mmd
  python diagram.py spec.json --pptx diagram.pptx            # M365: bara PowerPoint
  python diagram.py --exempel simbana                         # skriv ut en exempelspecifikation

Kräver Pythons standardbibliotek, skillverket_design.py och skillverket_ritning.py (samma mapp) samt python-pptx för PPTX.
Gör inga nätverksanrop och raderar inga filer. Licens Apache-2.0 (Skillverket).
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from skillverket_design import check_theme, contrast_ratio, load_profile, mix, readable_text, text_width_pt, theme  # noqa: E402
from skillverket_ritning import Scene  # noqa: E402

TYPER = ["flode", "simbana", "hierarki", "beslutstrad", "matris", "ekosystem", "kundresa", "tjanstekarta",
         "orsakslopp", "gantt", "fardplan", "beroenden", "raci"]

NODTYPER = {
    "start": "Start eller slut", "slut": "Start eller slut", "aktivitet": "Aktivitet", "beslut": "Beslut", "dokument": "Dokument",
    "data": "Information", "system": "System eller register", "delprocess": "Delprocess", "extern": "Extern part",
    "handelse": "Händelse", "vantan": "Väntan", "milstolpe": "Milstolpe",
}


class SpecFel(Exception):
    pass


class Diagram:
    """Gemensamt sammanhang: tema, typografi, figurstilar, innehållsscen, teckenförklaring och Mermaid."""

    def __init__(self, spec):
        prof = spec.get("profil")
        if isinstance(prof, str):
            prof = load_profile(prof)
        self.spec = spec
        self.t = theme(spec.get("uttryck", "institutionell"), profile=prof)
        t = self.t
        self.font = t["font_body"]
        self.hfont = t["font_heading"]
        self.fs = float(spec.get("textstorlek", 10.5))
        self.nw = float(spec.get("nodbredd", 150))
        self.ink, self.muted, self.accent, self.accent2 = t["text"], t["muted"], t["accent"], t["accent2"]
        self.bg, self.panel = t["bg"], t["panel"]
        self.line = mix(self.ink, self.bg, 0.25)
        self.c = Scene(20000, 20000, bg=self.bg, font=self.font, font_web=t["font_web"])
        self.legend: list[tuple] = []
        self.mermaid: str | None = None
        self.mermaid_note = ""
        self.notes: list[str] = []
        self.table: list[str] = []   # textversion (läsordning) för anteckningar och alt-text

    # -------------------------------------------------------- stilar
    def node_style(self, typ: str | None, color: str | None = None) -> dict:
        typ = (typ or "aktivitet").lower()
        a, a2 = self.accent, self.accent2
        base = color or a
        st = {"shape": "rounded", "fill": mix(base, self.bg, 0.86), "stroke": mix(base, self.ink, 0.15), "color": self.ink,
              "bold": False, "dash": None}
        if typ in ("start", "slut"):
            st.update(shape="pill", fill=base, stroke=base, color=readable_text(base), bold=True)
        elif typ == "beslut":
            st.update(shape="diamond", fill=mix(a2, self.bg, 0.82), stroke=mix(a2, self.ink, 0.25))
        elif typ == "dokument":
            st.update(shape="document", fill=self.panel, stroke=self.muted)
        elif typ == "data":
            st.update(shape="parallelogram", fill=self.panel, stroke=self.muted)
        elif typ == "system":
            st.update(shape="cylinder", fill=self.panel, stroke=self.muted)
        elif typ == "delprocess":
            st.update(shape="subprocess")
        elif typ == "extern":
            st.update(shape="rounded", fill=self.bg, stroke=self.muted, dash="5,3")
        elif typ in ("handelse", "vantan"):
            st.update(shape="ellipse", fill=self.bg, stroke=self.muted)
        elif typ == "milstolpe":
            st.update(shape="diamond", fill=a2, stroke=a2, color=readable_text(a2))
        if contrast_ratio(st["color"], st["fill"]) < 4.5:
            st["color"] = readable_text(st["fill"])
        return st

    def use_legend(self, kind, label, **style):
        key = (kind, label)
        if key not in [(k, lab) for k, lab, _ in self.legend]:
            self.legend.append((kind, label, style))

    def node(self, id, x, y, w, h, text, typ=None, color=None, sub="", parent=None, size=None, bold=None):
        st = self.node_style(typ, color)
        if typ and typ.lower() in NODTYPER and (typ.lower() not in ("aktivitet",) or self.spec.get("visa_aktivitet_i_forklaring")):
            self.use_legend("node", NODTYPER[typ.lower()], **st)
        return self.c.node(id, x, y, w, h, text=text, shape=st["shape"], fill=st["fill"], stroke=st["stroke"],
                           color=st["color"], size=size or self.fs, bold=st["bold"] if bold is None else bold,
                           parent=parent, dash=st["dash"], sub=sub, sub_color=self.muted if st["color"] == self.ink else st["color"])

    def node_size(self, text, typ=None, w=None, sub=""):
        st = self.node_style(typ)
        w = w or (self.nw * (1.12 if st["shape"] == "diamond" else 1.0))
        h = Scene.node_height_for(text, w, self.fs, st["shape"], self.font, st["bold"], min_h=40, sub=sub)
        if st["shape"] == "diamond":
            h = max(h, w * 0.42)
        return w, h

    def edge(self, src, dst, pts, label="", dashed=False, src_side=None, dst_side=None, color=None, label_at=None):
        if dashed:
            self.use_legend("edge", self.spec.get("streckad_betyder", "Informationsflöde eller stöd"), dash=True)
        return self.c.edge(src, dst, pts, label=label, stroke=color or self.line, sw=1.3, dash="5,4" if dashed else None,
                           label_color=self.ink, label_size=self.fs * 0.86, src_side=src_side, dst_side=dst_side,
                           label_at=label_at, label_bg=self.bg)


# ---------------------------------------------------------------- slutmontering

def item_bounds(it):
    k = it["kind"]
    if k in ("rect", "node", "text"):
        return (it["x"], it["y"], it["x"] + it["w"], it["y"] + it["h"])
    if k == "ellipse":
        return (it["cx"] - it["rx"], it["cy"] - it["ry"], it["cx"] + it["rx"], it["cy"] + it["ry"])
    if k in ("polygon", "line", "edge"):
        xs = [p[0] for p in it["points"]]
        ys = [p[1] for p in it["points"]]
        b = [min(xs), min(ys), max(xs), max(ys)]
        if it.get("label_box"):
            x, y, w, h = it["label_box"]
            b = [min(b[0], x), min(b[1], y), max(b[2], x + w), max(b[3], y + h)]
        return tuple(b)
    return None


def translate(items, dx, dy):
    for it in items:
        for key in ("x", "cx"):
            if key in it:
                it[key] += dx
        for key in ("y", "cy"):
            if key in it:
                it[key] += dy
        if "points" in it:
            it["points"] = [(x + dx, y + dy) for x, y in it["points"]]
        if it.get("label_box"):
            x, y, w, h = it["label_box"]
            it["label_box"] = (x + dx, y + dy, w, h)


def finalize(d: Diagram, utkast=False) -> Scene:
    spec = d.spec
    m = 28.0
    bs = [b for b in (item_bounds(it) for it in d.c.items) if b]
    minx, miny = min(b[0] for b in bs), min(b[1] for b in bs)
    maxx, maxy = max(b[2] for b in bs), max(b[3] for b in bs)
    cw, ch = maxx - minx, maxy - miny
    title_s, sub_s, small = 19.0, 11.0, 8.6
    W = max(cw + 2 * m, 560)
    probe = Scene(W, 1000, font=d.font)
    y = m
    tt = probe.text(m, y, W - 2 * m, spec.get("titel", ""), size=title_s, bold=True, font=d.hfont, lh=1.15)
    y += tt["h"]
    if spec.get("underrubrik"):
        y += 4 + probe.text(m, y + 4, W - 2 * m, spec["underrubrik"], size=sub_s, font=d.font, lh=1.3)["h"]
    head_h = y + 18
    # teckenförklaring
    leg_h = _legend(probe, d, m, 0, W - 2 * m) if d.legend else 0
    foot_h = _footer(probe, d, m, 0, W - 2 * m, utkast)
    H = head_h + ch + (16 + leg_h if leg_h else 0) + 18 + foot_h + m * 0.8
    sc = Scene(W, H, bg=d.bg, title=spec.get("titel", ""), font=d.font, font_web=d.t["font_web"])
    sc.warnings = list(d.c.warnings)
    y = m
    sc.rect(m, y - 10, 30, 3.5, fill=d.accent)
    y += sc.text(m, y, W - 2 * m, spec.get("titel", ""), size=title_s, color=d.ink, bold=True, font=d.hfont, lh=1.15)["h"]
    if spec.get("underrubrik"):
        y += 4 + sc.text(m, y + 4, W - 2 * m, spec["underrubrik"], size=sub_s, color=d.muted, font=d.font, lh=1.3)["h"]
    items = d.c.items
    translate(items, m + (W - 2 * m - cw) / 2 - minx if spec.get("centrera", True) else m - minx, head_h - miny)
    with sc.group("diagram", d.spec.get("alt_text", "")):
        pass
    for it in items:
        it["group"] = None
    sc.items.extend(items)
    yy = head_h + ch + 16
    if d.legend:
        yy += _legend(sc, d, m, yy, W - 2 * m) + 18
    else:
        yy += 2
    _footer(sc, d, m, H - m * 0.8 - foot_h, W - 2 * m, utkast)
    sc.desc = spec.get("alt_text") or _auto_alt(d)
    sc.notes = "Textversion i läsordning:\n" + "\n".join(d.table)
    return sc


def _legend(sc, d, x, y, w):
    s = 8.8
    cx, cy = x, y
    sc.text(cx, cy, 90, "Förklaring", size=s, color=d.ink, bold=True, font=d.font, nowrap=True, check=False)
    cx += 76
    row_h = 20
    for kind, label, st in d.legend:
        lw = text_width_pt(label, s, d.font) + 10
        need = (34 if kind != "swatch" else 18) + lw + 14
        if cx + need > x + w:
            cx, cy = x + 76, cy + row_h
        if kind == "node":
            sh = st.get("shape", "rounded")
            nid = f"__leg_{len(sc.items)}"
            sc.node(nid, cx, cy - 1, 28, 14, text="", shape=sh, fill=st.get("fill"), stroke=st.get("stroke"),
                    sw=1, dash=st.get("dash"))
            cx += 34
        elif kind == "edge":
            sc.line([(cx, cy + 6), (cx + 26, cy + 6)], stroke=d.line, sw=1.3, dash="5,4" if st.get("dash") else None,
                    arrow_end=True)
            cx += 34
        elif kind == "swatch":
            sc.rect(cx, cy, 12, 12, fill=st.get("fill"), stroke=st.get("stroke"), sw=0.8, rx=2)
            cx += 18
        elif kind == "badge":
            sc.ellipse(cx + 8, cy + 6, 8, fill=st.get("fill"), stroke=st.get("stroke"), sw=1)
            sc.text(cx, cy + 6 - s * 0.62, 16, st.get("letter", ""), size=s, color=st.get("color", d.ink), bold=True,
                    align="center", nowrap=True, font=d.font, check=False)
            cx += 22
        sc.text(cx, cy, lw, label, size=s, color=d.ink, font=d.font, nowrap=True, check=False)
        cx += lw + 14
    return cy - y + row_h


def _footer(sc, d, x, y, w, utkast):
    s = 8.6
    sc.rect(x, y, w, 0.7, fill=mix(d.ink, d.bg, 0.7))
    k = d.spec.get("kalla") or "KÄLLA/UNDERLAG SAKNAS – utkast."
    yy = y + 6
    yy += sc.text(x, yy, w, f"Källa/underlag: {k}", size=s, color=d.ink if d.spec.get("kalla") else "#B00020", font=d.font, lh=1.3)["h"]
    for note in ([d.spec["fotnot"]] if d.spec.get("fotnot") else []) + d.notes:
        yy += 2 + sc.text(x, yy + 2, w, note, size=s, color=d.muted, font=d.font, lh=1.3)["h"]
    if utkast:
        yy += 2 + sc.text(x, yy + 2, w, "UTKAST – stäm av med verksamheten innan diagrammet används.", size=s,
                          color="#B00020", bold=True, font=d.font)["h"]
    return yy - y


def _auto_alt(d):
    s = d.spec
    return (f"{TYPNAMN.get(s['typ'], 'Diagram')}: {s.get('titel', '')}. {s.get('underrubrik', '')} "
            + " ".join(d.table[:60]))


TYPNAMN = {"flode": "Flödesschema", "simbana": "Processkarta med simbanor", "hierarki": "Hierarki",
           "beslutstrad": "Beslutsträd", "matris": "Matris", "ekosystem": "Ekosystemkarta", "kundresa": "Kundresa",
           "tjanstekarta": "Tjänstekarta", "orsakslopp": "Orsaksloopdiagram", "gantt": "Gantt-schema",
           "fardplan": "Färdplan", "beroenden": "Beroendenätverk", "raci": "RACI-matris"}


# ---------------------------------------------------------------- CLI

def main(argv=None):
    import dia_typer
    ap = argparse.ArgumentParser(description="Ritar visuella diagram (SVG, draw.io, Mermaid, PPTX) från en JSON-specifikation.",
                                 epilog="Diagramtyper: " + ", ".join(TYPER) + ".")
    ap.add_argument("spec", nargs="?", help="JSON-specifikation")
    ap.add_argument("--out", help="SVG-fil")
    ap.add_argument("--pptx", help="PowerPoint med redigerbara former och kopplingar")
    ap.add_argument("--pptx-format", choices=["16:9", "exakt"], default="16:9",
                    help="16:9 skalar in diagrammet på en vanlig bild (standard); exakt ger bildstorlek efter diagrammet")
    ap.add_argument("--drawio", help="draw.io-fil (.drawio) som kan redigeras i diagrams.net")
    ap.add_argument("--mermaid", help="Mermaid-text (.mmd) när diagramtypen har en motsvarighet")
    ap.add_argument("--utkast", action="store_true", help="tillåt saknad källa/underlag (märks UTKAST)")
    ap.add_argument("--exempel", choices=TYPER, help="skriv ut en exempelspecifikation för en typ")
    a = ap.parse_args(argv)
    if a.exempel:
        print(json.dumps(dia_typer.EXEMPEL[a.exempel], ensure_ascii=False, indent=2))
        return 0
    if not a.spec or not (a.out or a.pptx or a.drawio or a.mermaid):
        ap.error("ange en specifikation och minst en utfil (--out, --pptx, --drawio eller --mermaid)")
    try:
        spec = json.loads(Path(a.spec).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        print(f"FEL: kunde inte läsa specifikationen: {e}", file=sys.stderr)
        return 2
    typ = spec.get("typ")
    errs = []
    if typ not in TYPER:
        errs.append(f"okänd eller saknad 'typ' ({typ!r}). Välj bland: {', '.join(TYPER)}.")
    if not spec.get("titel"):
        errs.append("'titel' saknas.")
    if not spec.get("kalla") and not a.utkast:
        errs.append("'kalla' saknas – ange källa eller underlag (t.ex. 'Processworkshop 2026-11-20') eller använd --utkast.")
    if errs:
        for e in errs:
            print(f"FEL: {e}", file=sys.stderr)
        return 2
    d = Diagram(spec)
    try:
        dia_typer.BUILDERS[typ](d, spec)
    except SpecFel as e:
        print(f"FEL: {e}", file=sys.stderr)
        return 2
    except KeyError as e:
        print(f"FEL: specifikationen saknar fältet {e} eller hänvisar till ett id som inte finns.", file=sys.stderr)
        return 2
    sc = finalize(d, a.utkast)
    warns = [f"Kontrast i designuttrycket: {i}" for i in check_theme(d.t)] + sc.check()
    outs = []
    if a.out:
        Path(a.out).write_text(sc.to_svg(), encoding="utf-8")
        outs.append(a.out)
    if a.drawio:
        Path(a.drawio).write_text(sc.to_drawio(spec.get("titel", "Diagram")[:60]), encoding="utf-8")
        outs.append(a.drawio)
    if a.mermaid:
        if d.mermaid:
            Path(a.mermaid).write_text(d.mermaid, encoding="utf-8")
            outs.append(a.mermaid)
        else:
            warns.append(f"Mermaid saknar en motsvarighet för typen '{typ}' – ingen .mmd skrevs. Använd SVG, draw.io eller PPTX.")
    if a.pptx:
        try:
            k = sc.to_pptx(a.pptx, fit="exakt" if a.pptx_format == "exakt" else "16:9")
        except ImportError:
            print("FEL: python-pptx saknas – PPTX kan inte skrivas.", file=sys.stderr)
            return 3
        outs.append(a.pptx)
        if k < 0.62:
            warns.append(f"Diagrammet skalades till {k:.0%} för att rymmas på en 16:9-bild – texten kan bli liten. "
                         "Dela upp diagrammet eller använd --pptx-format exakt.")
    n_nodes = sum(1 for it in sc.items if it["kind"] == "node" and not str(it["id"]).startswith("__leg"))
    n_edges = sum(1 for it in sc.items if it["kind"] == "edge")
    print(f"{TYPNAMN[typ]} '{spec['titel']}': {n_nodes} figurer, {n_edges} kopplingar, {sc.width:.0f} × {sc.height:.0f} pt.")
    if d.mermaid_note and a.mermaid and d.mermaid:
        print(f"Mermaid: {d.mermaid_note}")
    print("Skrev: " + ", ".join(outs))
    warns = list(dict.fromkeys(warns))
    if warns:
        print(f"Varningar ({len(warns)}):")
        for w in warns:
            print(f"  – {w}")
    else:
        print("Kontroll: inga överlappande etiketter, figurer eller kopplingar genom figurer.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
