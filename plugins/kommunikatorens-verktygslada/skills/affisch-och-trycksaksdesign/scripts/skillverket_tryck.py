# SPDX-License-Identifier: Apache-2.0
"""Skillverkets tryckmodul: pappersformat, exakt textmätning och tryck-PDF från en skillverket_ritning.Scene.

Ritar samma scen som skillverket_ritning skriver till SVG, PPTX och draw.io som vektor-PDF med matplotlib
(finns både lokalt och i Microsoft 365 Copilots kodmiljö):

* utfall (bleed), skärmärken, falsmärken och en informationsrad utanför formatet,
* TrimBox och BleedBox i PDF:en så att tryckeriets program hittar slutformatet,
* inbäddade typsnitt (TrueType, pdf.fonttype 42),
* PNG-förhandsvisning av samma rendering.

Ärlig begränsning: PDF:en är i RGB och saknar utdataprofil (OutputIntent). Den är alltså inte PDF/X.
Tryckeriet konverterar till CMYK med sin profil, eller så gör en formgivare det i ett DTP-program.
cmyk_naiv() ger bara en grov, profillös uppskattning för att hitta riskfärger.

Endast standardbiblioteket krävs för format, mått och färgberäkningar; matplotlib krävs för PDF/PNG
och för exakt textmätning (annars används skillverket_design-uppskattningen).

Licens Apache-2.0 (Skillverket).
"""
from __future__ import annotations

import re
from functools import lru_cache

from skillverket_design import hex_to_rgb, wrap as _wrap_estimate

MM = 72 / 25.4  # punkter per millimeter

# Slutformat i mm (bredd, höjd) i stående läge.
PAPER = {
    "A0": (841, 1189), "A1": (594, 841), "A2": (420, 594), "A3": (297, 420), "A4": (210, 297),
    "A5": (148, 210), "A6": (105, 148), "DL": (99, 210), "SRA3": (320, 450),
    "rollup-850": (850, 2000), "rollup-1000": (1000, 2000),
}


def mm(v: float) -> float:
    return v * MM


def paper_pt(name: str, landscape: bool = False) -> tuple[float, float]:
    """Formatets storlek i punkter. Okänt namn ger ValueError med giltiga namn."""
    key = name.replace(" ", "").replace("liggande", "").replace("stående", "").strip("-")
    if key not in PAPER:
        m = re.fullmatch(r"(\d+(?:[.,]\d+)?)x(\d+(?:[.,]\d+)?)mm", key)
        if not m:
            raise ValueError(f"Okänt format '{name}'. Välj bland {', '.join(PAPER)} eller ange t.ex. '500x700mm'.")
        w, h = float(m.group(1).replace(",", ".")), float(m.group(2).replace(",", "."))
    else:
        w, h = PAPER[key]
    if landscape or "liggande" in name:
        w, h = max(w, h), min(w, h)
    return mm(w), mm(h)


# ---------------------------------------------------------------- typsnitt och textmätning

FALLBACK_FONTS = ["Arial", "Helvetica", "Liberation Sans", "DejaVu Sans"]


@lru_cache(maxsize=64)
def resolve_font(family: str) -> str:
    """Namnet på ett typsnitt som matplotlib faktiskt har, med reservkedja. Utan matplotlib: family."""
    try:
        from matplotlib import font_manager as fm
    except ImportError:
        return family
    names = {f.name for f in fm.fontManager.ttflist}
    for cand in [family] + FALLBACK_FONTS:
        if cand in names:
            return cand
    return "DejaVu Sans"


@lru_cache(maxsize=4096)
def text_width(text: str, size: float, font: str, bold: bool = False) -> float:
    """Textens bredd i punkter, mätt med typsnittets verkliga mått (matplotlib) eller uppskattad."""
    try:
        from matplotlib.font_manager import FontProperties
        from matplotlib.textpath import TextToPath
    except ImportError:
        from skillverket_design import text_width_pt
        return text_width_pt(text, size, font, bold) * 1.12
    prop = FontProperties(family=resolve_font(font), size=size, weight="bold" if bold else "normal")
    return TextToPath().get_text_width_height_descent(text.replace("$", "S"), prop, ismath=False)[0]


