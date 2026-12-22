#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Validera en grafisk profil (designtokens i JSON) och exportera den till Office, webb och diagram.

Del av Skillverkets skill grafisk-profil. Licens Apache-2.0.

Underkommandon:
  validera   Kontrollerar kontrast (WCAG 2.2), färgseende i paletten, typsnitt med reserv och obligatoriska fält.
  exportera  Skriver PowerPoint-mall (.pptx med tema), Word-mall (.docx med formatmallar), CSS-variabler,
             matplotlib-stil (JSON och .mplstyle) och en stilguide i HTML.

Exempel:
  python profil.py validera examples/exempelkommun-profil.json
  python profil.py exportera examples/exempelkommun-profil.json --ut ut/ --format alla
  python profil.py exportera profil.json --ut ut/ --format pptx,html

Skriptet använder Pythons standardbibliotek, python-pptx och python-docx (för pptx/docx-export).
Det gör inga nätverksanrop, raderar inga filer och bäddar aldrig in logotyper.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from skillverket_design import (contrast_ratio, distinguishable, diverging, readable_text,  # noqa: E402
                        sequential, simulate_cvd, wcag_level)

HEX_RE = re.compile(r"^#[0-9A-Fa-f]{6}$")
GENERIC_FAMILIES = {"serif", "sans-serif", "system-ui", "monospace", "cursive", "ui-sans-serif", "ui-serif"}
REQUIRED_COLORS = ["primary", "secondary", "text", "background"]
FORMATS = ["pptx", "docx", "css", "mpl", "html"]


# ------------------------------------------------------------------ inläsning och normalisering

def load(path: str | Path) -> dict:
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except FileNotFoundError:
        sys.exit(f"FEL: hittar inte profilen {path}")
    except json.JSONDecodeError as e:
        sys.exit(f"FEL: profilen är inte giltig JSON ({e})")
    return _strip(data)


def _strip(obj):
    """Tar bort förklarande fält som börjar med _ (på alla nivåer)."""
    if isinstance(obj, dict):
        return {k: _strip(v) for k, v in obj.items() if not str(k).startswith("_")}
    if isinstance(obj, list):
        return [_strip(v) for v in obj]
    return obj


def tokens(p: dict) -> dict:
    """Fyller ut saknade valfria fält med rimliga standardvärden så att exporten alltid fungerar."""
    c = dict(p.get("colors") or {})
    c.setdefault("text", "#1A1A1A")
    c.setdefault("background", "#FFFFFF")
    c.setdefault("primary", "#1F4E79")
    c.setdefault("secondary", c["primary"])
    c.setdefault("accent", c["secondary"])
    c.setdefault("muted", "#555555")
    c.setdefault("panel", "#F2F4F7")
    c.setdefault("link", c["primary"])
    pal = [x for x in (p.get("palette") or []) if isinstance(x, str)] or [c["primary"], c["secondary"], c["accent"]]
    f = dict(p.get("fonts") or {})
    f.setdefault("heading", "Calibri")
    f.setdefault("body", f["heading"])
    f.setdefault("web", f"{f['body']}, Arial, sans-serif")
    f.setdefault("web_heading", f.get("web"))
    ts = p.get("type_scale") or {}
    doc = {"title": 28, "h1": 18, "h2": 14, "h3": 12, "body": 11, "small": 9}
    doc.update(ts.get("document") or {})
    slides = {"display": 40, "h1": 30, "h2": 22, "body": 18, "small": 12}
    slides.update(ts.get("slides") or {})
    web = {"h1": 40, "h2": 28, "h3": 21, "body": 17, "small": 14}
    web.update(ts.get("web") or {})
    div = p.get("diverging") or {"low": c["secondary"], "mid": "#F4F4F2", "high": c["primary"]}
    ch = {"gridlines": "#D9D9D9", "axis": c["muted"], "font_size_pt": 10, "context_series": "#BDBDBD"}
    ch.update(p.get("charts") or {})
    return {"name": p.get("name", "Namnlös profil"), "fictional": bool(p.get("fictional")), "colors": c,
            "palette": pal, "sequential_base": p.get("sequential_base", c["primary"]), "diverging": div,
            "fonts": f, "doc": doc, "slides": slides, "web": web, "grid": p.get("grid") or {},
            "logo": p.get("logo") or {}, "tone": p.get("tone") or {}, "charts": ch,
            "do": p.get("do") or [], "dont": p.get("dont") or [], "description": p.get("description", ""),
            "source": p.get("source") or {}, "version": p.get("version", "")}


# ------------------------------------------------------------------ validering

