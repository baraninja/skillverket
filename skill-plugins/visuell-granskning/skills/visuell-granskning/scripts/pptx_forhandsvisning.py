#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Approximativ förhandsvisning av PowerPoint-filer: pptx → en SVG per bild + kontaktark (HTML).

Byggd för miljöer utan PowerPoint och LibreOffice. Läser presentationen med python-pptx
(och lxml) och ritar om bilderna: bakgrund, former, text, platshållare som ärver från
layout och mall, bilder, tabeller, diagram (stapel, linje, yta, cirkel, ring, punkt)
och anteckningar. Resultatet är en FÖRHANDSVISNING (approximativ) – inte PowerPoints
egen rendering. Typsnitt ersätts av webbläsarens, radbrytning uppskattas och effekter
(skuggor, 3D, animationer) ritas inte. Okända element hoppas över och räknas som varningar.

Användning:
    python pptx_forhandsvisning.py deck.pptx --out mapp/
    python pptx_forhandsvisning.py deck.pptx --out mapp/ --png          # PNG via lokal headless Chrome
    python pptx_forhandsvisning.py deck.pptx --out mapp/ --bilder 1,3-4 --skala 2

Ut: mapp/slide-01.svg … + mapp/index.html (+ slide-01.png … med --png) + mapp/forhandsvisning.json.
Chrome söks i miljövariabeln SKILLVERKET_CHROME och i /Applications/Google Chrome.app. Inga
nätverksanrop görs; Chrome startas med nätverksfunktioner avstängda och läser bara lokala filer.