def wrap(text: str, width: float, size: float, font: str, bold: bool = False) -> list[str]:
    """Radbryter med exakta mått. Hårda mellanslag bryts inte."""
    try:
        import matplotlib  # noqa: F401
    except ImportError:
        return _wrap_estimate(text, width / 1.12, size, font, bold)
    lines: list[str] = []
    for para in str(text).split("\n"):
        cur = ""
        for word in (w for w in para.replace("\t", " ").split(" ") if w):
            cand = f"{cur} {word}".strip()
            if not cur or text_width(cand, size, font, bold) <= width:
                cur = cand
            else:
                lines.append(cur)
                cur = word
        lines.append(cur)
    return lines


def put_text(scene, x, y, w, text, size, font=None, bold=False, lh=1.2, h=None, valign="top", **kw) -> dict:
    """Som Scene.text men radbryter med exakta mått. Returnerar elementet (it['h'] = verklig höjd)."""
    font = font or scene.font
    lines = wrap(str(text), w, size, font, bold)
    th = len(lines) * size * lh
    if h is not None and valign != "top":
        y = y + (h - th) / 2 if valign == "middle" else y + h - th
    it = scene.text(x, y, w, text, size=size, font=font, bold=bold, lh=lh, **kw)
    it["lines"], it["h"], it["y"] = lines, th, y
    if any(text_width(ln, size, font, bold) > w + 0.5 for ln in lines):
        scene.warnings.append(f"Ett ord i '{str(text)[:40]}' är bredare än rutan ({w:.0f} pt).")
    return it


def fit_size(text: str, w: float, h: float, max_size: float, min_size: float, font: str, bold=False, lh=1.15) -> float:
    """Största storlek (steg om 0,5 pt) där texten ryms i w × h."""
    s = max_size
    while s > min_size:
        lines = wrap(text, w, s, font, bold)
        if len(lines) * s * lh <= h and all(text_width(ln, s, font, bold) <= w for ln in lines):
            return s
        s -= 0.5
    return min_size


# ---------------------------------------------------------------- färg för tryck

def cmyk_naiv(hex_color: str) -> tuple[int, int, int, int]:
    """Grov, profillös RGB→CMYK i procent. Bara för att hitta riskfärger – inte för tryck."""
    r, g, b = (c / 255 for c in hex_to_rgb(hex_color))
    k = 1 - max(r, g, b)
    if k >= 0.999:
        return 0, 0, 0, 100
    c, m, y = ((1 - ch - k) / (1 - k) for ch in (r, g, b))
    return tuple(round(v * 100) for v in (c, m, y, k))


def farg_risker(colors: dict[str, str]) -> list[str]:
    """Varningar för färger som ofta blir problem i tryck (profillös uppskattning)."""
    out = []
    for name, h in colors.items():
        r, g, b = hex_to_rgb(h)
        c, m, y, k = cmyk_naiv(h)
        mx, mn = max(r, g, b), min(r, g, b)
        sat = 0 if mx == 0 else (mx - mn) / mx
        if sat > 0.85 and mx > 200 and (g > 180 and r < 80 or b > 200 and r < 60 and g < 120):
            out.append(f"{name} ({h}) är en mättad skärmfärg som troligen blir mattare i CMYK – be om provtryck.")
        if c + m + y + k > 300:
            out.append(f"{name} ({h}) ger hög färgmängd (≈{c + m + y + k} %) i en naiv omräkning – kontrollera med tryckeriet.")
    return out


# ---------------------------------------------------------------- PDF och PNG

def _dash(d):
    if not d:
        return "solid"
    parts = [float(p) for p in str(d).replace(",", " ").split()]
    return (0, tuple(parts)) if parts else "solid"