def validate(p: dict) -> tuple[list[str], list[str], list[dict]]:
    """Returnerar (fel, varningar, kontrastrader)."""
    errors, warnings, rows = [], [], []
    if not p.get("name"):
        errors.append("Fältet name saknas.")
    colors = p.get("colors") or {}
    for k in REQUIRED_COLORS:
        if k not in colors:
            errors.append(f"colors.{k} saknas.")
    for k, v in colors.items():
        if not isinstance(v, str) or not HEX_RE.match(v):
            errors.append(f"colors.{k} = {v!r} är inte en hexkod med sex tecken (#RRGGBB).")
    pal = p.get("palette") or []
    for i, v in enumerate(pal):
        if not isinstance(v, str) or not HEX_RE.match(v):
            errors.append(f"palette[{i}] = {v!r} är inte en hexkod med sex tecken.")
    if errors:
        return errors, warnings, rows
    t = tokens(p)
    c = t["colors"]
    bg, text = c["background"], c["text"]

    def pair(fg_name, fg, bg_name, bgc, minimum, kind):
        r = contrast_ratio(fg, bgc)
        ok = r >= minimum
        rows.append({"forgrund": fg_name, "fg": fg, "bakgrund": bg_name, "bg": bgc, "kontrast": r,
                     "krav": minimum, "typ": kind, "ok": ok})
        return ok, r

    for fg_name, minimum in [("text", 4.5), ("muted", 4.5), ("link", 4.5), ("primary", 4.5), ("secondary", 4.5)]:
        ok, r = pair(fg_name, c[fg_name], "background", bg, minimum, "text")
        if not ok:
            if fg_name in {"text", "muted", "link"}:
                errors.append(f"colors.{fg_name} mot background: {r}:1 – under {minimum}:1 för brödtext (WCAG 2.2, 1.4.3).")
            elif r >= 3.0:
                warnings.append(f"colors.{fg_name} mot background: {r}:1 – räcker bara för stor text (minst 18 pt eller 14 pt fet).")
            else:
                warnings.append(f"colors.{fg_name} mot background: {r}:1 – använd inte som textfärg.")
    for fg_name in ["text", "muted"]:
        ok, r = pair(fg_name, c[fg_name], "panel", c["panel"], 4.5, "text")
        if not ok:
            (errors if fg_name == "text" else warnings).append(
                f"colors.{fg_name} mot panel: {r}:1 – under 4.5:1. Mörka text eller ljusa panelen.")
    for name in ["primary", "secondary", "accent"]:
        on = readable_text(c[name], dark=text, light=bg if bg.upper() != c[name].upper() else "#FFFFFF")
        ok, r = pair(f"text på {name}", on, name, c[name], 4.5, "text")
        if not ok:
            warnings.append(f"Ingen av text/background ger 4.5:1 på colors.{name} ({r}:1). Använd den inte som bakgrund för text.")
    ok, r = pair("accent", c["accent"], "background", bg, 3.0, "grafik")
    if not ok:
        warnings.append(f"colors.accent mot background: {r}:1 – under 3:1 för grafiska objekt (WCAG 2.2, 1.4.11). "
                        "Använd som yta bakom mörk text, med kontur eller i kombination med en mörkare färg.")
    for i, col in enumerate(t["palette"]):
        ok, r = pair(f"palette[{i}]", col, "background", bg, 3.0, "grafik")
        if not ok:
            warnings.append(f"palette[{i}] {col} mot background: {r}:1 – under 3:1 för diagramobjekt. "
                            "Lägg till kontur eller direktetiketter, eller byt ton.")
    n = len(t["palette"])
    if n < 3:
        warnings.append(f"Paletten har {n} färger – minst 3–4 behövs för kategoriska diagram.")
    if n > 8:
        warnings.append(f"Paletten har {n} färger – mer än 8 kategorier går inte att skilja åt med färg.")
    for kind, label in [("deutan", "deuteranopi (grönsvaghet)"), ("protan", "protanopi (rödsvaghet)")]:
        bad = distinguishable(t["palette"], kind=kind)
        for a, b in bad:
            warnings.append(f"Paletten: {a} och {b} riskerar att förväxlas vid {label}. "
                            "Byt ordning så att de inte står bredvid varandra, ändra ljushet eller använd direktetiketter.")
    f = p.get("fonts") or {}
    for key in ["heading", "body"]:
        if not f.get(key):
            warnings.append(f"fonts.{key} saknas – standardtypsnitt används.")
    fb = (f.get("fallbacks") or {})
    for key in ["heading", "body"]:
        if f.get(key) and not fb.get(key):
            warnings.append(f"fonts.fallbacks.{key} saknas – ange ett systemtypsnitt som används om {f.get(key)} saknas hos mottagaren.")
    for key in ["web", "web_heading"]:
        stack = f.get(key)
        if stack:
            last = stack.split(",")[-1].strip().strip("'\"").lower()
            if last not in GENERIC_FAMILIES:
                warnings.append(f"fonts.{key} slutar inte med en generisk familj (sans-serif, serif …).")
        elif key == "web":
            warnings.append("fonts.web saknas – CSS-stacken byggs av body-typsnittet.")
    logo = p.get("logo") or {}
    if logo.get("file"):
        warnings.append("logo.file är ifylld. Skripten bäddar aldrig in logotyper – lägg in den egna logotypen manuellt i mallen "
                        "och kontrollera att ni har rätt att använda filen.")
    if not logo.get("clear_space"):
        warnings.append("logo.clear_space (frizon) saknas.")
    if not p.get("source"):
        warnings.append("source saknas – ange vilken grafisk manual värdena kommer från så att profilen kan granskas.")
    return errors, warnings, rows


def print_validation(path, errors, warnings, rows, as_json=False):
    if as_json:
        print(json.dumps({"profil": str(path), "fel": errors, "varningar": warnings, "kontrast": rows},
                         ensure_ascii=False, indent=2))
        return
    print(f"Validering av {path}")
    if rows:
        print("\nKontrast (WCAG 2.2):")
        for r in rows:
            mark = "OK " if r["ok"] else "LÅG"
            print(f"  {mark} {r['forgrund']:<18} {r['fg']} på {r['bakgrund']:<10} {r['bg']}  "
                  f"{r['kontrast']:>5}:1 (krav {r['krav']}:1, {r['typ']})")
    for e in errors:
        print(f"FEL       {e}")
    for w in warnings:
        print(f"VARNING   {w}")
    print(f"\n{len(errors)} fel, {len(warnings)} varningar.")


# ------------------------------------------------------------------ tema-XML (DrawingML) för pptx och docx

A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"


def theme_xml(blob: bytes, t: dict) -> bytes:
    """Skriver profilens färger och typsnitt till ett befintligt Office-tema (theme1.xml)."""
    from lxml import etree
    root = etree.fromstring(blob)
    ns = {"a": A_NS}
    c = t["colors"]
    pal = (t["palette"] + [c["primary"], c["secondary"], c["accent"], c["muted"]] * 2)[:6]
    mapping = {"dk1": c["text"], "lt1": c["background"], "dk2": c["primary"], "lt2": c["panel"],
               "accent1": pal[0], "accent2": pal[1], "accent3": pal[2], "accent4": pal[3], "accent5": pal[4],
               "accent6": pal[5], "hlink": c["link"], "folHlink": c["secondary"]}
    scheme = root.find(".//a:themeElements/a:clrScheme", ns)
    scheme.set("name", t["name"][:60])
    for tag, hexv in mapping.items():
        el = scheme.find(f"a:{tag}", ns)
        if el is None:
            el = etree.SubElement(scheme, f"{{{A_NS}}}{tag}")
        for child in list(el):
            el.remove(child)
        etree.SubElement(el, f"{{{A_NS}}}srgbClr", val=hexv.lstrip("#").upper())
    fs = root.find(".//a:themeElements/a:fontScheme", ns)
    fs.set("name", t["name"][:60])
    for tag, font in [("majorFont", t["fonts"]["heading"]), ("minorFont", t["fonts"]["body"])]:
        latin = fs.find(f"a:{tag}/a:latin", ns)
        latin.set("typeface", font)
        for attr in ("panose", "pitchFamily", "charset"):
            if attr in latin.attrib:
                del latin.attrib[attr]
    theme_el = root if root.tag == f"{{{A_NS}}}theme" else root.find(".//a:theme", ns)
    if theme_el is not None:
        theme_el.set("name", t["name"][:60])
    return etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)


def _theme_part(part):
    from pptx.opc.constants import RELATIONSHIP_TYPE as RT
    return part.part_related_by(RT.THEME)


