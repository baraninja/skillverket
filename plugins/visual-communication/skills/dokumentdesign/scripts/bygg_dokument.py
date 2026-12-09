#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Bygg ett professionellt och tillgängligt Word-dokument (.docx) från en JSON- eller Markdown-specifikation.

Del av Skillverkets skill dokumentdesign. Licens Apache-2.0.

Dokumentet får riktig Word-struktur: inbyggda rubrikformat (Rubrik 1–3) med automatisk numrering,
innehållsförteckning som fält (uppdateras när dokumentet öppnas), omslag, sidhuvud och sidfot med
sidnummer, figur- och tabellrubriker med SEQ-fält, tabeller med upprepad rubrikrad och egen tabellformatmall,
faktarutor, framhävda citat, nyckeltal, beslutsruta, bilder och diagram med alternativtext, noter som slutnoter,
dokumentegenskaper och svenska (sv-SE) som språk.

Exempel:
  python bygg_dokument.py spec.json --ut rapport.docx
  python bygg_dokument.py utkast.md --ut rapport.docx --uttryck redaktionellt --profil profil.json
  python bygg_dokument.py --exempel > spec.json      # skriv en exempelspecifikation

Kräver python-docx (och matplotlib för blocktypen diagram). Inga nätverksanrop. Skriver bara utfilen.
"""
from __future__ import annotations

import argparse
import copy
import io
import json
import re
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from skillverket_design import contrast_ratio, fmt_number, readable_text, theme  # noqa: E402

try:
    from docx import Document
    from docx.enum.section import WD_SECTION
    from docx.enum.style import WD_STYLE_TYPE
    from docx.enum.table import WD_TABLE_ALIGNMENT
    from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_TAB_ALIGNMENT
    from docx.opc.constants import RELATIONSHIP_TYPE as RT
    from docx.oxml import OxmlElement, parse_xml
    from docx.oxml.ns import nsdecls, qn
    from docx.shared import Cm, Emu, Mm, Pt, RGBColor
except ImportError:  # pragma: no cover
    sys.exit("FEL: python-docx saknas. Installera det eller kör i en miljö där det finns.")

# Typskalor för dokument (punkter) per designuttryck. Uttryck som saknas här använder institutionell.
DOC_SCALE = {
    "institutionell": {"title": 28, "h1": 18, "h2": 14, "h3": 12, "body": 11, "small": 9, "line": 1.2, "after": 6, "margin_mm": 25},
    "redaktionell": {"title": 36, "h1": 22, "h2": 15, "h3": 12, "body": 10.5, "small": 8.5, "line": 1.3, "after": 6, "margin_mm": 22},
    "vetenskaplig": {"title": 24, "h1": 16, "h2": 13, "h3": 11.5, "body": 10.5, "small": 8.5, "line": 1.15, "after": 6, "margin_mm": 25},
    "pedagogisk": {"title": 30, "h1": 20, "h2": 15, "h3": 12.5, "body": 11.5, "small": 9.5, "line": 1.35, "after": 8, "margin_mm": 25},
    "minimalistisk": {"title": 32, "h1": 18, "h2": 13, "h3": 11, "body": 10.5, "small": 8.5, "line": 1.3, "after": 8, "margin_mm": 28},
    "datadriven": {"title": 26, "h1": 17, "h2": 13, "h3": 11.5, "body": 10.5, "small": 8.5, "line": 1.2, "after": 6, "margin_mm": 22},
}
ALIASES = {"institutionellt": "institutionell", "redaktionellt": "redaktionell", "vetenskapligt": "vetenskaplig",
           "pedagogiskt": "pedagogisk", "minimalistiskt": "minimalistisk", "datadrivet": "datadriven"}

PPR_ORDER = ["pStyle", "keepNext", "keepLines", "pageBreakBefore", "framePr", "widowControl", "numPr",
             "suppressLineNumbers", "pBdr", "shd", "tabs", "suppressAutoHyphens", "kinsoku", "wordWrap",
             "overflowPunct", "topLinePunct", "autoSpaceDE", "autoSpaceDN", "bidi", "adjustRightInd", "snapToGrid",
             "spacing", "ind", "contextualSpacing", "mirrorIndents", "suppressOverlap", "jc", "textDirection",
             "textAlignment", "textboxTightWrap", "outlineLvl", "divId", "cnfStyle", "rPr", "sectPr", "pPrChange"]
TBLPR_ORDER = ["tblStyle", "tblpPr", "tblOverlap", "bidiVisual", "tblStyleRowBandSize", "tblStyleColBandSize", "tblW",
               "jc", "tblCellSpacing", "tblInd", "tblBorders", "shd", "tblLayout", "tblCellMar", "tblLook",
               "tblCaption", "tblDescription"]
SETTINGS_AFTER_UPDATEFIELDS = ["hdrShapeDefaults", "footnotePr", "endnotePr", "compat", "docVars", "rsids", "mathPr",
                               "attachedSchema", "themeFontLang", "clrSchemeMapping", "doNotIncludeSubdocsInStats",
                               "doNotAutoCompressPictures", "forceUpgrade", "captions", "readModeInkLockDown",
                               "smartTagType", "schemaLibrary", "shapeDefaults", "doNotEmbedSmartTags",
                               "decimalSymbol", "listSeparator"]

EXAMPLE = {
    "meta": {"title": "Utökad hemtjänst i Exempelkommun", "subtitle": "Beslutsunderlag inför socialnämndens sammanträde",
             "document_type": "Beslutsunderlag", "organisation": "Exempelkommun, socialförvaltningen",
             "author": "Socialförvaltningen", "date": "2026-12-08", "reference": "SN 2026/123",
             "keywords": ["hemtjänst", "beslutsunderlag"], "fictional": True},
    "design": {"expression": "institutionell", "cover": True, "toc": True, "numbered_headings": True},
    "blocks": [
        {"type": "heading", "level": 1, "text": "Sammanfattning"},
        {"type": "paragraph", "text": "Förvaltningen föreslår att **hemtjänsten utökas** med kvällsinsatser."},
        {"type": "faktaruta", "title": "Om underlaget", "items": ["Fiktiva siffror", "Demonstrationsexempel"]},
    ],
}


# ------------------------------------------------------------------ XML-hjälp

def insert_ordered(parent, child, order: list[str]):
    """Lägger in child i parent på den plats schemat kräver (elementordning är viktig för Word)."""
    tag = child.tag.split("}")[1]
    existing = parent.find(qn(f"w:{tag}"))
    if existing is not None:
        parent.replace(existing, child)
        return child
    idx = order.index(tag) if tag in order else len(order)
    for i, el in enumerate(parent):
        t = el.tag.split("}")[1] if "}" in el.tag else el.tag
        if t in order and order.index(t) > idx:
            parent.insert(i, child)
            return child
    parent.append(child)
    return child


def el(tag: str, **attrs):
    e = OxmlElement(tag)
    for k, v in attrs.items():
        e.set(qn(f"w:{k}"), str(v))
    return e


def hexval(h: str) -> str:
    return h.lstrip("#").upper()


def border(side: str, val="single", sz=4, space=0, color="auto"):
    return el(f"w:{side}", val=val, sz=sz, space=space, color=color)


def set_ppr_box(style_or_par_el, fill: str | None, borders: dict):
    """Kantlinjer och tonad bakgrund på ett styckeformat (pBdr + shd)."""
    ppr = style_or_par_el.get_or_add_pPr()
    if borders:
        bdr = el("w:pBdr")
        for side in ("top", "left", "bottom", "right"):
            if side in borders:
                bdr.append(border(side, **borders[side]))
        insert_ordered(ppr, bdr, PPR_ORDER)
    if fill:
        insert_ordered(ppr, el("w:shd", val="clear", color="auto", fill=hexval(fill)), PPR_ORDER)


def set_font(style, name=None, size=None, color=None, bold=None, italic=None, caps=None):
    f = style.font
    if name:
        rpr = style.element.get_or_add_rPr()
        rf = rpr.find(qn("w:rFonts"))
        if rf is None:
            rf = el("w:rFonts")
            rpr.insert(0, rf)
        for a in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
            if qn(a) in rf.attrib:
                del rf.attrib[qn(a)]
        for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
            rf.set(qn(a), name)
    if size:
        f.size = Pt(size)
    if color:
        f.color.rgb = RGBColor.from_string(hexval(color))
        col = style.element.get_or_add_rPr().find(qn("w:color"))
        for a in ("w:themeColor", "w:themeShade", "w:themeTint"):
            if col is not None and qn(a) in col.attrib:
                del col.attrib[qn(a)]
    if bold is not None:
        f.bold = bold
    if italic is not None:
        f.italic = italic
    if caps is not None:
        f.small_caps = caps


def add_field(paragraph, instr: str, placeholder: str = "", style_run=None):
    """Infogar ett Word-fält (t.ex. PAGE, NUMPAGES, SEQ Figur, TOC) med cachat visningsvärde."""
    def run_with(child):
        r = paragraph.add_run()
        if style_run:
            style_run(r)
        r._r.append(child)
        return r
    run_with(el("w:fldChar", fldCharType="begin"))
    it = el("w:instrText")
    it.set(qn("xml:space"), "preserve")
    it.text = f" {instr} "
    run_with(it)
    run_with(el("w:fldChar", fldCharType="separate"))
    r = paragraph.add_run(placeholder)
    if style_run:
        style_run(r)
    run_with(el("w:fldChar", fldCharType="end"))
    return r


# ------------------------------------------------------------------ formatmallar

class Builder:
    def __init__(self, spec: dict, base_dir: Path, expression: str | None, profile: dict | None,
                 template: str | None = None):
        self.spec = spec
        self.base = base_dir
        self.meta = spec.get("meta", {})
        self.design = spec.get("design", {})
        expr = (expression or self.design.get("expression") or "institutionell").lower()
        expr = ALIASES.get(expr, expr)
        self.expr = expr
        self.t = theme(expr, profile)
        self.profile = profile or {}
        sc = dict(DOC_SCALE.get(expr, DOC_SCALE["institutionell"]))
        sc.update(((self.profile.get("type_scale") or {}).get("document")) or {})
        self.sc = sc
        self.template = template
        self.doc = open_template(template) if template else Document()
        self.warnings: list[str] = []
        self.fig_no = 0
        self.tab_no = 0
        self.notes: dict[str, str] = {str(k): v for k, v in (spec.get("notes") or {}).items()}
        self.note_order: list[str] = []
        self.bookmark_id = 100
        self.heading_seen = 0
        self.colors = {
            "text": self.t["text"], "muted": self.t["muted"], "accent": self.t["accent"], "accent2": self.t["accent2"],
            "panel": self.t["panel"], "bg": self.t["bg"],
            "heading": self.t["text"] if expr == "vetenskaplig" and not profile else self.t["accent"],
        }
        if contrast_ratio(self.colors["heading"], self.colors["bg"]) < 4.5:
            self.warnings.append("Rubrikfärgen har kontrast under 4,5:1 mot bakgrunden – textfärgen används i stället.")
            self.colors["heading"] = self.colors["text"]
        if contrast_ratio(self.colors["muted"], self.colors["bg"]) < 4.5:
            self.colors["muted"] = self.colors["text"]

    # ---------- stilar
    def setup_styles(self):
        d, t, sc, c = self.doc, self.t, self.sc, self.colors
        st = d.styles
        hf, bf = t["font_heading"], t["font_body"]
        # Språk och standardvärden
        rpr = st.element.find(qn("w:docDefaults")).find(qn("w:rPrDefault")).find(qn("w:rPr"))
        lang = rpr.find(qn("w:lang"))
        if lang is None:
            lang = el("w:lang")
            rpr.append(lang)
        lang.set(qn("w:val"), "sv-SE")
        lang.set(qn("w:eastAsia"), "sv-SE")
        if self.profile and not self.template:
            apply_profile_theme(d, self.profile, self.t)
        if self.template:
            self.warnings.append("Organisationsmallens egna formatmallar för brödtext och rubriker behålls; "
                                 "bara saknade formatmallar (faktaruta, källa, tabeller m.fl.) läggs till.")
        else:
            self._builtin_styles()

        def ps(name, base="Normal"):
            try:
                return st[name]
            except KeyError:
                s = st.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
                s.base_style = st[base]
                s.quick_style = True
                return s

        def cs(name):
            try:
                return st[name]
            except KeyError:
                return st.add_style(name, WD_STYLE_TYPE.CHARACTER)

        src = ps("Källa")
        set_font(src, bf, sc["small"], c["muted"])
        src.paragraph_format.space_after = Pt(12)
        src.paragraph_format.space_before = Pt(2)

        box_border = {"left": {"val": "single", "sz": 24, "space": 10, "color": hexval(t["accent"])},
                      "top": {"val": "single", "sz": 4, "space": 6, "color": hexval(c["panel"])},
                      "bottom": {"val": "single", "sz": 4, "space": 6, "color": hexval(c["panel"])},
                      "right": {"val": "single", "sz": 4, "space": 10, "color": hexval(c["panel"])}}
        fr = ps("Faktaruta")
        set_font(fr, bf, sc["body"] - 0.5, c["text"])
        set_ppr_box(fr.element, c["panel"], box_border)
        # Alla stycken i en ruta måste ha samma vänster- och högerindrag, annars ritar Word separata rutor.
        fr.paragraph_format.left_indent = Mm(10)
        fr.paragraph_format.first_line_indent = Mm(-6)
        fr.paragraph_format.right_indent = Mm(4)
        fr.paragraph_format.space_after = Pt(0)
        fr.paragraph_format.space_before = Pt(0)
        fr.paragraph_format.line_spacing = sc["line"]
        frr = ps("Faktaruta rubrik", "Faktaruta")
        set_font(frr, hf, sc["h3"], c["heading"], bold=True)
        frr.paragraph_format.keep_with_next = True
        frr.paragraph_format.space_after = Pt(4)
        frr.paragraph_format.space_before = Pt(12)
        frp = ps("Faktaruta punkt", "Faktaruta")
        bullet_num = self._style_num_id("List Bullet")
        if bullet_num is not None:
            ppr = frp.element.get_or_add_pPr()
            numpr = el("w:numPr")
            numpr.append(el("w:ilvl", val=0))
            numpr.append(el("w:numId", val=bullet_num))
            insert_ordered(ppr, numpr, PPR_ORDER)
        frp.paragraph_format.left_indent = Mm(10)
        frp.paragraph_format.first_line_indent = Mm(-5)

        bes = ps("Beslutsruta")
        set_font(bes, bf, sc["body"], c["text"])
        set_ppr_box(bes.element, c["bg"], {s: {"val": "single", "sz": 12, "space": 8, "color": hexval(t["accent"])}
                                           for s in ("top", "left", "bottom", "right")})
        bes.paragraph_format.left_indent = Mm(10)
        bes.paragraph_format.first_line_indent = Mm(-7)
        bes.paragraph_format.right_indent = Mm(3)
        bes.paragraph_format.space_after = Pt(0)
        besr = ps("Beslutsruta rubrik", "Beslutsruta")
        set_font(besr, hf, sc["h3"], c["heading"], bold=True)
        besr.paragraph_format.keep_with_next = True

        q = ps("Framhävt citat")
        set_font(q, hf, sc["h2"] + 1, c["heading"], italic=True)
        set_ppr_box(q.element, None, {"left": {"val": "single", "sz": 36, "space": 14, "color": hexval(t["accent2"])}})
        q.paragraph_format.left_indent = Mm(8)
        q.paragraph_format.right_indent = Mm(10)
        q.paragraph_format.space_before = Pt(12)
        q.paragraph_format.space_after = Pt(2)
        q.paragraph_format.line_spacing = 1.2
        q.paragraph_format.keep_with_next = True
        qs = ps("Citat källa")
        set_font(qs, bf, sc["small"], c["muted"])
        qs.paragraph_format.left_indent = Mm(13)
        qs.paragraph_format.space_after = Pt(14)

        kv = ps("Nyckeltal värde")
        set_font(kv, hf, sc["title"] - 2, c["heading"], bold=True)
        kv.paragraph_format.space_after = Pt(0)
        kv.paragraph_format.line_spacing = 1.0
        kl = ps("Nyckeltal etikett")
        set_font(kl, bf, sc["small"] + 0.5, c["text"])
        kl.paragraph_format.space_after = Pt(2)

        dt = ps("Dokumenttyp")
        set_font(dt, bf, sc["small"] + 1, c["heading"], bold=True, caps=True)
        set_ppr_box(dt.element, None, {"top": {"val": "single", "sz": 48, "space": 12, "color": hexval(t["accent"])}})
        dt.paragraph_format.space_before = Pt(110)
        dt.paragraph_format.space_after = Pt(18)
        om = ps("Omslag uppgift")
        set_font(om, bf, sc["small"] + 1, c["text"])
        om.paragraph_format.space_after = Pt(2)
        tt = ps("Tabelltext")
        set_font(tt, bf, sc["body"] - 1.5, c["text"])
        tt.paragraph_format.space_after = Pt(0)
        tt.paragraph_format.space_before = Pt(0)
        tt.paragraph_format.line_spacing = 1.05
        tn = ps("Tabelltal", "Tabelltext")
        tn.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        th = ps("Tabellrubrik", "Tabelltext")
        set_font(th, bf, None, c["text"], bold=True)
        thn = ps("Tabellrubrik tal", "Tabellrubrik")
        thn.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        fg = ps("Figur")
        fg.paragraph_format.keep_with_next = True
        fg.paragraph_format.space_before = Pt(6)
        fg.paragraph_format.space_after = Pt(0)
        ih = ps("Innehåll rubrik")
        set_font(ih, hf, sc["h1"], c["heading"], bold=True)
        ih.paragraph_format.space_after = Pt(12)
        nt = ps("Notlista")
        set_font(nt, bf, sc["small"], c["text"])
        nt.paragraph_format.space_after = Pt(3)
        nr = cs("Notreferens")
        nr.font.superscript = True
        nr.font.color.rgb = RGBColor.from_string(hexval(c["heading"]))
        lk = cs("Länk")
        lk.font.underline = True
        lk.font.color.rgb = RGBColor.from_string(hexval(c["heading"]))
        self._table_styles()
        if self.design.get("numbered_headings", True):
            self._heading_numbering()

    def _builtin_styles(self):
        """Typsnitt, storlekar och färger för Words inbyggda formatmallar enligt designuttryck/profil."""
        d, t, sc, c = self.doc, self.t, self.sc, self.colors
        st = d.styles
        hf, bf = t["font_heading"], t["font_body"]
        rpr = st.element.find(qn("w:docDefaults")).find(qn("w:rPrDefault")).find(qn("w:rPr"))
        rf = rpr.find(qn("w:rFonts"))
        if rf is not None:
            for a in list(rf.attrib):
                del rf.attrib[a]
            for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
                rf.set(qn(a), bf)
        normal = st["Normal"]
        set_font(normal, bf, sc["body"], c["text"])
        pf = normal.paragraph_format
        pf.space_after = Pt(sc["after"])
        pf.space_before = Pt(0)
        pf.line_spacing = sc["line"]
        pf.widow_control = True

        set_font(st["Title"], hf, sc["title"], c["heading"], bold=True)
        tp = st["Title"].element.get_or_add_pPr()
        old = tp.find(qn("w:pBdr"))
        if old is not None:
            tp.remove(old)
        st["Title"].paragraph_format.space_after = Pt(10)
        st["Title"].paragraph_format.line_spacing = 1.05
        set_font(st["Subtitle"], bf, sc["h2"], c["muted"], italic=False)
        st["Subtitle"].paragraph_format.space_after = Pt(24)
        for lvl, key in [(1, "h1"), (2, "h2"), (3, "h3")]:
            h = st[f"Heading {lvl}"]
            set_font(h, hf, sc[key], c["heading"] if lvl < 3 else c["text"], bold=True, italic=False)
            hp = h.paragraph_format
            hp.space_before = Pt({1: 24, 2: 16, 3: 12}[lvl])
            hp.space_after = Pt({1: 8, 2: 6, 3: 4}[lvl])
            hp.keep_with_next = True
            hp.line_spacing = 1.1
            if lvl == 1:
                hp.page_break_before = bool(self.design.get("h1_new_page", False))
                if self.expr == "redaktionell":
                    set_ppr_box(h.element, None, {"top": {"val": "single", "sz": 12, "space": 8, "color": hexval(t["accent"])}})
            try:
                set_font(st[f"Heading {lvl} Char"], hf, sc[key], c["heading"] if lvl < 3 else c["text"], bold=True)
            except KeyError:
                pass
        for name in ("Title Char", "Subtitle Char"):
            try:
                set_font(st[name], hf if name.startswith("Title") else bf, None,
                         c["heading"] if name.startswith("Title") else c["muted"])
            except KeyError:
                pass
        set_font(st["Caption"], bf, sc["small"] + 0.5, c["text"], bold=True, italic=False)
        st["Caption"].paragraph_format.space_before = Pt(4)
        st["Caption"].paragraph_format.space_after = Pt(4)
        for name in ("Header", "Footer"):
            set_font(st[name], bf, sc["small"], c["muted"])
        for name in ("List Bullet", "List Number"):
            set_font(st[name], bf, sc["body"], c["text"])
            st[name].paragraph_format.space_after = Pt(3)


    def _style_num_id(self, style_name):
        try:
            ppr = self.doc.styles[style_name].element.pPr
        except KeyError:
            return None
        if ppr is None or ppr.numPr is None or ppr.numPr.numId is None:
            return None
        return ppr.numPr.numId.val

    def _table_styles(self):
        c, t = self.colors, self.t
        head_fill = hexval(c["panel"])
        line = hexval(c["text"])
        grid = "D9D9D9"
        band = hexval(c["panel"] if self.profile else _tint(c["panel"], 0.5))
        xml = f"""<w:style {nsdecls('w')} w:type="table" w:customStyle="1" w:styleId="SkillverketTabell">
  <w:name w:val="Skillverket Tabell"/><w:basedOn w:val="TableNormal"/><w:uiPriority w:val="40"/><w:qFormat/>
  <w:pPr><w:spacing w:before="0" w:after="0" w:line="240" w:lineRule="auto"/></w:pPr>
  <w:tblPr><w:tblStyleRowBandSize w:val="1"/>
    <w:tblBorders><w:top w:val="single" w:sz="8" w:space="0" w:color="{line}"/><w:bottom w:val="single" w:sz="8" w:space="0" w:color="{line}"/>
    <w:insideH w:val="single" w:sz="4" w:space="0" w:color="{grid}"/></w:tblBorders>
    <w:tblCellMar><w:top w:w="57" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="57" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tblCellMar>
  </w:tblPr>
  <w:tblStylePr w:type="firstRow"><w:rPr><w:b/></w:rPr><w:tblPr/>
    <w:tcPr><w:tcBorders><w:bottom w:val="single" w:sz="12" w:space="0" w:color="{line}"/></w:tcBorders><w:shd w:val="clear" w:color="auto" w:fill="{head_fill}"/><w:vAlign w:val="bottom"/></w:tcPr></w:tblStylePr>
  <w:tblStylePr w:type="lastRow"><w:rPr><w:b/></w:rPr><w:tblPr/><w:tcPr><w:tcBorders><w:top w:val="single" w:sz="8" w:space="0" w:color="{line}"/></w:tcBorders></w:tcPr></w:tblStylePr>
  <w:tblStylePr w:type="band2Horz"><w:tblPr/><w:tcPr><w:shd w:val="clear" w:color="auto" w:fill="{band}"/></w:tcPr></w:tblStylePr>