def _arrow(ax, p, q, color, sw, zorder):
    import math
    from matplotlib.patches import Polygon
    ang = math.atan2(q[1] - p[1], q[0] - p[0])
    L, W = 9 * max(1, sw / 1.25) ** 0.5, 4.5 * max(1, sw / 1.25) ** 0.5
    tip = q
    base = (q[0] - L * math.cos(ang), q[1] - L * math.sin(ang))
    left = (base[0] + W * math.sin(ang), base[1] - W * math.cos(ang))
    right = (base[0] - W * math.sin(ang), base[1] + W * math.cos(ang))
    ax.add_patch(Polygon([tip, left, right], closed=True, facecolor=color, edgecolor="none", zorder=zorder))


def _text_lines(ax, lines, x, y, w, size, color, bold, italic, align, lh, font, zorder):
    ha = {"left": "left", "center": "center", "right": "right"}[align]
    tx = x + {"left": 0, "center": w / 2, "right": w}[align]
    first = y + size * 0.80 + size * (lh - 1) / 2
    fam = resolve_font(font)
    for i, ln in enumerate(lines):
        ax.text(tx, first + i * size * lh, ln, fontsize=size, color=color, ha=ha, va="baseline", family=fam,
                fontweight="bold" if bold else "normal", fontstyle="italic" if italic else "normal",
                zorder=zorder, parse_math=False)


def _draw_scene(ax, scene, ox: float, oy: float):
    from matplotlib.patches import Ellipse, FancyBboxPatch, Polygon, Rectangle
    z = 1
    for it in scene.items:
        z += 1
        k = it["kind"]
        if k == "rect":
            fc = it["fill"] or "none"
            ec = it["stroke"] or "none"
            lw = it["sw"] if it["stroke"] else 0
            kw = dict(facecolor=fc, edgecolor=ec, linewidth=lw, linestyle=_dash(it["dash"]), zorder=z)
            if it.get("opacity") is not None and it["fill"]:
                kw["alpha"] = it["opacity"]
            if it["rx"]:
                r = min(it["rx"], it["w"] / 2, it["h"] / 2)
                ax.add_patch(FancyBboxPatch((ox + it["x"] + r, oy + it["y"] + r), it["w"] - 2 * r, it["h"] - 2 * r,
                                            boxstyle=f"round,pad={r},rounding_size={r}", **kw))
            else:
                ax.add_patch(Rectangle((ox + it["x"], oy + it["y"]), it["w"], it["h"], **kw))
        elif k == "ellipse":
            ax.add_patch(Ellipse((ox + it["cx"], oy + it["cy"]), 2 * it["rx"], 2 * it["ry"], facecolor=it["fill"] or "none",
                                 edgecolor=it["stroke"] or "none", linewidth=it["sw"] if it["stroke"] else 0, zorder=z))
        elif k == "polygon":
            ax.add_patch(Polygon([(ox + px, oy + py) for px, py in it["points"]], closed=True,
                                 facecolor=it["fill"] or "none", edgecolor=it["stroke"] or "none",
                                 linewidth=it["sw"] if it["stroke"] else 0, joinstyle="round", zorder=z))
        elif k in ("line", "edge"):
            pts = [(ox + px, oy + py) for px, py in it["points"]]
            ax.plot([p[0] for p in pts], [p[1] for p in pts], color=it["stroke"], linewidth=it["sw"],
                    linestyle=_dash(it["dash"]), solid_capstyle="round", solid_joinstyle="round", zorder=z)
            if it["arrow_end"]:
                _arrow(ax, pts[-2], pts[-1], it["stroke"], it["sw"], z)
            if it["arrow_start"]:
                _arrow(ax, pts[1], pts[0], it["stroke"], it["sw"], z)
            if k == "edge" and it.get("label_box"):
                x, y, w, h = it["label_box"]
                ax.add_patch(Rectangle((ox + x, oy + y), w, h, facecolor=it["label_bg"], edgecolor="none", zorder=z))
                _text_lines(ax, [it["label"]], ox + x, oy + y + h * 0.5 - it["label_size"] * 0.6, w, it["label_size"],
                            it["label_color"], False, False, "center", 1.2, scene.font, z + 0.5)
        elif k == "text":
            _text_lines(ax, it["lines"], ox + it["x"], oy + it["y"], it["w"], it["size"], it["color"], it["bold"],
                        it["italic"], it["align"], it["lh"], it["font"], z)
        elif k == "node":
            x, y, w, h = ox + it["x"], oy + it["y"], it["w"], it["h"]
            kw = dict(facecolor=it["fill"] or "none", edgecolor=it["stroke"] or "none", linewidth=it["sw"], zorder=z)
            sh = it["shape"]
            if sh == "ellipse":
                ax.add_patch(Ellipse((x + w / 2, y + h / 2), w, h, **kw))
            elif sh == "diamond":
                ax.add_patch(Polygon([(x + w / 2, y), (x + w, y + h / 2), (x + w / 2, y + h), (x, y + h / 2)], **kw))
            elif sh in ("rounded", "pill"):
                r = h / 2 if sh == "pill" else min(8, h / 4)
                ax.add_patch(FancyBboxPatch((x + r, y + r), w - 2 * r, h - 2 * r, boxstyle=f"round,pad={r},rounding_size={r}", **kw))
            else:
                ax.add_patch(Rectangle((x, y), w, h, **kw))
            from skillverket_ritning import Scene as _S
            size = it["size"]
            th = len(it["lines"]) * size * 1.18
            inner = _S.node_text_width(sh, w)
            _text_lines(ax, it["lines"], x + (w - inner) / 2, y + h / 2 - th / 2, inner, size, it["color"], it["bold"],
                        False, "center", 1.18, scene.font, z + 0.5)


