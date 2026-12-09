#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Bygger en avsiktligt dålig "innan"-presentation för demonstration och test av presentationsforbattring.

Innehållet är FIKTIVT (Exempelkommun). Presentationen har typiska problem: punktväggar i tre nivåer,
för liten text, låg kontrast, bild utan alt-text, former utanför bilden, överlappande textrutor,
saknad rubrik, ämnesrubriker, många typsnitt och färger, rubriken sist i läsordningen,
diagram utan alt-text och dold bild.

Användning: python bygg_daligt_deck.py --out innan.pptx
"""
from __future__ import annotations

import argparse
import io
import sys
from pathlib import Path

from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE
from pptx.util import Inches, Pt


def picture_bytes() -> io.BytesIO:
    """En enkel genererad bild (ingen extern fil)."""
    from PIL import Image, ImageDraw
    im = Image.new("RGB", (800, 500), "#9DB4C0")
    d = ImageDraw.Draw(im)
    for i in range(0, 800, 40):
        d.rectangle([i, 300 - (i % 160), i + 30, 500], fill="#5C6B73")
    buf = io.BytesIO()
    im.save(buf, format="PNG")
    buf.seek(0)
    return buf


def tb(slide, x, y, w, h, text, size, color="000000", font="Calibri", bold=False):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    paras = text if isinstance(text, list) else [text]
    for i, item in enumerate(paras):
        lvl, t = item if isinstance(item, tuple) else (0, item)
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.level = lvl
        r = p.add_run()
        r.text = t
        r.font.size, r.font.name, r.font.bold = Pt(size), font, bold
        r.font.color.rgb = RGBColor.from_string(color)
    return box


def build(out: Path):
    prs = Presentation()  # 4:3 som i många äldre mallar
    title_layout, content_layout, blank = prs.slide_layouts[0], prs.slide_layouts[1], prs.slide_layouts[6]

    s = prs.slides.add_slide(title_layout)
    s.shapes.title.text = "Lägesrapport"
    s.placeholders[1].text = "Digitaliseringsprogrammet, Exempelkommun (FIKTIVT EXEMPEL) – oktober 2026"

    s = prs.slides.add_slide(content_layout)
    s.shapes.title.text = "Bakgrund"
    body = s.placeholders[1].text_frame
    items = [(0, "Programmet startade 2024 efter beslut i kommunstyrelsen"), (1, "Budget 12 mnkr över tre år"),
             (2, "Varav 4 mnkr för e-tjänster och 3 mnkr för infrastruktur och resten för förvaltning"),
             (0, "Styrgrupp med alla förvaltningschefer"), (1, "Möten varannan månad"),
             (0, "Fem delprojekt"), (1, "E-tjänster"), (1, "Digital post"), (1, "Ny intranätplattform"),
             (1, "Automatisering av ekonomiadministration"), (1, "Kompetenslyft för medarbetare"),
             (0, "Uppföljning sker kvartalsvis till kommunstyrelsen och programmet ska utvärderas 2027")]
    body.text = items[0][1]
    for lvl, t in items[1:]:
        p = body.add_paragraph()
        p.text, p.level = t, lvl
    for p in body.paragraphs:
        for r in p.runs:
            r.font.size = Pt(14)

    s = prs.slides.add_slide(blank)  # ingen rubrik, låg kontrast, för liten text, utanför bilden
    tb(s, 0.5, 0.4, 9, 0.8, "Status per delprojekt", 28, color="BBBBBB", font="Comic Sans MS", bold=True)
    tb(s, 0.5, 1.4, 4.5, 4.5, [
        "E-tjänster: 14 av 20 planerade e-tjänster är i drift. Två är försenade på grund av leverantörsbyte.",
        "Digital post: anslutning klar för fyra förvaltningar, övriga under 2027.",
        "Intranät: upphandling avbruten, ny upphandling startar i januari.",
        "Ekonomi: robot för leverantörsfakturor i drift sedan juni.",
        "Kompetens: 310 medarbetare har gått grundutbildningen."], 10, color="999999", font="Times New Roman")
    tb(s, 4.6, 1.3, 4.8, 2.2, "Risk: Budgeten för intranätet kan överskridas med upp till 1,5 mnkr om den nya "
       "upphandlingen drar ut på tiden.", 16, color="FF0000", font="Arial Black")
    note = s.shapes.add_shape(1, Inches(8.4), Inches(5.6), Inches(2.6), Inches(1.4))
    note.fill.solid()
    note.fill.fore_color.rgb = RGBColor(0x2E, 0x7D, 0x32)
    note.text_frame.text = "OBS! Se bilaga 3"
    note.text_frame.paragraphs[0].runs[0].font.color.rgb = RGBColor(0xC6, 0x28, 0x28)
    note.text_frame.paragraphs[0].runs[0].font.size = Pt(18)

    s = prs.slides.add_slide(content_layout)  # bild utan alt-text, överlapp och rubriken sist i läsordningen
    s.placeholders[1].text_frame.text = "Medarbetarna har tagit emot utbildningen väl och fler vill gå vidare."
    s.shapes.add_picture(picture_bytes(), Inches(0.6), Inches(3.0), Inches(4.6), Inches(2.9))
    tb(s, 4.2, 3.4, 5.0, 1.6, "Enkät: 86 procent av deltagarna tyckte att utbildningen var användbar "
       "(fiktiv uppgift).", 18, color="1F1F1F", font="Georgia")
    title = s.shapes.title
    title.text = "Kompetens"
    sp = title._element
    tree = sp.getparent()
    tree.remove(sp)
    tree.append(sp)

    s = prs.slides.add_slide(content_layout)
    s.shapes.title.text = "Ekonomi"
    s.placeholders[1].text_frame.text = "Utfall per år (mnkr, fiktiva uppgifter)"
    cd = CategoryChartData()
    cd.categories = ["2024", "2025", "2026 (prognos)"]
    cd.add_series("Budget", (4.0, 4.0, 4.0))
    cd.add_series("Utfall", (3.1, 4.4, 4.9))
    s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(0.8), Inches(2.6), Inches(8.4), Inches(4.2), cd)

    s = prs.slides.add_slide(content_layout)
    s.shapes.title.text = "Ekonomi"
    s.placeholders[1].text_frame.text = "Klicka här för att lägga till text"
    s._element.set("show", "0")
    s.notes_slide.notes_text_frame.text = "Intern kommentar: leverantören har varit svår att samarbeta med."

    s = prs.slides.add_slide(content_layout)
    s.shapes.title.text = "Frågor?"
    prs.core_properties.title = "Lägesrapport digitalisering (fiktiv)"
    out.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(out))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description="Bygger en avsiktligt dålig demonstrationspresentation (fiktiv).")
    ap.add_argument("--out", required=True, help="utfil (.pptx)")
    a = ap.parse_args(argv)
    print(f"Skrev {build(Path(a.out))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