Källa: shared/scripts/pptx_forhandsvisning.py i Skillverket. Licens Apache-2.0.
"""
from __future__ import annotations

import argparse
import base64
import colorsys
import html
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
try:  # gemensam textmätning om den finns bredvid skriptet
    from skillverket_design import text_width_pt as _skillverket_text_width
except Exception:  # pragma: no cover - fristående användning
    _skillverket_text_width = None

try:
    from lxml import etree
    from pptx import Presentation
    from pptx.opc.constants import RELATIONSHIP_TYPE as RT
except ImportError:  # pragma: no cover
    print("Fel: python-pptx (och lxml) krävs. Installera med: pip install python-pptx", file=sys.stderr)
    sys.exit(2)

ETIKETT = "Förhandsvisning (approximativ) – inte PowerPoints egen rendering"

NS = {
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "c": "http://schemas.openxmlformats.org/drawingml/2006/chart",
    "mc": "http://schemas.openxmlformats.org/markup-compatibility/2006",
    "a14": "http://schemas.microsoft.com/office/drawing/2010/main",
}
EMU_PT = 12700.0


def q(tag: str) -> str:
    pre, local = tag.split(":")
    return "{%s}%s" % (NS[pre], local)


def ln(el) -> str:
    """Lokalt taggnamn."""
    t = el.tag if isinstance(el.tag, str) else ""
    return t.split("}")[-1]


def kid(el, tag):
    return None if el is None else el.find(q(tag))


def kids(el, tag):
    return [] if el is None else el.findall(q(tag))


def num(v, default=0.0):
    try:
        return float(v)
    except (TypeError, ValueError):
        return default


_CTRL = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\ufffe\uffff]")


def esc(s) -> str:
    """XML-säker text: ogiltiga styrtecken (t.ex. PowerPoints vertikala tab) tas bort."""
    return html.escape(_CTRL.sub(" ", str(s)), quote=True)


def f2(v: float) -> str:
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


# ------------------------------------------------------------------ färger

PRESET = {"black": "000000", "white": "FFFFFF", "red": "FF0000", "green": "008000", "blue": "0000FF",
          "yellow": "FFFF00", "gray": "808080", "grey": "808080", "orange": "FFA500", "darkGray": "A9A9A9",
          "lightGray": "D3D3D3", "darkBlue": "00008B", "darkRed": "8B0000", "navy": "000080"}
COLOR_TAGS = {"srgbClr", "schemeClr", "sysClr", "prstClr", "scrgbClr", "hslClr"}


def _hex(rgb) -> str:
    return "#{:02X}{:02X}{:02X}".format(*(max(0, min(255, int(round(c)))) for c in rgb))


def _rgb(h: str):
    h = h.lstrip("#")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


class Theme:
    """Färgschema, typsnitt och linjebredder ur temat för en bildmall."""

    def __init__(self, master_part):
        self.colors = {"dk1": "000000", "lt1": "FFFFFF", "dk2": "44546A", "lt2": "E7E6E6", "accent1": "4472C4",
                       "accent2": "ED7D31", "accent3": "A5A5A5", "accent4": "FFC000", "accent5": "5B9BD5",
                       "accent6": "70AD47", "hlink": "0563C1", "folHlink": "954F72"}
        self.major, self.minor = "Calibri Light", "Calibri"
        self.line_widths = [9525, 25400, 38100]
        try:
            tp = master_part.part_related_by(RT.THEME)
            root = etree.fromstring(tp.blob)
            cs = root.find(".//" + q("a:clrScheme"))
            if cs is not None:
                for c in cs:
                    name = ln(c)
                    sub = c[0] if len(c) else None
                    if sub is None:
                        continue
                    if ln(sub) == "srgbClr":
                        self.colors[name] = sub.get("val", "000000")
                    elif ln(sub) == "sysClr":
                        self.colors[name] = sub.get("lastClr") or ("000000" if sub.get("val") == "windowText" else "FFFFFF")
            fs = root.find(".//" + q("a:fontScheme"))
            if fs is not None:
                mj = fs.find(q("a:majorFont") + "/" + q("a:latin"))
                mn = fs.find(q("a:minorFont") + "/" + q("a:latin"))
                self.major = mj.get("typeface") if mj is not None else self.major
                self.minor = mn.get("typeface") if mn is not None else self.minor
            lst = root.find(".//" + q("a:lnStyleLst"))
            if lst is not None:
                self.line_widths = [int(num(l.get("w"), 9525)) for l in lst] or self.line_widths
        except Exception:
            pass


def apply_mods(hexv: str, el, alpha=1.0):
    r, g, b = _rgb(hexv)
    for m in el:
        name, val = ln(m), num(m.get("val"), 100000) / 100000.0
        if name in ("lumMod", "lumOff", "satMod", "satOff"):
            hh, ll, ss = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
            if name == "lumMod":
                ll *= val
            elif name == "lumOff":
                ll += val
            elif name == "satMod":
                ss *= val
            else:
                ss += val
            ll, ss = max(0, min(1, ll)), max(0, min(1, ss))
            r, g, b = (x * 255 for x in colorsys.hls_to_rgb(hh, ll, ss))
        elif name == "tint":
            r, g, b = (c * val + 255 * (1 - val) for c in (r, g, b))
        elif name == "shade":
            r, g, b = (c * val for c in (r, g, b))
        elif name == "alpha":
            alpha = val
        elif name == "inv":
            r, g, b = 255 - r, 255 - g, 255 - b
        elif name == "gray":
            y = 0.299 * r + 0.587 * g + 0.114 * b
            r = g = b = y
    return _hex((r, g, b)), alpha


class Ctx:
    """Renderingskontext per bild: tema, färgmappning, defs, varningar."""

    def __init__(self, prs, slide, warnings: Counter):
        self.prs, self.slide = prs, slide
        self.layout = slide.slide_layout
        self.master = self.layout.slide_master
        self.theme = Theme(self.master.part)
        cm = self.master._element.find(q("p:clrMap"))
        self.clrmap = dict(cm.attrib) if cm is not None else {}
        for src in (self.layout._element, slide._element):
            ov = src.find(q("p:clrMapOvr") + "/" + q("a:overrideClrMapping"))
            if ov is not None:
                self.clrmap = dict(ov.attrib)
        self.defs: list[str] = []
        self.n = 0
        self.warnings = warnings
        self.part = slide.part
        self.chart_default_pt = 18.0

    def uid(self, p="d"):
        self.n += 1
        return f"{p}{self.n}"

    def warn(self, what: str):
        self.warnings[what] += 1

    def scheme(self, name: str) -> str:
        mapped = {"bg1": self.clrmap.get("bg1", "lt1"), "tx1": self.clrmap.get("tx1", "dk1"),
                  "bg2": self.clrmap.get("bg2", "lt2"), "tx2": self.clrmap.get("tx2", "dk2")}.get(name, name)
        return "#" + self.theme.colors.get(mapped, self.theme.colors.get(name, "000000")).lstrip("#")

    def color(self, holder, ph=None):
        """(hex, alfa) ur ett element som innehåller (eller är) en färg, annars None."""
        if holder is None:
            return None
        c = holder if ln(holder) in COLOR_TAGS else next((x for x in holder if ln(x) in COLOR_TAGS), None)
        if c is None:
            return None
        t = ln(c)
        if t == "srgbClr":
            base = c.get("val", "000000")
        elif t == "sysClr":
            base = c.get("lastClr") or ("000000" if c.get("val") == "windowText" else "FFFFFF")
        elif t == "schemeClr":
            v = c.get("val", "tx1")
            if v == "phClr":
                if ph is None:
                    return None
                base = ph[0].lstrip("#")
            else:
                base = self.scheme(v).lstrip("#")
        elif t == "prstClr":
            base = PRESET.get(c.get("val"), "808080")
        elif t == "scrgbClr":
            def lin(v):
                v = num(v) / 100000
                return 255 * (12.92 * v if v <= 0.0031308 else 1.055 * v ** (1 / 2.4) - 0.055)
            base = _hex((lin(c.get("r")), lin(c.get("g")), lin(c.get("b")))).lstrip("#")
        else:  # hslClr
            hh, ss, ll = num(c.get("hue")) / 21600000, num(c.get("sat")) / 100000, num(c.get("lum")) / 100000
            base = _hex(tuple(x * 255 for x in colorsys.hls_to_rgb(hh, ll, ss))).lstrip("#")
        return apply_mods("#" + base, c)


# ------------------------------------------------------------------ fyllning och linjer

def paint_from(el, ctx: Ctx, ph=None):
    """Tolka a:spPr/a:tcPr/a:bgPr-liknande element. Returnerar dict eller None om ospecificerat."""
    if el is None:
        return None
    for ch in el:
        t = ln(ch)
        if t == "noFill":
            return {"type": "none"}
        if t == "solidFill":
            col = ctx.color(ch, ph)
            return {"type": "solid", "color": col[0], "alpha": col[1]} if col else None
        if t == "gradFill":
            stops = []
            for gs in ch.iter(q("a:gs")):
                col = ctx.color(gs, ph)
                if col:
                    stops.append((num(gs.get("pos")) / 100000, col[0], col[1]))
            if not stops:
                return None
            lin = kid(ch, "a:lin")
            path = kid(ch, "a:path")
            return {"type": "grad", "stops": sorted(stops), "angle": num(lin.get("ang")) / 60000 if lin is not None else 90.0,
                    "radial": path is not None}
        if t == "pattFill":
            col = ctx.color(kid(ch, "a:fgClr"), ph)
            return {"type": "solid", "color": col[0], "alpha": col[1]} if col else None
        if t == "blipFill":
            return {"type": "blip", "el": ch}
        if t == "grpFill":
            return {"type": "none"}
    return None


def paint_attr(p, ctx: Ctx, attr="fill") -> str:
    if p is None or p["type"] == "none":
        return f'{attr}="none"'
    if p["type"] == "solid":
        s = f'{attr}="{p["color"]}"'
        if p.get("alpha", 1) < 0.999:
            s += f' {attr}-opacity="{f2(p["alpha"])}"'
        return s
    if p["type"] == "grad":
        gid = ctx.uid("g")
        stops = "".join(f'<stop offset="{f2(o)}" stop-color="{c}" stop-opacity="{f2(a)}"/>' for o, c, a in p["stops"])
        if p.get("radial"):
            ctx.defs.append(f'<radialGradient id="{gid}">{stops}</radialGradient>')
        else:
            ang = math.radians(p["angle"])
            dx, dy = math.cos(ang) / 2, math.sin(ang) / 2
            ctx.defs.append(f'<linearGradient id="{gid}" x1="{f2(0.5 - dx)}" y1="{f2(0.5 - dy)}" x2="{f2(0.5 + dx)}" '
                            f'y2="{f2(0.5 + dy)}">{stops}</linearGradient>')
        return f'{attr}="url(#{gid})"'
    if p["type"] == "blip":
        return f'{attr}="#DDDDDD"'
    return f'{attr}="none"'


def style_ref(style, tag, ctx: Ctx):
    """Färg ur p:style (fillRef/lnRef/fontRef) som (hex, alfa) + idx."""
    if style is None:
        return None, 0
    r = kid(style, "a:" + tag)
    if r is None:
        return None, 0
    return ctx.color(r), int(num(r.get("idx"), 0))


def shape_fill(spPr, style, ctx: Ctx, default_none=True):
    p = paint_from(spPr, ctx)
    if p is not None:
        if p["type"] == "solid" or p["type"] == "grad":
            return p
        if p["type"] == "none":
            return p
        return p
    col, idx = style_ref(style, "fillRef", ctx)
    if col and idx > 0:
        # Temats fyllningar (ofta toningar) förenklas till platt färg
        if idx >= 1000:
            idx -= 1000
        return {"type": "solid", "color": col[0], "alpha": col[1]}
    return {"type": "none"} if default_none else None


def shape_line(spPr, style, ctx: Ctx):
    """Linjeegenskaper: dict(color, alpha, w, dash, head, tail) eller None."""
    lnel = kid(spPr, "a:ln")
    col, idx = style_ref(style, "lnRef", ctx)
    w = None
    color = None
    dash = None
    head = tail = None
    if lnel is not None:
        if lnel.get("w"):
            w = num(lnel.get("w")) / EMU_PT
        p = paint_from(lnel, ctx, ph=col)
        if p is not None:
            if p["type"] == "none":
                return None
            if p["type"] == "solid":
                color = (p["color"], p.get("alpha", 1))
            elif p["type"] == "grad":
                color = (p["stops"][0][1], p["stops"][0][2])
        pd = kid(lnel, "a:prstDash")
        if pd is not None and pd.get("val") not in (None, "solid"):
            dash = pd.get("val")
        he, te = kid(lnel, "a:headEnd"), kid(lnel, "a:tailEnd")
        head = he.get("type") if he is not None and he.get("type") not in (None, "none") else None
        tail = te.get("type") if te is not None and te.get("type") not in (None, "none") else None
    if color is None:
        if col and idx > 0:
            color = col
        else:
            return None
    if w is None:
        lw = ctx.theme.line_widths
        w = (lw[min(idx, len(lw)) - 1] if idx > 0 else 9525) / EMU_PT
    return {"color": color[0], "alpha": color[1], "w": max(w, 0.25), "dash": dash, "head": head, "tail": tail}


DASHES = {"dash": (4, 3), "sysDash": (3, 1), "dot": (1, 2), "sysDot": (1, 1), "lgDash": (8, 3), "dashDot": (4, 3, 1, 3),
          "lgDashDot": (8, 3, 1, 3), "lgDashDotDot": (8, 3, 1, 3, 1, 3), "sysDashDot": (3, 1, 1, 1)}


def line_attr(lnp, ctx: Ctx, with_markers=True) -> str:
    if lnp is None:
        return 'stroke="none"'
    s = f'stroke="{lnp["color"]}" stroke-width="{f2(lnp["w"])}"'
    if lnp.get("alpha", 1) < 0.999:
        s += f' stroke-opacity="{f2(lnp["alpha"])}"'
    if lnp.get("dash") in DASHES:
        s += ' stroke-dasharray="%s"' % ",".join(f2(d * lnp["w"]) for d in DASHES[lnp["dash"]])
    if with_markers:
        for end, key in (("start", "head"), ("end", "tail")):
            if lnp.get(key):
                mid = ctx.uid("m")
                kind = lnp[key]
                if kind in ("oval",):
                    shape = '<circle cx="5" cy="5" r="4"/>'
                elif kind == "diamond":
                    shape = '<path d="M5 0 L10 5 L5 10 L0 5 Z"/>'
                elif kind == "arrow":
                    shape = '<path d="M0 0 L10 5 L0 10" fill="none" stroke-width="1.6" stroke="%s"/>' % lnp["color"]
                else:  # triangle, stealth
                    shape = '<path d="M0 0 L10 5 L0 10 Z"/>'
                ctx.defs.append(f'<marker id="{mid}" viewBox="0 0 10 10" refX="{8 if kind != "oval" else 5}" refY="5" '
                                f'markerWidth="4" markerHeight="4" orient="auto-start-reverse" fill="{lnp["color"]}">{shape}</marker>')
                s += f' marker-{end}="url(#{mid})"'
    s += ' stroke-linejoin="round"'
    return s


# ------------------------------------------------------------------ geometri

def adj_values(prstGeom):
    out = {}
    av = kid(prstGeom, "a:avLst")
    for gd in kids(av, "a:gd"):
        m = re.match(r"val\s+(-?\d+)", gd.get("fmla", ""))
        if m:
            out[gd.get("name")] = int(m.group(1))
    return out


def pts(*xy):
    return " ".join(f"{f2(x)},{f2(y)}" for x, y in zip(xy[0::2], xy[1::2]))


def preset_path(prst: str, w: float, h: float, adj: dict, ctx: Ctx) -> str | None:
    """SVG-path i lokala koordinater (0..w, 0..h). None för linjetyper."""
    ss = min(w, h)

    def a(name, default):
        return adj.get(name, default) / 100000.0

    if prst in ("rect", "flowChartProcess", "frame", "flowChartAlternateProcess" if False else "_"):
        return f"M0,0 H{f2(w)} V{f2(h)} H0 Z"
    if prst in ("roundRect", "flowChartAlternateProcess", "flowChartTerminator"):
        r = ss / 2 if prst == "flowChartTerminator" else min(a("adj", 16667) * ss, ss / 2)
        return (f"M{f2(r)},0 H{f2(w - r)} A{f2(r)},{f2(r)} 0 0 1 {f2(w)},{f2(r)} V{f2(h - r)} "
                f"A{f2(r)},{f2(r)} 0 0 1 {f2(w - r)},{f2(h)} H{f2(r)} A{f2(r)},{f2(r)} 0 0 1 0,{f2(h - r)} "
                f"V{f2(r)} A{f2(r)},{f2(r)} 0 0 1 {f2(r)},0 Z")
    if prst in ("ellipse", "flowChartConnector"):
        return (f"M0,{f2(h / 2)} A{f2(w / 2)},{f2(h / 2)} 0 1 1 {f2(w)},{f2(h / 2)} "
                f"A{f2(w / 2)},{f2(h / 2)} 0 1 1 0,{f2(h / 2)} Z")
    if prst == "triangle":
        ax = a("adj", 50000) * w
        return f"M{pts(ax, 0, w, h, 0, h)} Z"
    if prst == "rtTriangle":
        return f"M{pts(0, 0, w, h, 0, h)} Z"
    if prst in ("diamond", "flowChartDecision"):
        return f"M{pts(w / 2, 0, w, h / 2, w / 2, h, 0, h / 2)} Z"
    if prst in ("parallelogram", "flowChartInputOutput"):
        o = min(a("adj", 25000) * ss, w)
        return f"M{pts(o, 0, w, 0, w - o, h, 0, h)} Z"
    if prst == "trapezoid":
        o = min(a("adj", 25000) * ss, w / 2)
        return f"M{pts(o, 0, w - o, 0, w, h, 0, h)} Z"
    if prst in ("pentagon", "homePlate"):
        if prst == "homePlate":
            o = min(a("adj", 50000) * ss, w)
            return f"M{pts(0, 0, w - o, 0, w, h / 2, w - o, h, 0, h)} Z"
    if prst in ("pentagon", "hexagon", "octagon", "heptagon", "decagon", "dodecagon"):
        n = {"pentagon": 5, "hexagon": 6, "octagon": 8, "heptagon": 7, "decagon": 10, "dodecagon": 12}[prst]
        if prst == "hexagon":
            o = min(a("adj", 25000) * ss, w / 2)
            return f"M{pts(o, 0, w - o, 0, w, h / 2, w - o, h, o, h, 0, h / 2)} Z"
        if prst == "octagon":
            o = min(a("adj", 29289) * ss, w / 2, h / 2)
            return f"M{pts(o, 0, w - o, 0, w, o, w, h - o, w - o, h, o, h, 0, h - o, 0, o)} Z"
        start = -math.pi / 2
        P = []
        for i in range(n):
            t = start + 2 * math.pi * i / n
            P += [w / 2 + w / 2 * math.cos(t), h / 2 + h / 2 * math.sin(t)]
        return f"M{pts(*P)} Z"
    if prst == "chevron":
        o = min(a("adj", 50000) * ss, w)
        return f"M{pts(0, 0, w - o, 0, w, h / 2, w - o, h, 0, h, o, h / 2)} Z"
    if prst in ("rightArrow", "leftArrow", "upArrow", "downArrow"):
        a1, a2 = a("adj1", 50000), a("adj2", 50000)
        if prst in ("rightArrow", "leftArrow"):
            sh, hl = h * a1, min(a2 * ss, w)
            y1, y2 = (h - sh) / 2, (h + sh) / 2
            if prst == "rightArrow":
                return f"M{pts(0, y1, w - hl, y1, w - hl, 0, w, h / 2, w - hl, h, w - hl, y2, 0, y2)} Z"
            return f"M{pts(w, y1, hl, y1, hl, 0, 0, h / 2, hl, h, hl, y2, w, y2)} Z"
        sw, hl = w * a1, min(a2 * ss, h)
        x1, x2 = (w - sw) / 2, (w + sw) / 2
        if prst == "downArrow":
            return f"M{pts(x1, 0, x2, 0, x2, h - hl, w, h - hl, w / 2, h, 0, h - hl, x1, h - hl)} Z"
        return f"M{pts(x1, h, x2, h, x2, hl, w, hl, w / 2, 0, 0, hl, x1, hl)} Z"
    if prst == "leftRightArrow":
        a1, a2 = a("adj1", 50000), a("adj2", 50000)
        sh, hl = h * a1, min(a2 * ss, w / 2)
        y1, y2 = (h - sh) / 2, (h + sh) / 2
        return f"M{pts(0, h / 2, hl, 0, hl, y1, w - hl, y1, w - hl, 0, w, h / 2, w - hl, h, w - hl, y2, hl, y2, hl, h)} Z"
    if prst in ("plus", "mathPlus"):
        o = a("adj", 25000) * ss
        return f"M{pts(o, 0, w - o, 0, w - o, o, w, o, w, h - o, w - o, h - o, w - o, h, o, h, o, h - o, 0, h - o, 0, o, o, o)} Z"
    if prst in ("star5", "star4", "star6", "star8"):
        n = int(prst[4:])
        inner = {4: 0.38, 5: 0.38, 6: 0.5, 8: 0.6}[n]
        P = []
        for i in range(2 * n):
            t = -math.pi / 2 + math.pi * i / n
            rr = 1 if i % 2 == 0 else inner
            P += [w / 2 + w / 2 * rr * math.cos(t), h / 2 + h / 2 * rr * math.sin(t)]
        return f"M{pts(*P)} Z"
    if prst == "donut":
        o = a("adj", 25000) * ss
        return (preset_path("ellipse", w, h, {}, ctx) + f" M{f2(o)},{f2(h / 2)} A{f2(w / 2 - o)},{f2(h / 2 - o)} 0 1 0 "
                f"{f2(w - o)},{f2(h / 2)} A{f2(w / 2 - o)},{f2(h / 2 - o)} 0 1 0 {f2(o)},{f2(h / 2)} Z")
    if prst in ("snip1Rect", "snip2SameRect", "round1Rect", "round2SameRect"):
        o = a("adj", 16667) * ss if prst.startswith("snip1") or prst.startswith("round1") else a("adj1", 16667) * ss
        if prst.startswith("snip1"):
            return f"M{pts(0, 0, w - o, 0, w, o, w, h, 0, h)} Z"
        if prst.startswith("snip2"):
            return f"M{pts(o, 0, w - o, 0, w, o, w, h, 0, h, 0, o)} Z"
        if prst.startswith("round1"):
            return f"M0,0 H{f2(w - o)} A{f2(o)},{f2(o)} 0 0 1 {f2(w)},{f2(o)} V{f2(h)} H0 Z"
        return (f"M{f2(o)},0 H{f2(w - o)} A{f2(o)},{f2(o)} 0 0 1 {f2(w)},{f2(o)} V{f2(h)} H0 V{f2(o)} "
                f"A{f2(o)},{f2(o)} 0 0 1 {f2(o)},0 Z")
    if prst in ("wedgeRectCallout", "wedgeRoundRectCallout"):
        tx, ty = w / 2 + a("adj1", -20833) * w, h / 2 + a("adj2", 62500) * h
        return f"M{pts(0, 0, w, 0, w, h, w * 0.6, h, tx, ty, w * 0.3, h, 0, h)} Z"
    if prst in ("can", "cube", "flowChartDocument", "flowChartMagneticDisk", "cloud", "heart", "sun", "moon",
                "blockArc", "arc", "pie", "chord", "teardrop", "flowChartPredefinedProcess", "flowChartManualInput"):
        ctx.warn(f"form '{prst}' ritad som rektangel/ellips")
        if prst in ("cloud", "sun", "moon", "pie", "chord", "teardrop", "heart"):
            return preset_path("ellipse", w, h, {}, ctx)
        return f"M0,0 H{f2(w)} V{f2(h)} H0 Z"
    if prst in LINE_PRESETS:
        return None
    ctx.warn(f"okänd form '{prst}' ritad som rektangel")
    return f"M0,0 H{f2(w)} V{f2(h)} H0 Z"


LINE_PRESETS = {"line", "straightConnector1", "bentConnector2", "bentConnector3", "bentConnector4", "bentConnector5",
                "curvedConnector2", "curvedConnector3", "curvedConnector4", "curvedConnector5", "lineInv"}


def connector_path(prst: str, w: float, h: float, adj: dict) -> str:
    if prst.startswith("bentConnector3"):
        x = adj.get("adj1", 50000) / 100000 * w
        return f"M0,0 H{f2(x)} V{f2(h)} H{f2(w)}"
    if prst.startswith("bentConnector2"):
        return f"M0,0 H{f2(w)} V{f2(h)}"
    if prst.startswith("curvedConnector"):
        return f"M0,0 C{f2(w / 2)},0 {f2(w / 2)},{f2(h)} {f2(w)},{f2(h)}"
    if prst == "lineInv":
        return f"M0,{f2(h)} L{f2(w)},0"
    return f"M0,0 L{f2(w)},{f2(h)}"


def custom_path(custGeom, w: float, h: float, ctx: Ctx) -> str:
    out = []
    for path in kids(kid(custGeom, "a:pathLst"), "a:path"):
        pw, ph = num(path.get("w"), 0), num(path.get("h"), 0)
        sx = w / pw if pw else 1 / EMU_PT
        sy = h / ph if ph else 1 / EMU_PT
        cur = (0.0, 0.0)
        for cmd in path:
            t = ln(cmd)
            P = [(num(p.get("x")) * sx, num(p.get("y")) * sy) for p in kids(cmd, "a:pt")]
            if t == "moveTo" and P:
                out.append(f"M{f2(P[0][0])},{f2(P[0][1])}")
                cur = P[0]
            elif t == "lnTo" and P:
                out.append(f"L{f2(P[0][0])},{f2(P[0][1])}")
                cur = P[0]
            elif t == "cubicBezTo" and len(P) == 3:
                out.append("C" + " ".join(f"{f2(x)},{f2(y)}" for x, y in P))
                cur = P[2]
            elif t == "quadBezTo" and len(P) == 2:
                out.append("Q" + " ".join(f"{f2(x)},{f2(y)}" for x, y in P))
                cur = P[1]
            elif t == "arcTo":
                wr, hr = num(cmd.get("wR")) * sx, num(cmd.get("hR")) * sy
                st, sw = math.radians(num(cmd.get("stAng")) / 60000), math.radians(num(cmd.get("swAng")) / 60000)
                cx, cy = cur[0] - wr * math.cos(st), cur[1] - hr * math.sin(st)
                ex, ey = cx + wr * math.cos(st + sw), cy + hr * math.sin(st + sw)
                out.append(f"A{f2(wr)},{f2(hr)} 0 {1 if abs(sw) > math.pi else 0} {1 if sw > 0 else 0} {f2(ex)},{f2(ey)}")
                cur = (ex, ey)
            elif t == "close":
                out.append("Z")
    return " ".join(out) or f"M0,0 H{f2(w)} V{f2(h)} H0 Z"


# ------------------------------------------------------------------ text

def font_css(name: str | None) -> str:
    n = name or "Calibri"
    serif = any(s in n for s in ("Georgia", "Times", "Cambria", "Garamond", "Book", "Palatino", "Constantia", "Iowan"))
    mono = any(s in n for s in ("Consolas", "Courier", "Mono"))
    fb = "Georgia, 'Times New Roman', serif" if serif else ("Menlo, Consolas, monospace" if mono else
                                                            "Carlito, 'Helvetica Neue', Arial, sans-serif")
    return f"'{n}', {fb}".replace('"', "")


_FONT_DIRS = ["/System/Library/Fonts", "/System/Library/Fonts/Supplemental", "/Library/Fonts",
              str(Path.home() / "Library/Fonts"), "/usr/share/fonts", "/usr/local/share/fonts",
              "C:/Windows/Fonts"]
_font_index: dict | None = None
_font_cache: dict = {}


def _fonts() -> dict:
    """Index över lokala typsnittsfiler (namn utan mellanslag, gemener → sökväg)."""
    global _font_index
    if _font_index is None:
        _font_index = {}
        for d in _FONT_DIRS:
            try:
                for f in Path(d).rglob("*"):
                    if f.suffix.lower() in (".ttf", ".ttc", ".otf"):
                        _font_index.setdefault(f.stem.lower().replace(" ", "").replace("-", ""), str(f))
            except Exception:
                continue
    return _font_index


def _render_font(name: str):
    """Det typsnitt webbläsaren troligen använder (första i reservlistan som finns lokalt) som PIL-font."""
    if name in _font_cache:
        return _font_cache[name]
    font = None
    try:
        from PIL import ImageFont
        idx = _fonts()
        for cand in [c.strip(" '") for c in font_css(name).split(",")]:
            key = cand.lower().replace(" ", "").replace("-", "")
            if key in idx:
                font = ImageFont.truetype(idx[key], 100)
                break
    except Exception:
        font = None
    _font_cache[name] = font
    return font


def measure(text: str, size: float, font: str, bold: bool) -> float:
    """Textbredd i punkter. Mäter med det lokala reservtypsnittet (PIL) om möjligt, annars uppskattning."""
    f = _render_font(font or "Calibri")
    if f is not None:
        try:
            return f.getlength(text) * size / 100 * (1.06 if bold else 1.0)
        except Exception:
            pass
    if _skillverket_text_width:
        return _skillverket_text_width(text, size, font or "Calibri", bold)
    return len(text) * size * 0.53 * (1.07 if bold else 1)


class TextStyleChain:
    """Arvskedja för textegenskaper: form → layoutplatshållare → mallplatshållare → mallens textstilar → presentationen."""

    def __init__(self, lst_styles: list, bodies: list, theme: Theme, ctx: Ctx, font_ref_color=None, font_ref_font=None):
        self.lst = [x for x in lst_styles if x is not None]
        self.bodies = [x for x in bodies if x is not None]
        self.theme, self.ctx = theme, ctx
        self.font_ref_color = font_ref_color
        self.font_ref_font = font_ref_font

    def lvl_ppr(self, lvl: int):
        tag = f"a:lvl{lvl + 1}pPr"
        return [kid(s, tag) for s in self.lst if kid(s, tag) is not None]

    def body_attr(self, name, default=None):
        for b in self.bodies:
            if b.get(name) is not None:
                return b.get(name)
        return default

    def autofit_scale(self):
        b = self.bodies[0] if self.bodies else None
        na = kid(b, "a:normAutofit")
        if na is not None:
            return num(na.get("fontScale"), 100000) / 100000, num(na.get("lnSpcReduction"), 0) / 100000
        return 1.0, 0.0


def resolve_font(face: str | None, theme: Theme) -> str | None:
    if not face:
        return None
    if face.startswith("+mj"):
        return theme.major
    if face.startswith("+mn"):
        return theme.minor
    return face


def run_props(rpr_list: list, chain: TextStyleChain):
    """Slår ihop rPr/defRPr i prioritetsordning."""
    st = {"size": None, "b": None, "i": None, "u": None, "strike": None, "color": None, "font": None, "caps": None,
          "baseline": None}
    for r in rpr_list:
        if r is None:
            continue
        if st["size"] is None and r.get("sz"):
            st["size"] = num(r.get("sz")) / 100
        for k, attr in (("b", "b"), ("i", "i")):
            if st[k] is None and r.get(attr) is not None:
                st[k] = r.get(attr) in ("1", "true")
        if st["u"] is None and r.get("u") is not None:
            st["u"] = r.get("u") != "none"
        if st["strike"] is None and r.get("strike") is not None:
            st["strike"] = r.get("strike") != "noStrike"
        if st["caps"] is None and r.get("cap") is not None:
            st["caps"] = r.get("cap")
        if st["baseline"] is None and r.get("baseline") is not None:
            st["baseline"] = num(r.get("baseline")) / 100000
        if st["color"] is None:
            sf = kid(r, "a:solidFill")
            if sf is not None:
                st["color"] = chain.ctx.color(sf)
            elif kid(r, "a:gradFill") is not None:
                gs = r.find(".//" + q("a:gs"))
                st["color"] = chain.ctx.color(gs)
        if st["font"] is None:
            lat = kid(r, "a:latin")
            if lat is not None and lat.get("typeface"):
                st["font"] = resolve_font(lat.get("typeface"), chain.theme)
    if st["color"] is None:
        st["color"] = chain.font_ref_color or (chain.ctx.scheme("tx1"), 1.0)
    if st["font"] is None:
        st["font"] = chain.font_ref_font or chain.theme.minor
    st["size"] = st["size"] or 18.0
    for k in ("b", "i", "u", "strike"):
        st[k] = bool(st[k])
    return st


def para_props(p, lvl: int, chain: TextStyleChain):
    ppr = kid(p, "a:pPr")
    sources = ([ppr] if ppr is not None else []) + chain.lvl_ppr(lvl)

    def first(attr, default=None):
        for s in sources:
            if s.get(attr) is not None:
                return s.get(attr)
        return default

    def first_child(tag):
        for s in sources:
            c = kid(s, tag)
            if c is not None:
                return c
        return None

    bullet = None
    for s in sources:
        found = False
        for c in s:
            t = ln(c)
            if t == "buNone":
                bullet, found = None, True
                break
            if t == "buChar":
                bullet, found = {"char": c.get("char", "•")}, True
                break
            if t == "buAutoNum":
                bullet, found = {"auto": c.get("type", "arabicPeriod"), "start": int(num(c.get("startAt"), 1))}, True
                break
            if t == "buBlip":
                bullet, found = {"char": "■"}, True
                break
        if found:
            break
    if bullet is not None:
        bc = first_child("a:buClr")
        bullet["color"] = chain.ctx.color(bc) if bc is not None else None
        bsp = first_child("a:buSzPct")
        bullet["scale"] = num(bsp.get("val"), 100000) / 100000 if bsp is not None else 1.0
        bf = first_child("a:buFont")
        bullet["font"] = bf.get("typeface") if bf is not None else None

    def spacing(tag, default_pct=None):
        e = first_child(tag)
        if e is None:
            return ("pct", default_pct) if default_pct is not None else ("pts", 0.0)
        if kid(e, "a:spcPct") is not None:
            return ("pct", num(kid(e, "a:spcPct").get("val"), 100000) / 100000)
        if kid(e, "a:spcPts") is not None:
            return ("pts", num(kid(e, "a:spcPts").get("val"), 0) / 100)
        return ("pts", 0.0)

    def_rpr = [kid(s, "a:defRPr") for s in sources]
    return {
        "algn": first("algn", "l"),
        "marL": num(first("marL", 0)) / EMU_PT,
        "indent": num(first("indent", 0)) / EMU_PT,
        "bullet": bullet,
        "lnSpc": spacing("a:lnSpc", 1.0),
        "spcBef": spacing("a:spcBef"),
        "spcAft": spacing("a:spcAft"),
        "defRPr": def_rpr,
    }


ROMAN = [(1000, "m"), (900, "cm"), (500, "d"), (400, "cd"), (100, "c"), (90, "xc"), (50, "l"), (40, "xl"), (10, "x"),
         (9, "ix"), (5, "v"), (4, "iv"), (1, "i")]


def autonum(kind: str, n: int) -> str:
    def roman(k):
        s = ""
        for v, r in ROMAN:
            while k >= v:
                s += r
                k -= v
        return s
    base = str(n)
    if kind.startswith("alphaLc"):
        base = chr(ord("a") + (n - 1) % 26)
    elif kind.startswith("alphaUc"):
        base = chr(ord("A") + (n - 1) % 26)
    elif kind.startswith("romanLc"):
        base = roman(n)
    elif kind.startswith("romanUc"):
        base = roman(n).upper()
    if kind.endswith("ParenBoth"):
        return f"({base})"
    if kind.endswith("ParenR"):
        return f"{base})"
    if kind.endswith("Plain"):
        return base
    return f"{base}."


def text_svg(txBody, chain: TextStyleChain, w: float, h: float, ctx: Ctx, insets=None, anchor_override=None):
    """Lägger ut textramen i lokala koordinater. Returnerar SVG-sträng."""
    if txBody is None:
        return ""
    paras = kids(txBody, "a:p")
    if not paras or not any((r.text or "").strip() for r in txBody.iter(q("a:t"))):
        return ""
    if insets is None:
        insets = (num(chain.body_attr("lIns", 91440)) / EMU_PT, num(chain.body_attr("tIns", 45720)) / EMU_PT,
                  num(chain.body_attr("rIns", 91440)) / EMU_PT, num(chain.body_attr("bIns", 45720)) / EMU_PT)
    li, ti, ri, bi = insets
    anchor = anchor_override or chain.body_attr("anchor", "t")
    nowrap = chain.body_attr("wrap", "square") == "none"
    vert = chain.body_attr("vert", "horz")
    fscale, lnred = chain.autofit_scale()
    rot_text = None
    bw, bh = w, h
    if vert in ("vert", "eaVert", "wordArtVert"):
        rot_text, bw, bh = 90, h, w
    elif vert == "vert270":
        rot_text, bw, bh = 270, h, w
    avail = max(bw - li - ri, 1)

    lines_all = []  # (y_offset placeholder) list of dict
    counters: dict = {}
    total = 0.0
    first_para = True
    for p in paras:
        ppr = kid(p, "a:pPr")
        lvl = int(num(ppr.get("lvl"), 0)) if ppr is not None else 0
        pp = para_props(p, lvl, chain)
        tokens = []  # (text, style) ; text "\n" = radbrytning
        end_rpr = kid(p, "a:endParaRPr")
        for r in p:
            t = ln(r)
            if t in ("r", "fld"):
                st = run_props([kid(r, "a:rPr")] + pp["defRPr"], chain)
                txt = "".join(x.text or "" for x in kids(r, "a:t"))
                if st["caps"] == "all":
                    txt = txt.upper()
                if txt:
                    tokens.append((txt, st))
            elif t == "br":
                tokens.append(("\n", run_props([kid(r, "a:rPr")] + pp["defRPr"], chain)))
        empty_st = run_props([end_rpr] + pp["defRPr"], chain)
        if fscale < 1:
            tokens = [(tx, dict(st, size=st["size"] * fscale)) for tx, st in tokens]
            empty_st = dict(empty_st, size=empty_st["size"] * fscale)
        # bullet
        btxt = None
        if pp["bullet"] is not None and tokens:
            b = pp["bullet"]
            if "auto" in b:
                key = (lvl, b["auto"])
                counters[key] = counters.get(key, b.get("start", 1) - 1) + 1
                btxt = autonum(b["auto"], counters[key])
            else:
                btxt = b["char"]
                if b.get("font") in ("Wingdings", "Symbol") and not btxt.isalnum():
                    btxt = "•" if btxt in ("§", "", "l", "Ø", "ü") or ord(btxt[0]) > 0xF000 else "•"
        else:
            counters = {k: v for k, v in counters.items() if k[0] < lvl}
        # radbrytning
        x0_first = pp["marL"] + (pp["indent"] if btxt is None else 0)
        x0_rest = pp["marL"]
        lines = []
        cur, cur_w = [], 0.0
        width_first = avail - x0_first
        width_rest = avail - x0_rest

        def flush():
            nonlocal cur, cur_w
            while cur and cur[-1][0].isspace():
                cur_w -= cur[-1][2]
                cur.pop()
            lines.append(cur)
            cur, cur_w = [], 0.0

        for txt, st in tokens:
            if txt == "\n":
                flush()
                continue
            for word in re.findall(r"\s+|\S+", txt):
                ww = measure(word, st["size"], st["font"], st["b"])
                limit = width_first if not lines else width_rest
                if not nowrap and cur and not word.isspace() and cur_w + ww > limit:
                    flush()
                    limit = width_rest
                if not cur and word.isspace():
                    continue
                if not nowrap and ww > limit and len(word) > 1:  # mycket långt ord: bryt på tecken
                    piece = ""
                    for chx in word:
                        if measure(piece + chx, st["size"], st["font"], st["b"]) > limit - cur_w and piece:
                            cur.append((piece, st, measure(piece, st["size"], st["font"], st["b"])))
                            flush()
                            limit = width_rest
                            piece = ""
                        piece += chx
                    word, ww = piece, measure(piece, st["size"], st["font"], st["b"])
                cur.append((word, st, ww))
                cur_w += ww
        flush()
        # höjder
        kind, val = pp["lnSpc"]
        bef = pp["spcBef"]
        aft = pp["spcAft"]
        for i, segs in enumerate(lines):
            size = max((s[1]["size"] for s in segs), default=empty_st["size"])
            lh = size * 1.2 * max(val - lnred, 0.5) if kind == "pct" else val
            spc_b = 0.0
            if i == 0 and not first_para:
                spc_b = bef[1] * size * 1.2 if bef[0] == "pct" else bef[1]
            elif i == 0 and first_para:
                spc_b = 0.0
            spc_a = 0.0
            if i == len(lines) - 1:
                spc_a = aft[1] * size * 1.2 if aft[0] == "pct" else aft[1]
            lines_all.append({"segs": segs, "size": size, "lh": lh, "before": spc_b, "after": spc_a, "algn": pp["algn"],
                              "x0": x0_first if i == 0 else x0_rest, "bullet": btxt if i == 0 else None, "pp": pp,
                              "bst": (segs[0][1] if segs else empty_st)})
            total += spc_b + lh + spc_a
        first_para = False

    if anchor == "ctr":
        y = ti + (bh - ti - bi - total) / 2
    elif anchor == "b":
        y = bh - bi - total
    else:
        y = ti
    out = []
    for L in lines_all:
        y += L["before"]
        base = y + L["lh"] * 0.78 if L["lh"] >= L["size"] else y + L["size"] * 0.9
        segs = L["segs"]
        if L["bullet"]:
            b = L["pp"]["bullet"]
            bst = L["bst"]
            bcol = (b.get("color") or bst["color"])
            bx = li + L["pp"]["marL"] + L["pp"]["indent"]
            out.append(f'<text x="{f2(bx)}" y="{f2(base)}" font-family="{esc(font_css(bst["font"]))}" '
                       f'font-size="{f2(bst["size"] * b.get("scale", 1))}" fill="{bcol[0]}">{esc(L["bullet"])}</text>')
        if segs:
            algn = L["algn"]
            if algn == "ctr":
                x, ta = li + L["x0"] + (avail - L["x0"]) / 2, "middle"
            elif algn == "r":
                x, ta = bw - ri, "end"
            else:
                x, ta = li + L["x0"], "start"
            spans = []
            for word, st, _ in _merge(segs):
                attrs = [f'font-family="{esc(font_css(st["font"]))}"', f'font-size="{f2(st["size"])}"',
                         f'fill="{st["color"][0]}"']
                if st["color"][1] < 0.999:
                    attrs.append(f'fill-opacity="{f2(st["color"][1])}"')
                if st["b"]:
                    attrs.append('font-weight="700"')
                if st["i"]:
                    attrs.append('font-style="italic"')
                deco = [d for d, on in (("underline", st["u"]), ("line-through", st["strike"])) if on]
                if deco:
                    attrs.append(f'text-decoration="{" ".join(deco)}"')
                if st.get("baseline"):
                    attrs.append(f'baseline-shift="{f2(st["baseline"] * 100)}%"')
                spans.append(f'<tspan {" ".join(attrs)}>{esc(word)}</tspan>')
            out.append(f'<text x="{f2(x)}" y="{f2(base)}" text-anchor="{ta}" xml:space="preserve">{"".join(spans)}</text>')
        y += L["lh"] + L["after"]
    body = "\n".join(out)
    if rot_text:
        if rot_text == 90:
            return f'<g transform="translate({f2(w)},0) rotate(90)">{body}</g>'
        return f'<g transform="translate(0,{f2(h)}) rotate(-90)">{body}</g>'
    return body


def _merge(segs):
    """Slår ihop intilliggande ord med samma stil till ett tspan."""
    out = []
    for word, st, ww in segs:
        if out and out[-1][1] is st:
            out[-1] = (out[-1][0] + word, st, out[-1][2] + ww)
        else:
            out.append((word, st, ww))
    return out


# ------------------------------------------------------------------ platshållare

TITLE_TYPES = {"title", "ctrTitle"}
BODY_TYPES = {"body", "subTitle", "obj", None, "tbl", "chart", "pic", "dgm", "media", "clipArt"}


def ph_info(el):
    nv = el.find(".//" + q("p:nvPr"))
    ph = kid(nv, "p:ph") if nv is not None else None
    if ph is None:
        return None
    return {"type": ph.get("type"), "idx": ph.get("idx")}


def find_ph(container_el, info):
    """Hittar motsvarande platshållare i en layout/mall (efter idx, sedan typ)."""
    if container_el is None or info is None:
        return None
    tree = container_el.find(q("p:cSld") + "/" + q("p:spTree"))
    if tree is None:
        return None
    cands = []
    for sp in tree.iter(q("p:sp")):
        pi = ph_info(sp)
        if pi:
            cands.append((sp, pi))
    t = info["type"]
    if info["idx"] is not None:
        for sp, pi in cands:
            if pi["idx"] == info["idx"] and (t is None or pi["type"] == t or pi["type"] is None or t in ("obj", "body")):
                return sp
    norm = {"ctrTitle": "title", "subTitle": "body", "obj": "body", None: "body"}
    tt = norm.get(t, t)
    for sp, pi in cands:
        if norm.get(pi["type"], pi["type"]) == tt:
            return sp
    return None


def master_txstyle(master_el, info):
    ts = master_el.find(q("p:txStyles"))
    if ts is None:
        return None
    if info is None:
        return None
    if info["type"] in TITLE_TYPES:
        return kid(ts, "p:titleStyle")
    if info["type"] in ("dt", "ftr", "sldNum", "hdr"):
        return kid(ts, "p:otherStyle")
    return kid(ts, "p:bodyStyle")


def xfrm_of(el):
    """(x, y, w, h, rot, flipH, flipV) i punkter ur spPr/grpSpPr/p:xfrm."""
    x = None
    for path in ("p:spPr/a:xfrm", "p:grpSpPr/a:xfrm", "p:xfrm"):
        parts = path.split("/")
        cur = el
        for pth in parts:
            cur = kid(cur, pth)
            if cur is None:
                break
        if cur is not None:
            x = cur
            break
    if x is None:
        return None
    off, ext = kid(x, "a:off"), kid(x, "a:ext")
    if off is None or ext is None:
        return None
    return (num(off.get("x")) / EMU_PT, num(off.get("y")) / EMU_PT, num(ext.get("cx")) / EMU_PT,
            num(ext.get("cy")) / EMU_PT, num(x.get("rot")) / 60000, x.get("flipH") in ("1", "true"),
            x.get("flipV") in ("1", "true"), x)


# ------------------------------------------------------------------ rendering av element

class Renderer:
    def __init__(self, ctx: Ctx):
        self.ctx = ctx
        prs_el = ctx.prs.part._element
        self.default_text = prs_el.find(q("p:defaultTextStyle"))
        self.layout_el = ctx.layout._element
        self.master_el = ctx.master._element
        self.stats = Counter()

    # -- hjälp
    def default_text_without_color(self):
        if not hasattr(self, "_dt_nocolor"):
            import copy
            dt = copy.deepcopy(self.default_text) if self.default_text is not None else None
            if dt is not None:
                for d in dt.iter(q("a:defRPr")):
                    for tag in ("a:solidFill", "a:latin"):
                        for c in kids(d, tag):
                            d.remove(c)
            self._dt_nocolor = dt
        return self._dt_nocolor

    def chain_for(self, el, txBody, part_kind, style=None):
        info = ph_info(el)
        lst = [kid(txBody, "a:lstStyle")]
        bodies = [kid(txBody, "a:bodyPr")]
        if info is not None:
            for cont in ((self.layout_el, self.master_el) if part_kind == "slide" else
                         ((self.master_el,) if part_kind == "layout" else ())):
                ph = find_ph(cont, info)
                if ph is not None:
                    tb = kid(ph, "p:txBody")
                    lst.append(kid(tb, "a:lstStyle"))
                    bodies.append(kid(tb, "a:bodyPr"))
            lst.append(master_txstyle(self.master_el, info))
        fcol, ffont = None, None
        if style is not None:
            fr = kid(style, "a:fontRef")
            if fr is not None:
                fcol = self.ctx.color(fr)
                ffont = self.ctx.theme.major if fr.get("idx") == "major" else self.ctx.theme.minor
        if info is None:
            # formens fontRef (p:style) går före presentationens standardtextstil
            lst.append(self.default_text_without_color() if (fcol or ffont) else self.default_text)
        return TextStyleChain(lst, bodies, self.ctx.theme, self.ctx, fcol, ffont)

    def inherited_sppr(self, el, part_kind):
        """Lista spPr från platshållare i layout/mall (för position och fyllning)."""
        info = ph_info(el)
        out = []
        if info is None:
            return out
        conts = (self.layout_el, self.master_el) if part_kind == "slide" else ((self.master_el,) if part_kind == "layout" else ())
        for cont in conts:
            ph = find_ph(cont, info)
            if ph is not None:
                out.append(ph)
        return out

    def transform(self, x, y, w, h, rot, fh, fv):
        t = f"translate({f2(x)},{f2(y)})"
        if rot:
            t += f" rotate({f2(rot)},{f2(w / 2)},{f2(h / 2)})"
        return t

    def flip(self, w, h, fh, fv):
        if not (fh or fv):
            return ""
        return f"translate({f2(w if fh else 0)},{f2(h if fv else 0)}) scale({-1 if fh else 1},{-1 if fv else 1})"

    # -- trädet
    def tree(self, spTree, part, part_kind):
        out = []
        for el in spTree:
            try:
                s = self.element(el, part, part_kind)
                if s:
                    out.append(s)
            except Exception as e:  # robust: hoppa över och räkna
                self.ctx.warn(f"element '{ln(el)}' kunde inte ritas ({type(e).__name__})")
        return "\n".join(out)

    def element(self, el, part, part_kind):
        t = ln(el)
        if t in ("nvGrpSpPr", "grpSpPr", "extLst"):
            return ""
        if t == "sp":
            return self.shape(el, part, part_kind)
        if t == "cxnSp":
            return self.shape(el, part, part_kind, connector=True)
        if t == "pic":
            return self.picture(el, part, part_kind)
        if t == "grpSp":
            return self.group(el, part, part_kind)
        if t == "graphicFrame":
            return self.graphic_frame(el, part, part_kind)
        if t == "AlternateContent":
            fb = kid(el, "mc:Fallback")
            ch = kid(el, "mc:Choice")
            for cont in (ch, fb):
                if cont is None:
                    continue
                inner = [self.element(c, part, part_kind) for c in cont]
                if any(inner):
                    return "\n".join(x for x in inner if x)
            return ""
        if t == "contentPart":
            self.ctx.warn("handskrift/innehållsdel (contentPart) hoppades över")
            return ""
        self.ctx.warn(f"okänt element '{t}' hoppades över")
        return ""

    def group(self, el, part, part_kind):
        xf = xfrm_of(el)
        inner = self.tree(el, part, part_kind)
        if xf is None:
            return f"<g>{inner}</g>"
        x, y, w, h, rot, fh, fv, xel = xf
        cho, che = kid(xel, "a:chOff"), kid(xel, "a:chExt")
        cx, cy = (num(cho.get("x")) / EMU_PT, num(cho.get("y")) / EMU_PT) if cho is not None else (x, y)
        cw, chh = (num(che.get("cx")) / EMU_PT, num(che.get("cy")) / EMU_PT) if che is not None else (w, h)
        sx = w / cw if cw else 1
        sy = h / chh if chh else 1
        t = self.transform(x, y, w, h, rot, fh, fv)
        fl = self.flip(w, h, fh, fv)
        t2 = f"scale({f2(sx) if abs(sx - 1) > 1e-4 else 1},{f2(sy) if abs(sy - 1) > 1e-4 else 1}) translate({f2(-cx)},{f2(-cy)})"
        self.stats["grupper"] += 1
        return f'<g transform="{t} {fl} {t2}">{inner}</g>'

    def shape(self, el, part, part_kind, connector=False):
        info = ph_info(el)
        if part_kind != "slide" and info is not None:
            return ""  # platshållare i layout/mall visas inte
        spPr = kid(el, "p:spPr")
        style = kid(el, "p:style")
        xf = xfrm_of(el)
        inh = self.inherited_sppr(el, part_kind)
        if xf is None:
            for ph in inh:
                xf = xfrm_of(ph)
                if xf:
                    break
        if xf is None:
            self.ctx.warn("form utan position hoppades över")
            return ""
        x, y, w, h, rot, fh, fv, _ = xf
        geom = kid(spPr, "a:prstGeom")
        cust = kid(spPr, "a:custGeom")
        prst = geom.get("prst") if geom is not None else ("cust" if cust is not None else "rect")
        if geom is None and cust is None:
            for ph in inh:
                g = kid(kid(ph, "p:spPr"), "a:prstGeom")
                if g is not None:
                    prst, geom = g.get("prst"), g
                    break
        adj = adj_values(geom) if geom is not None else {}
        fill = paint_from(spPr, self.ctx)
        lnp = shape_line(spPr, style, self.ctx)
        if fill is None:
            for ph in inh:
                fill = paint_from(kid(ph, "p:spPr"), self.ctx)
                if fill is not None:
                    break
        if fill is None:
            fill = shape_fill(None, style, self.ctx)
        if lnp is None and kid(spPr, "a:ln") is None:
            for ph in inh:
                lnp = shape_line(kid(ph, "p:spPr"), None, self.ctx)
                if lnp:
                    break
        tr = self.transform(x, y, w, h, rot, fh, fv)
        fl = self.flip(w, h, fh, fv)
        parts = []
        if connector or prst in LINE_PRESETS:
            d = connector_path(prst, w, h, adj)
            if lnp is None:
                lnp = {"color": self.ctx.scheme("tx1"), "alpha": 1, "w": 0.75, "dash": None, "head": None, "tail": None}
            parts.append(f'<path d="{d}" fill="none" {line_attr(lnp, self.ctx)}/>')
            self.stats["linjer"] += 1
        else:
            d = custom_path(cust, w, h, self.ctx) if prst == "cust" else preset_path(prst, w, h, adj, self.ctx)
            if fill and fill["type"] == "blip":
                parts.append(self.blip_in_shape(fill["el"], d, w, h, part))
                fill_s = 'fill="none"'
            else:
                fill_s = paint_attr(fill, self.ctx)
            if fill_s != 'fill="none"' or lnp is not None:
                parts.append(f'<path d="{d}" {fill_s} {line_attr(lnp, self.ctx, with_markers=False)}/>')
            self.stats["former"] += 1
        geo = f'<g transform="{fl}">{"".join(parts)}</g>' if fl else "".join(parts)
        txt = ""
        tb = kid(el, "p:txBody")
        if tb is not None:
            chain = self.chain_for(el, tb, part_kind, style)
            ins = None
            if prst in ("ellipse",):  # textytan i en ellips är mindre
                ins_b = TextStyleChain([], chain.bodies, self.ctx.theme, self.ctx)
                l = num(ins_b.body_attr("lIns", 91440)) / EMU_PT + w * 0.146
                t = num(ins_b.body_attr("tIns", 45720)) / EMU_PT + h * 0.146
                ins = (l, t, l, t)
            txt = text_svg(tb, chain, w, h, self.ctx, ins)
            if fv and txt:  # vertikalt speglad form: texten vänds 180°
                txt = f'<g transform="rotate(180,{f2(w / 2)},{f2(h / 2)})">{txt}</g>'
            if txt:
                self.stats["textramar"] += 1
        name = el.find(".//" + q("p:cNvPr"))
        label = esc(name.get("name", "")) if name is not None else ""
        return f'<g transform="{tr}" data-namn="{label}">{geo}{txt}</g>'

    def blip_uri(self, blip_el, part):
        blip = kid(blip_el, "a:blip")
        if blip is None:
            return None
        rid = blip.get(q("r:embed"))
        if not rid:
            if blip.get(q("r:link")):
                self.ctx.warn("länkad (extern) bild visas inte")
            return None
        try:
            ip = part.rels[rid].target_part
        except Exception:
            self.ctx.warn("bildrelation saknas")
            return None
        ct = getattr(ip, "content_type", "image/png")
        if ct in ("image/x-emf", "image/x-wmf", "image/emf", "image/wmf"):
            self.ctx.warn("EMF/WMF-bild kan inte visas")
            return None
        return f"data:{ct};base64,{base64.b64encode(ip.blob).decode('ascii')}"

    def image_markup(self, blip_el, w, h, part, clip_d=None):
        uri = self.blip_uri(blip_el, part)
        if uri is None:
            return (f'<rect width="{f2(w)}" height="{f2(h)}" fill="#E6E6E6" stroke="#9E9E9E" stroke-dasharray="4,3"/>'
                    f'<text x="{f2(w / 2)}" y="{f2(h / 2)}" font-size="10" text-anchor="middle" fill="#666" '
                    f'font-family="Arial">[bild]</text>')
        src = kid(blip_el, "a:srcRect")
        l = t = r = b = 0.0
        if src is not None:
            l, t, r, b = (num(src.get(k)) / 100000 for k in ("l", "t", "r", "b"))
        vw, vh = max(1 - l - r, 0.01), max(1 - t - b, 0.01)
        cp = ""
        if clip_d:
            cid = self.ctx.uid("c")
            self.ctx.defs.append(f'<clipPath id="{cid}"><path d="{clip_d}"/></clipPath>')
            cp = f' clip-path="url(#{cid})"'
        return (f'<g{cp}><svg x="0" y="0" width="{f2(w)}" height="{f2(h)}" viewBox="{f2(l)} {f2(t)} {f2(vw)} {f2(vh)}" '
                f'preserveAspectRatio="none" overflow="hidden"><image x="0" y="0" width="1" height="1" '
                f'preserveAspectRatio="none" href="{uri}"/></svg></g>')

    def blip_in_shape(self, blip_el, d, w, h, part):
        return self.image_markup(blip_el, w, h, part, clip_d=d)

    def picture(self, el, part, part_kind):
        if part_kind != "slide" and ph_info(el) is not None:
            return ""
        xf = xfrm_of(el)
        if xf is None:
            for ph in self.inherited_sppr(el, part_kind):
                xf = xfrm_of(ph)
                if xf:
                    break
        if xf is None:
            self.ctx.warn("bild utan position hoppades över")
            return ""
        x, y, w, h, rot, fh, fv, _ = xf
        blip = kid(el, "p:blipFill")
        spPr = kid(el, "p:spPr")
        geom = kid(spPr, "a:prstGeom")
        clip = None
        if geom is not None and geom.get("prst") not in (None, "rect"):
            clip = preset_path(geom.get("prst"), w, h, adj_values(geom), self.ctx)
        img = self.image_markup(blip, w, h, part, clip)
        lnp = shape_line(spPr, kid(el, "p:style"), self.ctx)
        border = f'<rect width="{f2(w)}" height="{f2(h)}" fill="none" {line_attr(lnp, self.ctx, False)}/>' if lnp else ""
        fl = self.flip(w, h, fh, fv)
        self.stats["bilder"] += 1
        inner = f'<g transform="{fl}">{img}</g>' if fl else img
        return f'<g transform="{self.transform(x, y, w, h, rot, fh, fv)}">{inner}{border}</g>'

    def graphic_frame(self, el, part, part_kind):
        xf = xfrm_of(el)
        if xf is None:
            for ph in self.inherited_sppr(el, part_kind):
                xf = xfrm_of(ph)
                if xf:
                    break
        if xf is None:
            self.ctx.warn("grafikram utan position hoppades över")
            return ""
        x, y, w, h = xf[:4]
        gd = el.find(".//" + q("a:graphicData"))
        uri = gd.get("uri", "") if gd is not None else ""
        if uri.endswith("/table"):
            self.stats["tabeller"] += 1
            return f'<g transform="translate({f2(x)},{f2(y)})">{self.table(kid(gd, "a:tbl"), w, h)}</g>'
        if uri.endswith("/chart"):
            c = kid(gd, "c:chart")
            rid = c.get(q("r:id")) if c is not None else None
            try:
                cp = part.rels[rid].target_part
                root = etree.fromstring(cp.blob)
            except Exception:
                self.ctx.warn("diagramdel saknas")
                return ""
            self.stats["diagram"] += 1
            return f'<g transform="translate({f2(x)},{f2(y)})">{ChartRenderer(self.ctx, root).render(w, h)}</g>'
        kind = "SmartArt" if "diagram" in uri else ("OLE-objekt" if "ole" in uri.lower() else uri.split("/")[-1] or "grafik")
        self.ctx.warn(f"{kind} visas som platshållarruta")
        return (f'<g transform="translate({f2(x)},{f2(y)})"><rect width="{f2(w)}" height="{f2(h)}" fill="#F3F3F3" '
                f'stroke="#9E9E9E" stroke-dasharray="5,4"/><text x="{f2(w / 2)}" y="{f2(h / 2)}" text-anchor="middle" '
                f'font-family="Arial" font-size="12" fill="#666">[{esc(kind)} – visas inte]</text></g>')

    # -- tabeller
    def table_style(self, tbl):
        tblPr = kid(tbl, "a:tblPr")
        flags = {k: (tblPr.get(k) in ("1", "true")) if tblPr is not None else False
                 for k in ("firstRow", "lastRow", "firstCol", "lastCol", "bandRow", "bandCol")}
        sid = kid(tblPr, "a:tableStyleId")
        sid = sid.text.strip() if sid is not None and sid.text else None
        st = None
        if sid:
            try:
                tsp = self.ctx.prs.part.part_related_by(RT.TABLE_STYLES)
                root = etree.fromstring(tsp.blob)
                for s in root.findall(q("a:tblStyle")):
                    if s.get("styleId") == sid:
                        st = s
            except Exception:
                st = None
        return flags, sid, st

    def table(self, tbl, fw, fh):
        if tbl is None:
            return ""
        flags, sid, st = self.table_style(tbl)
        cols = [num(g.get("w")) / EMU_PT for g in kids(kid(tbl, "a:tblGrid"), "a:gridCol")]
        rows = kids(tbl, "a:tr")
        acc = self.ctx.scheme("accent1")

        def part_style(name):
            """(fyllning, textfärg, fet) för en tabellstilsdel."""
            if st is not None:
                pe = kid(st, "a:" + name)
                if pe is None:
                    return None
                tcs = kid(pe, "a:tcStyle")
                fill = None
                fl = kid(tcs, "a:fill")
                if fl is not None:
                    p = paint_from(fl, self.ctx)
                    fill = p
                tx = kid(pe, "a:tcTxStyle")
                col = self.ctx.color(tx) if tx is not None else None
                bold = tx is not None and tx.get("b") == "on"
                return fill, col, bold
            # Inbyggd standard (ungefär "Medium Style 2 – Accent 1", python-pptx standard)
            if sid in (None, "{5C22544A-7EE6-4342-B048-85BDC9FD1C3A}") or True:
                if name == "firstRow":
                    return {"type": "solid", "color": acc, "alpha": 1}, ("#FFFFFF", 1), True
                if name == "lastRow":
                    return {"type": "solid", "color": acc, "alpha": 1}, ("#FFFFFF", 1), True
                if name == "firstCol" or name == "lastCol":
                    return {"type": "solid", "color": acc, "alpha": 1}, ("#FFFFFF", 1), True
                if name == "band1H" or name == "band1V":
                    return {"type": "solid", "color": apply_mods(acc, etree.fromstring(
                        f'<x xmlns:a="{NS["a"]}"><a:tint val="40000"/></x>'))[0], "alpha": 1}, None, False
                if name == "wholeTbl":
                    return {"type": "solid", "color": apply_mods(acc, etree.fromstring(
                        f'<x xmlns:a="{NS["a"]}"><a:tint val="20000"/></x>'))[0], "alpha": 1}, (self.ctx.scheme("tx1"), 1), False
            return None

        out = []
        y = 0.0
        nrows = len(rows)
        ymap = []
        for r in rows:
            ymap.append(y)
            y += num(r.get("h")) / EMU_PT
        ymap.append(y)
        xmap = [0.0]
        for c in cols:
            xmap.append(xmap[-1] + c)
        texts = []
        for ri, r in enumerate(rows):
            for ci, tc in enumerate(kids(r, "a:tc")):
                if ci >= len(cols):
                    break
                if tc.get("hMerge") in ("1", "true") or tc.get("vMerge") in ("1", "true"):
                    continue
                gs = int(num(tc.get("gridSpan"), 1))
                rs = int(num(tc.get("rowSpan"), 1))
                cx, cy = xmap[ci], ymap[ri]
                cw = xmap[min(ci + gs, len(cols))] - cx
                ch = ymap[min(ri + rs, nrows)] - cy
                # stil
                fill, tcol, bold = None, None, False
                layers = ["wholeTbl"]
                if flags["bandRow"]:
                    data_i = ri - (1 if flags["firstRow"] else 0)
                    if data_i >= 0 and data_i % 2 == 0:
                        layers.append("band1H")
                if flags["bandCol"] and ci % 2 == 0:
                    layers.append("band1V")
                if flags["firstCol"] and ci == 0:
                    layers.append("firstCol")
                if flags["lastCol"] and ci == len(cols) - 1:
                    layers.append("lastCol")
                if flags["firstRow"] and ri == 0:
                    layers.append("firstRow")
                if flags["lastRow"] and ri == nrows - 1:
                    layers.append("lastRow")
                for lay in layers:
                    s = part_style(lay)
                    if s:
                        if s[0] is not None:
                            fill = s[0]
                        if s[1] is not None:
                            tcol = s[1]
                        bold = bold or s[2]
                tcPr = kid(tc, "a:tcPr")
                own = paint_from(tcPr, self.ctx)
                if own is not None:
                    fill = own
                out.append(f'<rect x="{f2(cx)}" y="{f2(cy)}" width="{f2(cw)}" height="{f2(ch)}" '
                           f'{paint_attr(fill, self.ctx)} stroke="#FFFFFF" stroke-width="1"/>')
                for side, tag, (x1, y1, x2, y2) in (("L", "a:lnL", (cx, cy, cx, cy + ch)), ("R", "a:lnR", (cx + cw, cy, cx + cw, cy + ch)),
                                                    ("T", "a:lnT", (cx, cy, cx + cw, cy)), ("B", "a:lnB", (cx, cy + ch, cx + cw, cy + ch))):
                    le = kid(tcPr, tag)
                    if le is not None:
                        p = paint_from(le, self.ctx)
                        if p and p["type"] == "solid":
                            w = num(le.get("w"), 12700) / EMU_PT
                            out.append(f'<line x1="{f2(x1)}" y1="{f2(y1)}" x2="{f2(x2)}" y2="{f2(y2)}" '
                                       f'stroke="{p["color"]}" stroke-width="{f2(w)}"/>')
                tb = kid(tc, "a:txBody")
                if tb is not None:
                    ins = tuple(num(tcPr.get(k) if tcPr is not None else None, d) / EMU_PT
                                for k, d in (("marL", 91440), ("marT", 45720), ("marR", 91440), ("marB", 45720)))
                    lst = [kid(tb, "a:lstStyle"), self.default_text_without_color() if tcol else self.default_text]
                    chain = TextStyleChain(lst, [kid(tb, "a:bodyPr")], self.ctx.theme, self.ctx,
                                           tcol or (self.ctx.scheme("tx1"), 1), None)
                    if bold:
                        tb = _with_bold(tb)
                    anchor = tcPr.get("anchor") if tcPr is not None and tcPr.get("anchor") else "t"
                    t = text_svg(tb, chain, cw, ch, self.ctx, ins, anchor)
                    if t:
                        texts.append(f'<g transform="translate({f2(cx)},{f2(cy)})">{t}</g>')
        return "\n".join(out + texts)


def _with_bold(tb):
    """Kopia av textkroppen där körningar utan uttryckligt b får fetstil (tabellhuvud)."""
    import copy
    tb = copy.deepcopy(tb)
    for r in tb.iter(q("a:r")):
        rpr = kid(r, "a:rPr")
        if rpr is None:
            rpr = etree.SubElement(r, q("a:rPr"))
            r.remove(rpr)
            r.insert(0, rpr)
        if rpr.get("b") is None:
            rpr.set("b", "1")
    return tb


# ------------------------------------------------------------------ diagram

def nice_ticks(lo: float, hi: float, n: int = 5):
    if hi == lo:
        hi = lo + 1
    raw = (hi - lo) / n
    mag = 10 ** math.floor(math.log10(abs(raw)))
    step = next(m * mag for m in (1, 2, 2.5, 5, 10) if m * mag >= raw)
    start = math.floor(lo / step) * step
    end = math.ceil(hi / step) * step
    ticks = []
    v = start
    while v <= end + step * 1e-6:
        ticks.append(round(v, 10))
        v += step
    return ticks, step


def fmt_val(v: float, code: str | None, step: float | None = None) -> str:
    code = code or "General"
    pct = "%" in code
    if pct:
        v = v * 100
    dec = 0
    m = re.search(r"0\.(0+)", code)
    if m:
        dec = len(m.group(1))
    elif code == "General":
        ref = step if step else abs(v)
        dec = 0 if (ref == 0 or float(ref).is_integer() or abs(ref) >= 10) else (1 if abs(ref) >= 1 else 2)
        if not float(v).is_integer() and dec == 0 and step is None:
            dec = 1
    s = f"{v:,.{dec}f}".replace(",", " ").replace(".", ",")
    return s + (" %" if pct else "")


class ChartRenderer:
    def __init__(self, ctx: Ctx, root):
        self.ctx, self.root = ctx, root
        c = kid(root, "c:chart")
        self.chart = c
        self.plot = kid(c, "c:plotArea")
        txpr = kid(root, "c:txPr")
        dr = txpr.find(".//" + q("a:defRPr")) if txpr is not None else None
        self.fs = num(dr.get("sz"), 1800) / 100 if dr is not None and dr.get("sz") else ctx.chart_default_pt
        self.font = font_css(ctx.theme.minor)
        self.text_col = "#595959"

    def series(self, ct):
        out = []
        for i, s in enumerate(kids(ct, "c:ser")):
            name = s.find(".//" + q("c:tx") + "//" + q("c:v"))
            name = name.text if name is not None else f"Serie {i + 1}"
            cats = self.cache(kid(s, "c:cat")) or self.cache(kid(s, "c:xVal"))
            vals = self.cache(kid(s, "c:val")) or self.cache(kid(s, "c:yVal"))
            idx = int(num(kid(s, "c:idx").get("val") if kid(s, "c:idx") is not None else i, i))
            color = None
            spPr = kid(s, "c:spPr")
            p = paint_from(spPr, self.ctx)
            if p and p["type"] == "solid":
                color = p["color"]
            elif p and p["type"] == "grad":
                color = p["stops"][0][1]
            lncol = None
            lnel = kid(spPr, "a:ln")
            if lnel is not None:
                lp = paint_from(lnel, self.ctx)
                if lp and lp["type"] == "solid":
                    lncol = lp["color"]
            dpts = {}
            for dp in kids(s, "c:dPt"):
                pi = int(num(kid(dp, "c:idx").get("val"), 0))
                pp = paint_from(kid(dp, "c:spPr"), self.ctx)
                if pp and pp["type"] == "solid":
                    dpts[pi] = pp["color"]
            marker = kid(s, "c:marker")
            msym = kid(marker, "c:symbol").get("val") if marker is not None and kid(marker, "c:symbol") is not None else None
            dl = kid(s, "c:dLbls")
            out.append({"name": name, "cats": cats, "vals": vals, "idx": idx, "color": color, "line": lncol,
                        "dpts": dpts, "marker": msym, "dlbls": dl,
                        "fmt": self.fmt_code(kid(s, "c:val"))})
        return out

    def fmt_code(self, ref):
        if ref is None:
            return None
        fc = ref.find(".//" + q("c:formatCode"))
        return fc.text if fc is not None else None

    def cache(self, ref):
        if ref is None:
            return None
        cache = ref.find(".//" + q("c:strCache"))
        if cache is None:
            cache = ref.find(".//" + q("c:numCache"))
        if cache is None:
            cache = ref.find(".//" + q("c:strLit"))
            if cache is None:
                cache = ref.find(".//" + q("c:numLit"))
        if cache is None:
            # flernivåkategorier
            ml = ref.find(".//" + q("c:multiLvlStrCache"))
            if ml is not None:
                lvl = ml.find(q("c:lvl"))
                cache = lvl
        if cache is None:
            return None
        cnt = kid(cache, "c:ptCount")
        n = int(num(cnt.get("val"), 0)) if cnt is not None else 0
        pts_ = kids(cache, "c:pt")
        n = max(n, max((int(num(p.get("idx"))) + 1 for p in pts_), default=0))
        vals = [None] * n
        for p in pts_:
            v = kid(p, "c:v")
            vals[int(num(p.get("idx")))] = v.text if v is not None else None
        return vals

    def color(self, i, s=None):
        if s and s.get("color"):
            return s["color"]
        k = i % 6
        base = self.ctx.scheme(f"accent{k + 1}")
        cyc = i // 6
        if cyc:
            base = apply_mods(base, etree.fromstring(f'<x xmlns:a="{NS["a"]}"><a:lumMod val="{max(40000, 100000 - 25000 * cyc)}"/></x>'))[0]
        return base

    def text(self, x, y, s, size=None, anchor="middle", color=None, bold=False, rotate=None):
        size = size or self.fs
        tr = f' transform="rotate({rotate},{f2(x)},{f2(y)})"' if rotate else ""
        return (f'<text x="{f2(x)}" y="{f2(y)}" font-family="{esc(self.font)}" font-size="{f2(size)}" '
                f'text-anchor="{anchor}" fill="{color or self.text_col}"{" font-weight=\"700\"" if bold else ""}{tr}>'
                f'{esc(s)}</text>')

    def title_text(self, series_all):
        t = kid(self.chart, "c:title")
        atd = kid(self.chart, "c:autoTitleDeleted")
        if t is not None:
            txt = "".join(x.text or "" for x in t.iter(q("a:t")))
            if not txt:
                sref = t.find(".//" + q("c:v"))
                txt = sref.text if sref is not None else ""
            if not txt and len(series_all) == 1:
                txt = series_all[0]["name"]
            sz = t.find(".//" + q("a:defRPr"))
            rsz = t.find(".//" + q("a:rPr"))
            size = None
            for e in (rsz, sz):
                if e is not None and e.get("sz"):
                    size = num(e.get("sz")) / 100
                    break
            return txt, size or self.fs * 1.2
        if (atd is None or atd.get("val") in ("0", "false")) and len(series_all) == 1 and \
                any(ln(ct) in ("pieChart", "doughnutChart", "pie3DChart") for ct in self.plot):
            return series_all[0]["name"], self.fs * 1.2
        return None, None

    def render(self, w, h):
        out = [f'<rect width="{f2(w)}" height="{f2(h)}" fill="none"/>']
        cs_sppr = kid(self.root, "c:spPr")
        p = paint_from(cs_sppr, self.ctx)
        if p and p["type"] != "none":
            out[0] = f'<rect width="{f2(w)}" height="{f2(h)}" {paint_attr(p, self.ctx)}/>'
        types = [ct for ct in self.plot if ln(ct).endswith("Chart")]
        if not types:
            self.ctx.warn("diagram utan diagramtyp")
            return ""
        all_series = []
        for ct in types:
            all_series += self.series(ct)
        title, tsize = self.title_text(all_series)
        top = 6.0
        if title:
            out.append(self.text(w / 2, top + tsize, title, tsize, color="#404040"))
            top += tsize * 1.6
        legend = kid(self.chart, "c:legend")
        lpos = (kid(legend, "c:legendPos").get("val") if legend is not None and kid(legend, "c:legendPos") is not None else None) or "r"
        box = [6.0, top, w - 6.0, h - 6.0]  # x0 y0 x1 y1
        main = ln(types[0])
        if legend is not None:
            if main in ("pieChart", "doughnutChart", "pie3DChart"):
                cats = all_series[0]["cats"] or [str(i + 1) for i in range(len(all_series[0]["vals"] or []))]
                entries = [(str(c), self.point_color(all_series[0], i)) for i, c in enumerate(cats)]
            else:
                is_line = main in ("lineChart", "line3DChart")
                entries = [(s["name"], (s["line"] if is_line and s["line"] else self.color(i, s)))
                           for i, s in enumerate(all_series)]
            out.append(self.legend(entries, lpos, box))
        try:
            if main in ("barChart", "bar3DChart"):
                out.append(self.bar(types[0], box))
            elif main in ("lineChart", "line3DChart", "areaChart", "area3DChart"):
                out.append(self.line(types, box, area=main.startswith("area")))
            elif main in ("pieChart", "doughnutChart", "pie3DChart"):
                out.append(self.pie(types[0], box, doughnut=main == "doughnutChart"))
            elif main in ("scatterChart", "bubbleChart"):
                out.append(self.scatter(types[0], box))
            else:
                self.ctx.warn(f"diagramtypen '{main}' stöds inte")
                out.append(self.text(w / 2, h / 2, f"[{main} – visas inte]", 12))
        except Exception as e:
            self.ctx.warn(f"diagram kunde inte ritas ({type(e).__name__})")
        return "\n".join(out)

    def point_color(self, s, i):
        if i in s["dpts"]:
            return s["dpts"][i]
        return self.color(i)

    def legend(self, entries, pos, box):
        out = []
        fs = self.fs * 0.9
        sw = fs * 0.75
        if pos in ("r", "l", "tr"):
            colw = max((measure(e[0], fs, "Calibri", False) for e in entries), default=40) + sw + 10
            colw = min(colw, (box[2] - box[0]) * 0.4)
            x = box[2] - colw if pos != "l" else box[0]
            total = len(entries) * fs * 1.5
            y = (box[1] + box[3]) / 2 - total / 2
            for name, col in entries:
                out.append(f'<rect x="{f2(x)}" y="{f2(y + fs * 0.15)}" width="{f2(sw)}" height="{f2(sw)}" fill="{col}"/>')
                out.append(self.text(x + sw + 4, y + fs * 0.8, name, fs, "start"))
                y += fs * 1.5
            if pos == "l":
                box[0] += colw + 6
            else:
                box[2] -= colw + 6
        else:
            widths = [measure(e[0], fs, "Calibri", False) + sw + 14 for e in entries]
            total = sum(widths)
            x = (box[0] + box[2]) / 2 - total / 2
            y = box[3] - fs * 1.2 if pos == "b" else box[1]
            for (name, col), ww in zip(entries, widths):
                out.append(f'<rect x="{f2(x)}" y="{f2(y + fs * 0.15)}" width="{f2(sw)}" height="{f2(sw)}" fill="{col}"/>')
                out.append(self.text(x + sw + 4, y + fs * 0.8, name, fs, "start"))
                x += ww
            if pos == "b":
                box[3] -= fs * 2
            else:
                box[1] += fs * 2
        return "\n".join(out)

    def axes_info(self):
        va = kid(self.plot, "c:valAx")
        ca = kid(self.plot, "c:catAx")
        if ca is None:
            ca = kid(self.plot, "c:dateAx")
        info = {"min": None, "max": None, "fmt": None, "grid": True, "val_deleted": False, "cat_deleted": False,
                "cat_reverse": False, "major": None}
        if va is not None:
            sc = kid(va, "c:scaling")
            if kid(sc, "c:min") is not None:
                info["min"] = num(kid(sc, "c:min").get("val"))
            if kid(sc, "c:max") is not None:
                info["max"] = num(kid(sc, "c:max").get("val"))
            nf = kid(va, "c:numFmt")
            if nf is not None and nf.get("sourceLinked") not in ("1",):
                info["fmt"] = nf.get("formatCode")
            info["grid"] = kid(va, "c:majorGridlines") is not None
            d = kid(va, "c:delete")
            info["val_deleted"] = d is not None and d.get("val") in ("1", "true")
            mu = kid(va, "c:majorUnit")
            info["major"] = num(mu.get("val")) if mu is not None else None
        if ca is not None:
            d = kid(ca, "c:delete")
            info["cat_deleted"] = d is not None and d.get("val") in ("1", "true")
            o = kid(kid(ca, "c:scaling"), "c:orientation")
            info["cat_reverse"] = o is not None and o.get("val") == "maxMin"
        return info

    def show_val(self, ct, s):
        for dl in (s.get("dlbls"), kid(ct, "c:dLbls")):
            if dl is not None:
                sv = kid(dl, "c:showVal")
                if sv is not None:
                    return sv.get("val") in ("1", "true")
        return False

    def value_axis(self, lo, hi, info, percent=False):
        if info["min"] is not None:
            lo = info["min"]
        if info["max"] is not None:
            hi = info["max"]
        ticks, step = nice_ticks(min(lo, 0) if info["min"] is None else lo, hi)
        if info["major"]:
            step = info["major"]
            ticks = [ticks[0] + i * step for i in range(int(round((ticks[-1] - ticks[0]) / step)) + 1)]
        if info["min"] is not None:
            ticks = [t for t in ticks if t >= info["min"] - 1e-9]
        if info["max"] is not None:
            ticks = [t for t in ticks if t <= info["max"] + 1e-9]
        return ticks, step

    def bar(self, ct, box):
        info = self.axes_info()
        horiz = kid(ct, "c:barDir") is not None and kid(ct, "c:barDir").get("val") == "bar"
        grouping = kid(ct, "c:grouping").get("val") if kid(ct, "c:grouping") is not None else "clustered"
        gap = num(kid(ct, "c:gapWidth").get("val"), 150) / 100 if kid(ct, "c:gapWidth") is not None else 1.5
        ov = num(kid(ct, "c:overlap").get("val"), 0) / 100 if kid(ct, "c:overlap") is not None else 0
        ser = self.series(ct)
        ncat = max((len(s["vals"] or []) for s in ser), default=0)
        cats = next((s["cats"] for s in ser if s["cats"]), None) or [str(i + 1) for i in range(ncat)]
        V = [[num(v, 0) for v in (s["vals"] or [])] + [0] * (ncat - len(s["vals"] or [])) for s in ser]
        stacked = grouping in ("stacked", "percentStacked")
        pct = grouping == "percentStacked"
        if pct:
            tots = [sum(abs(V[si][ci]) for si in range(len(V))) or 1 for ci in range(ncat)]
            V = [[V[si][ci] / tots[ci] for ci in range(ncat)] for si in range(len(V))]
        if stacked:
            pos = [sum(max(V[si][ci], 0) for si in range(len(V))) for ci in range(ncat)]
            neg = [sum(min(V[si][ci], 0) for si in range(len(V))) for ci in range(ncat)]
            lo, hi = min(neg + [0]), max(pos + [0])
        else:
            flat = [v for row in V for v in row] or [0]
            lo, hi = min(flat + [0]), max(flat + [0])
        fmt = info["fmt"] or (ser[0]["fmt"] if ser else None)
        if pct:
            fmt = "0%"
        ticks, step = self.value_axis(lo, hi, info)
        vmin = info["min"] if info["min"] is not None else ticks[0]
        vmax = info["max"] if info["max"] is not None else ticks[-1]
        out = []
        fs = self.fs * 0.9
        lab_w = 0 if info["val_deleted"] else max(measure(fmt_val(t, fmt, step), fs, "Calibri", False) for t in ticks) + 8
        cat_labels = [str(c) if c is not None else "" for c in cats]
        x0, y0, x1, y1 = box
        if horiz:
            catw = 0 if info["cat_deleted"] else min(max((measure(c, fs, "Calibri", False) for c in cat_labels), default=0) + 10,
                                                    (x1 - x0) * 0.35)
            px0, px1 = x0 + catw, x1 - 8
            py0, py1 = y0 + 4, y1 - (0 if info["val_deleted"] else fs * 1.8)
        else:
            px0, px1 = x0 + lab_w, x1 - 4
            py0, py1 = y0 + 4, y1 - (0 if info["cat_deleted"] else fs * 1.9)

        def vpos(v):
            t = (v - vmin) / (vmax - vmin or 1)
            return px0 + t * (px1 - px0) if horiz else py1 - t * (py1 - py0)

        for t in ticks:
            p_ = vpos(t)
            if info["grid"]:
                if horiz:
                    out.append(f'<line x1="{f2(p_)}" y1="{f2(py0)}" x2="{f2(p_)}" y2="{f2(py1)}" stroke="#D9D9D9" stroke-width="0.75"/>')
                else:
                    out.append(f'<line x1="{f2(px0)}" y1="{f2(p_)}" x2="{f2(px1)}" y2="{f2(p_)}" stroke="#D9D9D9" stroke-width="0.75"/>')
            if not info["val_deleted"]:
                if horiz:
                    out.append(self.text(p_, py1 + fs * 1.3, fmt_val(t, fmt, step), fs))
                else:
                    out.append(self.text(px0 - 5, p_ + fs * 0.35, fmt_val(t, fmt, step), fs, "end"))
        nser = len(ser) if not stacked else 1
        band = ((py1 - py0) if horiz else (px1 - px0)) / max(ncat, 1)
        bw = band / (nser - ov * (nser - 1) + gap) if nser else band
        showv = [self.show_val(ct, s) for s in ser]
        lbls = []
        for ci in range(ncat):
            order = (ncat - 1 - ci) if (horiz and not info["cat_reverse"]) or (not horiz and info["cat_reverse"]) else ci
            b0 = (py0 if horiz else px0) + order * band + bw * gap / 2
            accp, accn = 0.0, 0.0
            for si, s in enumerate(ser):
                v = V[si][ci]
                if stacked:
                    base = accp if v >= 0 else accn
                    a_, b_ = base, base + v
                    if v >= 0:
                        accp += v
                    else:
                        accn += v
                    off = b0
                else:
                    a_, b_ = 0, v
                    off = b0 + si * bw * (1 - ov)
                pa, pb = vpos(max(a_, vmin) if not stacked else a_), vpos(b_)
                col = s["dpts"].get(ci) or self.color(si, s)
                if horiz:
                    xa, xb = sorted((pa, pb))
                    out.append(f'<rect x="{f2(xa)}" y="{f2(off)}" width="{f2(max(xb - xa, 0))}" height="{f2(bw)}" fill="{col}"/>')
                    if showv[si]:
                        tx = (xa + xb) / 2 if stacked else xb + 3
                        lbls.append(self.text(tx, off + bw / 2 + fs * 0.35, fmt_val(V[si][ci], fmt), fs * 0.95,
                                              "middle" if stacked else "start", "#FFFFFF" if stacked else "#404040"))
                else:
                    ya, yb = sorted((pa, pb))
                    out.append(f'<rect x="{f2(off)}" y="{f2(ya)}" width="{f2(bw)}" height="{f2(max(yb - ya, 0))}" fill="{col}"/>')
                    if showv[si]:
                        ty = (ya + yb) / 2 + fs * 0.35 if stacked else ya - 4
                        lbls.append(self.text(off + bw / 2, ty, fmt_val(V[si][ci], fmt), fs * 0.95, "middle",
                                              "#FFFFFF" if stacked else "#404040"))
            if not info["cat_deleted"]:
                c = cat_labels[ci] if ci < len(cat_labels) else ""
                center = (py0 if horiz else px0) + order * band + band / 2
                if horiz:
                    out.append(self.text(px0 - 5, center + fs * 0.35, c, fs, "end"))
                else:
                    toolong = measure(c, fs, "Calibri", False) > band * 0.98
                    if toolong:
                        out.append(self.text(center, py1 + fs * 1.1, c, fs, "end", rotate=-35))
                    else:
                        out.append(self.text(center, py1 + fs * 1.3, c, fs))
        # axellinje
        z = vpos(max(vmin, 0) if vmin <= 0 <= vmax else vmin)
        if horiz:
            out.append(f'<line x1="{f2(z)}" y1="{f2(py0)}" x2="{f2(z)}" y2="{f2(py1)}" stroke="#BFBFBF" stroke-width="0.75"/>')
        else:
            out.append(f'<line x1="{f2(px0)}" y1="{f2(z)}" x2="{f2(px1)}" y2="{f2(z)}" stroke="#BFBFBF" stroke-width="0.75"/>')
        return "\n".join(out + lbls)

    def line(self, types, box, area=False):
        info = self.axes_info()
        ser = []
        for ct in types:
            for s in self.series(ct):
                s["ct"] = ct
                ser.append(s)
        ncat = max((len(s["vals"] or []) for s in ser), default=0)
        cats = next((s["cats"] for s in ser if s["cats"]), None) or [str(i + 1) for i in range(ncat)]
        grouping = kid(types[0], "c:grouping").get("val") if kid(types[0], "c:grouping") is not None else "standard"
        V = [[(None if v is None else num(v)) for v in (s["vals"] or [])] for s in ser]
        if grouping in ("stacked", "percentStacked"):
            acc = [0.0] * ncat
            for row in V:
                for i in range(len(row)):
                    if row[i] is not None:
                        acc[i] += row[i]
                        row[i] = acc[i]
        flat = [v for row in V for v in row if v is not None] or [0]
        lo, hi = min(flat), max(flat)
        if info["min"] is None and lo > 0 and (hi - lo) < hi * 0.6 and not area:
            # PowerPoint börjar inte alltid vid noll för linjediagram; vi följer standarden noll om inget annat anges
            lo = 0 if lo < hi * 0.5 else lo
        fmt = info["fmt"] or (ser[0]["fmt"] if ser else None)
        ticks, step = self.value_axis(lo if lo < 0 or info["min"] is not None else min(lo, 0), hi, info)
        vmin = info["min"] if info["min"] is not None else ticks[0]
        vmax = info["max"] if info["max"] is not None else ticks[-1]
        fs = self.fs * 0.9
        x0, y0, x1, y1 = box
        lab_w = 0 if info["val_deleted"] else max(measure(fmt_val(t, fmt, step), fs, "Calibri", False) for t in ticks) + 8
        px0, px1, py0, py1 = x0 + lab_w, x1 - 6, y0 + 4, y1 - (0 if info["cat_deleted"] else fs * 1.9)
        out = []

        def vy(v):
            return py1 - (v - vmin) / (vmax - vmin or 1) * (py1 - py0)

        band = (px1 - px0) / max(ncat, 1)

        def cx(i):
            return px0 + band * (i + 0.5)

        for t in ticks:
            if info["grid"]:
                out.append(f'<line x1="{f2(px0)}" y1="{f2(vy(t))}" x2="{f2(px1)}" y2="{f2(vy(t))}" stroke="#D9D9D9" stroke-width="0.75"/>')
            if not info["val_deleted"]:
                out.append(self.text(px0 - 5, vy(t) + fs * 0.35, fmt_val(t, fmt, step), fs, "end"))
        every = max(1, math.ceil(max((measure(str(c), fs, "Calibri", False) for c in cats), default=10) / (band * 0.95)))
        if not info["cat_deleted"]:
            for i, c in enumerate(cats):
                if i % every == 0:
                    out.append(self.text(cx(i), py1 + fs * 1.3, "" if c is None else str(c), fs))
        out.append(f'<line x1="{f2(px0)}" y1="{f2(vy(max(vmin, 0)))}" x2="{f2(px1)}" y2="{f2(vy(max(vmin, 0)))}" stroke="#BFBFBF" stroke-width="0.75"/>')
        for si, s in enumerate(ser):
            col = s["line"] or self.color(si, s)
            P = [(cx(i), vy(v)) for i, v in enumerate(V[si]) if v is not None]
            if not P:
                continue
            d = "M" + " L".join(f"{f2(a)},{f2(b)}" for a, b in P)
            if area:
                base = vy(max(vmin, 0))
                out.append(f'<path d="{d} L{f2(P[-1][0])},{f2(base)} L{f2(P[0][0])},{f2(base)} Z" fill="{self.color(si, s)}" fill-opacity="0.85"/>')
            else:
                out.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2.25" stroke-linejoin="round" stroke-linecap="round"/>')
                if s["marker"] not in ("none",):
                    for a, b in P:
                        out.append(f'<circle cx="{f2(a)}" cy="{f2(b)}" r="2.6" fill="{col}"/>')
            if self.show_val(s["ct"], s):
                for i, v in enumerate(V[si]):
                    if v is not None:
                        out.append(self.text(cx(i), vy(v) - 6, fmt_val(v, fmt), fs * 0.95, color="#404040"))
        return "\n".join(out)

    def pie(self, ct, box, doughnut=False):
        ser = self.series(ct)
        if not ser:
            return ""
        s = ser[0]
        vals = [max(num(v, 0), 0) for v in (s["vals"] or [])]
        cats = s["cats"] or [str(i + 1) for i in range(len(vals))]
        tot = sum(vals) or 1
        x0, y0, x1, y1 = box
        r = min(x1 - x0, y1 - y0) / 2 - 4
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        fsa = kid(ct, "c:firstSliceAng")
        ang = math.radians(num(fsa.get("val"), 0)) if fsa is not None else 0.0
        hole = kid(ct, "c:holeSize")
        hr = r * (num(hole.get("val"), 50) / 100 if hole is not None else 0.5) if doughnut else 0
        dl = s.get("dlbls") if s.get("dlbls") is not None else kid(ct, "c:dLbls")

        def flag(name):
            e = kid(dl, name)
            return e is not None and e.get("val") in ("1", "true")

        showp, showv, showc = flag("c:showPercent"), flag("c:showVal"), flag("c:showCatName")
        out, lbls = [], []
        a = -math.pi / 2 + ang
        fs = self.fs * 0.9
        for i, v in enumerate(vals):
            sweep = 2 * math.pi * v / tot
            col = self.point_color(s, i)
            if sweep >= 2 * math.pi - 1e-6:
                out.append(f'<circle cx="{f2(cx)}" cy="{f2(cy)}" r="{f2(r)}" fill="{col}"/>')
            elif sweep > 0:
                large = 1 if sweep > math.pi else 0
                p1 = (cx + r * math.cos(a), cy + r * math.sin(a))
                p2 = (cx + r * math.cos(a + sweep), cy + r * math.sin(a + sweep))
                if hr:
                    q1 = (cx + hr * math.cos(a + sweep), cy + hr * math.sin(a + sweep))
                    q2 = (cx + hr * math.cos(a), cy + hr * math.sin(a))
                    d = (f"M{f2(p1[0])},{f2(p1[1])} A{f2(r)},{f2(r)} 0 {large} 1 {f2(p2[0])},{f2(p2[1])} "
                         f"L{f2(q1[0])},{f2(q1[1])} A{f2(hr)},{f2(hr)} 0 {large} 0 {f2(q2[0])},{f2(q2[1])} Z")
                else:
                    d = (f"M{f2(cx)},{f2(cy)} L{f2(p1[0])},{f2(p1[1])} A{f2(r)},{f2(r)} 0 {large} 1 "
                         f"{f2(p2[0])},{f2(p2[1])} Z")
                out.append(f'<path d="{d}" fill="{col}" stroke="#FFFFFF" stroke-width="1"/>')
            if showp or showv or showc:
                mid = a + sweep / 2
                rr = (r + hr) / 2 if hr else r * 0.65
                parts = []
                if showc:
                    parts.append(str(cats[i]) if i < len(cats) else "")
                if showv:
                    parts.append(fmt_val(v, s["fmt"]))
                if showp:
                    parts.append(fmt_val(v / tot, "0%"))
                lx, ly = cx + rr * math.cos(mid), cy + rr * math.sin(mid)
                from_skillverket = "#FFFFFF"
                lbls.append(self.text(lx, ly + fs * 0.35, "; ".join(parts), fs, color=from_skillverket))
            a += sweep
        return "\n".join(out + lbls)

    def scatter(self, ct, box):
        ser = self.series(ct)
        info = self.axes_info()
        xs, ys = [], []
        for s in ser:
            xs += [num(v) for v in (s["cats"] or []) if v is not None]
            ys += [num(v) for v in (s["vals"] or []) if v is not None]
        if not ys:
            return ""
        if not xs:
            xs = list(range(1, len(ys) + 1))
        xt, xstep = nice_ticks(min(xs + [0]), max(xs))
        yt, ystep = self.value_axis(min(ys + [0]), max(ys), info)
        fs = self.fs * 0.9
        x0, y0, x1, y1 = box
        lab_w = max(measure(fmt_val(t, None, ystep), fs, "Calibri", False) for t in yt) + 8
        px0, px1, py0, py1 = x0 + lab_w, x1 - 6, y0 + 4, y1 - fs * 1.9
        out = []

        def X(v):
            return px0 + (v - xt[0]) / (xt[-1] - xt[0] or 1) * (px1 - px0)

        def Y(v):
            return py1 - (v - yt[0]) / (yt[-1] - yt[0] or 1) * (py1 - py0)

        for t in yt:
            out.append(f'<line x1="{f2(px0)}" y1="{f2(Y(t))}" x2="{f2(px1)}" y2="{f2(Y(t))}" stroke="#D9D9D9" stroke-width="0.75"/>')
            out.append(self.text(px0 - 5, Y(t) + fs * 0.35, fmt_val(t, None, ystep), fs, "end"))
        for t in xt:
            out.append(self.text(X(t), py1 + fs * 1.3, fmt_val(t, None, xstep), fs))
        for si, s in enumerate(ser):
            col = self.color(si, s)
            sx = s["cats"] or list(range(1, len(s["vals"] or []) + 1))
            for a, b in zip(sx, s["vals"] or []):
                if a is not None and b is not None:
                    out.append(f'<circle cx="{f2(X(num(a)))}" cy="{f2(Y(num(b)))}" r="3" fill="{col}"/>')
        return "\n".join(out)


# ------------------------------------------------------------------ bild → SVG

def background(ctx: Ctx, w: float, h: float) -> str:
    for src in (ctx.slide._element, ctx.layout._element, ctx.master._element):
        bg = src.find(q("p:cSld") + "/" + q("p:bg"))
        if bg is None:
            continue
        bgPr = kid(bg, "p:bgPr")
        if bgPr is not None:
            p = paint_from(bgPr, ctx)
            if p is not None:
                if p["type"] == "blip":
                    part = ctx.slide.part if src is ctx.slide._element else (
                        ctx.layout.part if src is ctx.layout._element else ctx.master.part)
                    r = Renderer(ctx)
                    return r.image_markup(p["el"], w, h, part)
                return f'<rect width="{f2(w)}" height="{f2(h)}" {paint_attr(p, ctx)}/>'
        ref = kid(bg, "p:bgRef")
        if ref is not None:
            col = ctx.color(ref)
            if col:
                return f'<rect width="{f2(w)}" height="{f2(h)}" fill="{col[0]}"/>'
    return f'<rect width="{f2(w)}" height="{f2(h)}" fill="{ctx.scheme("bg1")}"/>'


def slide_title(slide) -> str:
    for sh in slide.shapes:
        try:
            if sh.is_placeholder and sh.placeholder_format.type is not None and \
                    str(sh.placeholder_format.type).split(".")[-1].split(" ")[0] in ("TITLE", "CENTER_TITLE"):
                return sh.text_frame.text.strip()
        except Exception:
            continue
    return ""


def render_slide(prs, slide, index: int, label_band: bool = True):
    warnings = Counter()
    ctx = Ctx(prs, slide, warnings)
    W, H = prs.slide_width / EMU_PT, prs.slide_height / EMU_PT
    r = Renderer(ctx)
    body = [background(ctx, W, H)]
    show_master = slide.slide_layout._element.get("showMasterSp") not in ("0", "false")
    if slide._element.get("showMasterSp") in ("0", "false"):
        show_master = False
    try:
        if show_master:
            body.append(r.tree(ctx.master._element.find(q("p:cSld") + "/" + q("p:spTree")), ctx.master.part, "master"))
        if slide._element.get("showMasterSp") not in ("0", "false"):
            body.append(r.tree(ctx.layout._element.find(q("p:cSld") + "/" + q("p:spTree")), ctx.layout.part, "layout"))
    except Exception as e:
        warnings[f"layout/mall kunde inte ritas ({type(e).__name__})"] += 1
    body.append(r.tree(slide._element.find(q("p:cSld") + "/" + q("p:spTree")), slide.part, "slide"))
    band = 16.0 if label_band else 0.0
    px_w, px_h = W * 96 / 72, (H + band) * 96 / 72
    title = slide_title(slide)
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
             f'width="{f2(px_w)}" height="{f2(px_h)}" viewBox="0 0 {f2(W)} {f2(H + band)}">',
             f"<title>Bild {index}{(': ' + esc(title)) if title else ''}</title>",
             f"<desc>{esc(ETIKETT)}</desc>"]
    if ctx.defs:
        parts.append("<defs>" + "".join(ctx.defs) + "</defs>")
    parts.append(f'<clipPath id="slideclip"><rect width="{f2(W)}" height="{f2(H)}"/></clipPath>')
    parts.append(f'<g id="bild" clip-path="url(#slideclip)">')
    parts += body
    parts.append("</g>")
    if label_band:
        parts.append(f'<rect y="{f2(H)}" width="{f2(W)}" height="{f2(band)}" fill="#2B2B2B"/>'
                     f'<text x="6" y="{f2(H + band * 0.68)}" font-family="Arial, sans-serif" font-size="8" fill="#E0E0E0">'
                     f'Bild {index} · {esc(ETIKETT)}</text>')
    parts.append("</svg>")
    return "\n".join(parts), warnings, r.stats, title, (px_w, px_h)


# ------------------------------------------------------------------ PNG via Chrome

def find_chrome() -> str | None:
    env = os.environ.get("SKILLVERKET_CHROME")
    for cand in ([env] if env else []) + ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                                           "/Applications/Chromium.app/Contents/MacOS/Chromium"]:
        if cand and Path(cand).exists():
            return cand
    for name in ("google-chrome", "chromium", "chromium-browser", "chrome"):
        p = shutil.which(name)
        if p:
            return p
    return None


def svg_to_png(chrome: str, svg: Path, png: Path, size, scale: float, profile: str) -> bool:
    w, h = int(math.ceil(size[0])), int(math.ceil(size[1]))
    cmd = [chrome, "--headless=new", "--disable-gpu", "--no-first-run", "--no-default-browser-check",
           "--disable-extensions", "--disable-background-networking", "--disable-component-update", "--disable-sync",
           "--disable-default-apps", "--metrics-recording-only", "--no-pings", "--hide-scrollbars",
           f"--user-data-dir={profile}", f"--force-device-scale-factor={scale}", f"--window-size={w},{h}",
           f"--screenshot={png}", svg.resolve().as_uri()]
    try:
        subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=90, check=False)
    except (subprocess.TimeoutExpired, OSError):
        return False
    return png.exists() and png.stat().st_size > 0


# ------------------------------------------------------------------ kontaktark

def contact_sheet(deck: Path, slides: list, out: Path, use_png: bool):
    cards = []
    for s in slides:
        img = s["png"] if (use_png and s.get("png")) else s["svg"]
        notes = esc(s["notes"]).replace("\n", "<br>") if s["notes"] else "<em>Inga anteckningar</em>"
        warn = ", ".join(f"{k} ({v})" for k, v in s["warnings"].items())
        cards.append(f"""<article class="kort{' dold' if s['hidden'] else ''}">
