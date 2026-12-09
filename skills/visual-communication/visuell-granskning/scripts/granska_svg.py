#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Granskning av SVG-grafik (diagram, kartor, infografik) utan webbläsare.

Kontrollerar:
  - text: uppskattade textrutor som överlappar varandra eller hamnar utanför viewBox
  - kontrast: text mot underliggande fyllning (enkel analys av rect/circle/ellipse/polygon/slutna path)
    och grafiska objekt mot bakgrunden (WCAG 2.2 1.4.3 och 1.4.11)
  - teckenstorlek: minsta storlek i pixlar vid avsedd visningsstorlek
  - tillgänglighet: <title>, <desc>, role="img" och aria-etikett
  - färger: förväxlingsrisk vid nedsatt färgseende och färger utanför palett/grafisk profil
  - diagram: trolig trunkerad värdeaxel (staplar som börjar på en axel som inte är noll), saknad källa
  - siffror: alla tal i texten (jämförelse mot källunderlag med --kalla, se siffror.py)

Användning:
    python granska_svg.py diagram.svg --json rapport.json --md rapport.md --html rapport.html
    python granska_svg.py karta.svg --profil profil.json --min-px 12
    python granska_svg.py diagram.svg --palett "#0072B2,#E69F00" --kalla underlag.csv

Textmått är uppskattningar (typsnittet är inte känt utan rendering). Rendera alltid och titta
på resultatet innan slutsatser dras. Inga nätverksanrop.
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
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from skillverket_design import confusable_pairs, contrast_ratio, hex_to_rgb, text_width_pt  # noqa: E402
from siffror import compare, extract_numbers, parse_number, read_expected  # noqa: E402

PRIO = {"kritiskt": 0, "viktigt": 1, "förbättring": 2}
NAMED = {"white": "#FFFFFF", "black": "#000000", "red": "#FF0000", "green": "#008000", "blue": "#0000FF",
         "gray": "#808080", "grey": "#808080", "lightgray": "#D3D3D3", "lightgrey": "#D3D3D3", "darkgray": "#A9A9A9",
         "silver": "#C0C0C0", "orange": "#FFA500", "yellow": "#FFFF00", "navy": "#000080", "teal": "#008080",
         "purple": "#800080", "maroon": "#800000", "olive": "#808000", "lime": "#00FF00", "whitesmoke": "#F5F5F5",
         "steelblue": "#4682B4", "tomato": "#FF6347", "gold": "#FFD700", "crimson": "#DC143C"}
INHERIT = ("fill", "font-size", "font-family", "font-weight", "text-anchor", "opacity", "fill-opacity", "stroke",
           "visibility", "display")


def local(tag):
    return tag.split("}")[-1] if isinstance(tag, str) else ""


def color(v):
    if not v:
        return None
    v = v.strip()
    if v in ("none", "transparent") or v.startswith("url("):
        return None if v != "currentColor" else None
    if v.lower() in NAMED:
        return NAMED[v.lower()]
    m = re.fullmatch(r"#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})", v)
    if m:
        h = m.group(1)
        if len(h) == 3:
            h = "".join(c * 2 for c in h)
        return "#" + h.upper()
    m = re.fullmatch(r"rgba?\(\s*([\d.]+)%?\s*,\s*([\d.]+)%?\s*,\s*([\d.]+)%?.*\)", v)
    if m:
        return "#{:02X}{:02X}{:02X}".format(*(min(255, int(float(x))) for x in m.groups()))
    return None


def length(v, default=0.0, font=16.0):
    if v is None:
        return default
    m = re.match(r"\s*(-?[\d.]+(?:e-?\d+)?)\s*(px|pt|em|rem|%)?", str(v))
    if not m:
        return default
    x = float(m.group(1))
    unit = m.group(2)
    if unit == "pt":
        return x * 4 / 3
    if unit in ("em", "rem"):
        return x * font
    return x


# ------------------------------------------------------------------ transformer

def mat_mul(a, b):
    return (a[0] * b[0] + a[2] * b[1], a[1] * b[0] + a[3] * b[1], a[0] * b[2] + a[2] * b[3],
            a[1] * b[2] + a[3] * b[3], a[0] * b[4] + a[2] * b[5] + a[4], a[1] * b[4] + a[3] * b[5] + a[5])