# ------------------------------------------------------------------ export: PowerPoint

def export_pptx(t: dict, out: Path) -> list[str]:
    from pptx import Presentation
    from pptx.dml.color import RGBColor
    from pptx.enum.dml import MSO_THEME_COLOR
    from pptx.enum.shapes import MSO_SHAPE
    from pptx.util import Emu, Inches, Pt

    notes = []
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    master = prs.slide_master
    tp = _theme_part(master.part)
    tp._blob = theme_xml(tp.blob, t)
    c = t["colors"]

    def rgb(h):
        return RGBColor.from_string(h.lstrip("#").upper())

    # Formatmallar i bildbakgrundens platshållare: rubriker i rubriktypsnitt och primärfärg.
    for layout in [master] + list(master.slide_layouts):
        for ph in layout.placeholders:
            if ph.placeholder_format.type is not None and "TITLE" in str(ph.placeholder_format.type):
                for para in ph.text_frame.paragraphs:
                    for r in para.runs or []:
                        r.font.color.theme_color = MSO_THEME_COLOR.TEXT_2
    W, H = prs.slide_width, prs.slide_height
    margin = Inches(0.6)

    def textbox(slide, x, y, w, h, text, size, bold=False, color=None, font=None, theme=None):
        tb = slide.shapes.add_textbox(x, y, w, h)
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = 0
        p = tf.paragraphs[0]
        r = p.add_run()
        r.text = text
        r.font.size = Pt(size)
        r.font.bold = bold
        if font:
            r.font.name = font
        if theme is not None:
            r.font.color.theme_color = theme
        elif color:
            r.font.color.rgb = rgb(color)
        return tb

    # Bild 1: titelbild
    s = prs.slides.add_slide(prs.slide_layouts[6])
    band = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(0.35), H)
    band.fill.solid()
    band.fill.fore_color.theme_color = MSO_THEME_COLOR.TEXT_2
    band.line.fill.background()
    textbox(s, Inches(1.1), Inches(2.3), Inches(10.5), Inches(1.4), f"{t['name']} – presentationsmall",
            t["slides"]["display"], True, font=t["fonts"]["heading"], theme=MSO_THEME_COLOR.TEXT_2)
    sub = "Temafärger och typsnitt kommer från den grafiska profilen."
    if t["fictional"]:
        sub = "FIKTIV demoprofil. " + sub
    textbox(s, Inches(1.1), Inches(3.8), Inches(10.5), Inches(0.8), sub, t["slides"]["h2"],
            font=t["fonts"]["body"], color=c["muted"])
    textbox(s, Inches(1.1), Inches(6.4), Inches(10.5), Inches(0.4),
            "Plats för organisationens egen logotyp enligt profilens regler – ingen logotyp ingår.",
            t["slides"]["small"], font=t["fonts"]["body"], color=c["muted"])

    # Bild 2: temafärger som rutor med temafärgsreferens (följer med om temat byts)
    s = prs.slides.add_slide(prs.slide_layouts[6])
    textbox(s, margin, Inches(0.45), W - 2 * margin, Inches(0.9), "Temafärger", t["slides"]["h1"], True,
            font=t["fonts"]["heading"], theme=MSO_THEME_COLOR.TEXT_2)
    swatches = [("Text 1", MSO_THEME_COLOR.TEXT_1, c["text"]), ("Text 2", MSO_THEME_COLOR.TEXT_2, c["primary"]),
                ("Bakgrund 2", MSO_THEME_COLOR.BACKGROUND_2, c["panel"])]
    pal = (t["palette"] + [c["primary"]] * 6)[:6]
    accents = [MSO_THEME_COLOR.ACCENT_1, MSO_THEME_COLOR.ACCENT_2, MSO_THEME_COLOR.ACCENT_3,
               MSO_THEME_COLOR.ACCENT_4, MSO_THEME_COLOR.ACCENT_5, MSO_THEME_COLOR.ACCENT_6]
    swatches += [(f"Dekorfärg {i + 1}", accents[i], pal[i]) for i in range(6)]
    cols = 5
    gap = Inches(0.25)
    sw = int((W - 2 * margin - gap * (cols - 1)) / cols)
    sh = Inches(1.6)
    for i, (label, theme_col, hexv) in enumerate(swatches):
        x = margin + (i % cols) * (sw + gap)
        y = Inches(1.6) + (i // cols) * (sh + Inches(0.75))
        box = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, sw, sh)
        box.fill.solid()
        box.fill.fore_color.theme_color = theme_col
        box.line.color.rgb = rgb(t["charts"]["gridlines"])
        box.line.width = Pt(0.5)
        textbox(s, x, y + sh + Inches(0.05), sw, Inches(0.6), f"{label}  {hexv.upper()}", t["slides"]["small"],
                font=t["fonts"]["body"], color=c["text"])

    # Bild 3: typografi
    s = prs.slides.add_slide(prs.slide_layouts[6])
    textbox(s, margin, Inches(0.45), W - 2 * margin, Inches(0.9), "Typografi", t["slides"]["h1"], True,
            font=t["fonts"]["heading"], theme=MSO_THEME_COLOR.TEXT_2)
    y = Inches(1.7)
    for key, label in [("display", "Display"), ("h1", "Rubrik 1"), ("h2", "Rubrik 2"), ("body", "Brödtext"), ("small", "Källa och fotnot")]:
        size = t["slides"][key]
        font = t["fonts"]["heading"] if key in {"display", "h1", "h2"} else t["fonts"]["body"]
        textbox(s, margin, y, W - 2 * margin, Emu(int(Pt(size) * 1.5)), f"{label} – {font} {size} pt", size,
                key in {"display", "h1"}, font=font, color=c["text"] if key != "small" else c["muted"])
        y += Emu(int(Pt(size) * 1.75))
    prs.core_properties.title = f"{t['name']} – presentationsmall"
    prs.core_properties.subject = "Mall genererad från grafisk profil (Skillverket, grafisk-profil)"
    prs.core_properties.language = "sv-SE"
    prs.save(out)
    notes.append("Spara som PowerPoint-mall (.potx) i PowerPoint om ni vill dela den som organisationsmall.")
    return notes


# ------------------------------------------------------------------ export: Word

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


def _qn(tag):
    from docx.oxml.ns import qn
    return qn(tag)