</w:style>"""
        layout = f"""<w:style {nsdecls('w')} w:type="table" w:customStyle="1" w:styleId="SkillverketLayout">
  <w:name w:val="Skillverket Layout utan linjer"/><w:basedOn w:val="TableNormal"/><w:uiPriority w:val="41"/>
  <w:tblPr><w:tblBorders><w:top w:val="nil"/><w:left w:val="nil"/><w:bottom w:val="nil"/><w:right w:val="nil"/><w:insideH w:val="nil"/><w:insideV w:val="nil"/></w:tblBorders>
  <w:tblCellMar><w:top w:w="0" w:type="dxa"/><w:left w:w="0" w:type="dxa"/><w:bottom w:w="0" w:type="dxa"/><w:right w:w="170" w:type="dxa"/></w:tblCellMar></w:tblPr>
</w:style>"""
        self.doc.styles.element.append(parse_xml(xml))
        self.doc.styles.element.append(parse_xml(layout))

    def _heading_numbering(self):
        numbering = self.doc.part.numbering_part.element
        aid, nid = 90, 90
        lv = []
        for i, txt in enumerate(["%1", "%1.%2", "%1.%2.%3"]):
            ind = [0, 0, 0][i]
            lv.append(f'<w:lvl w:ilvl="{i}"><w:start w:val="1"/><w:numFmt w:val="decimal"/>'
                      f'<w:pStyle w:val="Heading{i + 1}"/><w:suff w:val="tab"/><w:lvlText w:val="{txt}"/><w:lvlJc w:val="left"/>'
                      f'<w:pPr><w:tabs><w:tab w:val="num" w:pos="{ind + 680}"/></w:tabs><w:ind w:left="{ind + 680}" w:hanging="680"/></w:pPr></w:lvl>')
        absn = parse_xml(f'<w:abstractNum {nsdecls("w")} w:abstractNumId="{aid}"><w:multiLevelType w:val="multilevel"/>'
                         + "".join(lv) + "</w:abstractNum>")
        first_num = numbering.find(qn("w:num"))
        if first_num is not None:
            first_num.addprevious(absn)
        else:
            numbering.append(absn)
        numbering.append(parse_xml(f'<w:num {nsdecls("w")} w:numId="{nid}"><w:abstractNumId w:val="{aid}"/></w:num>'))
        for i in range(3):
            ppr = self.doc.styles[f"Heading {i + 1}"].element.get_or_add_pPr()
            numpr = el("w:numPr")
            numpr.append(el("w:ilvl", val=i))
            numpr.append(el("w:numId", val=nid))
            insert_ordered(ppr, numpr, PPR_ORDER)

    # ---------- sida, sidhuvud, sidfot, egenskaper
    def setup_page(self):
        sec = self.doc.sections[0]
        if not self.template:
            sec.page_width, sec.page_height = Mm(210), Mm(297)
            m = Mm(self.design.get("margin_mm", self.sc["margin_mm"]))
            sec.left_margin = sec.right_margin = m
            sec.top_margin = Mm(25)
            sec.bottom_margin = Mm(22)
            sec.header_distance = Mm(11)
            sec.footer_distance = Mm(10)
        elif any(p.text.strip() for p in sec.header.paragraphs + sec.footer.paragraphs):
            self.text_width = sec.page_width - sec.left_margin - sec.right_margin
            self.warnings.append("Mallens sidhuvud och sidfot behålls oförändrade.")
            return
        cover = self.design.get("cover", True)
        sec.different_first_page_header_footer = bool(cover)
        text_w = sec.page_width - sec.left_margin - sec.right_margin
        meta = self.meta
        left = " · ".join(x for x in [meta.get("organisation"), meta.get("document_type")] if x)
        right = meta.get("reference") or meta.get("date") or ""
        hp = sec.header.paragraphs[0]
        hp.style = self.doc.styles["Header"]
        hp.paragraph_format.tab_stops.clear_all()
        hp.paragraph_format.tab_stops.add_tab_stop(text_w, WD_TAB_ALIGNMENT.RIGHT)
        hp.add_run(left)
        if right:
            hp.add_run("\t" + (f"Dnr {right}" if meta.get("reference") else right))
        fp = sec.footer.paragraphs[0]
        fp.style = self.doc.styles["Footer"]
        fp.paragraph_format.tab_stops.add_tab_stop(text_w, WD_TAB_ALIGNMENT.RIGHT)
        fp.add_run(meta.get("title", ""))
        fp.add_run("\tSida ")
        add_field(fp, "PAGE", "1")
        fp.add_run(" av ")
        add_field(fp, "NUMPAGES", "1")
        self.text_width = text_w

    def set_properties(self):
        cp = self.doc.core_properties
        m = self.meta
        cp.title = m.get("title", "")
        cp.subject = m.get("subtitle", "")
        cp.author = m.get("author") or m.get("organisation") or ""
        cp.last_modified_by = m.get("organisation") or cp.author
        cp.category = m.get("document_type", "")
        kw = m.get("keywords") or []
        cp.keywords = ", ".join(kw) if isinstance(kw, list) else str(kw)
        cp.language = "sv-SE"
        cp.comments = ("FIKTIVT EXEMPEL. " if m.get("fictional") else "") + \
            "Skapat med Skillverkets dokumentdesign (bygg_dokument.py). Granska innehållet före spridning."
        cp.revision = 1
        if not cp.title:
            self.warnings.append("Dokumenttitel saknas (meta.title) – skärmläsare och sökfunktioner visar filnamnet.")
        # Uppdatera fält (innehållsförteckning, sidantal) när dokumentet öppnas, och svenska som temaspråk.
        settings = self.doc.settings.element
        uf = el("w:updateFields", val="true")
        anchor = None
        for tag in SETTINGS_AFTER_UPDATEFIELDS:
            anchor = settings.find(qn(f"w:{tag}"))
            if anchor is not None:
                break
        if anchor is not None:
            anchor.addprevious(uf)
        else:
            settings.append(uf)
        tfl = settings.find(qn("w:themeFontLang"))
        if tfl is not None:
            tfl.set(qn("w:val"), "sv-SE")

    # ---------- inline-text
    def add_inline(self, paragraph, text: str):
        """Stöd för **fet**, *kursiv*, [länktext](https://…) och notmarkering [^1]."""
        pattern = re.compile(r"(\*\*[^*]+\*\*|\*[^*]+\*|\[\^[^\]]+\]|\[[^\]]+\]\([^)]+\))")
        for part in pattern.split(str(text)):
            if not part:
                continue
            if part.startswith("**") and part.endswith("**"):
                paragraph.add_run(part[2:-2]).bold = True
            elif part.startswith("[^"):
                self._note_ref(paragraph, part[2:-1])
            elif part.startswith("[") and "](" in part:
                label, url = part[1:].split("](", 1)
                self._hyperlink(paragraph, label, url[:-1])
            elif part.startswith("*") and part.endswith("*") and len(part) > 2:
                paragraph.add_run(part[1:-1]).italic = True
            else:
                paragraph.add_run(part)

    def _hyperlink(self, paragraph, label, url=None, anchor=None):
        h = el("w:hyperlink")
        if anchor:
            h.set(qn("w:anchor"), anchor)
        else:
            rid = paragraph.part.relate_to(url, RT.HYPERLINK, is_external=True)
            h.set(qn("r:id"), rid)
        r = el("w:r")
        rpr = el("w:rPr")
        rpr.append(el("w:rStyle", val=self.doc.styles["Notreferens" if anchor else "Länk"].style_id))
        r.append(rpr)
        tx = el("w:t")
        tx.text = label
        tx.set(qn("xml:space"), "preserve")
        r.append(tx)
        h.append(r)
        paragraph._p.append(h)

    def _note_ref(self, paragraph, key):
        if key not in self.notes:
            self.warnings.append(f"Noten [^{key}] används i texten men saknas i notes – markeringen visas som text.")
            paragraph.add_run(f"[{key}]")
            return
        if key not in self.note_order:
            self.note_order.append(key)
        n = self.note_order.index(key) + 1
        self._hyperlink(paragraph, str(n), anchor=f"not_{n}")

    # ---------- block
    def block(self, b: dict):
        typ = b.get("type")
        fn = getattr(self, f"b_{typ}", None)
        if fn is None:
            self.warnings.append(f"Okänd blocktyp '{typ}' hoppades över.")
            return
        fn(b)

    def b_heading(self, b):
        lvl = int(b.get("level", 1))
        if lvl > 3:
            self.warnings.append(f"Rubriknivå {lvl} stöds inte – nivå 3 används.")
            lvl = 3
        if lvl > self.heading_seen + 1:
            self.warnings.append(f"Rubriken '{b.get('text')}' hoppar från nivå {self.heading_seen} till {lvl}.")
        self.heading_seen = lvl
        self.doc.add_paragraph(b.get("text", ""), style=f"Heading {lvl}")

    def b_paragraph(self, b):
        p = self.doc.add_paragraph(style=b.get("style") or "Normal")
        self.add_inline(p, b.get("text", ""))
        if len(str(b.get("text", "")).split()) > 160:
            self.warnings.append("Ett stycke har över 160 ord – dela upp det för läsbarheten.")

    def b_list(self, b):
        style = "List Number" if b.get("ordered") else "List Bullet"
        for item in b.get("items", []):
            p = self.doc.add_paragraph(style=style)
            self.add_inline(p, item)

    def b_faktaruta(self, b):
        if b.get("title"):
            self.doc.add_paragraph(b["title"], style="Faktaruta rubrik")
        texts = b.get("text")
        paras = [texts] if isinstance(texts, str) else (texts or [])
        for t in paras:
            p = self.doc.add_paragraph(style="Faktaruta")
            self.add_inline(p, t)
        for item in b.get("items", []):
            p = self.doc.add_paragraph(style="Faktaruta punkt")
            self.add_inline(p, item)
        self._spacer_after_box()

    def _spacer_after_box(self):
        # Avstånd efter rutan som styckeformatering på nästa stycke i stället för tomma stycken.
        self._pending_space = True

    def b_beslutsruta(self, b):
        self.doc.add_paragraph(b.get("title", "Förslag till beslut"), style="Beslutsruta rubrik")
        if b.get("intro"):
            self.doc.add_paragraph(b["intro"], style="Beslutsruta")
        for i, item in enumerate(b.get("items", []), 1):
            p = self.doc.add_paragraph(style="Beslutsruta")
            p.add_run(f"{i}.\t")
            self.add_inline(p, item)
        self._spacer_after_box()

    def b_citat(self, b):
        p = self.doc.add_paragraph(style="Framhävt citat")
        quote = str(b.get("text", "")).strip('”"')
        p.add_run(f"”{quote}”")
        if b.get("source"):
            self.doc.add_paragraph(f"– {b['source']}", style="Citat källa")

    def b_sidbrytning(self, b):
        self.doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

    def b_nyckeltal(self, b):
        items = b.get("items", [])
        if not items:
            return
        n = len(items)
        table = self.doc.add_table(rows=2, cols=n)
        table.style = self.doc.styles["Skillverket Layout utan linjer"]
        table.alignment = WD_TABLE_ALIGNMENT.LEFT
        self._tbl_look(table, first_row=False)
        self._tbl_caption(table, b.get("title") or "Nyckeltal", "Nyckeltal: " + "; ".join(
            f"{it.get('label')}: {it.get('value')}" for it in items))
        self._col_widths(table, [int(self.text_width / n)] * n)
        for i, it in enumerate(items):
            top = table.cell(0, i)
            top.paragraphs[0].style = self.doc.styles["Nyckeltal värde"]
            top.paragraphs[0].add_run(str(it.get("value", "")))
            bot = table.cell(1, i)
            bot.paragraphs[0].style = self.doc.styles["Nyckeltal etikett"]
            bot.paragraphs[0].add_run(str(it.get("label", "")))
            self._cell_border(top, "top", self.t["accent"], 18)
        if b.get("source"):
            self.add_inline(self.doc.add_paragraph(style="Källa"), f"Källa: {b['source']}")
        else:
            self._pending_space = True

    def b_tabell(self, b):
        cols = b.get("columns") or []
        rows = b.get("rows") or []
        if not cols:
            self.warnings.append("En tabell saknar kolumnrubriker (columns) – den hoppades över.")
            return
        self.tab_no += 1
        cap = self.doc.add_paragraph(style="Caption")
        cap.paragraph_format.keep_with_next = True
        cap.add_run("Tabell ")
        add_field(cap, "SEQ Tabell \\* ARABIC", str(self.tab_no))
        if b.get("caption"):
            cap.add_run(f". {b['caption']}")
        else:
            self.warnings.append(f"Tabell {self.tab_no} saknar rubrik (caption).")
        numeric = [all(_is_num(r[i]) for r in rows if i < len(r) and r[i] not in (None, "", "..")) and
                   any(_is_num(r[i]) for r in rows if i < len(r)) for i in range(len(cols))]
        table = self.doc.add_table(rows=1 + len(rows), cols=len(cols))
        table.style = self.doc.styles["Skillverket Tabell"]
        table.alignment = WD_TABLE_ALIGNMENT.LEFT
        total = bool(b.get("total_row"))
        self._tbl_look(table, first_row=True, last_row=total)
        self._tbl_caption(table, b.get("caption") or f"Tabell {self.tab_no}", b.get("description") or b.get("caption") or "")
        decimals = b.get("decimals")
        for i, name in enumerate(cols):
            cell = table.cell(0, i)
            cell.paragraphs[0].style = self.doc.styles["Tabellrubrik tal" if numeric[i] else "Tabellrubrik"]
            cell.paragraphs[0].add_run(str(name))
        hdr = table.rows[0]._tr.get_or_add_trPr()
        hdr.append(el("w:tblHeader"))
        hdr.append(el("w:cantSplit"))
        for r_i, row in enumerate(rows, 1):
            for c_i in range(len(cols)):
                v = row[c_i] if c_i < len(row) else ""
                cell = table.cell(r_i, c_i)
                cell.paragraphs[0].style = self.doc.styles["Tabelltal" if numeric[c_i] else "Tabelltext"]
                if v is None or v == "":
                    txt = ".."
                elif isinstance(v, (int, float)) and not isinstance(v, bool):
                    d = decimals if decimals is not None else (0 if float(v).is_integer() else 1)
                    txt = fmt_number(v, d)
                else:
                    txt = str(v)
                cell.paragraphs[0].add_run(txt)
            table.rows[r_i]._tr.get_or_add_trPr().append(el("w:cantSplit"))
        widths = b.get("col_widths_cm")
        if widths:
            self._col_widths(table, [Cm(w) for w in widths[:len(cols)]])
        notes = []
        if any(v in (None, "", "..") for r in rows for v in r):
            notes.append("Två punkter (..) betyder att uppgift saknas.")
        src = b.get("source")
        text = " ".join(([f"Källa: {src}."] if src else []) + notes + ([b["note"]] if b.get("note") else []))
        if text:
            self.add_inline(self.doc.add_paragraph(style="Källa"), text)
        else:
            self.warnings.append(f"Tabell {self.tab_no} saknar källa (source).")
            self._pending_space = True

    def _figure(self, stream_or_path, b, width_cm):
        self.fig_no += 1
        p = self.doc.add_paragraph(style="Figur")
        run = p.add_run()
        try:
            run.add_picture(stream_or_path, width=Cm(width_cm))
        except Exception as e:  # noqa: BLE001
            self.warnings.append(f"Bilden kunde inte läggas in ({e}).")
            return
        alt = b.get("alt") or ""
        deco = bool(b.get("decorative"))
        if not alt and not deco:
            self.warnings.append(f"Figur {self.fig_no} saknar alternativtext (alt).")
        for docpr in run._r.iter(qn("wp:docPr")):
            docpr.set("descr", alt)
            if deco:
                from lxml import etree
                a = "http://schemas.openxmlformats.org/drawingml/2006/main"
                ext_lst = etree.SubElement(docpr, f"{{{a}}}extLst")
                ext = etree.SubElement(ext_lst, f"{{{a}}}ext", uri="{C183D7F6-B498-43B3-948B-1728B52AA6E4}")
                etree.SubElement(ext, "{http://schemas.microsoft.com/office/drawing/2017/decorative}decorative", val="1")
            docpr.set("title", b.get("caption", "")[:250])
            docpr.set("name", f"Figur {self.fig_no}")
        cap = self.doc.add_paragraph(style="Caption")
        cap.add_run("Figur ")
        add_field(cap, "SEQ Figur \\* ARABIC", str(self.fig_no))
        if b.get("caption"):
            cap.add_run(f". {b['caption']}")
        else:
            self.warnings.append(f"Figur {self.fig_no} saknar figurtext (caption).")
        if b.get("source"):
            cap.paragraph_format.space_after = Pt(0)
            self.add_inline(self.doc.add_paragraph(style="Källa"), f"Källa: {b['source']}")

    def b_bild(self, b):
        path = Path(b.get("path", ""))
        if not path.is_absolute():
            path = self.base / path
        if not path.exists():
            self.warnings.append(f"Bildfilen {path} finns inte – bilden hoppades över.")
            return
        self._figure(str(path), b, float(b.get("width_cm", self._max_width_cm())))

    def _max_width_cm(self):
        return round(Emu(self.text_width).cm, 1)

    def b_diagram(self, b):
        try:
            png, alt = render_chart(b, self.t)
        except ImportError:
            self.warnings.append("matplotlib saknas – diagrammet ersattes av en datatabell.")
            png, alt = None, ""
        except ValueError as e:
            self.warnings.append(f"Diagrammet kunde inte ritas: {e}")
            return
        if png is not None:
            bb = dict(b)
            bb.setdefault("alt", alt)
            self._figure(png, bb, float(b.get("width_cm", min(16.0, self._max_width_cm()))))
        if b.get("data_table") or png is None:
            cats = b.get("categories", [])
            series = b.get("series", [])
            self.b_tabell({"caption": f"Data till {('figur ' + str(self.fig_no)) if png is not None else b.get('caption', 'diagrammet')}",
                           "columns": [b.get("category_label", "")] + [s.get("name", "") for s in series],
                           "rows": [[c] + [s["values"][i] if i < len(s["values"]) else None for s in series]
                                    for i, c in enumerate(cats)],
                           "source": b.get("source"), "decimals": b.get("decimals")})

    def b_innehall(self, b=None):
        self.doc.add_paragraph(b.get("title", "Innehåll") if b else "Innehåll", style="Innehåll rubrik")
        p = self.doc.add_paragraph()
        add_field(p, 'TOC \\o "1-3" \\h \\z \\u',
                  "Innehållsförteckningen fylls i när dokumentet öppnas i Word. Svara Ja på frågan om att uppdatera fält, "
                  "eller högerklicka här och välj Uppdatera fält.")
        p.add_run().add_break(WD_BREAK.PAGE)

    # ---------- omslag och noter
    def cover(self):
        m = self.meta
        d = self.doc
        d.add_paragraph(m.get("document_type", "Dokument"), style="Dokumenttyp")
        d.add_paragraph(m.get("title", "Namnlöst dokument"), style="Title")
        if m.get("subtitle"):
            d.add_paragraph(m["subtitle"], style="Subtitle")
        rows = [("Organisation", m.get("organisation")), ("Diarienummer", m.get("reference")),
                ("Datum", m.get("date")), ("Version", m.get("version")), ("Kontakt", m.get("contact"))]
        for k, v in rows:
            if v:
                p = d.add_paragraph(style="Omslag uppgift")
                r = p.add_run(f"{k}: ")
                r.bold = True
                p.add_run(str(v))
        if m.get("fictional"):
            p = d.add_paragraph(style="Omslag uppgift")
            p.paragraph_format.space_before = Pt(18)
            p.add_run("Fiktivt exempel – namn, siffror och förslag är påhittade.").italic = True
        d.paragraphs[-1].add_run().add_break(WD_BREAK.PAGE)

    def endnotes(self):
        if not self.note_order:
            return
        self.doc.add_paragraph(self.spec.get("notes_title", "Noter"), style="Heading 1")
        for i, key in enumerate(self.note_order, 1):
            p = self.doc.add_paragraph(style="Notlista")
            self._bookmark(p, f"not_{i}", f"{i}. ")
            self.add_inline(p, self.notes[key])
        unused = [k for k in self.notes if k not in self.note_order]
        if unused:
            self.warnings.append(f"Noterna {unused} används inte i texten.")

    def _bookmark(self, paragraph, name, text):
        self.bookmark_id += 1
        start = el("w:bookmarkStart", id=self.bookmark_id, name=name)
        end = el("w:bookmarkEnd", id=self.bookmark_id)
        paragraph._p.append(start)
        paragraph.add_run(text)
        paragraph._p.append(end)

    # ---------- tabellhjälp
    def _tbl_look(self, table, first_row=True, last_row=False):
        tblpr = table._tbl.tblPr
        look = tblpr.find(qn("w:tblLook"))
        if look is None:
            look = el("w:tblLook")
            insert_ordered(tblpr, look, TBLPR_ORDER)
        look.set(qn("w:val"), "04A0" if first_row else "0000")
        for k, v in {"firstRow": first_row, "lastRow": last_row, "firstColumn": False, "lastColumn": False,
                     "noHBand": not first_row, "noVBand": True}.items():
            look.set(qn(f"w:{k}"), "1" if v else "0")
        tw = tblpr.find(qn("w:tblW"))
        if tw is None:
            tw = el("w:tblW")
            insert_ordered(tblpr, tw, TBLPR_ORDER)
        tw.set(qn("w:w"), "5000")
        tw.set(qn("w:type"), "pct")

    def _col_widths(self, table, widths):
        """Fasta kolumnbredder i både tblGrid och cellerna (Word och andra läsare använder olika)."""
        table.autofit = False
        grid = table._tbl.tblGrid
        for gc, w in zip(grid.findall(qn("w:gridCol")), widths):
            gc.set(qn("w:w"), str(int(Emu(w).twips)))
        for row in table.rows:
            for cell, w in zip(row.cells, widths):
                cell.width = w
        tw = table._tbl.tblPr.find(qn("w:tblW"))
        if tw is not None:
            tw.set(qn("w:w"), str(int(sum(Emu(w).twips for w in widths))))
            tw.set(qn("w:type"), "dxa")

    def _tbl_caption(self, table, caption, description):
        tblpr = table._tbl.tblPr
        insert_ordered(tblpr, el("w:tblCaption", val=str(caption)[:250]), TBLPR_ORDER)
        if description:
            insert_ordered(tblpr, el("w:tblDescription", val=str(description)[:1000]), TBLPR_ORDER)

    def _cell_border(self, cell, side, color, sz):
        tcpr = cell._tc.get_or_add_tcPr()
        b = tcpr.find(qn("w:tcBorders"))
        if b is None:
            b = el("w:tcBorders")
            # tcBorders ska komma efter tcW/gridSpan/vMerge och före shd/vAlign
            after = [qn("w:shd"), qn("w:noWrap"), qn("w:tcMar"), qn("w:textDirection"), qn("w:vAlign"), qn("w:hideMark")]
            placed = False
            for i, ch in enumerate(tcpr):
                if ch.tag in after:
                    tcpr.insert(i, b)
                    placed = True
                    break
            if not placed:
                tcpr.append(b)
        b.append(border(side, sz=sz, space=4, color=hexval(color)))

    # ---------- bygg
    def build(self, out: Path):
        self.setup_styles()
        self.setup_page()
        self.set_properties()
        self._pending_space = False
        if self.design.get("cover", True):
            self.cover()
        if self.design.get("toc", True):
            self.b_innehall({})
        for b in self.spec.get("blocks", []):
            before = len(self.doc.paragraphs)
            pending = self._pending_space
            self._pending_space = False
            self.block(b)
            if pending and len(self.doc.paragraphs) > before:
                first = self.doc.paragraphs[before]
                if first.paragraph_format.space_before in (None, 0) and first.style.name not in ("Heading 1", "Heading 2"):
                    first.paragraph_format.space_before = Pt(14)
        self.endnotes()
        self.doc.save(out)


A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"


def apply_profile_theme(doc, profile: dict, t: dict):
    """Skriver profilens färger och typsnitt till dokumentets Office-tema, så att temafärger och
    temateckensnitt i Word följer profilen."""
    from docx.opc.constants import RELATIONSHIP_TYPE as RT
    from lxml import etree
    try:
        part = doc.part.part_related_by(RT.THEME)
    except KeyError:
        return
    root = etree.fromstring(part.blob)
    ns = {"a": A_NS}
    c = profile.get("colors", {})
    get = lambda k, d: c.get(k) or d  # noqa: E731
    pal = (list(profile.get("palette") or t["palette"]) * 2)[:6]
    mapping = {"dk1": get("text", t["text"]), "lt1": get("background", t["bg"]), "dk2": get("primary", t["accent"]),
               "lt2": get("panel", t["panel"]), "hlink": get("link", get("primary", t["accent"])),
               "folHlink": get("secondary", t["accent2"])}
    mapping.update({f"accent{i + 1}": pal[i] for i in range(6)})
    scheme = root.find(".//a:themeElements/a:clrScheme", ns)
    name = str(profile.get("name", "Profil"))[:60]
    if scheme is not None:
        scheme.set("name", name)
        for tag, hexv in mapping.items():
            el = scheme.find(f"a:{tag}", ns)
            if el is None:
                el = etree.SubElement(scheme, f"{{{A_NS}}}{tag}")
            for child in list(el):
                el.remove(child)
            etree.SubElement(el, f"{{{A_NS}}}srgbClr", val=hexv.lstrip("#").upper())
    fs = root.find(".//a:themeElements/a:fontScheme", ns)
    if fs is not None:
        fs.set("name", name)
        for tag, font in [("majorFont", t["font_heading"]), ("minorFont", t["font_body"])]:
            latin = fs.find(f"a:{tag}/a:latin", ns)
            if latin is not None:
                latin.set("typeface", font)
                for attr in ("panose", "pitchFamily", "charset"):
                    latin.attrib.pop(attr, None)
    part._blob = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)