def parse_transform(t):
    m = (1, 0, 0, 1, 0, 0)
    for name, args in re.findall(r"(\w+)\s*\(([^)]*)\)", t or ""):
        v = [float(x) for x in re.findall(r"-?[\d.]+(?:e-?\d+)?", args)]
        if name == "translate":
            n = (1, 0, 0, 1, v[0], v[1] if len(v) > 1 else 0)
        elif name == "scale":
            n = (v[0], 0, 0, v[1] if len(v) > 1 else v[0], 0, 0)
        elif name == "rotate":
            a = math.radians(v[0])
            c, s = math.cos(a), math.sin(a)
            n = (c, s, -s, c, 0, 0)
            if len(v) == 3:
                n = mat_mul(mat_mul((1, 0, 0, 1, v[1], v[2]), n), (1, 0, 0, 1, -v[1], -v[2]))
        elif name == "matrix" and len(v) == 6:
            n = tuple(v)
        elif name == "skewX":
            n = (1, 0, math.tan(math.radians(v[0])), 1, 0, 0)
        elif name == "skewY":
            n = (1, math.tan(math.radians(v[0])), 0, 1, 0, 0)
        else:
            continue
        m = mat_mul(m, n)
    return m


def apply(m, x, y):
    return m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5]


def bbox_t(m, x0, y0, x1, y1):
    pts = [apply(m, x, y) for x, y in ((x0, y0), (x1, y0), (x0, y1), (x1, y1))]
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return min(xs), min(ys), max(xs), max(ys)


def path_bbox(d):
    """Grov bbox för en path (hanterar absoluta och relativa kommandon, bågar via ändpunkt)."""
    toks = re.findall(r"[MmLlHhVvCcSsQqTtAaZz]|-?[\d.]+(?:e-?\d+)?", d or "")
    x = y = 0.0
    sx = sy = 0.0
    xs, ys = [], []
    cmd = None
    i = 0
    closed = False
    nargs = {"M": 2, "L": 2, "H": 1, "V": 1, "C": 6, "S": 4, "Q": 4, "T": 2, "A": 7, "Z": 0}
    while i < len(toks):
        t = toks[i]
        if re.match(r"[A-Za-z]", t):
            cmd = t
            i += 1
            if cmd in "Zz":
                x, y = sx, sy
                closed = True
                continue
        if cmd is None:
            break
        n = nargs[cmd.upper()]
        if i + n > len(toks):
            break
        try:
            v = [float(z) for z in toks[i:i + n]]
        except ValueError:
            break
        i += n
        rel = cmd.islower()
        C = cmd.upper()
        if C == "H":
            x = x + v[0] if rel else v[0]
        elif C == "V":
            y = y + v[0] if rel else v[0]
        else:
            ex, ey = v[-2], v[-1]
            if C != "A":
                for k in range(0, n - 2, 2):
                    px, py = (x + v[k], y + v[k + 1]) if rel else (v[k], v[k + 1])
                    xs.append(px)
                    ys.append(py)
            x, y = (x + ex, y + ey) if rel else (ex, ey)
        if C == "M":
            sx, sy = x, y
            cmd = "l" if rel else "L"
        xs.append(x)
        ys.append(y)
    if not xs:
        return None, closed
    return (min(xs), min(ys), max(xs), max(ys)), closed


# ------------------------------------------------------------------ CSS (enkel)

def parse_css(text):
    rules = []
    for sel, body in re.findall(r"([^{}]+)\{([^}]*)\}", re.sub(r"/\*.*?\*/", "", text or "", flags=re.S)):
        decl = dict((k.strip(), v.strip()) for k, v in (d.split(":", 1) for d in body.split(";") if ":" in d))
        for s in sel.split(","):
            rules.append((s.strip(), decl))
    return rules


def css_for(el, rules):
    out = {}
    tag = local(el.tag)
    classes = set((el.get("class") or "").split())
    for sel, decl in rules:
        m = re.fullmatch(r"([a-zA-Z]*)((?:\.[\w-]+)*)", sel)
        if not m:
            continue
        stag, scls = m.group(1), set(c for c in m.group(2).split(".") if c)
        if (not stag or stag == tag) and scls <= classes and (stag or scls):
            out.update(decl)
    style = el.get("style")
    if style:
        out.update(dict((k.strip(), v.strip()) for k, v in (d.split(":", 1) for d in style.split(";") if ":" in d)))
    return out