def set_style_font(style, name: str | None = None, size: float | None = None, color: str | None = None,
                   bold: bool | None = None, italic: bool | None = None):
    """Sätter typsnitt på en formatmall och tar bort temareferenser som annars skulle gälla före namnet."""
    from docx.shared import Pt, RGBColor
    f = style.font
    if name:
        rpr = style.element.get_or_add_rPr()
        rfonts = rpr.find(_qn("w:rFonts"))
        if rfonts is None:
            rfonts = rpr.makeelement(_qn("w:rFonts"), {})
            rpr.insert(0, rfonts)
        for attr in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
            if _qn(attr) in rfonts.attrib:
                del rfonts.attrib[_qn(attr)]
        for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
            rfonts.set(_qn(attr), name)
    if size:
        f.size = Pt(size)
    if color:
        f.color.rgb = RGBColor.from_string(color.lstrip("#").upper())
        rpr = style.element.get_or_add_rPr()
        col = rpr.find(_qn("w:color"))
        for attr in ("w:themeColor", "w:themeShade", "w:themeTint"):
            if col is not None and _qn(attr) in col.attrib:
                del col.attrib[_qn(attr)]
    if bold is not None:
        f.bold = bold
    if italic is not None:
        f.italic = italic


def set_language(doc, lang="sv-SE"):
    styles = doc.styles.element
    dd = styles.find(_qn("w:docDefaults"))
    rpr = dd.find(_qn("w:rPrDefault")).find(_qn("w:rPr"))
    el = rpr.find(_qn("w:lang"))
    if el is None:
        el = rpr.makeelement(_qn("w:lang"), {})
        rpr.append(el)
    el.set(_qn("w:val"), lang)
    el.set(_qn("w:eastAsia"), lang)
    el.set(_qn("w:bidi"), "ar-SA")
    doc.core_properties.language = lang


def export_docx(t: dict, out: Path) -> list[str]:
    from docx import Document
    from docx.enum.style import WD_STYLE_TYPE
    from docx.oxml import OxmlElement
    from docx.shared import Pt

    doc = Document()
    tp = _theme_part(doc.part)
    tp._blob = theme_xml(tp.blob, t)
    c, f, s = t["colors"], t["fonts"], t["doc"]
    set_language(doc)
    st = doc.styles
    set_style_font(st["Normal"], f["body"], s["body"], c["text"])
    st["Normal"].paragraph_format.space_after = Pt(6)
    st["Normal"].paragraph_format.line_spacing = 1.2
    set_style_font(st["Title"], f["heading"], s["title"], c["primary"], bold=True)
    set_style_font(st["Subtitle"], f["body"], s["h2"], c["muted"], italic=False)
    for lvl, key in [(1, "h1"), (2, "h2"), (3, "h3")]:
        h = st[f"Heading {lvl}"]
        set_style_font(h, f["heading"], s[key], c["primary"], bold=True, italic=False)
        h.paragraph_format.space_before = Pt(18 if lvl == 1 else 12)
        h.paragraph_format.space_after = Pt(6)
        h.paragraph_format.keep_with_next = True
    set_style_font(st["Caption"], f["body"], s["small"], c["muted"], bold=False, italic=False)
    set_style_font(st["Quote"], f["heading"], s["h2"], c["primary"], italic=True)
    # Länkade teckenformat (t.ex. "Heading 1 Char") ska ha samma typsnitt och färg som styckeformatet.
    for name, font, size, color in [("Title", f["heading"], s["title"], c["primary"]), ("Subtitle", f["body"], s["h2"], c["muted"]),
                                    ("Heading 1", f["heading"], s["h1"], c["primary"]), ("Heading 2", f["heading"], s["h2"], c["primary"]),
                                    ("Heading 3", f["heading"], s["h3"], c["primary"]), ("Quote", f["heading"], s["h2"], c["primary"])]:
        try:
            set_style_font(st[f"{name} Char"], font, size, color)
        except KeyError:
            pass

    def para_style(name, base="Normal"):
        try:
            return st[name]
        except KeyError:
            ps = st.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
            ps.base_style = st[base]
            return ps

    def shade_border(style, fill, border):
        ppr = style.element.get_or_add_pPr()
        bdr = OxmlElement("w:pBdr")
        for side in ("top", "left", "bottom", "right"):
            b = OxmlElement(f"w:{side}")
            b.set(_qn("w:val"), "single")
            b.set(_qn("w:sz"), "24" if side == "left" else "4")
            b.set(_qn("w:space"), "8" if side in ("left", "right") else "4")
            b.set(_qn("w:color"), (border if side == "left" else fill).lstrip("#"))
            bdr.append(b)
        ppr.append(bdr)
        shd = OxmlElement("w:shd")
        shd.set(_qn("w:val"), "clear")
        shd.set(_qn("w:color"), "auto")
        shd.set(_qn("w:fill"), fill.lstrip("#"))
        ppr.append(shd)

    fr = para_style("Faktaruta")
    set_style_font(fr, f["body"], s["body"], c["text"])
    shade_border(fr, c["panel"], c["primary"])
    frr = para_style("Faktaruta rubrik", "Faktaruta")
    set_style_font(frr, f["heading"], s["h3"], c["primary"], bold=True)
    src = para_style("Källa")
    set_style_font(src, f["body"], s["small"], c["muted"])

    doc.add_paragraph(f"{t['name']} – dokumentmall", style="Title")
    doc.add_paragraph("FIKTIV demoprofil" if t["fictional"] else "Formatmallar från den grafiska profilen", style="Subtitle")
    doc.add_paragraph("Rubrik 1 – avsnitt", style="Heading 1")
    doc.add_paragraph("Brödtext i formatmallen Normal. Använd formatmallarna i stället för direktformatering, "
                      "så blir dokumentet tillgängligt och lätt att ändra.", style="Normal")
    doc.add_paragraph("Rubrik 2 – underavsnitt", style="Heading 2")
    doc.add_paragraph("Rubrik 3 – del av underavsnitt", style="Heading 3")
    doc.add_paragraph("Faktaruta", style="Faktaruta rubrik")
    doc.add_paragraph("Formatmallen Faktaruta ger tonad bakgrund och kantlinje i primärfärg.", style="Faktaruta")
    doc.add_paragraph("Ett framhävt citat i formatmallen Quote.", style="Quote")
    doc.add_paragraph("Källa: formatmallen Källa för källhänvisningar under figurer och tabeller.", style="Källa")
    doc.core_properties.title = f"{t['name']} – dokumentmall"
    doc.core_properties.subject = "Mall genererad från grafisk profil (Skillverket, grafisk-profil)"
    doc.save(out)
    return ["Spara som Word-mall (.dotx) i Word om den ska användas som organisationsmall."]


# ------------------------------------------------------------------ export: CSS och matplotlib

