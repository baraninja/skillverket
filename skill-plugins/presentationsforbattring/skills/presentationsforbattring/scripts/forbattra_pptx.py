#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Gör säkra, automatiska förbättringar i en befintlig PowerPoint-presentation och sparar en NY fil.

Rättningar (var och en kan stängas av):
- höjer text under minsta teckenstorlek (standard 12 pt; 18 pt för brödtext med --brodtext-pt 18),
- ensar typsnitt till temats rubrik- och brödtypsnitt (eller ett angivet typsnitt),
- flyttar in former som ligger utanför bilden,
- byter textfärg till mörk eller ljus där kontrasten mot en enfärgad bakgrund är för låg (WCAG 2.2),
- tar bort tomma platshållare (visas som "Klicka för att lägga till …" och förvirrar skärmläsare),
- markerar bilder utan alt-text med texten "[ALT-TEXT SAKNAS]" (bara med --markera-alt).

Skriptet ändrar inte innehåll, ordning eller budskap. Originalfilen skrivs aldrig över.
Allt som ändras listas i en logg (Markdown eller JSON).

Användning:
    python forbattra_pptx.py innan.pptx --out efter.pptx --logg andringar.md
    python forbattra_pptx.py innan.pptx --out efter.pptx --typsnitt Calibri --ingen-kontrast

Kräver python-pptx. Inga nätverksanrop. Skillverket, licens Apache-2.0.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
for _p in HERE.parents:
    if (_p / "shared" / "scripts" / "skillverket_design.py").exists():
        sys.path.append(str(_p / "shared" / "scripts"))
        break
try:
    from skillverket_design import contrast_ratio, mix, readable_text
    from analysera_pptx import (FILENAME_ALT, FOOTER_NAMES, FOOTER_TYPES, TITLE_TYPES, Theme, color_of, inherited_size,
                                iter_shapes, shape_fill, slide_bg)
except ImportError as e:  # pragma: no cover
    sys.exit(f"Fel: {e}. skillverket_design.py och analysera_pptx.py ska ligga i samma mapp som skriptet.")
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE_TYPE
from pptx.oxml.ns import qn
from pptx.util import Pt