# ------------------------------------------------------------------ insamling

class Item:
    def __init__(self, **kw):
        self.__dict__.update(kw)


def collect(root):
    rules = []
    for st in root.iter():
        if local(st.tag) == "style":
            rules += parse_css(st.text or "")
    items = []
    seq = [0]

    def walk(el, m, inh, parent_id):
        tag = local(el.tag)
        if tag in ("defs", "clipPath", "mask", "symbol", "marker", "pattern", "linearGradient", "radialGradient",
                   "style", "title", "desc", "metadata", "script"):
            return
        props = dict(inh)
        for k in INHERIT:
            if el.get(k) is not None:
                props[k] = el.get(k)
        props.update({k: v for k, v in css_for(el, rules).items()})
        if props.get("display") == "none" or props.get("visibility") == "hidden":
            return
        mm = mat_mul(m, parse_transform(el.get("transform"))) if el.get("transform") else m
        seq[0] += 1
        my = seq[0]
        fs = length(props.get("font-size"), 16.0)
        op = float(props.get("opacity", 1) or 1) * float(props.get("fill-opacity", 1) or 1)
        fill = color(props.get("fill", "#000000")) if props.get("fill", "black") != "none" else None
        if tag == "text":
            lines = []
            x0, y0 = length((el.get("x") or "0").split()[0] if el.get("x") else 0), length((el.get("y") or "0").split()[0] if el.get("y") else 0)
            own = (el.text or "").strip()
            children = [c for c in el if local(c.tag) == "tspan"]
            if children and any(c.get("x") is not None or c.get("y") is not None or c.get("dy") is not None for c in children):
                cx, cy = x0, y0
                if own:
                    lines.append((own, cx, cy, props, fs))
                for c in children:
                    cp = dict(props)
                    cp.update({k: c.get(k) for k in INHERIT if c.get(k) is not None})
                    cp.update(css_for(c, rules))
                    if c.get("x") is not None:
                        cx = length(c.get("x").split()[0])
                    if c.get("y") is not None:
                        cy = length(c.get("y").split()[0])
                    if c.get("dy") is not None:
                        cy += length(c.get("dy").split()[0], 0, fs)
                    t = "".join(c.itertext()).strip()
                    if t:
                        lines.append((t, cx, cy, cp, length(cp.get("font-size"), fs)))
            else:
                t = re.sub(r"\s+", " ", "".join(el.itertext())).strip()
                if t:
                    lines.append((t, x0, y0, props, fs))
            for t, x, y, p, size in lines:
                fam = (p.get("font-family") or "Arial").split(",")[0].strip(" '\"")
                bold = str(p.get("font-weight", "")).strip() in ("bold", "600", "700", "800", "900", "bolder")
                w = text_width_pt(t, size, fam if fam in ("Verdana", "Segoe UI", "Trebuchet MS") else "Calibri", bold) * 1.08
                anchor = p.get("text-anchor", "start")
                xa = x - (w / 2 if anchor == "middle" else (w if anchor == "end" else 0))
                bb = bbox_t(mm, xa, y - size * 0.78, xa + w, y + size * 0.22)
                items.append(Item(kind="text", text=t, bbox=bb, size=size, scale=math.sqrt(abs(mm[0] * mm[3] - mm[1] * mm[2])),
                                  bold=bold, fill=color(p.get("fill", "#000000")) or "#000000", seq=my, parent=my,
                                  anchor_pt=apply(mm, x, y), el=el, rot=abs(mm[1]) > 1e-3))
            return
        bb, closed = None, True
        if tag == "rect":
            x, y = length(el.get("x")), length(el.get("y"))
            w, h = length(el.get("width")), length(el.get("height"))
            if w > 0 and h > 0:
                bb = bbox_t(mm, x, y, x + w, y + h)
        elif tag in ("circle", "ellipse"):
            cx, cy = length(el.get("cx")), length(el.get("cy"))
            rx = length(el.get("r") or el.get("rx"))
            ry = length(el.get("r") or el.get("ry"))
            bb = bbox_t(mm, cx - rx, cy - ry, cx + rx, cy + ry)
        elif tag in ("polygon", "polyline"):
            v = [float(z) for z in re.findall(r"-?[\d.]+(?:e-?\d+)?", el.get("points", ""))]
            if len(v) >= 4:
                bb = bbox_t(mm, min(v[0::2]), min(v[1::2]), max(v[0::2]), max(v[1::2]))
            closed = tag == "polygon"
        elif tag == "path":
            pb, closed = path_bbox(el.get("d"))
            if pb:
                bb = bbox_t(mm, *pb)
        elif tag == "line":
            bb = bbox_t(mm, length(el.get("x1")), length(el.get("y1")), length(el.get("x2")), length(el.get("y2")))
            closed = False
        elif tag == "image":
            x, y = length(el.get("x")), length(el.get("y"))
            bb = bbox_t(mm, x, y, x + length(el.get("width")), y + length(el.get("height")))
            items.append(Item(kind="image", bbox=bb, fill="bild", seq=my, el=el, closed=True, op=1, stroke=None,
                              tag=tag))
            return
        if bb is not None:
            items.append(Item(kind="shape", tag=tag, bbox=bb, fill=fill if closed or tag in ("rect", "circle", "ellipse") else None,
                              op=op, stroke=color(props.get("stroke")), seq=my, el=el, closed=closed))
        for c in el:
            walk(c, mm, props, my)

    walk(root, (1, 0, 0, 1, 0, 0), {}, 0)
    return items