def open_template(path: str):
    """Öppnar en organisationsmall (.docx eller .dotx) som grund. Innehållet i mallen tas bort, formatmallar,
    sidhuvud, sidfot och tema behålls."""
    import zipfile
    p = Path(path)
    if not p.exists():
        sys.exit(f"FEL: hittar inte mallen {p}")
    data = p.read_bytes()
    if p.suffix.lower() == ".dotx":
        src = zipfile.ZipFile(io.BytesIO(data))
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as out:
            for item in src.infolist():
                b = src.read(item.filename)
                if item.filename == "[Content_Types].xml":
                    b = b.replace(b"wordprocessingml.template.main+xml", b"wordprocessingml.document.main+xml")
                out.writestr(item, b)
        data = buf.getvalue()
    doc = Document(io.BytesIO(data))
    body = doc.element.body
    for child in list(body):
        if child.tag != qn("w:sectPr"):
            body.remove(child)
    return doc


def _tint(h: str, t: float) -> str:
    from skillverket_design import mix
    return mix(h, "#FFFFFF", t)


def _is_num(v) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool)


# ------------------------------------------------------------------ diagram med matplotlib

def render_chart(b: dict, t: dict):
    """Ritar ett enkelt, tillgängligt diagram (stapel, liggande stapel, linje) och returnerar (PNG-ström, alt-text)."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.ticker import FuncFormatter

    cats = [str(c) for c in b.get("categories", [])]
    series = b.get("series", [])
    if not cats or not series:
        raise ValueError("categories och series krävs")
    kind = b.get("chart", "column")
    decimals = int(b.get("decimals", 0))
    unit = b.get("unit", "")
    highlight = b.get("highlight")
    font = t["font_body"]
    plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": [font, "Arial", "Helvetica", "DejaVu Sans"],
                         "font.size": 9.5, "axes.edgecolor": t["muted"], "axes.labelcolor": t["text"],
                         "xtick.color": t["text"], "ytick.color": t["text"], "text.color": t["text"]})
    w_in = float(b.get("width_cm", 16)) / 2.54
    h_in = float(b.get("height_cm", 8.5)) / 2.54
    fig, ax = plt.subplots(figsize=(w_in, h_in), dpi=220)
    pal = t["palette"]
    context = "#B8C2CC"
    fmt = FuncFormatter(lambda v, _: fmt_number(v, decimals))
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    n = len(series)
    if kind in {"column", "bar"}:
        import numpy as np
        x = np.arange(len(cats))
        width = 0.75 / n
        for si, s in enumerate(series):
            vals = [v if v is not None else 0 for v in s["values"]]
            col = s.get("color") or (pal[si % len(pal)] if n > 1 else t["accent"])
            colors = [col] * len(cats)
            if highlight and n == 1:
                colors = [t["accent"] if c == highlight else context for c in cats]
            pos = x - 0.375 + width * (si + 0.5)
            if kind == "column":
                bars = ax.bar(pos, vals, width * 0.92, color=colors, label=s.get("name"), zorder=3)
            else:
                bars = ax.barh(pos, vals, width * 0.92, color=colors, label=s.get("name"), zorder=3)
            if b.get("value_labels", True):
                for rect, v, raw in zip(bars, vals, s["values"]):
                    label = ".." if raw is None else fmt_number(raw, decimals)
                    if kind == "column":
                        ax.annotate(label, (rect.get_x() + rect.get_width() / 2, rect.get_height()), xytext=(0, 2),
                                    textcoords="offset points", ha="center", va="bottom", fontsize=8)
                    else:
                        ax.annotate(label, (rect.get_width(), rect.get_y() + rect.get_height() / 2), xytext=(3, 0),
                                    textcoords="offset points", ha="left", va="center", fontsize=8)
        if kind == "column":
            ax.set_xticks(x, cats)
            ax.yaxis.set_major_formatter(fmt)
            ax.grid(axis="y", color="#D9D9D9", linewidth=0.7, zorder=0)
            ax.spines["left"].set_visible(False)
            ax.tick_params(axis="y", length=0)
        else:
            ax.set_yticks(x, cats)
            ax.invert_yaxis()
            vmax = max((v for s in series for v in s["values"] if v is not None), default=0)
            ax.set_xlim(0, vmax * 1.12 if vmax > 0 else 1)
            ax.xaxis.set_major_formatter(fmt)
            ax.grid(axis="x", color="#D9D9D9", linewidth=0.7, zorder=0)
            ax.spines["bottom"].set_visible(False)
            ax.tick_params(axis="x", length=0)
    elif kind == "line":
        for si, s in enumerate(series):
            vals = [float("nan") if v is None else v for v in s["values"]]
            emph = (highlight is None and si == 0) or s.get("name") == highlight
            col = s.get("color") or (t["accent"] if emph else (pal[(si) % len(pal)] if n <= 3 else context))
            ax.plot(cats, vals, color=col, linewidth=2.4 if emph else 1.6, marker="o", markersize=3.5, zorder=3)
            last = max(i for i, v in enumerate(s["values"]) if v is not None)
            ax.annotate(f"{s.get('name', '')} {fmt_number(s['values'][last], decimals)}", (last, s["values"][last]),
                        xytext=(6, 0), textcoords="offset points", va="center", fontsize=8.5, color=col,
                        fontweight="bold" if emph else "normal")
        ax.yaxis.set_major_formatter(fmt)
        ax.grid(axis="y", color="#D9D9D9", linewidth=0.7, zorder=0)
        ax.spines["left"].set_visible(False)
        ax.tick_params(axis="y", length=0)
        ax.margins(x=0.02)
        ax.set_xlim(-0.3, len(cats) - 1 + max(1.5, len(cats) * 0.28))
        if b.get("y_from_zero", True):
            ax.set_ylim(bottom=0)
    else:
        raise ValueError(f"okänd diagramtyp '{kind}' (column, bar, line)")
    if b.get("y_title") or unit:
        lab = b.get("y_title") or unit
        (ax.set_xlabel if kind == "bar" else ax.set_ylabel)(lab, fontsize=8.5, color=t["muted"])
    if n > 1 and kind != "line":
        ax.legend(frameon=False, fontsize=8.5, loc="upper left", bbox_to_anchor=(0, 1.12), ncol=n)
    if b.get("chart_title"):
        ax.set_title(b["chart_title"], loc="left", fontsize=11, fontweight="bold", pad=14)
    fig.tight_layout()
    buf = io.BytesIO()
    fig.savefig(buf, format="png", facecolor="white")
    plt.close(fig)
    buf.seek(0)
    kind_sv = {"column": "Stapeldiagram", "bar": "Liggande stapeldiagram", "line": "Linjediagram"}[kind]
    parts = []
    for s in series:
        vals = ", ".join(f"{c} {'..' if v is None else fmt_number(v, decimals)}" for c, v in zip(cats, s["values"]))
        parts.append(f"{s.get('name', 'Serie')}: {vals}")
    alt = f"{kind_sv}. {b.get('caption', '')} " + ". ".join(parts) + (f" ({unit})" if unit else "") + "."
    return buf, alt.strip()


# ------------------------------------------------------------------ Markdown-läsare

def parse_markdown(text: str) -> dict:
    """Enkel Markdown → spec. Stöder ---metadata---, #/##/###, stycken, listor, > citat, tabeller med |,
    ![alt](sökväg "figurtext"), :::faktaruta Rubrik … :::, ```diagram {json} ``` och [^1]: noter."""
    spec = {"meta": {}, "design": {}, "blocks": [], "notes": {}}
    lines = text.splitlines()
    i = 0
    if lines and lines[0].strip() == "---":
        i = 1
        while i < len(lines) and lines[i].strip() != "---":
            if ":" in lines[i]:
                k, v = lines[i].split(":", 1)
                k, v = k.strip(), v.strip()
                if k in {"expression", "profile", "template"}:
                    spec["design"][k] = v
                elif k in {"cover", "toc", "numbered_headings"}:
                    spec["design"][k] = v.lower() in {"ja", "true", "1"}
                else:
                    spec["meta"][k] = v
            i += 1
        i += 1
    para: list[str] = []

    def flush():
        if para:
            spec["blocks"].append({"type": "paragraph", "text": " ".join(para)})
            para.clear()

    while i < len(lines):
        line = lines[i].rstrip()
        s = line.strip()
        m = re.match(r"^(#{1,3})\s+(.*)", s)
        if not s:
            flush()
        elif m:
            flush()
            spec["blocks"].append({"type": "heading", "level": len(m.group(1)), "text": m.group(2)})
        elif re.match(r"^\[\^([^\]]+)\]:\s*(.*)", s):
            flush()
            mm = re.match(r"^\[\^([^\]]+)\]:\s*(.*)", s)
            spec["notes"][mm.group(1)] = mm.group(2)
        elif s.startswith("```diagram"):
            flush()
            buf = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                buf.append(lines[i])
                i += 1
            blk = json.loads("\n".join(buf))
            blk["type"] = "diagram"
            spec["blocks"].append(blk)
        elif s.startswith(":::faktaruta"):
            flush()
            box = {"type": "faktaruta", "title": s[len(":::faktaruta"):].strip(), "text": [], "items": []}
            i += 1
            while i < len(lines) and lines[i].strip() != ":::":
                ls = lines[i].strip()
                if ls.startswith(("- ", "* ")):
                    box["items"].append(ls[2:])
                elif ls:
                    box["text"].append(ls)
                i += 1
            spec["blocks"].append(box)
        elif s.startswith(("- ", "* ")) or re.match(r"^\d+\.\s", s):
            flush()
            ordered = bool(re.match(r"^\d+\.\s", s))
            items = []
            while i < len(lines) and (lines[i].strip().startswith(("- ", "* ")) or re.match(r"^\d+\.\s", lines[i].strip())):
                items.append(re.sub(r"^(\d+\.|[-*])\s+", "", lines[i].strip()))
                i += 1
            spec["blocks"].append({"type": "list", "ordered": ordered, "items": items})
            continue
        elif s.startswith(">"):
            flush()
            q = s.lstrip("> ").strip()
            src = None
            if " -- " in q:
                q, src = q.split(" -- ", 1)
            spec["blocks"].append({"type": "citat", "text": q, "source": src})
        elif s.startswith("!["):
            flush()
            mm = re.match(r'!\[([^\]]*)\]\(([^)\s]+)(?:\s+"([^"]*)")?\)', s)
            if mm:
                spec["blocks"].append({"type": "bild", "alt": mm.group(1), "path": mm.group(2), "caption": mm.group(3) or ""})
        elif s.startswith("|"):
            flush()
            rows = []
            caption = None
            if spec["blocks"] and spec["blocks"][-1].get("type") == "paragraph" and spec["blocks"][-1]["text"].startswith("Tabell:"):
                caption = spec["blocks"].pop()["text"][len("Tabell:"):].strip()
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.match(r"^:?-+:?$", c) for c in cells):
                    rows.append([_num(c) for c in cells])
                i += 1
            src = None
            if i < len(lines) and lines[i].strip().startswith("Källa:"):
                src = lines[i].strip()[len("Källa:"):].strip().rstrip(".")
                i += 1
            spec["blocks"].append({"type": "tabell", "caption": caption, "columns": [str(c) for c in rows[0]],
                                   "rows": rows[1:], "source": src})
            continue
        else:
            para.append(s)
        i += 1
    flush()
    return spec


def _num(s: str):
    t = s.replace(" ", "").replace(" ", "")
    if re.match(r"^-?\d+(,\d+)?$", t):
        return float(t.replace(",", ".")) if "," in t else int(t)
    return s


# ------------------------------------------------------------------ huvudprogram

def main(argv=None):
    ap = argparse.ArgumentParser(description="Bygg ett tillgängligt Word-dokument (.docx) med riktig struktur från JSON eller Markdown.")
    ap.add_argument("spec", nargs="?", help="Specifikation (.json) eller utkast (.md). Se references/spec-format.md.")
    ap.add_argument("--ut", help="Utfil (.docx).")
    ap.add_argument("--uttryck", help="Designuttryck: institutionell, redaktionell, vetenskaplig, pedagogisk "
                                      "(även minimalistisk, datadriven). Ersätter design.expression.")
    ap.add_argument("--profil", help="Grafisk profil i JSON (se grafisk-profil). Ersätter färger och typsnitt.")
    ap.add_argument("--mall", help="Organisationens Word-mall (.dotx eller .docx). Dess formatmallar, tema och marginaler behålls.")
    ap.add_argument("--exempel", action="store_true", help="Skriv en liten exempelspecifikation till standard ut.")
    args = ap.parse_args(argv)
    if args.exempel:
        print(json.dumps(EXAMPLE, ensure_ascii=False, indent=2))
        return 0
    if not args.spec or not args.ut:
        ap.error("ange spec och --ut (eller --exempel)")
    sp = Path(args.spec)
    if not sp.exists():
        sys.exit(f"FEL: hittar inte {sp}")
    text = sp.read_text(encoding="utf-8")
    spec = parse_markdown(text) if sp.suffix.lower() in {".md", ".markdown", ".txt"} else json.loads(text)
    profile = None
    prof_path = args.profil or (spec.get("design") or {}).get("profile")
    if prof_path:
        pp = Path(prof_path)
        if not pp.is_absolute() and not pp.exists():
            pp = sp.parent / pp
        profile = {k: v for k, v in json.loads(pp.read_text(encoding="utf-8")).items() if not k.startswith("_")}
    b = Builder(spec, sp.parent, args.uttryck, profile, args.mall or (spec.get("design") or {}).get("template"))
    out = Path(args.ut)
    out.parent.mkdir(parents=True, exist_ok=True)
    b.build(out)
    print(f"Skrev {out}")
    print(f"  uttryck: {b.expr}{' + profil ' + profile.get('name', '') if profile else ''}; "
          f"typsnitt {b.t['font_heading']}/{b.t['font_body']}; {len(spec.get('blocks', []))} block, "
          f"{b.fig_no} figurer, {b.tab_no} tabeller, {len(b.note_order)} noter")
    print("  Innehållsförteckning, sidnummer och figurnummer uppdateras när dokumentet öppnas i Word.")
    for w in b.warnings:
        print(f"VARNING  {w}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