def _marks(ax, ox, oy, tw, th, bleed, slug, folds, info, color="#000000"):
    """Skärmärken i hörnen (börjar utanför utfallet), falsmärken och informationsrad."""
    gap = max(bleed, mm(3)) + mm(1)
    ln = max(mm(4), slug - gap - mm(1))
    lw = 0.25
    x0, y0, x1, y1 = ox, oy, ox + tw, oy + th
    for x in (x0, x1):
        for y, d in ((y0, -1), (y1, 1)):
            ax.plot([x, x], [y + d * gap, y + d * (gap + ln)], color=color, linewidth=lw, zorder=1e6)
    for y in (y0, y1):
        for x, d in ((x0, -1), (x1, 1)):
            ax.plot([x + d * gap, x + d * (gap + ln)], [y, y], color=color, linewidth=lw, zorder=1e6)
    for fx in folds or []:
        for y, d in ((y0, -1), (y1, 1)):
            ax.plot([x0 + fx, x0 + fx], [y + d * gap, y + d * (gap + ln)], color=color, linewidth=lw,
                    linestyle=(0, (2, 2)), zorder=1e6)
    if info:
        ax.text(x0, y1 + gap + ln * 0.75, info, fontsize=6, color=color, ha="left", va="baseline",
                family=resolve_font("Arial"), zorder=1e6, parse_math=False)