# ------------------------------------------------------------------ granskning

def inter(a, b):
    w, h = min(a[2], b[2]) - max(a[0], b[0]), min(a[3], b[3]) - max(a[1], b[1])
    return (w, h) if w > 0 and h > 0 else (0, 0)


def neutral(c):
    r, g, b = hex_to_rgb(c)
    return max(r, g, b) - min(r, g, b) < 14


def fmt(v, d=1):
    return f"{v:.{d}f}".replace(".", ",")


class SvgReview:
    def __init__(self, a):
        self.a = a
        self.findings = []

    def add(self, prio, kat, problem, atgard, element=None, kriterium=None, bbox=None, matt=None):
        f = {"prioritet": prio, "kategori": kat, "element": element, "problem": problem, "atgard": atgard}
        if kriterium:
            f["kriterium"] = kriterium
        if bbox:
            f["bbox"] = [round(v, 1) for v in bbox]
        if matt is not None:
            f["matvarde"] = matt
        self.findings.append(f)

    def run(self, path: Path):
        a = self.a
        tree = ET.parse(str(path))
        root = tree.getroot()
        vb = [float(x) for x in re.findall(r"-?[\d.]+", root.get("viewBox", ""))] or None
        W = length(root.get("width"), vb[2] if vb else 800)
        H = length(root.get("height"), vb[3] if vb else 600)
        if not vb:
            vb = [0, 0, W, H]
        self.vb = vb
        px = (W / vb[2]) if vb[2] else 1.0
        self.px = px
        if a.visningsbredd:
            px = a.visningsbredd / vb[2]
        items = collect(root)
        self.items = items
        texts = [i for i in items if i.kind == "text"]
        shapes = [i for i in items if i.kind in ("shape", "image")]
        root_bg = color((css_for(root, []).get("background") or css_for(root, []).get("background-color") or "")) or "#FFFFFF"
        # 1 tillgänglighet
        kids_ = [local(c.tag) for c in root]
        if "title" not in kids_ and not root.get("aria-label"):
            self.add("viktigt", "tillgänglighet", "SVG:n saknar <title> (och aria-label).",
                     "Lägg till <title> som första barn med en kort beskrivning, och role=\"img\" + aria-labelledby.",
                     kriterium="WCAG 2.2 1.1.1")
        if "desc" not in kids_:
            self.add("förbättring", "tillgänglighet", "SVG:n saknar <desc>.",
                     "Lägg till <desc> med diagrammets huvudbudskap och var data finns (eller en datatabell bredvid).",
                     kriterium="WCAG 2.2 1.1.1")
        if root.get("role") != "img" and "title" in kids_:
            self.add("förbättring", "tillgänglighet", "Rotelementet saknar role=\"img\".",
                     "Sätt role=\"img\" och aria-labelledby som pekar på <title>/<desc> för stabilt stöd i skärmläsare.")
        # 2 utanför viewBox
        for t in texts:
            b = t.bbox
            if b[2] < vb[0] or b[0] > vb[0] + vb[2] or b[3] < vb[1] or b[1] > vb[1] + vb[3]:
                self.add("viktigt", "geometri", f"Texten \"{t.text[:40]}\" ligger helt utanför bildytan (viewBox).",
                         "Flytta texten in i bildytan eller ta bort den.", t.text[:40], bbox=b)
            elif b[0] < vb[0] - 1 or b[1] < vb[1] - 1 or b[2] > vb[0] + vb[2] + 1 or b[3] > vb[1] + vb[3] + 1:
                self.add("viktigt", "geometri", f"Texten \"{t.text[:40]}\" klipps troligen av vid kanten.",
                         "Flytta texten, minska den eller öka marginalen (viewBox).", t.text[:40], bbox=b)
        # 3 överlapp
        tol = a.tolerans
        for i, t1 in enumerate(texts):
            for t2 in texts[i + 1:]:
                w, h = inter(t1.bbox, t2.bbox)
                if w > tol and h > tol:
                    small = min((t1.bbox[2] - t1.bbox[0]) * (t1.bbox[3] - t1.bbox[1]),
                                (t2.bbox[2] - t2.bbox[0]) * (t2.bbox[3] - t2.bbox[1])) or 1
                    share = w * h / small
                    if share < 0.08:
                        continue
                    self.add("kritiskt" if share > 0.35 else "viktigt", "geometri",
                             f"Texterna \"{t1.text[:30]}\" och \"{t2.text[:30]}\" överlappar (ca {round(share * 100)} %).",
                             "Flytta etiketterna, förkorta dem, rotera kategorietiketter eller byt till liggande staplar.",
                             f"{t1.text[:25]} / {t2.text[:25]}",
                             bbox=(min(t1.bbox[0], t2.bbox[0]), min(t1.bbox[1], t2.bbox[1]),
                                   max(t1.bbox[2], t2.bbox[2]), max(t1.bbox[3], t2.bbox[3])))
        # 4 teckenstorlek och kontrast
        small = []
        worst = {}
        for t in texts:
            size_px = t.size * t.scale * px
            if size_px < a.min_px:
                small.append((size_px, t))
            bg = root_bg
            cx, cy = (t.bbox[0] + t.bbox[2]) / 2, (t.bbox[1] + t.bbox[3]) / 2
            for s in shapes:
                if s.seq < t.seq and s.fill and (s.op or 1) > 0.5 and s.bbox[0] <= cx <= s.bbox[2] and s.bbox[1] <= cy <= s.bbox[3]:
                    if s.kind == "shape" and s.tag in ("line", "polyline"):
                        continue
                    bg = s.fill
            if bg == "bild":
                continue
            large = size_px >= 24 or (t.bold and size_px >= 18.66)
            need = 3.0 if large else 4.5
            cr = contrast_ratio(t.fill, bg)
            if cr < need:
                key = (t.fill, bg)
                if key not in worst:
                    worst[key] = (cr, need, [], large)
                worst[key][2].append(t)
        if small:
            m = min(s for s, _ in small)
            self.add("viktigt", "typografi",
                     f"{len(small)} textelement är mindre än {fmt(a.min_px, 0)} px vid avsedd storlek (minst {fmt(m)} px), t.ex. \"{small[0][1].text[:30]}\".",
                     "Öka teckenstorleken; diagramtext bör vara minst 12 px (gärna 14 px) vid publicerad storlek.",
                     matt={"min_px": round(m, 1)})
        for (fg, bg), (cr, need, ts, large) in sorted(worst.items(), key=lambda kv: kv[1][0]):
            self.add("kritiskt" if cr < 3 else "viktigt", "kontrast",
                     f"Kontrast {fmt(cr, 2)}:1 för text {fg} på {bg} (krav {fmt(need)}:1) – {len(ts)} textelement, t.ex. \"{ts[0].text[:30]}\".",
                     "Mörka texten (t.ex. #595959 eller mörkare på vitt) eller byt bakgrund.", ts[0].text[:30],
                     "WCAG 2.2 1.4.3", bbox=ts[0].bbox, matt={"kontrast": cr})
        # 5 färger
        data_fills = [s.fill for s in shapes if s.kind == "shape" and s.fill and not neutral(s.fill)
                      and (s.bbox[2] - s.bbox[0]) * (s.bbox[3] - s.bbox[1]) < vb[2] * vb[3] * 0.6]
        cnt = Counter(data_fills)
        cols = [c for c, _ in cnt.most_common(10)]
        if len(cols) >= 2:
            bad = confusable_pairs(cols)
            if bad:
                sv = {"deutan": "deuteranopi", "protan": "protanopi"}
                self.add("viktigt", "tillgänglighet",
                         "Färger som kan förväxlas vid nedsatt färgseende: " + ", ".join(f"{x}/{y} ({sv.get(k, k)}, ΔE {fmt(d)})" for x, y, k, d in bad),
                         "Byt till en färgblindsäker palett (t.ex. Okabe–Ito) och komplettera med direktetiketter.",
                         kriterium="WCAG 2.2 1.4.1")
        low = [c for c in cols if contrast_ratio(c, root_bg) < 3]
        if low:
            self.add("viktigt", "kontrast", "Grafiska objekt med låg kontrast mot bakgrunden: "
                     + ", ".join(f"{c} ({fmt(contrast_ratio(c, root_bg), 2)}:1)" for c in low),
                     "Grafiska objekt som bär information behöver minst 3:1 mot bakgrunden, eller en mörkare kontur.",
                     kriterium="WCAG 2.2 1.4.11")
        palette = None
        if a.palett:
            palette = [color(c) for c in a.palett.split(",") if color(c)]
        elif a.profil:
            prof = json.loads(Path(a.profil).read_text(encoding="utf-8"))
            palette = [c for c in list((prof.get("colors") or {}).values()) + (prof.get("palette") or []) if color(c)]
            palette = [color(c) for c in palette]
        if palette:
            used = set(cols) | {t.fill for t in texts if not neutral(t.fill)}
            off = [c for c in used if not any(math.dist(hex_to_rgb(c), hex_to_rgb(p)) < 18 for p in palette)]
            if off:
                self.add("förbättring", "grafisk profil", "Färger utanför paletten/profilen: " + ", ".join(sorted(off)),
                         "Använd profilens färger för data och text.")
        # 6 trunkerad axel (heuristik)
        self.check_axis(texts, shapes)
        # 7 källa
        alltext = " ".join(t.text for t in texts).lower()
        if not re.search(r"\bkälla|\bkällor|\bsource", alltext):
            self.add("viktigt", "statistik", "Ingen källangivelse hittades i grafiken.",
                     "Lägg till en källrad (producent, tabell, år/uttagsdatum) nederst.")
        # 8 siffror
        self.numbers = []
        for t in texts:
            self.numbers += extract_numbers(t.text, f"text \"{t.text[:30]}\"")
        if a.kalla:
            res = compare(self.numbers, read_expected(Path(a.kalla)))
            self.source_comparison = res
            for r in res["jamforelser"]:
                if r["status"] == "avviker":
                    e = r["forvantat"]
                    self.add("kritiskt", "siffror", f"{e['etikett']}: underlaget anger {e['varde']:g}, grafiken visar "
                             + ", ".join(h["text"] for h in r["hittat"][:3]), "Rätta värdet eller förklara skillnaden.")
            if res["utan_kalla"]:
                self.add("förbättring", "siffror", f"{len(res['utan_kalla'])} tal saknar motsvarighet i underlaget.",
                         "Kontrollera dem mot källan (se faktagranskning).")
        self.findings.sort(key=lambda f: PRIO[f["prioritet"]])
        for i, f in enumerate(self.findings, 1):
            f["id"] = f"S{i:03d}"
        return self

    def check_axis(self, texts, shapes):
        nums = []
        for t in texts:
            if t.rot:
                continue
            v = parse_number(t.text) if re.fullmatch(r"[\s\d,.\-−%+  kr]+", t.text) else None
            if v is not None:
                nums.append((t, v))
        # grupper med samma högerkant/vänsterkant (y-axel) eller samma baslinje (x-axel)
        groups = {}
        for t, v in nums:
            key = round(t.bbox[2] / 3)  # högerjusterade etiketter vid y-axeln
            groups.setdefault(("y", key), []).append((t, v))
        rects = [s for s in shapes if s.kind == "shape" and s.tag in ("rect", "path", "polygon") and s.fill
                 and not neutral(s.fill)]
        for (axis, _), g in groups.items():
            if len(g) < 3:
                continue
            g.sort(key=lambda tv: -tv[0].anchor_pt[1])  # nederst först
            vals = [v for _, v in g]
            if not all(b > a for a, b in zip(vals, vals[1:])):
                continue
            low_t, low_v = g[0]
            base_y = low_t.anchor_pt[1] - low_t.size * 0.35
            bars = [r for r in rects if abs(r.bbox[3] - base_y) < max(4, low_t.size * 0.6)
                    and (r.bbox[2] - r.bbox[0]) < (self.vb[2] * 0.3)]
            if len(bars) >= 2 and low_v > 0:
                self.add("kritiskt", "diagram",
                         f"Staplarna utgår från axelvärdet {fmt(low_v, 0)} i stället för 0 (trunkerad värdeaxel).",
                         "Börja värdeaxeln på noll i stapeldiagram, eller byt till punkt-/linjediagram med tydligt markerad axelbrytning.",
                         kriterium="UK Analysis Function: Data visualisation: charts", matt={"axel_min": low_v})
                return