<a href="{esc(s['svg'])}"><img src="{esc(img)}" alt="Förhandsvisning av bild {s['index']}{(': ' + esc(s['title'])) if s['title'] else ''}" loading="lazy"></a>
<h2>Bild {s['index']}{' (dold)' if s['hidden'] else ''}{(' – ' + esc(s['title'])) if s['title'] else ''}</h2>
<details><summary>Anteckningar</summary><p>{notes}</p></details>
{f'<p class="varn">Ej återgivet: {esc(warn)}</p>' if warn else ''}
</article>""")
    page = f"""<!DOCTYPE html>
<html lang="sv"><head><meta charset="utf-8"><title>Förhandsvisning – {esc(deck.name)}</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
body{{font-family:system-ui,'Segoe UI',Arial,sans-serif;margin:0;background:#F4F4F2;color:#1A1A1A}}
header{{padding:24px 32px;background:#1A1A1A;color:#fff}} header h1{{margin:0 0 6px;font-size:22px}}
.etikett{{display:inline-block;background:#FFD166;color:#1A1A1A;padding:3px 8px;border-radius:3px;font-size:13px;font-weight:600}}
main{{display:grid;grid-template-columns:repeat(auto-fill,minmax(420px,1fr));gap:24px;padding:24px 32px}}
.kort{{background:#fff;border:1px solid #DDD;border-radius:6px;padding:12px}} .kort img{{width:100%;display:block;border:1px solid #CCC}}
.kort h2{{font-size:15px;margin:10px 0 6px}} .dold{{opacity:.6}} .varn{{font-size:12px;color:#8A4B00}}
details{{font-size:13px}} summary{{cursor:pointer;color:#33508A}}
</style></head><body>
<header><h1>{esc(deck.name)} – {len(slides)} bilder</h1><span class="etikett">{esc(ETIKETT)}</span>
<p style="margin:8px 0 0;font-size:13px;color:#CCC">Typsnitt ersätts av webbläsarens, radbrytning är uppskattad och effekter, animationer och SmartArt återges inte.</p></header>
<main>
{''.join(cards)}
</main></body></html>"""
    out.write_text(page, encoding="utf-8")


def parse_range(spec: str | None, n: int) -> list[int]:
    if not spec:
        return list(range(1, n + 1))
    out = []
    for part in spec.split(","):
        part = part.strip()
        if "-" in part:
            a, b = part.split("-", 1)
            out += list(range(int(a), int(b) + 1))
        elif part:
            out.append(int(part))
    return [i for i in out if 1 <= i <= n]


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="Approximativ förhandsvisning av en PowerPoint-fil: en SVG per bild, kontaktark (index.html) "
                    "och valfritt PNG via lokal headless Chrome. " + ETIKETT + ".")
    ap.add_argument("pptx", help="presentation (.pptx)")
    ap.add_argument("--out", required=True, help="utmapp (skapas vid behov)")
    ap.add_argument("--png", action="store_true", help="rendera även PNG med headless Chrome (SKILLVERKET_CHROME eller standardsökväg)")
    ap.add_argument("--skala", type=float, default=1.0, help="pixeltäthet för PNG (1 = 96 dpi, 2 = 192 dpi)")
    ap.add_argument("--bilder", help="urval, t.ex. 1,3-5 (standard: alla)")
    ap.add_argument("--utan-markering", action="store_true", help="utelämna etikettremsan under varje bild")
    a = ap.parse_args(argv)

    src = Path(a.pptx)
    if not src.exists():
        print(f"Fel: hittar inte {src}", file=sys.stderr)
        return 2
    try:
        prs = Presentation(str(src))
    except Exception as e:
        print(f"Fel: kunde inte läsa presentationen ({e})", file=sys.stderr)
        return 2
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    slides = list(prs.slides)
    chosen = parse_range(a.bilder, len(slides))
    chrome = find_chrome() if a.png else None
    if a.png and not chrome:
        print("Varning: Chrome hittades inte (sätt SKILLVERKET_CHROME). Bara SVG skrivs.", file=sys.stderr)
    profile = tempfile.mkdtemp(prefix="skillverket-chrome-") if chrome else ""
    summary = []
    total_warn = Counter()
    for i in chosen:
        slide = slides[i - 1]
        try:
            svg, warns, stats, title, size = render_slide(prs, slide, i, not a.utan_markering)
        except Exception as e:  # sista skyddsnät: tom bild med felmeddelande
            warns = Counter({f"bilden kunde inte ritas ({type(e).__name__}: {e})": 1})
            stats, title = Counter(), ""
            W, H = prs.slide_width / EMU_PT, prs.slide_height / EMU_PT
            size = (W * 96 / 72, H * 96 / 72)
            svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{f2(size[0])}" height="{f2(size[1])}" viewBox="0 0 {f2(W)} {f2(H)}">'
                   f'<rect width="100%" height="100%" fill="#FFF"/><text x="20" y="40" font-size="16" font-family="Arial">'
                   f'Bild {i}: kunde inte ritas</text></svg>')
        name = f"slide-{i:02d}"
        (out / f"{name}.svg").write_text(svg, encoding="utf-8")
        png_name = None
        if chrome:
            if svg_to_png(chrome, out / f"{name}.svg", out / f"{name}.png", size, a.skala, profile):
                png_name = f"{name}.png"
            else:
                warns["PNG kunde inte skapas"] += 1
        notes = ""
        try:
            if slide.has_notes_slide:
                notes = slide.notes_slide.notes_text_frame.text.strip()
        except Exception:
            pass
        hidden = slide._element.get("show") in ("0", "false")
        total_warn.update(warns)
        summary.append({"index": i, "title": title, "svg": f"{name}.svg", "png": png_name, "notes": notes,
                        "hidden": hidden, "warnings": dict(warns), "elements": dict(stats)})
    contact_sheet(src, summary, out / "index.html", bool(chrome))
    (out / "forhandsvisning.json").write_text(json.dumps({
        "fil": src.name, "etikett": ETIKETT, "bildstorlek_pt": [prs.slide_width / EMU_PT, prs.slide_height / EMU_PT],
        "bilder": summary, "varningar_totalt": dict(total_warn)}, ensure_ascii=False, indent=2), encoding="utf-8")
    nwarn = sum(total_warn.values())
    print(f"Klart: {len(summary)} bilder → {out}/ (SVG{', PNG' if chrome else ''}, index.html, forhandsvisning.json)")
    print(f"Obs: {ETIKETT}.")
    if nwarn:
        print(f"Varningar ({nwarn}) – ej eller förenklat återgivet:")
        for k, v in total_warn.most_common():
            print(f"  - {k}: {v}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