def export_css(t: dict) -> str:
    c, f = t["colors"], t["fonts"]
    lines = [f"/* Designtokens för {t['name']} – genererade av Skillverkets grafisk-profil. */", ":root {"]
    for k, v in c.items():
        lines.append(f"  --color-{k}: {v};")
    lines.append(f"  --color-on-primary: {readable_text(c['primary'], c['text'], c['background'])};")
    for i, v in enumerate(t["palette"], 1):
        lines.append(f"  --palette-{i}: {v};")
    for i, v in enumerate(sequential(7, t["sequential_base"]), 1):
        lines.append(f"  --seq-{i}: {v};")
    d = t["diverging"]
    for i, v in enumerate(diverging(7, d["low"], d["high"], d["mid"]), 1):
        lines.append(f"  --div-{i}: {v};")
    lines.append(f"  --font-heading: {f['web_heading']};")
    lines.append(f"  --font-body: {f['web']};")
    for k, v in t["web"].items():
        lines.append(f"  --fs-{k}: {v / 16:.4g}rem;")
    g = t["grid"]
    lines.append(f"  --grid-columns: {g.get('columns', 12)};")
    lines.append(f"  --chart-grid: {t['charts']['gridlines']};")
    lines.append(f"  --chart-axis: {t['charts']['axis']};")
    lines.append("}")
    return "\n".join(lines) + "\n"


def mpl_style(t: dict) -> dict:
    c, ch = t["colors"], t["charts"]
    body = t["fonts"]["body"]
    fb = (t.get("fonts") or {}).get("fallbacks", {}).get("body", []) if isinstance(t.get("fonts"), dict) else []
    rc = {
        "font.family": "sans-serif",
        "font.sans-serif": [body] + list(fb) + ["DejaVu Sans"],
        "font.size": ch.get("font_size_pt", 10),
        "text.color": c["text"],
        "axes.labelcolor": c["text"],
        "axes.edgecolor": ch["axis"],
        "axes.facecolor": c["background"],
        "figure.facecolor": c["background"],
        "axes.grid": True,
        "axes.grid.axis": "y",
        "grid.color": ch["gridlines"],
        "grid.linewidth": 0.8,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.titlesize": ch.get("font_size_pt", 10) + 3,
        "axes.titleweight": "bold",
        "axes.titlelocation": "left",
        "xtick.color": ch["axis"],
        "ytick.color": ch["axis"],
        "legend.frameon": False,
        "savefig.dpi": 200,
        "savefig.bbox": "tight",
    }
    return {"profil": t["name"], "rcParams": rc, "palette": t["palette"],
            "highlight": c.get(ch.get("highlight", "primary"), c["primary"]),
            "context_series": ch["context_series"],
            "anvandning": "import json, matplotlib.pyplot as plt; from cycler import cycler; s = json.load(open('profil-matplotlib.json')); "
                          "plt.rcParams.update(s['rcParams']); plt.rcParams['axes.prop_cycle'] = cycler(color=s['palette'])"}


def mplstyle_text(style: dict) -> str:
    out = [f"# matplotlib-stil för {style['profil']} (Skillverket, grafisk-profil)"]
    for k, v in style["rcParams"].items():
        if isinstance(v, list):
            v = ", ".join(v)
        elif isinstance(v, bool):
            v = str(v)
        out.append(f"{k}: {str(v).lstrip('#') if str(v).startswith('#') else v}")
    out.append("axes.prop_cycle: cycler('color', [{}])".format(", ".join(f"'{p.lstrip('#')}'" for p in style["palette"])))
    return "\n".join(out) + "\n"


# ------------------------------------------------------------------ export: HTML-stilguide

def _swatch_card(name, hexv, usage, t):
    c = t["colors"]
    on = readable_text(hexv, c["text"], "#FFFFFF")
    r_bg = contrast_ratio(hexv, c["background"])
    r_on = contrast_ratio(on, hexv)
    lvl = wcag_level(r_bg)
    grafik = "klarar 3:1 som grafik" if r_bg >= 3 else "under 3:1 som grafik"
    if name in {"background", "panel"}:
        return (f'<figure class="swatch"><div class="chip" style="background:{hexv};color:{on}">'
                f'<span>{html.escape(name)}</span><span class="mono">{hexv.upper()}</span></div>'
                f'<figcaption><strong>{html.escape(usage)}</strong><br>Bakgrundsfärg – används inte för text eller grafik.<br>'
                f'Brödtext på färgen: {str(contrast_ratio(c["text"], hexv)).replace(".", ",")}:1 '
                f'({wcag_level(contrast_ratio(c["text"], hexv))})</figcaption></figure>')
    return (f'<figure class="swatch"><div class="chip" style="background:{hexv};color:{on}">'
            f'<span>{html.escape(name)}</span><span class="mono">{hexv.upper()}</span></div>'
            f'<figcaption><strong>{html.escape(usage)}</strong><br>'
            f'Mot bakgrund {str(r_bg).replace(".", ",")}:1 – text: {lvl}, {grafik}.<br>'
            f'Text på färgen: {"mörk" if on == c["text"] else "vit"} ({str(r_on).replace(".", ",")}:1)</figcaption></figure>')


def _bar_chart_svg(t: dict) -> str:
    """Litet exempeldiagram i ren SVG: markerad serie i primärfärg, övriga i kontextfärg, direktetiketter."""
    c, ch = t["colors"], t["charts"]
    data = [("Område A", 62), ("Område B", 48), ("Område C", 81), ("Område D", 55), ("Område E", 39)]
    w, h, left, top, bar_h, gap = 560, 230, 110, 34, 26, 12
    scale = (w - left - 60) / 100
    parts = [f'<svg viewBox="0 0 {w} {h}" role="img" aria-labelledby="dtitle ddesc" class="chart">',
             '<title id="dtitle">Exempeldiagram med påhittade värden</title>',
             '<desc id="ddesc">Liggande stapeldiagram med fem områden. Område C är markerat med 81. '
             'Övriga: A 62, B 48, D 55, E 39. Påhittade värden.</desc>',
             f'<text x="0" y="16" font-weight="700" fill="{c["text"]}" style="font-family:var(--font-heading)">'
             'Område C har högst andel</text>']
    for i in range(0, 101, 25):
        x = left + i * scale
        parts.append(f'<line x1="{x:.1f}" y1="{top - 6}" x2="{x:.1f}" y2="{top + 5 * (bar_h + gap)}" stroke="{ch["gridlines"]}"/>')
        parts.append(f'<text x="{x:.1f}" y="{top + 5 * (bar_h + gap) + 14}" font-size="11" text-anchor="middle" fill="{ch["axis"]}">{i}</text>')
    for i, (lab, v) in enumerate(data):
        y = top + i * (bar_h + gap)
        col = c["primary"] if lab == "Område C" else ch["context_series"]
        parts.append(f'<text x="{left - 10}" y="{y + bar_h * 0.68:.1f}" font-size="13" text-anchor="end" fill="{c["text"]}">{lab}</text>')
        parts.append(f'<rect x="{left}" y="{y}" width="{v * scale:.1f}" height="{bar_h}" fill="{col}"/>')
        parts.append(f'<text x="{left + v * scale + 6:.1f}" y="{y + bar_h * 0.68:.1f}" font-size="13" '
                     f'font-weight="{700 if lab == "Område C" else 400}" fill="{c["text"]}">{v} %</text>')
    parts.append("</svg>")
    return "".join(parts)