# ------------------------------------------------------------------ rapporter

def to_md(rv, path):
    c = Counter(f["prioritet"] for f in rv.findings)
    out = [f"# Visuell granskning: {path.name}", "",
           f"**Sammanfattning:** {c.get('kritiskt', 0)} kritiska, {c.get('viktigt', 0)} viktiga, {c.get('förbättring', 0)} förbättringar. "
           "Textmått är uppskattade – kontrollera mot en rendering.", "",
           "| Id | Prioritet | Kategori | Problem | Åtgärd | Kriterium |", "|---|---|---|---|---|---|"]
    for f in rv.findings:
        out.append("| " + " | ".join(str(x).replace("|", "/") for x in (f["id"], f["prioritet"], f["kategori"], f["problem"],
                                                                         f["atgard"], f.get("kriterium", ""))) + " |")
    nums = [n for n in rv.numbers if n["typ"] != "årtal"]
    out += ["", f"## Siffror ({len(nums)})", ""] + [f"- {n['text']} ({n['plats']})" for n in nums[:40]]
    return "\n".join(out) + "\n"


def to_html(rv, path):
    vb = rv.vb
    uri = "data:image/svg+xml;base64," + base64.b64encode(path.read_bytes()).decode("ascii")
    marks = []
    for f in rv.findings:
        if "bbox" in f:
            x0, y0, x1, y1 = f["bbox"]
            col = {"kritiskt": "#B3261E", "viktigt": "#E07A1F", "förbättring": "#5B7A99"}[f["prioritet"]]
            marks.append(f'<rect x="{x0 - 2}" y="{y0 - 2}" width="{x1 - x0 + 4}" height="{y1 - y0 + 4}" fill="none" stroke="{col}" '
                         f'stroke-width="{max(vb[2] / 400, 1.5)}" stroke-dasharray="6,3"/><text x="{x0 - 2}" y="{y0 - 5}" '
                         f'font-size="{max(vb[2] / 70, 10)}" font-family="Arial" font-weight="700" fill="{col}">{f["id"]}</text>')
    c = Counter(f["prioritet"] for f in rv.findings)
    rows = "".join(f'<li class="{f["prioritet"][:4]}"><b>{f["id"]} · {html.escape(f["prioritet"])}</b> · {html.escape(f["kategori"])}'
                   f'<br>{html.escape(f["problem"])}<br><span class="atg">Åtgärd: {html.escape(f["atgard"])}'
                   f'{" (" + html.escape(f["kriterium"]) + ")" if f.get("kriterium") else ""}</span></li>' for f in rv.findings)
    return f"""<!DOCTYPE html><html lang="sv"><head><meta charset="utf-8"><title>Visuell granskning – {html.escape(path.name)}</title>
<style>body{{font-family:system-ui,'Segoe UI',Arial,sans-serif;margin:0;background:#F4F4F2;color:#1A1A1A}}
header{{background:#16202A;color:#fff;padding:24px 36px}} h1{{margin:0 0 8px;font-size:24px}}
.sum span{{display:inline-block;margin-right:10px;padding:4px 10px;border-radius:3px;font-weight:600;font-size:14px}}
.k{{background:#B3261E;color:#fff}} .v{{background:#E07A1F;color:#1A1A1A}} .f{{background:#D9E2EC;color:#1A1A1A}}
main{{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:28px;padding:24px 36px}}
.fig{{background:#fff;border:1px solid #DDD;padding:12px;align-self:start}} .fig svg{{width:100%;height:auto;display:block}}
ul{{list-style:none;margin:0;padding:0}} li{{font-size:13.5px;line-height:1.4;padding:8px 10px;margin-bottom:6px;border-left:5px solid #ccc;background:#fff}}
li.krit{{border-color:#B3261E}} li.vikt{{border-color:#E07A1F}} li.förb{{border-color:#8FA3B8}} .atg{{color:#33414E}}
.note{{font-size:13px;color:#C9D3DD}}</style></head><body>
<header><h1>Visuell granskning: {html.escape(path.name)}</h1><div class="sum"><span class="k">{c.get('kritiskt', 0)} kritiska</span>
<span class="v">{c.get('viktigt', 0)} viktiga</span><span class="f">{c.get('förbättring', 0)} förbättringar</span></div>
<p class="note">Granskat med granska_svg.py. Markeringarna visar uppskattade textrutor för fynden.</p></header>
<main><div class="fig"><svg viewBox="{' '.join(str(v) for v in vb)}" role="img" aria-label="Granskad grafik med markerade fynd: {html.escape(path.name)}">
<image href="{uri}" x="{vb[0]}" y="{vb[1]}" width="{vb[2]}" height="{vb[3]}"/>{''.join(marks)}</svg></div>
<section><ul>{rows}</ul></section></main></body></html>"""


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Granskar en SVG: textöverlapp, klippning, kontrast, teckenstorlek, "
                                             "title/desc, färger, trunkerad axel, källa och siffror.")
    ap.add_argument("svg")
    ap.add_argument("--json")
    ap.add_argument("--md")
    ap.add_argument("--html", help="rapport med grafiken och markerade fynd")
    ap.add_argument("--min-px", type=float, default=12.0, help="minsta textstorlek i px vid visning (standard 12)")
    ap.add_argument("--visningsbredd", type=float, help="avsedd visningsbredd i px (standard: SVG:ns width)")
    ap.add_argument("--tolerans", type=float, default=1.0, help="överlapp (i SVG-enheter) som tolereras")
    ap.add_argument("--palett", help="tillåtna färger, kommaseparerade")
    ap.add_argument("--profil", help="grafisk profil i JSON")
    ap.add_argument("--kalla", help="källunderlag (CSV/JSON) för sifferkontroll")
    a = ap.parse_args(argv)
    path = Path(a.svg)
    if not path.exists():
        print(f"Fel: hittar inte {path}", file=sys.stderr)
        return 2
    try:
        rv = SvgReview(a).run(path)
    except ET.ParseError as e:
        print(f"Fel: ogiltig SVG ({e})", file=sys.stderr)
        return 2
    c = Counter(f["prioritet"] for f in rv.findings)
    rep = {"fil": path.name, "verktyg": "granska_svg.py", "viewBox": rv.vb,
           "sammanfattning": {k: c.get(k, 0) for k in ("kritiskt", "viktigt", "förbättring")},
           "fynd": rv.findings, "siffror": [n for n in rv.numbers if n["typ"] != "årtal"],
           "antal_textelement": sum(1 for i in rv.items if i.kind == "text")}
    if getattr(rv, "source_comparison", None):
        rep["kalljamforelse"] = rv.source_comparison
    if a.json:
        Path(a.json).write_text(json.dumps(rep, ensure_ascii=False, indent=2), encoding="utf-8")
    if a.md:
        Path(a.md).write_text(to_md(rv, path), encoding="utf-8")
    if a.html:
        Path(a.html).write_text(to_html(rv, path), encoding="utf-8")
    print(f"{path.name}: {c.get('kritiskt', 0)} kritiska, {c.get('viktigt', 0)} viktiga, {c.get('förbättring', 0)} förbättringar.")
    for f in rv.findings:
        print(f"  [{f['prioritet']}] {f['problem']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
