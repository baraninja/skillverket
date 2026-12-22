#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Bygger en redigerbar PowerPoint-presentation (.pptx, 16:9) från en JSON-specifikation.

Allt blir riktiga PowerPoint-objekt: textrutor, former, tabeller och diagram med data
(redigerbara i PowerPoint), talaranteckningar, bildnummer, sidfot med källa, länkad
dagordning samt valfria övergångar och enkla intoningsanimationer (PresentationML).
Färger och typsnitt kommer från ett designuttryck i skillverket_design (eller en grafisk profil).

Användning:
    python bygg_presentation.py spec.json --out presentation.pptx
    python bygg_presentation.py spec.json --out ut.pptx --profil profil.json --motion ingen
    python bygg_presentation.py --layouter        # listar layouter och fält

Kräver python-pptx (finns i Microsoft 365 Copilots kodmiljö). Inga nätverksanrop.
Skillverket, licens Apache-2.0.
"""
from __future__ import annotations

import argparse
import copy
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
for _p in HERE.parents:  # i källträdet ligger skillverket_design i shared/scripts
    if (_p / "shared" / "scripts" / "skillverket_design.py").exists():
        sys.path.append(str(_p / "shared" / "scripts"))
        break

try:
    from skillverket_design import (contrast_ratio, fit_font_size, fmt_number, load_profile, mix,
                            readable_text, theme, check_theme)
except ImportError:  # pragma: no cover
    sys.exit("Fel: skillverket_design.py saknas. Den ska ligga i samma mapp som skriptet (scripts/).")

try:
    from lxml import etree
    from pptx import Presentation
    from pptx.chart.data import CategoryChartData
    from pptx.dml.color import RGBColor
    from pptx.enum.chart import (XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION, XL_MARKER_STYLE,
                                XL_TICK_LABEL_POSITION)
    from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
    from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
    from pptx.opc.constants import RELATIONSHIP_TYPE as RT
    from pptx.oxml.ns import qn
    from pptx.util import Emu, Inches, Pt
except ImportError:  # pragma: no cover
    sys.exit("Fel: python-pptx saknas. Installera med 'pip install python-pptx' (finns i Copilots kodmiljö).")

W, H = 13.333, 7.5  # tum, 16:9
NS_P = "http://schemas.openxmlformats.org/presentationml/2006/main"
NS_A = "http://schemas.openxmlformats.org/drawingml/2006/main"
DECOR_URI = "{C183D7F6-B498-43B3-948B-1728B52AA6E4}"
NS_DECOR = "http://schemas.microsoft.com/office/drawing/2017/decorative"

# Typsnitt som följer med Office på Windows och Mac (eller som molntypsnitt i Microsoft 365).
OFFICE_FONTS = {"Calibri", "Calibri Light", "Aptos", "Aptos Display", "Arial", "Georgia", "Verdana",
                "Trebuchet MS", "Segoe UI", "Segoe UI Semibold", "Segoe UI Light", "Cambria", "Times New Roman",
                "Tahoma", "Corbel", "Candara", "Consolas", "Century Gothic", "Franklin Gothic Book",
                "Gill Sans MT", "Garamond", "Book Antiqua", "Palatino Linotype", "Sitka Text"}
FONT_SUBST = {"Helvetica Neue": "Arial", "Helvetica": "Arial", "Avenir Next": "Aptos", "Avenir": "Aptos",
              "Iowan Old Style": "Georgia", "system-ui": "Segoe UI"}

LAYOUTS = {
    "titel": "rubrik, underrubrik, datum, organisation – inledande titelbild",
    "agenda": "rubrik, punkter (lista av text eller {text, mal}) – länkas till avsnittsbilder med samma id",
    "avsnitt": "id, rubrik, nummer, ingress – avsnittsbild (mål för dagordningens länkar)",
    "punkter": "rubrik, punkter (högst 6), slutsats (valfri sidopanel)",
    "stort-tal": "rubrik, tal, etikett, kontext, kalla – ett nyckeltal i stort format",
    "nyckeltal": "rubrik, tal: [{varde, etikett, forandring, riktning}] – 2–4 nyckeltal",
    "jamforelse": "rubrik, vanster {rubrik, punkter}, hoger {rubrik, punkter}, slutsats",
    "tidslinje": "rubrik, steg: [{tid, text}] – 3–6 hållpunkter",
    "process": "rubrik, steg: [{rubrik, text}] – 3–5 steg",
    "citat": "rubrik (kort), citat, avsandare",
    "bild-text": "rubrik, bild (sökväg), alt, punkter eller text, bild_sida (vanster/hoger)",
    "diagram": "rubrik, diagram {typ, kategorier, serier, enhet, markera, decimaler}, slutsats, kalla",
    "tabell": "rubrik, kolumner, rader, kalla, slutsats",
    "kort": "rubrik, kort: [{ikon, rubrik, text}] – 2–4 kort med ikoner",
    "sammanfattning": "rubrik, budskap: [text] – 2–4 numrerade huvudbudskap",
    "beslut": "rubrik, ingress, punkter (att-satser), kontakt",
    "avslutning": "rubrik, text, kontakt – avslutande bild",
}

# Ikoner byggda av inbyggda former i en enhetsruta (x, y, b, h, rotation) – redigerbara i PowerPoint.
# "fg" = förgrundsfärg (läsbar mot cirkeln), "bg" = cirkelns färg (för hål och detaljer).
S = MSO_SHAPE
ICON_PARTS = {
    "manniska": [(S.OVAL, .36, .12, .28, .28, 0, "fg"), (S.ROUND_2_SAME_RECTANGLE, .22, .46, .56, .42, 0, "fg")],
    "grupp": [(S.OVAL, .16, .2, .22, .22, 0, "fg"), (S.ROUND_2_SAME_RECTANGLE, .06, .46, .42, .34, 0, "fg"),
              (S.OVAL, .62, .2, .22, .22, 0, "fg"), (S.ROUND_2_SAME_RECTANGLE, .52, .46, .42, .34, 0, "fg")],
    "hus": [(S.ISOSCELES_TRIANGLE, .12, .1, .76, .38, 0, "fg"), (S.RECTANGLE, .22, .46, .56, .42, 0, "fg"),
            (S.RECTANGLE, .43, .62, .14, .26, 0, "bg")],
    "kugghjul": [(S.STAR_8_POINT, .08, .08, .84, .84, 0, "fg"), (S.OVAL, .36, .36, .28, .28, 0, "bg")],
    "diagram": [(S.RECTANGLE, .14, .52, .18, .36, 0, "fg"), (S.RECTANGLE, .41, .3, .18, .58, 0, "fg"),
                (S.RECTANGLE, .68, .12, .18, .76, 0, "fg")],
    "dokument": [(S.FLOWCHART_DOCUMENT, .18, .1, .64, .8, 0, "fg"), (S.RECTANGLE, .3, .3, .4, .06, 0, "bg"),
                 (S.RECTANGLE, .3, .44, .4, .06, 0, "bg"), (S.RECTANGLE, .3, .58, .26, .06, 0, "bg")],
    "pratbubbla": [(S.ROUNDED_RECTANGULAR_CALLOUT, .08, .12, .84, .6, 0, "fg")],
    "mal": [(S.DONUT, .08, .08, .84, .84, 0, "fg"), (S.OVAL, .38, .38, .24, .24, 0, "fg")],
    "plats": [(S.TEAR, .2, .08, .6, .6, 135, "fg"), (S.OVAL, .4, .26, .2, .2, 0, "bg")],
    "hjarta": [(S.HEART, .12, .14, .76, .72, 0, "fg")],
    "stjarna": [(S.STAR_5_POINT, .08, .08, .84, .8, 0, "fg")],
    "moln": [(S.CLOUD, .06, .18, .88, .62, 0, "fg")],
    "databas": [(S.CAN, .2, .08, .6, .84, 0, "fg")],
    "pil": [(S.RIGHT_ARROW, .08, .2, .84, .6, 0, "fg")],
    "plus": [(S.MATH_PLUS, .08, .08, .84, .84, 0, "fg")],
    "kryss": [(S.MATH_PLUS, .08, .08, .84, .84, 45, "fg")],
    "trakt": [(S.TRAPEZOID, .1, .14, .8, .44, 180, "fg"), (S.RECTANGLE, .42, .56, .16, .32, 0, "fg")],
    "sol": [(S.SUN, .06, .06, .88, .88, 0, "fg")],
    "kub": [(S.CUBE, .14, .14, .72, .72, 0, "fg")],
    "hexagon": [(S.HEXAGON, .1, .16, .8, .68, 0, "fg")],
    "stopp": [(S.OCTAGON, .12, .12, .76, .76, 0, "fg")],
    "varning": [(S.ISOSCELES_TRIANGLE, .08, .1, .84, .76, 0, "fg"), (S.RECTANGLE, .465, .36, .07, .26, 0, "bg"),
                (S.OVAL, .46, .68, .08, .08, 0, "bg")],
    "check": "\u2713", "fraga": "?", "info": "i", "procent": "%",
}
ICONS = ICON_PARTS

CHART_TYPES = {
    "stapel": XL_CHART_TYPE.COLUMN_CLUSTERED, "liggande": XL_CHART_TYPE.BAR_CLUSTERED,
    "staplad": XL_CHART_TYPE.COLUMN_STACKED, "linje": XL_CHART_TYPE.LINE_MARKERS,
    "cirkel": XL_CHART_TYPE.PIE, "ring": XL_CHART_TYPE.DOUGHNUT,
}

TRANSITIONS = {"tona": "<p:fade/>", "skjut": '<p:push dir="u"/>', "torka": '<p:wipe dir="r"/>',
               "dela": '<p:split orient="horz" dir="out"/>', "klipp": "<p:cut/>"}


def rgb(h: str) -> RGBColor:
    return RGBColor.from_string(h.lstrip("#").upper()[:6])


class Bygge:
    """Håller tema, presentation och varningar under bygget."""

    def __init__(self, spec: dict, spec_dir: Path, profil: dict | None, motion: str | None):
        self.spec = spec
        self.dir = spec_dir
        self.warn: list[str] = []
        expr = spec.get("uttryck", "institutionell")
        self.t = theme(expr, profil)
        self.expr = expr
        c = (profil or {}).get("colors", {})
        if c.get("muted"):
            self.t["muted"] = c["muted"]
        ts = ((profil or {}).get("type_scale") or {}).get("slides")
        if ts:
            self.t["scale"].update({k: v for k, v in ts.items() if k in self.t["scale"]})
        self.context_color = ((profil or {}).get("charts") or {}).get("context_series")
        self.motion = motion or spec.get("motion") or self.t.get("motion", "ingen")
        if self.motion not in {"ingen", "subtil", "uttrycksfull"}:
            self.warn.append(f"Okänd motion '{self.motion}' – använder 'ingen'.")
            self.motion = "ingen"
        self.dark = contrast_ratio(self.t["bg"], "#000000") < contrast_ratio(self.t["bg"], "#FFFFFF")
        self.font_h = self._font(spec.get("typsnitt", {}).get("rubrik") or self.t["font_heading"], profil)
        self.font_b = self._font(spec.get("typsnitt", {}).get("brod") or self.t["font_body"], profil)
        if self.t["muted"] and contrast_ratio(self.t["muted"], self.t["bg"]) < 4.5:
            self.t["muted"] = mix(self.t["muted"], self.t["text"], 0.4)
        for issue in check_theme(self.t):
            self.warn.append(f"Tema: {issue}")
        g = self.t["grid"]
        self.m = g["margin_in"]
        self.gut = g["gutter_in"]
        self.family = {"cinematisk": "mork", "kreativ": "mork", "pedagogisk": "mjuk", "illustrativ": "mjuk",
                       "redaktionell": "redaktionell"}.get(expr, "lugn")
        self.prs = Presentation()
        self.anim: dict[int, list[list[tuple]]] = {}
        self.links: list[tuple] = []
        self.section_ids: dict[str, object] = {}
        self.agenda_slide = None

    # ------------------------------------------------------------ grundinställningar
    def _font(self, name: str, profil: dict | None) -> str:
        name = name.split(",")[0].strip().strip("'\"")
        from_profile = bool(profil and name in (profil.get("fonts") or {}).values())
        if name in OFFICE_FONTS or from_profile:
            if from_profile and name not in OFFICE_FONTS:
                self.warn.append(f"Typsnittet '{name}' från profilen måste finnas installerat hos alla som öppnar filen.")
            return name
        sub = FONT_SUBST.get(name, "Calibri")
        self.warn.append(f"Typsnittet '{name}' finns inte i alla Office-installationer – använder '{sub}'.")
        return sub

    def setup(self):
        prs = self.prs
        old_w = prs.slide_width
        prs.slide_width, prs.slide_height = Inches(W), Inches(H)
        fx = prs.slide_width / old_w
        # skala mallens platshållare till 16:9 så att nya bilder som användaren lägger till blir rätt
        for holder in [prs.slide_master] + list(prs.slide_layouts):
            for shp in holder.shapes:
                if shp.left is not None and shp.width is not None:
                    shp.left, shp.width = int(shp.left * fx), int(shp.width * fx)
        self._write_theme()
        for holder in [prs.slide_master] + list(prs.slide_layouts):
            holder.background.fill.solid()
            holder.background.fill.fore_color.rgb = rgb(self.t["bg"])
        core = prs.core_properties
        core.title = self.spec.get("titel", "")
        core.author = self.spec.get("forfattare", "")
        core.language = "sv-SE"
        core.subject = self.spec.get("amne", "")
        core.keywords = "Skillverket; presentationsdesign"

    def _write_theme(self):
        """Skriver temats färger och typsnitt till ppt/theme så att PowerPoints färg- och typsnittsval följer temat."""
        part = self.prs.slide_master.part.part_related_by(RT.THEME)
        root = etree.fromstring(part.blob)
        a = "{%s}" % NS_A
        pal = self.t["palette"]
        dark_txt = self.t["text"] if not self.dark else self.t["bg"]
        light_bg = self.t["bg"] if not self.dark else self.t["text"]
        colors = {"dk1": dark_txt, "lt1": light_bg, "dk2": self.t["accent"], "lt2": self.t["panel"],
                  "accent1": self.t["accent"], "accent2": self.t["accent2"], "accent3": pal[2 % len(pal)],
                  "accent4": pal[3 % len(pal)], "accent5": pal[4 % len(pal)], "accent6": pal[5 % len(pal)],
                  "hlink": self.t["accent"], "folHlink": self.t["muted"]}
        cs = root.find(f".//{a}clrScheme")
        cs.set("name", f"Skillverket {self.expr}")
        for tag, val in colors.items():
            el = cs.find(f"{a}{tag}")
            if el is None:
                continue
            for child in list(el):
                el.remove(child)
            etree.SubElement(el, f"{a}srgbClr", val=val.lstrip("#").upper())
        fs = root.find(f".//{a}fontScheme")
        fs.set("name", f"Skillverket {self.expr}")
        fs.find(f"{a}majorFont/{a}latin").set("typeface", self.font_h)
        fs.find(f"{a}minorFont/{a}latin").set("typeface", self.font_b)
        part._blob = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)

    # ------------------------------------------------------------ hjälpfunktioner för former
    def col(self, start: int, n: int) -> tuple[float, float]:
        cols = self.t["grid"]["cols"]
        cw = (W - 2 * self.m - self.gut * (cols - 1)) / cols
        x = self.m + start * (cw + self.gut)
        return x, n * cw + (n - 1) * self.gut

    def decorative(self, shape):
        cNvPr = shape._element.find(".//" + qn("p:cNvPr"))
        ext_lst = etree.SubElement(cNvPr, qn("a:extLst"))
        ext = etree.SubElement(ext_lst, qn("a:ext"), uri=DECOR_URI)
        etree.SubElement(ext, "{%s}decorative" % NS_DECOR, nsmap={"adec": NS_DECOR}, val="1")

    def rect(self, slide, x, y, w, h, fill, kind=MSO_SHAPE.RECTANGLE, line=None, deco=True, name=None):
        if kind == MSO_SHAPE.RECTANGLE and self.t.get("radius", 0) and deco is not None and name == "kort":
            kind = MSO_SHAPE.ROUNDED_RECTANGLE
        shp = slide.shapes.add_shape(kind, Inches(x), Inches(y), Inches(w), Inches(h))
        if kind == MSO_SHAPE.ROUNDED_RECTANGLE:
            shp.adjustments[0] = min(0.5, 0.08 + self.t.get("radius", 0) * 0.4)
        if fill:
            shp.fill.solid()
            shp.fill.fore_color.rgb = rgb(fill)
        else:
            shp.fill.background()
        if line:
            shp.line.color.rgb = rgb(line)
            shp.line.width = Pt(1.25)
        else:
            shp.line.fill.background()
        shp.shadow.inherit = False
        if name:
            shp.name = name
        if deco:
            self.decorative(shp)
        return shp

    def line(self, slide, x1, y1, x2, y2, color, width=1.5, deco=True):
        ln = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
        ln.line.color.rgb = rgb(color)
        ln.line.width = Pt(width)
        if deco:
            self.decorative(ln)
        return ln

    def text(self, slide, x, y, w, h, content, size, color=None, font=None, bold=False, italic=False,
             align="l", anchor="t", min_size=12, spacing=1.15, bullets=False, shape=None, numbered=False,
             para_space=None, name=None, caps=False, safety=0.94):
        """Textruta där teckenstorleken anpassas (skillverket_design.fit_font_size) så att inget svämmar över."""
        color = color or self.t["text"]
        font = font or self.font_b
        paras = content if isinstance(content, list) else [str(content)]
        paras = [str(p) for p in paras if str(p).strip()] or [""]
        if caps:
            paras = [p.upper() for p in paras]
        inset = 0.05
        bullet_in = 0.32 if (bullets or numbered) else 0
        width_pt = (w - 2 * inset - bullet_in) * 72 * safety
        gap = para_space if para_space is not None else (0.45 if (bullets or numbered) else 0.15)
        height_pt = (h - 2 * inset) * 72
        joined = "\n".join(paras)
        fs = fit_font_size(joined, width_pt, height_pt / (1 + gap * max(0, len(paras) - 1) / max(1, len(paras)) * 1.0),
                           max_pt=size, min_pt=min_size, font=font, line_height=spacing * 1.08, bold=bold)
        from skillverket_design import wrap
        need = sum(len(wrap(p, width_pt, fs, font, bold)) for p in paras) * fs * spacing * 1.08 + gap * fs * (len(paras) - 1)
        if need > height_pt + 1 and fs <= min_size:
            self.warn.append(f"Texten '{joined[:40]}…' ryms inte ens i {min_size} pt – korta texten eller dela bilden.")
        if shape is None:
            shape = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
        if name:
            shape.name = name
        tf = shape.text_frame
        tf.word_wrap = True
        tf.auto_size = MSO_AUTO_SIZE.NONE
        for side in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
            setattr(tf, side, Inches(inset))
        tf.vertical_anchor = {"t": MSO_ANCHOR.TOP, "m": MSO_ANCHOR.MIDDLE, "b": MSO_ANCHOR.BOTTOM}[anchor]
        for i, ptxt in enumerate(paras):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT}[align]
            p.line_spacing = spacing
            if i > 0:
                p.space_before = Pt(fs * gap)
            run = p.add_run()
            run.text = ptxt
            f = run.font
            f.size, f.bold, f.italic, f.name = Pt(fs), bold, italic, font
            f.color.rgb = rgb(color)
            run._r.get_or_add_rPr().set("lang", "sv-SE")
            if bullets or numbered:
                pPr = p._p.get_or_add_pPr()
                pPr.set("marL", str(Inches(bullet_in)))
                pPr.set("indent", str(-Inches(bullet_in)))
                buclr = etree.SubElement(pPr, qn("a:buClr"))
                etree.SubElement(buclr, qn("a:srgbClr"), val=self.t["accent"].lstrip("#").upper())
                if numbered:
                    etree.SubElement(pPr, qn("a:buFont"), typeface=font)
                    etree.SubElement(pPr, qn("a:buAutoNum"), type="arabicPeriod")
                else:
                    etree.SubElement(pPr, qn("a:buFont"), typeface="Arial")
                    etree.SubElement(pPr, qn("a:buChar"), char="•" if self.family != "redaktionell" else "–")
        return shape

    def title(self, slide, text, x=None, y=None, w=None, h=None, size=None, color=None, align="l", anchor="b",
              caps=False):
        """Bildens rubrik i rubrikplatshållaren – viktigt för skärmläsare, disposition och navigering."""
        ph = slide.shapes.title
        x = self.m if x is None else x
        w = (W - 2 * self.m) if w is None else w
        y = 0.42 if y is None else y
        h = 1.15 if h is None else h
        ph.left, ph.top, ph.width, ph.height = Inches(x), Inches(y), Inches(w), Inches(h)
        ph.text_frame.text = ""
        self.text(slide, x, y, w, h, text, size or self.t["scale"]["h1"], color=color or self.t["text"],
                  font=self.font_h, bold=self.family != "redaktionell", align=align, anchor=anchor, spacing=1.0,
                  min_size=18, shape=ph, caps=caps)
        return ph

    def footer(self, slide, nr, source=None, show_number=True):
        y, h = H - 0.5, 0.32
        muted = self.t["muted"]
        parts = []
        if source:
            parts.append(source if source.lower().startswith(("källa", "källor", "data")) else f"Källa: {source}")
        foot = self.spec.get("sidfot")
        left_w = W - 2 * self.m - 1.0
        if parts and foot:
            share = min(0.72, max(0.45, len(parts[0]) / (len(parts[0]) + len(foot))))
            self.text(slide, self.m, y, left_w * share - 0.1, h, parts[0], 12, color=muted, anchor="m", name="Källa")
            self.text(slide, self.m + left_w * share, y, left_w * (1 - share), h, foot, 12, color=muted, anchor="m",
                      align="r", name="Sidfot")
        elif parts or foot:
            self.text(slide, self.m, y, left_w, h, parts[0] if parts else foot, 12, color=muted, anchor="m",
                      name="Källa" if parts else "Sidfot")
        if show_number and self.spec.get("bildnummer", True):
            box = self.text(slide, W - self.m - 0.8, y, 0.8, h, str(nr), 12, color=muted, anchor="m", align="r",
                            name="Bildnummer")
            self._as_slide_number(box)

    def _as_slide_number(self, box):
        p = box.text_frame.paragraphs[0]._p
        r = p.find(qn("a:r"))
        fld = etree.Element(qn("a:fld"), id="{B6F15528-21DE-4FAA-801E-634DDDAF4B2B}", type="slidenum")
        fld.append(copy.deepcopy(r.find(qn("a:rPr"))))
        t = etree.SubElement(fld, qn("a:t"))
        t.text = r.find(qn("a:t")).text
        p.replace(r, fld)

    def kicker(self, slide, text, x, y, w, color=None):
        return self.text(slide, x, y, w, 0.4, text, 13, color=color or self.t["accent"], bold=True, caps=True,
                         min_size=12, name="Etikett")

    def accent_text(self) -> str:
        """Accentfärg som text – med tillräcklig kontrast mot bakgrunden."""
        a = self.t["accent"]
        if contrast_ratio(a, self.t["bg"]) >= 4.5:
            return a
        return self.t["text"]

    def notes(self, slide, b):
        n = b.get("anteckningar") or b.get("talarmanus")
        if n:
            slide.notes_slide.notes_text_frame.text = n if isinstance(n, str) else "\n".join(n)

    def add_anim(self, slide, targets):
        """targets: lista av grupper; varje grupp är en lista av (shape, delmängd) som visas samtidigt."""
        self.anim.setdefault(slide.slide_id, []).extend(targets)

    def standard_title(self, slide, b):
        """Rubrikzon: valfri överrubrik (etikett) och budskapsrubrik som slutar ovanför innehållet (y = 1,8 tum)."""
        t = self.t
        kick = b.get("overrubrik")
        top = {"redaktionell": 0.62, "mork": 0.4, "mjuk": 0.35, "lugn": 0.35}[self.family]
        if self.family == "redaktionell":
            self.line(slide, self.m, 0.45, W - self.m, 0.45, t["text"], 2.5)
        if kick:
            self.kicker(slide, kick, self.m, top, 8)
            top += 0.4
        if self.family == "lugn":
            self.rect(slide, self.m - 0.22, top + 0.12, 0.07, 1.72 - top - 0.2, t["accent"])
        self.title(slide, b.get("rubrik", ""), y=top, h=1.75 - top, anchor="t" if kick else "b")

    # ------------------------------------------------------------ layouter
    def build(self):
        self.setup()
        slides = self.spec.get("bilder") or []
        if not slides:
            sys.exit("Fel: specifikationen saknar 'bilder'.")
        for i, b in enumerate(slides, start=1):
            lay = b.get("layout", "punkter")
            fn = getattr(self, "l_" + lay.replace("-", "_"), None)
            if fn is None:
                self.warn.append(f"Bild {i}: okänd layout '{lay}' – använder 'punkter'.")
                fn = self.l_punkter
            slide = self.prs.slides.add_slide(self.prs.slide_layouts[5])
            slide.background.fill.solid()
            slide.background.fill.fore_color.rgb = rgb(b.get("bakgrund") or self.t["bg"])
            fn(slide, b, i)
            self.notes(slide, b)
            if b.get("id"):
                self.section_ids[b["id"]] = slide
            if lay == "agenda":
                self.agenda_slide = slide
            slide._skillverket_spec = b
        self._links()
        self._motion()

    def l_titel(self, s, b, nr):
        t, m = self.t, self.m
        if self.family == "mork":
            self._halo(s)
            self.line(s, m, 2.05, m + 1.2, 2.05, t["accent"], 3)
            ph = self.title(s, b.get("rubrik", ""), y=2.25, w=W - 4.9 - m - 0.3, h=2.4, size=t["scale"]["display"],
                            anchor="t")
        elif self.family == "redaktionell":
            self.line(s, m, 0.7, W - m, 0.7, t["text"], 3)
            self.line(s, m, 0.78, W - m, 0.78, t["text"], 0.75)
            ph = self.title(s, b.get("rubrik", ""), y=1.6, w=W - 2 * m - 1.5, h=2.8, size=t["scale"]["display"],
                            anchor="t")
        elif self.family == "mjuk":
            self.rect(s, W - 4.6, -0.0, 4.6, H, t["panel"])
            self.rect(s, W - 3.7, 1.4, 2.6, 2.6, t["accent"], kind=MSO_SHAPE.OVAL)
            self.rect(s, W - 2.2, 3.6, 1.5, 1.5, t["accent2"], kind=MSO_SHAPE.OVAL)
            ph = self.title(s, b.get("rubrik", ""), y=1.9, w=7.6, h=2.4, size=t["scale"]["display"], anchor="b")
        else:
            self.rect(s, 0, 0, 0.28, H, t["accent"])
            self.rect(s, W - 3.2, 0, 3.2, H, t["panel"])
            ph = self.title(s, b.get("rubrik", ""), y=1.9, w=8.6, h=2.4, size=t["scale"]["display"], anchor="b")
        y = Emu(ph.top + ph.height).inches + 0.2
        tw = Emu(ph.width).inches
        if b.get("underrubrik"):
            self.text(s, m, y, tw, 1.2, b["underrubrik"], t["scale"]["h2"], color=t["muted"], name="Underrubrik")
        meta = " · ".join(x for x in [b.get("organisation"), b.get("datum")] if x)
        if meta:
            self.text(s, m, H - 1.15, tw, 0.45, meta, 14, color=t["muted"], name="Avsändare")

    def _halo(self, s):
        """Dekor för mörka uttryck: tunn ring och en accentskiva till höger."""
        t = self.t
        ring = self.rect(s, W - 4.9, 1.3, 4.2, 4.2, mix(t["bg"], t["accent"], 0.22), kind=MSO_SHAPE.DONUT)
        ring.adjustments[0] = 0.04
        self.rect(s, W - 3.45, 2.75, 1.3, 1.3, t["accent"], kind=MSO_SHAPE.OVAL)

    def l_avslutning(self, s, b, nr):
        t, m = self.t, self.m
        if self.family == "mork":
            self._halo(s)
        else:
            self.rect(s, 0, H - 0.28, W, 0.28, t["accent"])
        self.title(s, b.get("rubrik", "Tack"), y=2.0, w=W - 5.2 - m, h=1.6, size=t["scale"]["display"])
        if b.get("text"):
            self.text(s, m, 3.8, 8.0, 1.2, b["text"], t["scale"]["h2"], color=t["muted"], name="Text")
        if b.get("kontakt"):
            self.text(s, m, 5.1, 8.0, 0.9, b["kontakt"], 16, color=t["text"], name="Kontakt")

    def l_avsnitt(self, s, b, nr):
        t, m = self.t, self.m
        num = b.get("nummer", "")
        if self.family in {"lugn", "mjuk"}:
            self.rect(s, 0, 0, 4.4, H, t["accent"])
            if num:
                self.text(s, m, 2.3, 3.4, 2.0, num, 96, color=t["on_accent"], font=self.font_h, bold=True,
                          name="Avsnittsnummer", min_size=40)
            self.title(s, b.get("rubrik", ""), x=5.0, y=2.2, w=W - 5.0 - m, h=1.6, size=t["scale"]["display"])
            if b.get("ingress"):
                self.text(s, 5.0, 3.95, W - 5.6 - m, 1.6, b["ingress"], t["scale"]["h2"], color=t["muted"],
                          name="Ingress")
        else:
            if num:
                self.text(s, m, 1.2, 4, 1.6, num, 88, color=self.accent_text(), font=self.font_h, bold=True,
                          name="Avsnittsnummer", min_size=40)
            self.line(s, m, 3.0, m + 1.4, 3.0, t["accent"], 3)
            self.title(s, b.get("rubrik", ""), y=3.15, w=W - 2 * m - 2, h=1.6, size=t["scale"]["display"], anchor="t")
            if b.get("ingress"):
                self.text(s, m, 4.85, 8.5, 1.4, b["ingress"], t["scale"]["h2"], color=t["muted"], name="Ingress")
        if self.agenda_slide is not None or any(x.get("layout") == "agenda" for x in self.spec["bilder"]):
            back = self.text(s, W - m - 2.6, H - 0.55, 2.6, 0.4, "← Till dagordningen", 12, color=t["muted"],
                             align="r", anchor="m", name="Länk till dagordningen")
            self.links.append((back, "__agenda__"))

    def l_agenda(self, s, b, nr):
        t, m = self.t, self.m
        self.standard_title(s, b)
        items = b.get("punkter", [])[:7]
        top, bottom = 1.95, H - 0.85
        rh = min(0.82, (bottom - top) / max(1, len(items)))
        x0, w0 = self.col(0, 9)
        group = []
        for i, it in enumerate(items):
            label = it["text"] if isinstance(it, dict) else str(it)
            target = it.get("mal") if isinstance(it, dict) else None
            y = top + i * rh
            if i:
                self.line(s, x0, y, x0 + w0, y, mix(t["bg"], t["text"], 0.18), 0.75)
            self.text(s, x0, y + 0.06, 0.9, rh - 0.12, f"{i + 1:02d}", 22, color=self.accent_text(),
                      font=self.font_h, bold=True, anchor="m", name="Nummer")
            row = self.text(s, x0 + 1.0, y + 0.06, w0 - 1.0, rh - 0.12, label, t["scale"]["h2"], anchor="m",
                            name=f"Dagordning: {label[:30]}")
            if target:
                self.links.append((row, target))
            group.append([(row, None)])
        if any(isinstance(it, dict) and it.get("mal") for it in items):
            self.text(s, *self.col(9, 3)[:1], top, self.col(9, 3)[1], 1.2,
                      "Klicka på en punkt i bildspelsläget för att gå direkt till avsnittet.", 13, color=t["muted"],
                      name="Navigeringstips")
        self.footer(s, nr, b.get("kalla"))
        if b.get("animation"):
            self.add_anim(s, group)

    def l_punkter(self, s, b, nr):
        t = self.t
        self.standard_title(s, b)
        pts = b.get("punkter", [])
        if len(pts) > 6:
            self.warn.append(f"Bild {nr}: {len(pts)} punkter – överväg att dela bilden (högst 6).")
        top, bottom = 1.95, H - 0.85
        if b.get("slutsats"):
            x, w = self.col(0, 7)
            px, pw = self.col(8, 4)
            panel = self.rect(s, px, top, pw, bottom - top, t["panel"], name="kort")
            self.kicker(s, b.get("slutsats_etikett", "Slutsats"), px + 0.3, top + 0.3, pw - 0.6)
            self.text(s, px + 0.3, top + 0.8, pw - 0.6, bottom - top - 1.1, b["slutsats"], t["scale"]["h2"],
                      font=self.font_h, bold=True, name="Slutsats")
        else:
            x, w = self.col(0, 10)
        box = self.text(s, x, top, w, bottom - top, pts, t["scale"]["body"] + 4, bullets=not b.get("numrerad"),
                        numbered=bool(b.get("numrerad")), name="Punkter", min_size=14)
        self.footer(s, nr, b.get("kalla"))
        self.add_anim(s, [[(box, i)] for i in range(len(pts))] if b.get("animation", self.motion == "uttrycksfull") else [])

    def l_stort_tal(self, s, b, nr):
        t, m = self.t, self.m
        self.standard_title(s, b) if b.get("rubrik") else self.title(s, b.get("etikett", "Nyckeltal"), size=20, h=0.8)
        x, w = self.col(0, 7)
        tal = str(b.get("tal", ""))
        est = sum(0.3 if c == " " else 0.42 if c in ",.:" else 0.62 for c in tal) or 1  # bred fet siffra ≈ 0,6 em
        bsize = max(48, min(150 if self.family == "mork" else 120, int(w * 72 * 0.95 / est)))
        big = self.text(s, x, 1.9, w, 2.6, tal, bsize,
                        color=self.accent_text(), font=self.font_h, bold=True, anchor="b", spacing=0.9, min_size=48,
                        name="Nyckeltal", safety=0.8)
        big.text_frame.word_wrap = False
        lab = self.text(s, x, 4.6, w, 1.3, b.get("etikett", ""), t["scale"]["h2"] + 2, bold=True, name="Etikett")
        grp = [[(big, None)], [(lab, None)]]
        if b.get("kontext"):
            cx, cw = self.col(8, 4)
            self.line(s, cx, 2.3, cx, 5.6, t["accent"], 2)
            ctx = self.text(s, cx + 0.3, 2.3, cw - 0.3, 3.3, b["kontext"], t["scale"]["body"], color=t["muted"],
                            name="Kontext")
            grp.append([(ctx, None)])
        self.footer(s, nr, b.get("kalla"))
        if b.get("animation", self.motion == "uttrycksfull"):
            self.add_anim(s, grp)

    def l_nyckeltal(self, s, b, nr):
        t = self.t
        self.standard_title(s, b)
        tal = b.get("tal", [])[:4]
        n = max(1, len(tal))
        span = 12 // n
        top, hh = 2.25, 3.1
        grp = []
        for i, k in enumerate(tal):
            x, w = self.col(i * span, span)
            card = self.rect(s, x, top, w, hh, t["panel"], name="kort")
            if not self.t.get("radius"):
                self.rect(s, x, top, w, 0.09, t["accent"] if i == 0 else mix(t["accent"], t["panel"], 0.45))
            v = self.text(s, x + 0.3, top + 0.25, w - 0.6, 1.3, k.get("varde", ""), 54, color=self.accent_text(),
                          font=self.font_h, bold=True, anchor="b", min_size=24, name="Värde")
            lab = self.text(s, x + 0.3, top + 1.6, w - 0.6, 0.85, k.get("etikett", ""), t["scale"]["body"],
                            bold=True, name="Etikett")
            items = [(card, None), (v, None), (lab, None)]
            if k.get("forandring"):
                arrow = {"upp": "▲ ", "ned": "▼ ", "": ""}.get(k.get("riktning", ""), "")
                ch = self.text(s, x + 0.3, top + 2.45, w - 0.6, 0.5, arrow + k["forandring"], 14, color=t["muted"],
                               name="Förändring")
                items.append((ch, None))
            grp.append(items)
        self.footer(s, nr, b.get("kalla"))
        if b.get("animation", self.motion == "uttrycksfull"):
            self.add_anim(s, grp)

    def l_jamforelse(self, s, b, nr):
        t = self.t
        self.standard_title(s, b)
        top = 1.95
        bottom = H - (1.75 if b.get("slutsats") else 0.85)
        grp = []
        panel_bottom = top
        for side, (c0, n) in (("vanster", (0, 6)), ("hoger", (6, 6))):
            d = b.get(side, {})
            x, w = self.col(c0, n)
            head_fill = t["accent"] if side == "vanster" else t["accent2"]
            if contrast_ratio(readable_text(head_fill), head_fill) < 4.5:
                head_fill = t["accent"]
            hb = self.rect(s, x, top, w, 0.7, head_fill, deco=False, name=f"Rubrik {side}")
            self.text(s, x, top, w, 0.7, d.get("rubrik", ""), t["scale"]["h2"], color=readable_text(head_fill),
                      bold=True, anchor="m", shape=hb, font=self.font_h)
            npts = len(d.get("punkter", []))
            ph_ = min(bottom - top - 0.7, max(1.6, 0.5 + npts * 0.62))
            panel = self.rect(s, x, top + 0.7, w, ph_, t["panel"])
            panel_bottom = max(panel_bottom, top + 0.7 + ph_)
            body = self.text(s, x + 0.25, top + 0.95, w - 0.5, ph_ - 0.4, d.get("punkter", []),
                             t["scale"]["body"] + 2, bullets=True, name=f"Punkter {side}", min_size=14)
            grp.append([(hb, None), (panel, None), (body, None)])
        if b.get("slutsats"):
            x, w = self.col(0, 12)
            sl = self.text(s, x, min(panel_bottom + 0.35, H - 1.6), w, 0.75, b["slutsats"], t["scale"]["h2"],
                           font=self.font_h, bold=True, anchor="m", name="Slutsats")
            grp.append([(sl, None)])
        self.footer(s, nr, b.get("kalla"))
        if b.get("animation", self.motion == "uttrycksfull"):
            self.add_anim(s, grp)

    def l_tidslinje(self, s, b, nr):
        t, m = self.t, self.m
        self.standard_title(s, b)
        steps = b.get("steg", [])[:6]
        n = max(1, len(steps))
        y = 4.1
        x0, x1 = m + 0.3, W - m - 0.3
        self.line(s, x0, y, x1, y, mix(t["bg"], t["text"], 0.35), 2)
        step_w = (x1 - x0) / n
        grp = []
        for i, st in enumerate(steps):
            cx = x0 + step_w * (i + 0.5)
            dot = self.rect(s, cx - 0.17, y - 0.17, 0.34, 0.34, t["accent"] if i < n - 1 or not b.get("markera_sista")
                            else t["accent2"], kind=MSO_SHAPE.OVAL)
            up = i % 2 == 0
            tw = min(step_w * 1.7, 3.2)
            when = self.text(s, cx - tw / 2, (y - 1.05) if up else (y + 0.35), tw, 0.6, st.get("tid", ""), 22,
                             color=self.accent_text(), font=self.font_h, bold=True, align="c",
                             anchor="b" if up else "t", name="Tidpunkt")
            what = self.text(s, cx - tw / 2, (y - 2.3) if up else (y + 0.95), tw, 1.25, st.get("text", ""),
                             t["scale"]["body"], align="c", anchor="b" if up else "t", name="Händelse", min_size=12)
            grp.append([(dot, None), (when, None), (what, None)])
        self.footer(s, nr, b.get("kalla"))
        if b.get("animation", self.motion != "ingen"):
            self.add_anim(s, grp)

    def l_process(self, s, b, nr):
        t, m = self.t, self.m
        self.standard_title(s, b)
        steps = b.get("steg", [])[:5]
        n = max(1, len(steps))
        x0, x1 = m, W - m
        gap = 0.06
        sw = (x1 - x0 - gap * (n - 1)) / n
        grp = []
        for i, st in enumerate(steps):
            x = x0 + i * (sw + gap)
            kind = MSO_SHAPE.PENTAGON if i == 0 else MSO_SHAPE.CHEVRON
            fill = mix(t["accent"], t["bg"], 0.0 + 0.16 * i) if not self.dark else mix(t["accent"], t["bg"], 0.1 * i)
            chev = self.rect(s, x, 2.15, sw, 1.0, fill, kind=kind, deco=False,
                             name=f"Steg {i + 1}")
            chev.adjustments[0] = 0.32
            self.text(s, x, 2.15, sw, 1.0, f"{i + 1}", 30, color=readable_text(fill), font=self.font_h, bold=True,
                      align="c", anchor="m", shape=chev, min_size=16)
            head = self.text(s, x + 0.05, 3.4, sw - 0.15, 0.85, st.get("rubrik", ""), t["scale"]["h2"], bold=True,
                             font=self.font_h, name="Stegrubrik", anchor="t", min_size=14)
            body = self.text(s, x + 0.05, 4.3, sw - 0.15, 2.2, st.get("text", ""), t["scale"]["body"] - 1,
                             color=t["muted"], name="Stegtext", min_size=12)
            grp.append([(chev, None), (head, None), (body, None)])
        self.footer(s, nr, b.get("kalla"))
        if b.get("animation", self.motion != "ingen"):
            self.add_anim(s, grp)

    def l_citat(self, s, b, nr):
        t, m = self.t, self.m
        self.title(s, b.get("rubrik", "Citat"), y=0.45, h=0.6, size=16, color=t["muted"], caps=True)
        self.text(s, m - 0.1, 1.0, 2.0, 2.0, "”", 160, color=t["accent"], font="Georgia", bold=True,
                  name="Citattecken", min_size=60)
        q = self.text(s, m + 1.4, 1.6, W - 2 * m - 2.4, 3.6, b.get("citat", ""), 36, font="Georgia" if
                      self.family in {"redaktionell", "lugn"} else self.font_h, italic=self.family == "redaktionell",
                      anchor="m", spacing=1.1, name="Citat", min_size=20)
        who = self.text(s, m + 1.4, 5.35, W - 2 * m - 2.4, 0.8, "— " + b.get("avsandare", ""), 18,
                        color=t["muted"], name="Avsändare")
        self.footer(s, nr, b.get("kalla"))
        if b.get("animation", self.motion == "uttrycksfull"):
            self.add_anim(s, [[(q, None)], [(who, None)]])

    def l_bild_text(self, s, b, nr):
        t, m = self.t, self.m
        right = b.get("bild_sida", "vanster") == "hoger"
        ix, iw = (W / 2, W / 2) if right else (0, W / 2)
        img = b.get("bild")
        path = (self.dir / img) if img else None
        if path and path.exists():
            pic = s.shapes.add_picture(str(path), Inches(ix), Inches(0), Inches(iw), Inches(H))
            self._crop_fill(pic, iw / H)
            pic._element.nvPicPr.cNvPr.set("descr", b.get("alt", ""))
            if not b.get("alt"):
                self.warn.append(f"Bild {nr}: bilden saknar alt-text ('alt').")
        else:
            ph = self.rect(s, ix, 0, iw, H, t["panel"], deco=False, name="Bildplats")
            self.text(s, ix + 0.5, H / 2 - 0.6, iw - 1, 1.2, f"Bild saknas: {b.get('alt') or img or 'ange bild'}", 16,
                      color=t["muted"], align="c", anchor="m", shape=ph)
            if img:
                self.warn.append(f"Bild {nr}: hittar inte bildfilen '{img}'.")
        tx = (m if right else W / 2 + 0.6)
        tw = W / 2 - 0.6 - m
        self.title(s, b.get("rubrik", ""), x=tx, y=0.9, w=tw, h=1.8, anchor="b")
        content = b.get("punkter") or b.get("text", "")
        self.text(s, tx, 2.95, tw, H - 3.9, content, t["scale"]["body"] + 2, bullets=bool(b.get("punkter")),
                  name="Text", min_size=14)
        self.footer(s, nr, b.get("kalla"), show_number=right)

    def _crop_fill(self, pic, target_ratio):
        iw, ih = pic.image.size
        r = iw / ih
        if r > target_ratio:
            c = (1 - target_ratio / r) / 2
            pic.crop_left = pic.crop_right = c
        else:
            c = (1 - r / target_ratio) / 2
            pic.crop_top = pic.crop_bottom = c

    def l_diagram(self, s, b, nr):
        t = self.t
        self.standard_title(s, b)
        top, bottom = 1.9, H - 0.75
        if b.get("slutsats"):
            x, w = self.col(0, 8)
            px, pw = self.col(8, 4)
            self.line(s, px + 0.1, top + 0.2, px + 0.1, bottom - 0.3, t["accent"], 2.5)
            self.kicker(s, b.get("slutsats_etikett", "Så ska diagrammet läsas"), px + 0.4, top + 0.15, pw - 0.4)
            sl = self.text(s, px + 0.4, top + 0.65, pw - 0.4, bottom - top - 1.0, b["slutsats"],
                           t["scale"]["h2"], font=self.font_h, bold=True, name="Slutsats")
        else:
            x, w = self.col(0, 12)
            sl = None
        gf = self.chart(s, x, top, w, bottom - top, b.get("diagram", {}), nr)
        self.footer(s, nr, b.get("kalla"))
        if b.get("animation", self.motion == "uttrycksfull") and gf is not None:
            self.add_anim(s, [[(gf, None)]] + ([[(sl, None)]] if sl else []))

    def chart(self, s, x, y, w, h, d, nr):
        t = self.t
        typ = d.get("typ", "stapel")
        if typ not in CHART_TYPES:
            self.warn.append(f"Bild {nr}: okänd diagramtyp '{typ}' – använder 'stapel'.")
            typ = "stapel"
        cats = [str(c) for c in d.get("kategorier", [])]
        series = d.get("serier", [])
        if not cats or not series:
            self.warn.append(f"Bild {nr}: diagrammet saknar kategorier eller serier.")
            return None
        dec = int(d.get("decimaler", 0))
        pct = bool(d.get("procent"))  # värden anges i procent (22,7) och lagras som andelar (0,227)
        fmt = ("0" if pct else "#,##0") + ("." + "0" * dec if dec else "") + (" %" if pct else "")
        adec = int(d.get("axel_decimaler", min(dec, 1)))
        axis_fmt = ("0" if pct else "#,##0") + ("." + "0" * adec if adec else "") + (" %" if pct else "")
        cd = CategoryChartData(number_format=fmt)
        cd.categories = cats
        for se in series:
            vals = [None if v is None else float(v) / (100 if pct else 1) for v in se.get("varden", [])]
            if len(vals) != len(cats):
                self.warn.append(f"Bild {nr}: serien '{se.get('namn')}' har {len(vals)} värden men {len(cats)} kategorier.")
            cd.add_series(se.get("namn", ""), vals)
        gf = s.shapes.add_chart(CHART_TYPES[typ], Inches(x), Inches(y), Inches(w), Inches(h), cd)
        gf.name = "Diagram"
        ch = gf.chart
        ch.has_title = False  # budskapet står i bildens rubrik
        txt = t["text"]
        grid = mix(t["bg"], t["text"], 0.16)
        ch.font.size = Pt(14)
        ch.font.name = self.font_b
        ch.font.color.rgb = rgb(txt)
        multi = len(series) > 1
        ch.has_legend = multi or typ in {"cirkel", "ring"}
        if ch.has_legend:
            ch.legend.position = XL_LEGEND_POSITION.TOP if typ not in {"cirkel", "ring"} else XL_LEGEND_POSITION.RIGHT
            ch.legend.include_in_layout = False
            ch.legend.font.size = Pt(14)
            ch.legend.font.color.rgb = rgb(txt)
        pal = t["palette"]
        base_colors = [t["accent"]]
        for c in [t["accent2"]] + pal:  # hoppa över färger som liknar en redan vald (t.ex. guld och orange)
            if all(sum((x - y) ** 2 for x, y in zip(rgb(c), rgb(b0))) ** 0.5 > 90 for b0 in base_colors):
                if contrast_ratio(c, t["bg"]) >= 2.0:
                    base_colors.append(c)
        context = self.context_color or mix(t["bg"], t["muted"], 0.55)
        plot = ch.plots[0]
        mark = d.get("markera")
        if typ in {"cirkel", "ring"}:
            ser = plot.series[0]
            for i in range(len(cats)):
                pt = ser.points[i]
                pt.format.fill.solid()
                pt.format.fill.fore_color.rgb = rgb(base_colors[i % len(base_colors)])
                pt.format.line.color.rgb = rgb(t["bg"])
            plot.has_data_labels = True
            dl = plot.data_labels
            dl.number_format = fmt
            dl.number_format_is_linked = False
            dl.show_percentage = bool(d.get("visa_andel"))
            dl.show_value = not d.get("visa_andel")
            dl.font.size = Pt(14)
            dl.font.color.rgb = rgb(txt)
            dl.position = XL_LABEL_POSITION.OUTSIDE_END if typ == "cirkel" else XL_LABEL_POSITION.CENTER
            if typ == "ring":
                dl.font.color.rgb = rgb("#FFFFFF")
                hole = ch._chartSpace.find(".//" + qn("c:holeSize"))
                if hole is not None:
                    hole.set("val", "58")
        else:
            va, ca = ch.value_axis, ch.category_axis
            va.has_major_gridlines = True
            va.major_gridlines.format.line.color.rgb = rgb(grid)
            va.major_gridlines.format.line.width = Pt(0.75)
            va.format.line.fill.background()
            va.tick_labels.font.size = Pt(13)
            va.tick_labels.font.color.rgb = rgb(t["muted"])
            va.tick_labels.number_format = axis_fmt
            va.tick_labels.number_format_is_linked = False
            if d.get("min") is not None:
                va.minimum_scale = float(d["min"]) / (100 if pct else 1)
            elif typ != "linje":
                va.minimum_scale = 0
            if d.get("max") is not None:
                va.maximum_scale = float(d["max"]) / (100 if pct else 1)
            ca.format.line.color.rgb = rgb(mix(t["bg"], t["text"], 0.45))
            ca.tick_labels.font.size = Pt(13 if len(cats) > 8 else 14)
            ca.tick_labels.font.color.rgb = rgb(txt)
            ca.has_major_gridlines = False
            if any((v or 0) < 0 for se in series for v in se.get("varden", [])):
                ca.tick_label_position = XL_TICK_LABEL_POSITION.LOW  # etiketter utanför negativa staplar
            if d.get("enhet"):
                va.has_title = True
                va.axis_title.text_frame.text = d["enhet"]
                r = va.axis_title.text_frame.paragraphs[0].runs[0]
                r.font.size, r.font.bold = Pt(13), False
                r.font.color.rgb = rgb(t["muted"])
            if typ == "liggande":
                ca.reverse_order = True  # första kategorin överst
            if typ in {"stapel", "liggande", "staplad"}:
                plot.gap_width = 55 if len(cats) < 12 else 35
                if typ != "staplad":
                    plot.overlap = -10 if multi else 0
            for si, ser in enumerate(plot.series):
                color = base_colors[si % len(base_colors)]
                if typ == "linje":
                    ser.format.line.color.rgb = rgb(color)
                    ser.format.line.width = Pt(3.25 if si == 0 else 2.25)
                    ser.smooth = False
                    ser.marker.style = XL_MARKER_STYLE.CIRCLE
                    ser.marker.size = 7
                    ser.marker.format.fill.solid()
                    ser.marker.format.fill.fore_color.rgb = rgb(color)
                    ser.marker.format.line.color.rgb = rgb(t["bg"])
                else:
                    ser.format.fill.solid()
                    ser.format.fill.fore_color.rgb = rgb(color)
                    ser.format.line.fill.background()
                    if mark is not None and not multi:
                        marks = mark if isinstance(mark, list) else [mark]
                        for i, c in enumerate(cats):
                            if c not in [str(mm) for mm in marks]:
                                pt = ser.points[i]
                                pt.format.fill.solid()
                                pt.format.fill.fore_color.rgb = rgb(context)
            show_labels = d.get("datatiketter", d.get("dataetiketter", len(cats) * len(series) <= 14))
            if show_labels:
                plot.has_data_labels = True
                dl = plot.data_labels
                dl.number_format = fmt
                dl.number_format_is_linked = False
                dl.font.size = Pt(13)
                dl.font.color.rgb = rgb(txt)
                if typ in {"stapel", "liggande"}:
                    dl.position = XL_LABEL_POSITION.OUTSIDE_END
                elif typ == "linje":
                    dl.position = XL_LABEL_POSITION.ABOVE
        alt = d.get("alt") or self._chart_alt(typ, cats, series, d)
        gf._element.nvGraphicFramePr.cNvPr.set("descr", alt)
        return gf

    def _chart_alt(self, typ, cats, series, d):
        names = {"stapel": "Stapeldiagram", "liggande": "Liggande stapeldiagram", "staplad": "Staplat stapeldiagram",
                 "linje": "Linjediagram", "cirkel": "Cirkeldiagram", "ring": "Ringdiagram"}
        dec = int(d.get("decimaler", 0))
        parts = []
        for se in series[:3]:
            vals = se.get("varden", [])
            pairs = [f"{c} {fmt_number(v, dec)}{' %' if d.get('procent') else ''}" for c, v in list(zip(cats, vals))[:12]]
            parts.append(f"{se.get('namn', '')}: " + ", ".join(pairs))
        unit = f" ({d['enhet']})" if d.get("enhet") else ""
        return f"{names[typ]}{unit}. " + "; ".join(parts)

    def l_tabell(self, s, b, nr):
        t = self.t
        self.standard_title(s, b)
        cols = b.get("kolumner", [])
        rows = b.get("rader", [])
        if not cols:
            self.warn.append(f"Bild {nr}: tabellen saknar kolumner.")
            return
        if len(rows) > 10:
            self.warn.append(f"Bild {nr}: {len(rows)} rader är mycket för en bild – visa ett urval eller lägg tabellen i bilaga.")
        top = 1.95
        bottom = H - (1.7 if b.get("slutsats") else 0.85)
        x, w = self.col(0, 12)
        rh = min(0.55, (bottom - top) / (len(rows) + 1))
        gf = s.shapes.add_table(len(rows) + 1, len(cols), Inches(x), Inches(top), Inches(w), Inches(rh * (len(rows) + 1)))
        gf.name = "Tabell"
        tbl = gf.table
        tbl.first_row = True
        tbl.horz_banding = False
        numeric = [all(re.fullmatch(r"[-−+]?[\d\s .,]+%?", str(r[j]).strip() or "0") for r in rows if j < len(r))
                   for j in range(len(cols))]
        size = 16 if len(rows) <= 6 else 14 if len(rows) <= 9 else 12
        lens = [max([len(str(c))] + [len(str(r[j])) for r in rows if j < len(r)]) for j, c in enumerate(cols)]
        weights = [max(6, min(40, n)) for n in lens]
        for j, wt in enumerate(weights):
            tbl.columns[j].width = Inches(w * wt / sum(weights))
        for j, c in enumerate(cols):
            self._cell(tbl.cell(0, j), c, t["accent"], t["on_accent"], size, True, "r" if numeric[j] and j else "l")
        for i, r in enumerate(rows, start=1):
            fill = t["panel"] if i % 2 == 0 else t["bg"]
            for j in range(len(cols)):
                v = r[j] if j < len(r) else ""
                self._cell(tbl.cell(i, j), v, fill, t["text"], size, j == 0 and b.get("fet_forsta_kolumn", False),
                           "r" if numeric[j] and j else "l")
        if b.get("slutsats"):
            self.text(s, x, min(top + rh * (len(rows) + 1) + 0.4, H - 1.6), w, 0.75, b["slutsats"], t["scale"]["h2"],
                      font=self.font_h, bold=True, anchor="m", name="Slutsats")
        self.footer(s, nr, b.get("kalla"))

    def _cell(self, cell, value, fill, color, size, bold, align):
        cell.fill.solid()
        cell.fill.fore_color.rgb = rgb(fill)
        cell.margin_left = cell.margin_right = Inches(0.1)
        cell.margin_top = cell.margin_bottom = Inches(0.04)
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf = cell.text_frame
        tf.text = ""
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.RIGHT if align == "r" else PP_ALIGN.LEFT
        r = p.add_run()
        r.text = str(value)
        r.font.size, r.font.bold, r.font.name = Pt(size), bold, self.font_b
        r.font.color.rgb = rgb(color)
        r._r.get_or_add_rPr().set("lang", "sv-SE")

    def icon(self, s, name, x, y, d, fill):
        """Ikon i en fylld cirkel. Returnerar formerna (för animation)."""
        circ = self.rect(s, x, y, d, d, fill, kind=MSO_SHAPE.OVAL)
        fg = readable_text(fill)
        parts = ICON_PARTS.get(name)
        if parts is None:
            self.warn.append(f"Okänd ikon '{name}'. Välj bland: {', '.join(ICON_PARTS)}.")
            parts = ICON_PARTS["check"]
        if isinstance(parts, str):
            self.text(s, x, y, d, d, parts, d * 34, color=fg, align="c", anchor="m", bold=True, font="Arial",
                      shape=circ, min_size=12)
            return [circ]
        shapes = [circ]
        pad = d * 0.22
        inner = d - 2 * pad
        for kind, px, py, pw, ph_, rot, col in parts:
            g = self.rect(s, x + pad + px * inner, y + pad + py * inner, pw * inner, ph_ * inner,
                          fg if col == "fg" else fill, kind=kind)
            if rot:
                g.rotation = rot
            if kind == MSO_SHAPE.DONUT:
                g.adjustments[0] = 0.16
            shapes.append(g)
        return shapes

    def l_kort(self, s, b, nr):
        t = self.t
        self.standard_title(s, b)
        cards = b.get("kort", [])[:4]
        n = max(1, len(cards))
        span = 12 // n
        top, bottom = 2.0, H - 0.9
        cw = self.col(0, span)[1] - 0.7
        from skillverket_design import wrap
        bsize = t["scale"]["body"] - 1
        lines = max((len(wrap(k.get("text", ""), cw * 72 * 0.94, bsize, self.font_b)) for k in cards), default=1)
        bottom = min(bottom, top + 2.6 + lines * bsize * 1.3 / 72 + 0.5)
        head_size = min(fit_font_size(k.get("rubrik", ""), cw * 72 * 0.9, 1.0 * 72 * 0.85, t["scale"]["h2"], 14,
                                      self.font_h, 1.25, True) for k in cards) if cards else 20
        grp = []
        for i, k in enumerate(cards):
            x, w = self.col(i * span, span)
            card = self.rect(s, x, top, w, bottom - top, t["panel"], name="kort")
            fill = t["accent"] if i % 2 == 0 or self.family != "mjuk" else t["accent2"]
            if contrast_ratio(readable_text(fill), fill) < 3:
                fill = t["accent"]
            ic = self.icon(s, k.get("ikon", "check"), x + 0.35, top + 0.35, 0.9, fill)
            head = self.text(s, x + 0.35, top + 1.45, w - 0.7, 1.0, k.get("rubrik", ""), head_size, bold=True,
                             font=self.font_h, name="Kortrubrik", min_size=14)
            body = self.text(s, x + 0.35, top + 2.6, w - 0.7, bottom - top - 2.85, k.get("text", ""),
                             t["scale"]["body"] - 1, color=t["muted"], name="Korttext", min_size=12)
            grp.append([(card, None)] + [(c, None) for c in ic] + [(head, None), (body, None)])
        self.footer(s, nr, b.get("kalla"))
        if b.get("animation", self.motion == "uttrycksfull"):
            self.add_anim(s, grp)

    def l_sammanfattning(self, s, b, nr):
        t = self.t
        self.standard_title(s, b)
        msgs = b.get("budskap", [])[:4]
        n = max(1, len(msgs))
        top, bottom = 2.0, H - 0.9
        rh = (bottom - top) / n
        grp = []
        for i, msg in enumerate(msgs):
            y = top + i * rh
            num = self.text(s, self.m, y, 1.1, rh - 0.15, str(i + 1), 44, color=self.accent_text(), font=self.font_h,
                            bold=True, anchor="m", min_size=20, name="Nummer")
            x, w = self.col(1, 11)
            txt = self.text(s, x + 0.2, y, w - 0.2, rh - 0.15, msg, t["scale"]["h2"] + 2, anchor="m",
                            font=self.font_h, bold=i == 0, name="Budskap", min_size=14)
            if i < n - 1:
                self.line(s, x + 0.2, y + rh - 0.07, W - self.m, y + rh - 0.07, mix(t["bg"], t["text"], 0.18), 0.75)
            grp.append([(num, None), (txt, None)])
        self.footer(s, nr, b.get("kalla"))
        if b.get("animation", self.motion == "uttrycksfull"):
            self.add_anim(s, grp)

    def l_beslut(self, s, b, nr):
        t = self.t
        self.standard_title(s, b)
        top = 1.95
        if b.get("ingress"):
            self.text(s, self.m, top, W - 2 * self.m, 0.7, b["ingress"], t["scale"]["body"] + 2, color=t["muted"],
                      name="Ingress")
            top += 0.85
        bottom = H - (1.45 if b.get("kontakt") else 0.85)
        x, w = self.col(0, 12)
        self.rect(s, x, top, w, bottom - top, t["panel"], name="kort")
        self.rect(s, x, top, 0.1, bottom - top, t["accent"])
        self.text(s, x + 0.45, top + 0.3, w - 0.9, bottom - top - 0.6, b.get("punkter", []), t["scale"]["body"] + 4,
                  numbered=True, name="Beslutspunkter", min_size=14, para_space=0.6)
        if b.get("kontakt"):
            self.text(s, x, H - 1.35, w, 0.5, b["kontakt"], 14, color=t["muted"], name="Kontakt")
        self.footer(s, nr, b.get("kalla"))

    # ------------------------------------------------------------ länkar och rörelse
    def _links(self):
        for shape, target in self.links:
            dest = self.agenda_slide if target == "__agenda__" else self.section_ids.get(target)
            if dest is None:
                if target != "__agenda__":
                    self.warn.append(f"Dagordningslänk: hittar ingen bild med id '{target}'.")
                continue
            shape.click_action.target_slide = dest

    def _motion(self):
        if self.motion == "ingen":
            return
        default_tr = self.spec.get("overgang") or ("tona" if self.motion == "subtil" else "skjut")
        for slide in self.prs.slides:
            b = getattr(slide, "_skillverket_spec", {})
            tr = b.get("overgang", default_tr)
            if b.get("layout") in {"avsnitt", "titel"} and self.motion == "uttrycksfull" and "overgang" not in b:
                tr = "tona"
            xml_parts = []
            if tr and tr != "ingen":
                if tr not in TRANSITIONS:
                    self.warn.append(f"Okänd övergång '{tr}' – använder 'tona'.")
                    tr = "tona"
                spd = "slow" if self.motion == "uttrycksfull" and tr == "tona" else "med"
                xml_parts.append(f'<p:transition xmlns:p="{NS_P}" spd="{spd}">{TRANSITIONS[tr]}</p:transition>')
            groups = self.anim.get(slide.slide_id, [])
            effect = b.get("animation") if isinstance(b.get("animation"), str) else "tona"
            if groups and effect != "ingen":
                xml_parts.append(self._timing_xml(groups, effect, auto=b.get("animation_start") == "auto"))
            root = slide._element
            anchor = root.find(qn("p:clrMapOvr"))
            if anchor is None:
                anchor = root.find(qn("p:cSld"))
            for old in root.findall(qn("p:transition")) + root.findall(qn("p:timing")):
                root.remove(old)
            for xml in reversed(xml_parts):
                el = etree.fromstring(xml)
                for n, ctn in enumerate(el.iter(qn("p:cTn")), start=1):  # id:n i dokumentordning
                    ctn.set("id", str(n))
                anchor.addnext(el)

    def _timing_xml(self, groups, effect, auto=False):
        """Bygger <p:timing>: intoning (presetID 10) eller framträdande (presetID 1).

        Klickläge: en grupp per klick. Autoläge: första gruppen startar med bilden och resten följer
        efter föregående (600 ms mellan grupperna)."""
        ids = iter(range(3, 100000))
        preset = "1" if effect == "visa" else "10"
        bld = {}
        group_pars = []
        for gi, group in enumerate(groups):
            effects = []
            for shape, para in group:
                spid = shape.shape_id
                tgt = f'<p:spTgt spid="{spid}"/>' if para is None else \
                    f'<p:spTgt spid="{spid}"><p:txEl><p:pRg st="{para}" end="{para}"/></p:txEl></p:spTgt>'
                if shape._element.tag == qn("p:graphicFrame"):
                    bld[spid] = f'<p:bldGraphic spid="{spid}" grpId="0"><p:bldAsOne/></p:bldGraphic>'
                elif shape._element.tag == qn("p:sp"):
                    has_text = shape.has_text_frame and shape.text_frame.text.strip()
                    attrs = ' build="p"' if para is not None else ("" if has_text else ' animBg="1"')
                    bld[spid] = f'<p:bldP spid="{spid}" grpId="0"{attrs}/>'
                cid, sid = next(ids), next(ids)
                if effects:
                    node = "withEffect"
                else:
                    node = "afterEffect" if auto else "clickEffect"
                inner = (f'<p:set><p:cBhvr><p:cTn id="{sid}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/>'
                         f'</p:stCondLst></p:cTn><p:tgtEl>{tgt}</p:tgtEl><p:attrNameLst><p:attrName>style.visibility'
                         f'</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set>')
                if preset == "10":
                    inner += (f'<p:animEffect transition="in" filter="fade"><p:cBhvr><p:cTn id="{next(ids)}" '
                              f'dur="500"/><p:tgtEl>{tgt}</p:tgtEl></p:cBhvr></p:animEffect>')
                effects.append(f'<p:par><p:cTn id="{cid}" presetID="{preset}" presetClass="entr" presetSubtype="0" '
                               f'fill="hold" grpId="0" nodeType="{node}"><p:stCondLst><p:cond delay="0"/></p:stCondLst>'
                               f'<p:childTnLst>{inner}</p:childTnLst></p:cTn></p:par>')
            delay = gi * 600 if auto else 0
            group_pars.append(f'<p:par><p:cTn id="{next(ids)}" fill="hold"><p:stCondLst><p:cond delay="{delay}"/>'
                              f'</p:stCondLst><p:childTnLst>{"".join(effects)}</p:childTnLst></p:cTn></p:par>')
        if auto:
            body = (f'<p:par><p:cTn id="{next(ids)}" fill="hold"><p:stCondLst><p:cond delay="indefinite"/>'
                    f'<p:cond evt="onBegin" delay="0"><p:tn val="2"/></p:cond></p:stCondLst>'
                    f'<p:childTnLst>{"".join(group_pars)}</p:childTnLst></p:cTn></p:par>')
        else:
            body = "".join(f'<p:par><p:cTn id="{next(ids)}" fill="hold"><p:stCondLst><p:cond delay="indefinite"/>'
                           f'</p:stCondLst><p:childTnLst>{gp}</p:childTnLst></p:cTn></p:par>' for gp in group_pars)
        return (f'<p:timing xmlns:p="{NS_P}"><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" '
                f'nodeType="tmRoot"><p:childTnLst><p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" '
                f'nodeType="mainSeq"><p:childTnLst>{body}</p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" '
                f'delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst><p:nextCondLst><p:cond evt="onNext" '
                f'delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq></p:childTnLst></p:cTn>'
                f'</p:par></p:tnLst><p:bldLst>{"".join(bld.values())}</p:bldLst></p:timing>')


def verify(path: Path) -> list[str]:
    """Öppnar filen igen och kontrollerar XML, geometri och teckenstorlekar."""
    problems = []
    prs = Presentation(str(path))
    sw, sh = prs.slide_width, prs.slide_height
    for i, slide in enumerate(prs.slides, start=1):
        etree.fromstring(etree.tostring(slide._element))  # välformad XML
        if slide.shapes.title is None or not slide.shapes.title.text_frame.text.strip():
            problems.append(f"Bild {i}: saknar rubrik.")
        boxes = []
        for shp in slide.shapes:
            if shp.left is None:
                continue
            if shp.left < 0 or shp.top < 0 or shp.left + shp.width > sw + 1 or shp.top + shp.height > sh + 1:
                problems.append(f"Bild {i}: '{shp.name}' går utanför bilden.")
            if shp.has_text_frame and shp.text_frame.text.strip():
                for p in shp.text_frame.paragraphs:
                    for r in p.runs:
                        if r.font.size is not None and r.font.size.pt < 12:
                            problems.append(f"Bild {i}: '{shp.name}' har text under 12 pt.")
                boxes.append(shp)
        for a_i in range(len(boxes)):
            for b_i in range(a_i + 1, len(boxes)):
                a, b = boxes[a_i], boxes[b_i]
                ox = min(a.left + a.width, b.left + b.width) - max(a.left, b.left)
                oy = min(a.top + a.height, b.top + b.height) - max(a.top, b.top)
                if ox > Inches(0.05) and oy > Inches(0.05):
                    problems.append(f"Bild {i}: textrutorna '{a.name}' och '{b.name}' överlappar.")
    return problems


def main(argv=None):
    ap = argparse.ArgumentParser(description="Bygger en redigerbar 16:9-presentation (.pptx) från en JSON-specifikation.",
                                 epilog="Exempel: python bygg_presentation.py spec.json --out presentation.pptx")
    ap.add_argument("spec", nargs="?", help="JSON-specifikation (se references/specifikation.md)")
    ap.add_argument("--out", help="utfil (.pptx)")
    ap.add_argument("--profil", help="grafisk profil i JSON (ersätter färger och typsnitt)")
    ap.add_argument("--uttryck", help="designuttryck (ersätter 'uttryck' i specifikationen)")
    ap.add_argument("--motion", choices=["ingen", "subtil", "uttrycksfull"], help="övergångar och animationer")
    ap.add_argument("--layouter", action="store_true", help="lista layouter och fält och avsluta")
    a = ap.parse_args(argv)
    if a.layouter:
        for k, v in LAYOUTS.items():
            print(f"{k:15} {v}")
        print("\nIkoner: " + ", ".join(ICONS))
        print("Diagramtyper: " + ", ".join(CHART_TYPES))
        print("Övergångar: " + ", ".join(TRANSITIONS) + ", ingen")
        return 0
    if not a.spec or not a.out:
        ap.error("ange specifikation och --out")
    spec_path = Path(a.spec)
    try:
        spec = json.loads(spec_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        sys.exit(f"Fel: kan inte läsa specifikationen: {e}")
    if a.uttryck:
        spec["uttryck"] = a.uttryck
    profil = None
    prof_ref = a.profil or spec.get("profil")
    if isinstance(prof_ref, dict):
        profil = prof_ref
    elif prof_ref:
        pp = Path(prof_ref) if a.profil else (spec_path.parent / prof_ref)
        try:
            profil = load_profile(pp)
        except (OSError, json.JSONDecodeError) as e:
            sys.exit(f"Fel: kan inte läsa den grafiska profilen {pp}: {e}")
    try:
        bygge = Bygge(spec, spec_path.parent, profil, a.motion)
    except ValueError as e:
        sys.exit(f"Fel: {e}")
    bygge.build()
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    bygge.prs.save(str(out))
    problems = verify(out)
    n = len(bygge.prs.slides)
    animated = sum(1 for v in bygge.anim.values() if v) if bygge.motion != "ingen" else 0
    print(f"Klart: {out} – {n} bilder, uttryck '{bygge.expr}', rörelse '{bygge.motion}'"
          f"{f', animationer på {animated} bilder' if animated else ''}.")
    print("Kontrollerat: filen öppnas med python-pptx, XML är välformad.")
    for w in dict.fromkeys(bygge.warn):
        print(f"Varning: {w}")
    for p in problems:
        print(f"Kontroll: {p}")
    if not problems:
        print("Geometri: inga former utanför bilden, inga överlappande textrutor, ingen text under 12 pt.")
    print("Granska bilderna visuellt i PowerPoint innan presentationen används (typsnitt kan ersättas).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
