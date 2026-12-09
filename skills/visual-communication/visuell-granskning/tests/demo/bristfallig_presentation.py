#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Demo: skapar en AVSIKTLIGT bristfällig presentation (fiktiv "Exempelkommun") och granskar den.

Bristerna är inplanterade för att visa vad visuell-granskning hittar: saknad rubrik, textvägg,
versaler, låg kontrast, trunkerad axel, färger som förväxlas, överlappande text, form utanför
bilden, nästan-linjerade kanter, liten text, fel läsordning, saknad alt-text, cirkeldiagram som
inte summerar till 100 %, tabell utan rubrikrad och siffror som avviker från källunderlaget.
Alla siffror är fiktiva.

Användning (från skillpaketets rot):
    python tests/demo/bristfallig_presentation.py --out UTMAPP
Skriver UTMAPP/bristfallig.pptx, granskning.json, granskning.md och granskning.html.
"""
from __future__ import annotations

import argparse
import io
import sys
from pathlib import Path

from lxml import etree
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

TEXTVAGG = ("Under året har förvaltningen arbetat vidare med uppdraget att utveckla verksamheten i enlighet med "
            "nämndens mål och den av fullmäktige beslutade budgeten. Arbetet har bedrivits i nära samverkan med "
            "andra förvaltningar, civilsamhällets organisationer och regionen. Särskilt fokus har legat på att "
            "förbättra tillgängligheten, korta handläggningstiderna och stärka den digitala servicen till invånarna. "
            "Samtidigt har verksamheten påverkats av ökade kostnader för lokaler, energi och personal, vilket har "
            "inneburit att vissa planerade satsningar har skjutits upp till kommande år. Förvaltningen bedömer att "
            "de långsiktiga målen fortfarande är möjliga att nå om nuvarande arbetssätt utvecklas vidare och om "
            "resurserna fördelas efter behov i hela kommunen under den kommande planeringsperioden.")


def tb(slide, x, y, w, h, text, size=18, color="1A1A1A", bold=False, name=None):
    s = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    s.text_frame.word_wrap = True
    s.text_frame.text = text
    for p in s.text_frame.paragraphs:
        for r in p.runs:
            r.font.size, r.font.bold = Pt(size), bold
            r.font.color.rgb = RGBColor.from_string(color)
    if name:
        s.name = name
    return s


def build(path: Path):
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    L_TITLE, L_CONTENT, L_TITLEONLY, L_BLANK = (prs.slide_layouts[i] for i in (0, 1, 5, 6))

    # 1 Titelbild: undertitel med låg kontrast
    s = prs.slides.add_slide(L_TITLE)
    s.shapes.title.text = "Verksamhetsuppföljning 2025"
    s.shapes.title.left, s.shapes.title.top = Inches(1.2), Inches(2.0)
    s.shapes.title.width, s.shapes.title.height = Inches(10.9), Inches(1.6)
    sub = s.placeholders[1]
    sub.left, sub.top, sub.width, sub.height = Inches(1.2), Inches(3.8), Inches(10.9), Inches(1.2)
    sub.text = "Exempelkommun – fiktiva siffror för demonstration"
    sub.text_frame.paragraphs[0].runs[0].font.color.rgb = RGBColor(0xC8, 0xC8, 0xC8)

    # 2 Ingen rubrik, textvägg i versaler och 13 pt
    s = prs.slides.add_slide(L_BLANK)
    tb(s, 0.6, 0.5, 12.1, 1.0, "SAMMANFATTNING AV ÅRETS ARBETE OCH VIKTIGA HÄNDELSER", 24, "1F4E79", True, "Rubrikliknande text")
    tb(s, 0.6, 1.5, 12.1, 4.9, TEXTVAGG + " " + TEXTVAGG, 16, "333333", name="Brödtext")

    # 3 Stapeldiagram med trunkerad axel, rött/grönt, ingen källa, ingen alt-text
    s = prs.slides.add_slide(L_TITLEONLY)
    s.shapes.title.text = "Nöjdheten ökar kraftigt"
    cd = CategoryChartData()
    cd.categories = ["2022", "2023", "2024", "2025"]
    cd.add_series("Hemtjänst", (91.0, 92.5, 93.1, 94.0))
    cd.add_series("Särskilt boende", (90.2, 91.0, 92.4, 92.9))
    gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(1.2), Inches(1.6), Inches(10.9), Inches(5.4), cd)
    gf.name = "Diagram nöjdhet"
    ch = gf.chart
    ch.font.size = Pt(14)
    ch.has_legend, ch.legend.position, ch.legend.include_in_layout = True, XL_LEGEND_POSITION.BOTTOM, False
    va = ch.value_axis
    va.minimum_scale, va.maximum_scale = 89, 95
    va.has_major_gridlines = True
    for ser, col in zip(ch.plots[0].series, ("D62728", "2CA02C")):
        ser.format.fill.solid()
        ser.format.fill.fore_color.rgb = RGBColor.from_string(col)

    # 4 Överlapp, utanför bilden, nästan linjerat, liten text, fel läsordning, flyttad rubrik
    s = prs.slides.add_slide(L_BLANK)
    tb(s, 0.62, 1.55, 5.6, 1.4, "Andelen invånare som är nöjda med servicen har ökat till 78 procent.", 22, name="Påstående A")
    tb(s, 0.66, 2.0, 5.6, 1.6, "Handläggningstiden för bygglov minskade till 41 dagar i snitt, en minskning med 12 %.",
       22, name="Påstående B")
    card = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.0), Inches(1.5), Inches(6.9), Inches(3.2))
    card.name = "Kort utanför"
    card.fill.solid()
    card.fill.fore_color.rgb = RGBColor(0xFF, 0xD1, 0x66)
    card.line.fill.background()
    card.text_frame.text = "Kostnaden per invånare: 52 400 kr (+3,4 procentenheter)"
    for r in card.text_frame.paragraphs[0].runs:
        r.font.size, r.font.color.rgb = Pt(24), RGBColor(0xFF, 0xFF, 0xFF)
    tb(s, 0.6, 6.7, 8, 0.4, "Not: uppgifterna är preliminära och kan komma att revideras efter årsbokslutet.", 9, "777777",
       name="Fotnot")
    t = s.shapes.add_textbox(Inches(0.75), Inches(0.35), Inches(11), Inches(1.0))  # läggs sist → läses sist
    t.name = "Rubrik (textruta)"
    t.text_frame.text = "Resultat i korthet"
    t.text_frame.paragraphs[0].runs[0].font.size = Pt(36)

    # 5 Cirkeldiagram som summerar till 104 %, bild utan alt-text, vit text på gult
    s = prs.slides.add_slide(L_TITLEONLY)
    s.shapes.title.text = "Kostnadsfördelning"
    tt = s.shapes.title
    tt.left, tt.top, tt.width, tt.height = Inches(0.72), Inches(0.42), Inches(11.5), Inches(1.25)
    pdat = CategoryChartData()
    pdat.categories = ["Skola", "Förskola", "Äldreomsorg", "LSS", "IFO", "Kultur", "Fritid", "Övrigt"]
    pdat.add_series("Andel", (0.31, 0.16, 0.22, 0.09, 0.08, 0.06, 0.07, 0.05), number_format="0%")
    pg = s.shapes.add_chart(XL_CHART_TYPE.PIE, Inches(0.8), Inches(1.6), Inches(6.2), Inches(5.4), pdat)
    pg.name = "Cirkeldiagram kostnader"
    pc = pg.chart
    pc.font.size = Pt(12)
    pc.has_legend, pc.legend.position = True, XL_LEGEND_POSITION.RIGHT
    pc.plots[0].has_data_labels = True
    pc.plots[0].data_labels.show_percentage = False
    pc.plots[0].data_labels.show_value = True
    try:
        from PIL import Image, ImageDraw
        im = Image.new("RGB", (480, 320), "#E9EEF3")
        d = ImageDraw.Draw(im)
        d.rectangle((40, 160, 440, 300), fill="#9DB4C8")
        d.polygon([(40, 160), (240, 50), (440, 160)], fill="#5B7A99")
        buf = io.BytesIO()
        im.save(buf, "PNG")
        buf.seek(0)
        pic = s.shapes.add_picture(buf, Inches(7.6), Inches(1.6), Inches(5.0))
        pic.name = "Foto stadshus"
    except ImportError:
        pass
    box = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(7.6), Inches(5.2), Inches(5.0), Inches(1.0))
    box.name = "Gul platta"
    box.fill.solid()
    box.fill.fore_color.rgb = RGBColor(0xF0, 0xE4, 0x42)
    box.line.fill.background()
    box.text_frame.text = "Totalt 2,9 mdkr"
    box.text_frame.paragraphs[0].runs[0].font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    box.text_frame.paragraphs[0].runs[0].font.size = Pt(20)

    # 6 Tabell utan rubrikrad, avvikande siffra mot underlaget
    s = prs.slides.add_slide(L_TITLEONLY)
    s.shapes.title.text = "Befolkning per kommundel"
    rows = [["Kommundel", "2024", "2025", "Förändring"], ["Norra", "12 345", "12 870", "+4,3 %"],
            ["Södra", "8 100", "7 950", "−1,9 %"], ["Centrum", "20 410", "20 408", "0,0 %"],
            ["Hela kommunen", "40 855", "41 228", "+0,9 %"]]
    gt = s.shapes.add_table(5, 4, Inches(1.2), Inches(1.7), Inches(10.9), Inches(3.6))
    gt.name = "Tabell befolkning"
    tbl = gt.table
    tbl.first_row = False
    for r_, row in enumerate(rows):
        for c_, v in enumerate(row):
            tbl.cell(r_, c_).text = v
            tbl.cell(r_, c_).text_frame.paragraphs[0].runs[0].font.size = Pt(16)
    tb(s, 1.2, 5.6, 10, 0.5, "Källa: Exempelkommunens befolkningsregister (fiktivt).", 12, "595959", name="Källrad")
    s.notes_slide.notes_text_frame.text = "Befolkningen ökade med 373 personer."
    prs.save(str(path))


def main():
    ap = argparse.ArgumentParser(description="Skapar och granskar en avsiktligt bristfällig demopresentation.")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    deck = out / "bristfallig.pptx"
    build(deck)
    import granska_pptx
    return granska_pptx.main([str(deck), "--json", str(out / "granskning.json"), "--md", str(out / "granskning.md"),
                              "--html", str(out / "granskning.html"), "--forhandsvisning", str(out / "forhandsvisning"),
                              "--kalla", str(Path(__file__).with_name("underlag.csv"))])


if __name__ == "__main__":
    sys.exit(main())