def render(pages: list, pdf_path: str | None = None, png_path: str | None = None, bleed_mm: float = 0.0,
           marks: bool = False, folds_mm: list[list[float]] | None = None, info: str = "", title: str = "",
           png_dpi: int = 110, png_page: int = 0) -> dict:
    """Ritar en eller flera scener som sidor i en PDF och/eller en PNG.

    Varje scen ska vara slutformatet plus utfall på alla sidor (scene.width = trim + 2 × utfall).
    marks=True lägger till skärmärken och en marginal (slug) runt utfallet. folds_mm anger falslinjer
    per sida i mm från slutformatets vänsterkant. Returnerar sidrutorna i punkter.
    """
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.backends.backend_pdf import PdfPages
    plt.rcParams["pdf.fonttype"] = 42
    plt.rcParams["svg.fonttype"] = "path"
    b = mm(bleed_mm)
    slug = mm(12) if marks else 0.0
    boxes = []
    figs = []
    for i, sc in enumerate(pages):
        mw, mh = sc.width + 2 * slug, sc.height + 2 * slug
        fig = plt.figure(figsize=(mw / 72, mh / 72), dpi=72)
        ax = fig.add_axes([0, 0, 1, 1])
        ax.set_xlim(0, mw)
        ax.set_ylim(mh, 0)
        ax.axis("off")
        fig.patch.set_facecolor("#FFFFFF")
        ax.add_patch(matplotlib.patches.Rectangle((slug, slug), sc.width, sc.height, facecolor=sc.bg, edgecolor="none", zorder=0))
        _draw_scene(ax, sc, slug, slug)
        clip = matplotlib.patches.Rectangle((slug, slug), sc.width, sc.height, transform=ax.transData)
        for art in list(ax.patches) + list(ax.lines) + list(ax.texts):
            art.set_clip_path(clip)
        tw, th = sc.width - 2 * b, sc.height - 2 * b
        if marks:
            folds = [mm(f) for f in (folds_mm[i] if folds_mm and i < len(folds_mm) else [])]
            _marks(ax, slug + b, slug + b, tw, th, b, slug, folds, info and f"{info} · sida {i + 1}/{len(pages)}")
        boxes.append({"media": (mw, mh), "bleed": (slug, slug, slug + sc.width, slug + sc.height),
                      "trim": (slug + b, slug + b, slug + b + tw, slug + b + th)})
        figs.append(fig)
    if pdf_path:
        with PdfPages(pdf_path, metadata={"Title": title or (pages[0].title if pages else ""),
                                          "Creator": "Skillverket skillverket_tryck (matplotlib)"}) as pdf:
            for fig in figs:
                pdf.savefig(fig)
        _set_boxes(pdf_path, boxes)
    if png_path and figs:
        figs[min(png_page, len(figs) - 1)].savefig(png_path, dpi=png_dpi, facecolor="#FFFFFF")
    for fig in figs:
        plt.close(fig)
    return {"pages": boxes}


def _set_boxes(path: str, boxes: list[dict]):
    """Lägger in TrimBox och BleedBox i varje sida och räknar om korsreferenstabellen."""
    data = bytearray(open(path, "rb").read())
    starts = [m.start() for m in re.finditer(rb"/MediaBox \[", data)]
    if len(starts) != len(boxes):
        return
    m = re.search(rb"startxref\s+(\d+)", data[-200:])
    if not m:
        return
    xref_pos = int(m.group(1))
    head = data[xref_pos:xref_pos + 40]
    hm = re.match(rb"xref\s+0 (\d+)\s+", head)
    if not hm:
        return
    inserts = []
    for pos, bx in zip(starts, boxes):
        mh = bx["media"][1]

        def pdfbox(r):  # PDF har origo nere till vänster
            x0, y0, x1, y1 = r
            return f"[ {x0:.3f} {mh - y1:.3f} {x1:.3f} {mh - y0:.3f} ]"
        inserts.append((pos, f"/TrimBox {pdfbox(bx['trim'])} /BleedBox {pdfbox(bx['bleed'])} ".encode()))
    for pos, ins in reversed(inserts):
        data[pos:pos] = ins

    def shift(off):
        return off + sum(len(ins) for p, ins in inserts if p < off)
    n = int(hm.group(1))
    new_xref_pos = shift(xref_pos)
    entries_at = new_xref_pos + hm.end()
    for i in range(n):
        e = entries_at + i * 20
        off, gen, kind = int(data[e:e + 10]), data[e + 11:e + 16], data[e + 17:e + 18]
        if kind == b"n":
            data[e:e + 10] = f"{shift(off):010d}".encode()
    tail = data.rfind(b"startxref")
    data[tail:] = f"startxref\n{new_xref_pos}\n%%EOF\n".encode()
    open(path, "wb").write(bytes(data))


def pdf_kontroll(path: str) -> dict:
    """Enkel kontroll av en PDF: antal sidor, sidrutor och om typsnitten är inbäddade."""
    data = open(path, "rb").read()
    fonts = set(re.findall(rb"/BaseFont /([A-Za-z0-9+\-_,]+)", data))
    return {
        "sidor": len(re.findall(rb"/Type /Page\b", data)),
        "trimbox": len(re.findall(rb"/TrimBox", data)), "bleedbox": len(re.findall(rb"/BleedBox", data)),
        "typsnitt": sorted(f.decode() for f in fonts),
        "inbaddade": len(re.findall(rb"/FontFile2|/FontFile3|/FontFile ", data)),
        "giltig_slut": data.rstrip().endswith(b"%%EOF"),
    }