def main(argv=None):
    ap = argparse.ArgumentParser(description="Säkra automatiska förbättringar av en .pptx – sparas som ny fil.")
    ap.add_argument("pptx", help="presentation att förbättra (ändras inte)")
    ap.add_argument("--out", required=True, help="ny utfil (.pptx)")
    ap.add_argument("--logg", help="logg över ändringar (.md eller .json)")
    ap.add_argument("--min-pt", type=float, default=12, help="minsta teckenstorlek för all text (standard 12)")
    ap.add_argument("--brodtext-pt", type=float, default=None, help="minsta storlek för brödtext utanför sidfot (t.ex. 18)")
    ap.add_argument("--typsnitt", help="ett typsnitt för all text (annars temats rubrik- och brödtypsnitt)")
    ap.add_argument("--behall-typsnitt", action="store_true", help="ensa inte typsnitt")
    ap.add_argument("--ingen-kontrast", action="store_true", help="ändra inte textfärger")
    ap.add_argument("--behall-platshallare", action="store_true", help="ta inte bort tomma platshållare")
    ap.add_argument("--markera-alt", action="store_true", help="skriv [ALT-TEXT SAKNAS] som alt-text där den saknas")
    a = ap.parse_args(argv)
    src, out = Path(a.pptx), Path(a.out)
    if src.resolve() == out.resolve():
        sys.exit("Fel: utfilen får inte vara samma som originalet. Ange ett nytt filnamn med --out.")
    prs = Presentation(str(src))
    theme = Theme(prs)
    sw, sh = prs.slide_width, prs.slide_height
    log: list[dict] = []

    def note(nr, kind, text):
        log.append({"bild": nr, "typ": kind, "andring": text})

    for nr, slide in enumerate(prs.slides, start=1):
        bg = slide_bg(slide, theme)
        for shape in list(iter_shapes(slide.shapes)):
            # tomma platshållare
            if shape.is_placeholder and shape.has_text_frame and not shape.text_frame.text.strip() \
                    and not a.behall_platshallare and shape.placeholder_format.type not in TITLE_TYPES:
                el = shape._element
                el.getparent().remove(el)
                note(nr, "platshållare", f"Tog bort tom platshållare '{shape.name}'.")
                continue
            # utanför bilden
            if shape.left is not None and shape.width is not None and shape.width <= sw and shape.height <= sh:
                nl = min(max(shape.left, 0), sw - shape.width)
                nt = min(max(shape.top, 0), sh - shape.height)
                if (nl, nt) != (shape.left, shape.top):
                    shape.left, shape.top = int(nl), int(nt)
                    note(nr, "position", f"Flyttade in '{shape.name}' inom bilden.")
            # alt-text
            if a.markera_alt and shape.shape_type == MSO_SHAPE_TYPE.PICTURE:
                c = shape._element.find(".//" + qn("p:cNvPr"))
                if not c.get("descr", "").strip() or FILENAME_ALT.search(c.get("descr", "").strip()):
                    c.set("descr", "[ALT-TEXT SAKNAS]")
                    note(nr, "alt-text", f"Markerade '{shape.name}' med [ALT-TEXT SAKNAS] – skriv en riktig alt-text.")
            if not shape.has_text_frame or not shape.text_frame.text.strip():
                continue
            ptype = shape.placeholder_format.type if shape.is_placeholder else None
            footerish = ptype in FOOTER_TYPES or bool(FOOTER_NAMES.search(shape.name or "")) or (shape.top or 0) > sh * 0.9
            is_title = ptype in TITLE_TYPES
            fill = shape_fill(shape, theme) or bg
            raised = recolored = refont = 0
            body_pr = shape.text_frame._txBody.find(qn("a:bodyPr"))
            na = body_pr.find(qn("a:normAutofit")) if body_pr is not None else None
            scale = int(na.get("fontScale")) / 100000 if na is not None and na.get("fontScale") else 1.0
            for p in shape.text_frame.paragraphs:
                for r in p.runs:
                    if not r.text.strip():
                        continue
                    size = r.font.size.pt if r.font.size is not None else inherited_size(shape, p.level, slide)
                    floor = a.min_pt if footerish or is_title or a.brodtext_pt is None else max(a.min_pt, a.brodtext_pt)
                    if size and size * scale < floor:
                        r.font.size = Pt(floor / scale)
                        raised += 1
                    if not a.behall_typsnitt:
                        want = a.typsnitt or (theme.major if is_title else theme.minor)
                        cur = theme.font(r.font.name)
                        if want and cur and cur != want:
                            r.font.name = want
                            refont += 1
                    if not a.ingen_kontrast:
                        rpr = r._r.find(qn("a:rPr"))
                        col = (color_of(rpr, theme) if rpr is not None else None) or theme.scheme("tx1") or "#000000"
                        big = (size or 18) >= 18 or ((size or 18) >= 14 and r.font.bold)
                        if contrast_ratio(col, fill) < (3.0 if big else 4.5):
                            new = readable_text(fill)
                            for step in range(1, 11):  # behåll kulören så långt det går: blanda mot mörkt/ljust
                                cand = mix(col, new, step / 10)
                                if contrast_ratio(cand, fill) >= (3.0 if big else 4.5) + 0.1:
                                    new = cand
                                    break
                            r.font.color.rgb = RGBColor.from_string(new.lstrip("#"))
                            recolored += 1
            if raised:
                note(nr, "teckenstorlek", f"Höjde {raised} textavsnitt i '{shape.name}' till minst {floor:g} pt. Kontrollera att texten ryms.")
            if refont:
                note(nr, "typsnitt", f"Ensade typsnitt i {refont} textavsnitt i '{shape.name}'.")
            if recolored:
                note(nr, "kontrast", f"Bytte textfärg i {recolored} textavsnitt i '{shape.name}' för tillräcklig kontrast mot {fill}.")
    out.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(out))
    Presentation(str(out))  # kontroll: filen går att öppna
    summary: dict[str, int] = {}
    for item in log:
        summary[item["typ"]] = summary.get(item["typ"], 0) + 1
    print(f"Klart: {out} – {len(log)} ändringar ({', '.join(f'{k}: {v}' for k, v in summary.items()) or 'inga'}).")
    print("Originalet är oförändrat. Kontrollera resultatet visuellt: höjd text kan behöva kortas eller bilden delas.")
    if a.logg:
        lp = Path(a.logg)
        lp.parent.mkdir(parents=True, exist_ok=True)
        if lp.suffix == ".json":
            lp.write_text(json.dumps({"fil": src.name, "utfil": out.name, "andringar": log}, ensure_ascii=False, indent=2),
                          encoding="utf-8")
        else:
            lines = [f"# Automatiska ändringar i {src.name}", "", f"Ny fil: {out.name}. Originalet är oförändrat.", "",
                     "| Bild | Typ | Ändring |", "|---|---|---|"]
            lines += [f"| {i['bild']} | {i['typ']} | {i['andring']} |" for i in log]
            lines += ["", "Ändringarna rör bara form. Rubriker, textmängd och struktur behöver arbetas om för hand "
                      "eller via ett specifikationsutkast (analysera_pptx.py --spec-utkast).", ""]
            lp.write_text("\n".join(lines), encoding="utf-8")
        print(f"Skrev {lp}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