def export_html(t: dict, errors: list[str], warnings: list[str], rows: list[dict]) -> str:
    c, f = t["colors"], t["fonts"]
    esc = html.escape
    css_vars = export_css(t)
    usage = {"primary": "Primär – rubriker, nyckeltal, markerad serie", "secondary": "Sekundär – kompletterande markering",
             "accent": "Accent – ytor och tunna markeringar", "text": "Text – brödtext", "muted": "Dämpad – källor, fotnoter",
             "background": "Bakgrund", "panel": "Panel – faktarutor och kort", "link": "Länk"}
    swatches = "".join(_swatch_card(k, v, usage.get(k, k), t) for k, v in c.items())
    pal = "".join(
        f'<div class="pal"><div class="pchip" style="background:{p}"></div>'
        f'<div class="pchip sim" style="background:{simulate_cvd(p, "deutan")}" title="deuteranopi"></div>'
        f'<div class="pchip sim" style="background:{simulate_cvd(p, "protan")}" title="protanopi"></div>'
        f'<span class="mono">{i}. {p.upper()}</span></div>' for i, p in enumerate(t["palette"], 1))
    seq = "".join(f'<div style="background:{x}" title="{x}"></div>' for x in sequential(7, t["sequential_base"]))
    d = t["diverging"]
    div = "".join(f'<div style="background:{x}" title="{x}"></div>' for x in diverging(7, d["low"], d["high"], d["mid"]))
    type_rows = []
    for key, label, fam in [("h1", "Rubrik 1", "var(--font-heading)"), ("h2", "Rubrik 2", "var(--font-heading)"),
                            ("h3", "Rubrik 3", "var(--font-heading)"), ("body", "Brödtext", "var(--font-body)"),
                            ("small", "Liten text, källa", "var(--font-body)")]:
        px = t["web"][key]
        doc_pt = t["doc"].get(key, t["doc"].get("body"))
        weight = 700 if key.startswith("h") else 400
        sample = "Så fördelas resurserna mellan områdena" if key.startswith("h") else \
            "Brödtexten ska vara lätt att läsa på skärm och papper, med 50–75 tecken per rad."
        type_rows.append(f'<div class="type-row"><div class="type-meta">{label}<br><span class="mono">{px} px · '
                         f'Word {str(doc_pt).replace(".", ",")} pt</span></div><div style="font-family:{fam};'
                         f'font-size:{px}px;font-weight:{weight};line-height:1.25">{sample}</div></div>')
    contrast_rows = "".join(
        f'<tr><td>{esc(r["forgrund"])}</td><td><span class="dot" style="background:{r["fg"]}"></span>{r["fg"].upper()}</td>'
        f'<td>{esc(r["bakgrund"])}</td><td class="num">{str(r["kontrast"]).replace(".", ",")}:1</td>'
        f'<td class="num">{str(r["krav"]).replace(".", ",")}:1 ({r["typ"]})</td>'
        f'<td>{"Godkänd" if r["ok"] else "<strong class=bad>Underkänd</strong>"}</td></tr>' for r in rows)
    issues = "".join(f'<li class="bad">Fel: {esc(e)}</li>' for e in errors) + \
        "".join(f"<li>{esc(w)}</li>" for w in warnings) or "<li>Inga anmärkningar.</li>"
    logo = t["logo"]
    tone = t["tone"]
    do = "".join(f"<li>{esc(x)}</li>" for x in t["do"]) or "<li>–</li>"
    dont = "".join(f"<li>{esc(x)}</li>" for x in t["dont"]) or "<li>–</li>"
    fict = '<p class="badge">Fiktiv profil – endast för demonstration</p>' if t["fictional"] else ""
    src = t["source"]
    src_line = " · ".join(esc(str(v)) for v in [src.get("document"), src.get("version_or_date"), src.get("owner")] if v)
    on_primary = readable_text(c["primary"], c["text"], "#FFFFFF")
    return f"""<!DOCTYPE html>
<html lang="sv">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Stilguide – {esc(t['name'])}</title>
<style>
{css_vars}
* {{ box-sizing: border-box; }}
body {{ margin: 0; font-family: var(--font-body); color: var(--color-text); background: var(--color-background);
  font-size: var(--fs-body); line-height: 1.55; }}
header.hero {{ background: var(--color-primary); color: {on_primary}; padding: 56px 0 44px; }}
.wrap {{ max-width: 1180px; margin: 0 auto; padding: 0 40px; }}
.hero h1 {{ font-family: var(--font-heading); font-size: var(--fs-h1); margin: 0 0 8px; line-height: 1.1; }}
.hero p {{ margin: 0; max-width: 60ch; opacity: .92; }}
.badge {{ display: inline-block; margin-top: 18px !important; padding: 4px 12px; border: 1.5px solid currentColor;
  font-size: var(--fs-small); letter-spacing: .04em; text-transform: uppercase; }}
nav.toc {{ border-bottom: 1px solid var(--chart-grid); background: var(--color-panel); }}
nav.toc ol {{ display: flex; flex-wrap: wrap; gap: 6px 28px; list-style: none; margin: 0; padding: 14px 0; font-size: var(--fs-small); }}
nav.toc a {{ color: var(--color-link); }}
section {{ padding: 48px 0 8px; }}
h2 {{ font-family: var(--font-heading); font-size: var(--fs-h2); color: var(--color-primary); margin: 0 0 6px; }}
h2 + .lead {{ color: var(--color-muted); margin: 0 0 24px; max-width: 70ch; }}
h3 {{ font-family: var(--font-heading); font-size: var(--fs-h3); margin: 28px 0 10px; }}
.mono {{ font-family: ui-monospace, Menlo, Consolas, monospace; font-size: .85em; }}
.swatches {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(250px, 1fr)); gap: 22px; }}
.swatch {{ margin: 0; border: 1px solid var(--chart-grid); background: var(--color-background); }}
.chip {{ height: 120px; padding: 14px; display: flex; flex-direction: column; justify-content: space-between; font-weight: 700; }}
.swatch figcaption {{ padding: 12px 14px; font-size: var(--fs-small); color: var(--color-muted); line-height: 1.45; }}
.swatch figcaption strong {{ color: var(--color-text); }}
.pal {{ display: grid; grid-template-columns: 90px 42px 42px 1fr; align-items: center; gap: 8px; margin-bottom: 8px; }}
.pchip {{ height: 42px; }} .pchip.sim {{ height: 42px; }}
.pal-head {{ display: grid; grid-template-columns: 90px 42px 42px 1fr; gap: 8px; font-size: 12px; color: var(--color-muted); margin-bottom: 6px; }}
.scale {{ display: grid; grid-template-columns: repeat(7, 1fr); height: 46px; margin-bottom: 6px; border: 1px solid var(--chart-grid); }}
.two {{ display: grid; grid-template-columns: 1fr 1fr; gap: 48px; }}
.type-row {{ display: grid; grid-template-columns: 190px 1fr; gap: 24px; padding: 16px 0; border-top: 1px solid var(--chart-grid); align-items: baseline; }}
.type-meta {{ font-size: var(--fs-small); color: var(--color-muted); }}
.cards {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 22px; }}
.kpi {{ border-top: 4px solid var(--color-primary); background: var(--color-panel); padding: 18px 20px; }}
.kpi .v {{ font-family: var(--font-heading); font-size: 44px; font-weight: 700; color: var(--color-primary); line-height: 1; }}
.kpi .l {{ font-size: var(--fs-small); color: var(--color-text); margin-top: 8px; }}
.fact {{ background: var(--color-panel); border-left: 6px solid var(--color-primary); padding: 18px 22px; }}
.fact h4 {{ margin: 0 0 6px; font-family: var(--font-heading); color: var(--color-primary); font-size: var(--fs-h3); }}
blockquote {{ margin: 0; padding: 4px 0 4px 22px; border-left: 4px solid var(--color-accent);
  font-family: var(--font-heading); font-size: var(--fs-h3); color: var(--color-primary); font-style: italic; }}
.btn {{ display: inline-block; background: var(--color-primary); color: {on_primary}; padding: 10px 18px; text-decoration: none; font-weight: 700; }}
.mark {{ background: var(--color-accent); color: {readable_text(c['accent'], c['text'], '#FFFFFF')}; padding: 0 4px; }}
.chart {{ width: 100%; max-width: 560px; font-family: var(--font-body); }}
.logo-demo {{ display: flex; gap: 40px; align-items: center; }}
.clear {{ position: relative; padding: 28px; border: 1.5px dashed var(--color-secondary); }}
.clear .ph {{ width: 180px; height: 64px; border: 1.5px solid var(--color-muted); display: grid; place-items: center;
  color: var(--color-muted); font-size: var(--fs-small); background: repeating-linear-gradient(45deg, transparent 0 8px, var(--color-panel) 8px 16px); }}
.clear span {{ position: absolute; font-size: 11px; color: var(--color-secondary); }}
.dodont {{ display: grid; grid-template-columns: 1fr 1fr; gap: 28px; }}
.dodont > div {{ padding: 18px 22px; border-top: 5px solid; background: var(--color-panel); }}
.dodont .do {{ border-color: var(--color-primary); }} .dodont .dont {{ border-color: var(--color-secondary); }}
.dodont h3 {{ margin-top: 0; }}
table {{ border-collapse: collapse; width: 100%; font-size: var(--fs-small); }}
th, td {{ text-align: left; padding: 8px 10px; border-bottom: 1px solid var(--chart-grid); }}
th {{ border-bottom: 2px solid var(--color-text); }}
td.num, th.num {{ text-align: right; font-variant-numeric: tabular-nums; }}
.dot {{ display: inline-block; width: 12px; height: 12px; margin-right: 6px; vertical-align: -1px; border: 1px solid #0003; }}
.bad {{ color: var(--color-secondary); }}
ul.issues li {{ margin-bottom: 6px; }}
footer {{ margin-top: 56px; padding: 26px 0 40px; border-top: 1px solid var(--chart-grid); color: var(--color-muted); font-size: var(--fs-small); }}
@media (max-width: 800px) {{ .two, .dodont, .cards {{ grid-template-columns: 1fr; }} .type-row {{ grid-template-columns: 1fr; }} }}
</style>
</head>
<body>
<header class="hero"><div class="wrap">
<h1>Stilguide – {esc(t['name'])}</h1>
<p>{esc(t['description'])}</p>
{fict}
</div></header>
<nav class="toc" aria-label="Innehåll"><div class="wrap"><ol>
<li><a href="#farger">Färger</a></li><li><a href="#diagram">Diagramfärger</a></li><li><a href="#typografi">Typografi</a></li>
<li><a href="#komponenter">Komponenter</a></li><li><a href="#logotyp">Logotyp</a></li><li><a href="#ton">Ton</a></li>
<li><a href="#gor">Gör och gör inte</a></li><li><a href="#kontrast">Kontrastkontroll</a></li></ol></div></nav>
<main class="wrap">
<section id="farger"><h2>Färger</h2>
<p class="lead">Varje färg visas med kontrast mot bakgrunden enligt WCAG 2.2. Text kräver 4,5:1 (stor text 3:1), grafiska objekt 3:1.</p>
<div class="swatches">{swatches}</div></section>
<section id="diagram"><h2>Diagramfärger</h2>
<p class="lead">Kategoriska färger i användningsordning, med simulering av de vanligaste formerna av nedsatt färgseende. Använd direktetiketter så att färgen aldrig är enda bäraren av information.</p>
<div class="two"><div><div class="pal-head"><span>Färg</span><span>Deutan</span><span>Protan</span><span>Ordning och kod</span></div>{pal}
<h3>Sekventiell skala</h3><div class="scale">{seq}</div>
<h3>Divergerande skala</h3><div class="scale">{div}</div></div>
<div><h3 style="margin-top:0">Exempel: en serie i fokus</h3>{_bar_chart_svg(t)}
<p style="font-size:var(--fs-small);color:var(--color-muted)">Källa: påhittade värden för illustration.</p></div></div></section>
<section id="typografi"><h2>Typografi</h2>
<p class="lead">Rubriker: {esc(f['heading'])}. Brödtext: {esc(f['body'])}. Webb: <span class="mono">{esc(f['web'])}</span>.</p>
{''.join(type_rows)}</section>
<section id="komponenter"><h2>Komponenter</h2>
<p class="lead">Byggstenar som återkommer i rapporter, presentationer och webb.</p>
<div class="cards"><div class="kpi"><div class="v">74 %</div><div class="l">Nyckeltal med etikett under – påhittat värde</div></div>
<div class="fact"><h4>Faktaruta</h4>Tonad panel med kantlinje i primärfärg. För definitioner och korta fakta.</div>
<div><blockquote>Ett framhävt citat bär en tanke, inte en siffra.</blockquote>
<p style="margin-top:22px"><a class="btn" href="#komponenter">Primär knapp</a> &nbsp; <span class="mark">markering</span></p></div></div></section>
<section id="logotyp"><h2>Logotyp</h2>
<p class="lead">Stilguiden innehåller ingen logotyp. Rutan nedan är en platshållare som visar regler för placering och frizon.</p>
<div class="logo-demo"><div class="clear"><span style="top:6px;left:8px">frizon</span><div class="ph">Logotyp (platshållare)</div></div>
<ul><li><strong>Placering:</strong> {esc(str(logo.get('placement', '–')))}</li>
<li><strong>Frizon:</strong> {esc(str(logo.get('clear_space', '–')))}</li>
<li><strong>Minsta bredd:</strong> {esc(str(logo.get('min_width_mm', '–')))} mm</li>
{''.join(f'<li>{esc(r)}</li>' for r in logo.get('rules', []))}</ul></div></section>
<section id="ton"><h2>Ton</h2><p class="lead">{esc(str(tone.get('voice', '–')))}</p>
<div class="two"><div><h3>Använd</h3><ul>{''.join(f'<li>{esc(x)}</li>' for x in tone.get('use', [])) or '<li>–</li>'}</ul></div>
<div><h3>Undvik</h3><ul>{''.join(f'<li>{esc(x)}</li>' for x in tone.get('avoid', [])) or '<li>–</li>'}</ul></div></div></section>
<section id="gor"><h2>Gör och gör inte</h2>
<div class="dodont"><div class="do"><h3>Gör</h3><ul>{do}</ul></div><div class="dont"><h3>Gör inte</h3><ul>{dont}</ul></div></div></section>
<section id="kontrast"><h2>Kontrastkontroll</h2>
<p class="lead">Resultat från <span class="mono">profil.py validera</span>. Underkända par får inte användas för text.</p>
<table><thead><tr><th>Förgrund</th><th>Färg</th><th>Bakgrund</th><th class="num">Kontrast</th><th class="num">Krav</th><th>Resultat</th></tr></thead>
<tbody>{contrast_rows}</tbody></table>
<h3>Anmärkningar</h3><ul class="issues">{issues}</ul></section>
</main>
<footer><div class="wrap">Genererad av Skillverkets skill grafisk-profil. Profilens källa: {src_line or 'ej angiven'}.
Version {esc(str(t['version']))}. Kontrollera alltid mot organisationens egen grafiska manual.</div></footer>
</body>
</html>
"""


# ------------------------------------------------------------------ huvudprogram

def main(argv=None):
    ap = argparse.ArgumentParser(
        description="Validera en grafisk profil (JSON) och exportera den till PowerPoint-tema, Word-formatmallar, "
                    "CSS-variabler, matplotlib-stil och HTML-stilguide.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    v = sub.add_parser("validera", help="Kontrollera kontrast, färgseende, typsnitt och obligatoriska fält.")
    v.add_argument("profil", help="Profil i JSON (se templates/profil-mall.json).")
    v.add_argument("--json", action="store_true", help="Skriv resultatet som JSON.")
    e = sub.add_parser("exportera", help="Skriv mallar och stilfiler från profilen.")
    e.add_argument("profil")
    e.add_argument("--ut", required=True, help="Utkatalog (skapas om den saknas).")
    e.add_argument("--format", default="alla", help=f"Kommaseparerat: {','.join(FORMATS)} eller alla (standard).")
    e.add_argument("--namn", default=None, help="Filnamnsprefix (standard: profilens namn i gemener).")
    args = ap.parse_args(argv)

    p = load(args.profil)
    errors, warnings, rows = validate(p)
    if args.cmd == "validera":
        print_validation(args.profil, errors, warnings, rows, args.json)
        return 1 if errors else 0

    if errors:
        print_validation(args.profil, errors, warnings, rows)
        print("Exporten avbröts: rätta felen först.")
        return 1
    t = tokens(p)
    out = Path(args.ut)
    out.mkdir(parents=True, exist_ok=True)
    prefix = args.namn or re.sub(r"[^a-z0-9]+", "-", t["name"].lower().replace("å", "a").replace("ä", "a").replace("ö", "o")).strip("-") or "profil"
    fmts = FORMATS if args.format in {"alla", "all"} else [x.strip() for x in args.format.split(",")]
    unknown = [x for x in fmts if x not in FORMATS]
    if unknown:
        sys.exit(f"FEL: okänt format {unknown}. Välj bland {FORMATS}.")
    written, notes = [], []
    if "pptx" in fmts:
        fp = out / f"{prefix}-mall.pptx"
        notes += export_pptx(t, fp)
        written.append(fp)
    if "docx" in fmts:
        fp = out / f"{prefix}-mall.docx"
        notes += export_docx(t, fp)
        written.append(fp)
    if "css" in fmts:
        fp = out / f"{prefix}-tokens.css"
        fp.write_text(export_css(t), encoding="utf-8")
        written.append(fp)
    if "mpl" in fmts:
        style = mpl_style(t)
        fp = out / f"{prefix}-matplotlib.json"
        fp.write_text(json.dumps(style, ensure_ascii=False, indent=2), encoding="utf-8")
        written.append(fp)
        fp2 = out / f"{prefix}.mplstyle"
        fp2.write_text(mplstyle_text(style), encoding="utf-8")
        written.append(fp2)
    if "html" in fmts:
        fp = out / f"{prefix}-stilguide.html"
        fp.write_text(export_html(t, errors, warnings, rows), encoding="utf-8")
        written.append(fp)
    print(f"Profil: {t['name']}{' (fiktiv)' if t['fictional'] else ''}")
    for fp in written:
        print(f"  skrev {fp}")
    for w in warnings:
        print(f"VARNING   {w}")
    for n in dict.fromkeys(notes):
        print(f"OBS       {n}")
    print("Ingen logotyp har bäddats in. Lägg in organisationens egen logotyp manuellt enligt profilens regler.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
