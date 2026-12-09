#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Granska struktur, tillgänglighet och läsbarhet i ett Word-dokument (.docx).

Del av Skillverkets skill dokumentdesign. Licens Apache-2.0.

Kontrollerar:
  - rubrikhierarki (hoppade nivåer, dokument utan rubriker, "falska rubriker" i fet direktformatering)
  - direktformatering i stället för formatmallar
  - tomma stycken som används för luft
  - bilder utan alternativtext
  - tabeller utan rubrikrad (upprepad rubrikrad / tblHeader)
  - dokumentspråk och dokumenttitel (egenskaper)
  - långa meningar och långa stycken
  - kontrast för färgad text mot bakgrund (WCAG 2.2, 1.4.3)

Exempel:
  python granska_docx.py rapport.docx
  python granska_docx.py rapport.docx --json > granskning.json
  python granska_docx.py rapport.docx --mening 30 --stycke 150

Kräver python-docx. Inga nätverksanrop. Filen ändras inte.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
try:
    from skillverket_design import contrast_ratio
except ImportError:  # fristående användning
    def contrast_ratio(a, b):
        def lum(h):
            h = h.lstrip("#")
            r, g, b_ = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
            f = lambda c: c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4  # noqa: E731
            return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b_)
        la, lb = sorted((lum(a), lum(b)), reverse=True)
        return round((la + 0.05) / (lb + 0.05), 2)

try:
    from docx import Document
    from docx.oxml.ns import qn
except ImportError:  # pragma: no cover
    sys.exit("FEL: python-docx saknas.")

HEADING_RE = re.compile(r"^(Heading|Rubrik) ([1-9])$")
SENT_SPLIT = re.compile(r"[.!?]\d*\s+(?=[A-ZÅÄÖ0-9”\"])")


def style_chain_attr(style, getter):
    s = style
    while s is not None:
        v = getter(s)
        if v is not None:
            return v
        s = s.base_style
    return None


def heading_level(par) -> int | None:
    name = par.style.name if par.style is not None else ""
    m = HEADING_RE.match(name)
    if m:
        return int(m.group(2))
    if name in ("Title", "Rubrik"):
        return 0
    ol = par._p.pPr.find(qn("w:outlineLvl")) if par._p.pPr is not None else None
    if ol is not None:
        return int(ol.get(qn("w:val"))) + 1
    return None


def run_color(run, par):
    rpr = run._r.rPr
    if rpr is not None:
        c = rpr.find(qn("w:color"))
        if c is not None and c.get(qn("w:val")) not in (None, "auto"):
            return "#" + c.get(qn("w:val")), "direkt"
    for st in (run.style, par.style):
        col = style_chain_attr(st, lambda s: s.font.color.rgb if s.font is not None and s.font.color is not None
                               and s.font.color.type is not None else None) if st is not None else None
        if col is not None:
            return f"#{col}", "formatmall"
    return None, None


def par_fill(par):
    ppr = par._p.pPr
    if ppr is not None:
        shd = ppr.find(qn("w:shd"))
        if shd is not None and shd.get(qn("w:fill")) not in (None, "auto"):
            return "#" + shd.get(qn("w:fill"))
    st = par.style
    while st is not None:
        sp = st.element.pPr
        if sp is not None:
            shd = sp.find(qn("w:shd"))
            if shd is not None and shd.get(qn("w:fill")) not in (None, "auto"):
                return "#" + shd.get(qn("w:fill"))
        st = st.base_style
    return "#FFFFFF"


def iter_paragraphs(doc):
    """Stycken i brödtexten och i tabellceller, i läsordning."""
    body = doc.element.body
    from docx.table import Table
    from docx.text.paragraph import Paragraph
    for child in body.iterchildren():
        if child.tag == qn("w:p"):
            yield Paragraph(child, doc), None
        elif child.tag == qn("w:tbl"):
            t = Table(child, doc)
            for row in t.rows:
                for cell in row.cells:
                    for p in cell.paragraphs:
                        yield p, t


def review(path: Path, max_sentence=30, max_par=150) -> dict:
    doc = Document(path)
    res = {"fil": str(path), "fel": [], "varningar": [], "info": [], "statistik": {}}
    E, W, I = res["fel"].append, res["varningar"].append, res["info"].append

    # ---- egenskaper och språk
    cp = doc.core_properties
    if not (cp.title or "").strip():
        E("Dokumenttiteln (Arkiv > Egenskaper > Titel) är tom. Skärmläsare och PDF-export visar då filnamnet.")
    lang_default = None
    dd = doc.styles.element.find(qn("w:docDefaults"))
    if dd is not None:
        lang_el = dd.find(f".//{qn('w:lang')}")
        if lang_el is not None:
            lang_default = lang_el.get(qn("w:val"))
    if not lang_default:
        W("Inget standardspråk är satt i formatmallarna. Ange svenska (sv-SE) så att stavningskontroll och skärmläsare fungerar.")
    elif not lang_default.lower().startswith("sv"):
        W(f"Standardspråket är {lang_default}, inte svenska (sv-SE).")
    if cp.language and not cp.language.lower().startswith("sv"):
        I(f"Dokumentegenskapen språk är {cp.language}.")

    # ---- stycken
    levels = []
    empty_runs = 0
    max_empty_run = 0
    empty_total = 0
    direct = Counter()
    fake_headings = []
    long_sent = []
    long_par = []
    low_contrast = []
    words_total = 0
    n_par = 0
    prev_empty = False
    for par, table in iter_paragraphs(doc):
        text = par.text.strip()
        has_drawing = bool(par._p.findall(f".//{qn('w:drawing')}"))
        has_break = any(br.get(qn("w:type")) == "page" for br in par._p.iter(qn("w:br")))
        if table is None:
            if not text and not has_drawing and not has_break and par._p.find(qn("w:sectPr")) is None \
                    and par._p.find(f".//{qn('w:pPr')}/{qn('w:sectPr')}") is None:
                empty_total += 1
                empty_runs = empty_runs + 1 if prev_empty else 1
                max_empty_run = max(max_empty_run, empty_runs)
                prev_empty = True
            else:
                prev_empty = False
        if not text:
            continue
        n_par += 1
        lvl = heading_level(par) if table is None else None
        if lvl is not None:
            levels.append((lvl, text[:60]))
        # direktformatering
        ppr = par._p.pPr
        if ppr is not None:
            for tag, label in [("jc", "justering"), ("spacing", "avstånd"), ("ind", "indrag")]:
                if ppr.find(qn(f"w:{tag}")) is not None and table is None and lvl is None:
                    direct[f"stycke: {label}"] += 1
        runs = [r for r in par.runs if r.text.strip()]
        for r in runs:
            rpr = r._r.rPr
            if rpr is None:
                continue
            for tag, label in [("sz", "teckenstorlek"), ("rFonts", "typsnitt"), ("color", "färg"), ("highlight", "överstrykning")]:
                if rpr.find(qn(f"w:{tag}")) is not None:
                    direct[f"tecken: {label}"] += 1
        if lvl is None and table is None and runs and len(text) < 90 and not text.endswith((".", ":", "?", "!")):
            all_bold = all(r.bold or (r._r.rPr is not None and r._r.rPr.find(qn("w:b")) is not None) for r in runs)
            bigger = any(r.font.size is not None and r.font.size.pt >= 13 for r in runs)
            if all_bold and (bigger or len(text.split()) <= 8) and par.style.name in ("Normal", "Body Text", "Brödtext"):
                fake_headings.append(text[:60])
        # läsbarhet (brödtext)
        if lvl is None and table is None:
            words = text.split()
            words_total += len(words)
            if len(words) > max_par:
                long_par.append(f"{len(words)} ord: \"{text[:60]}…\"")
            for s in SENT_SPLIT.split(text):
                n = len(s.split())
                if n > max_sentence:
                    long_sent.append(f"{n} ord: \"{s[:70]}…\"")
        # kontrast
        bg = par_fill(par)
        for r in runs:
            col, src = run_color(r, par)
            if col and len(col) == 7:
                try:
                    ratio = contrast_ratio(col, bg)
                except ValueError:
                    continue
                size = r.font.size.pt if r.font.size else None
                large = size is not None and (size >= 18 or (size >= 14 and r.bold))
                need = 3.0 if large else 4.5
                if ratio < need:
                    low_contrast.append(f"{col} på {bg} = {ratio}:1 (krav {need}:1, {src}): \"{r.text.strip()[:40]}\"")

    # ---- rubrikhierarki
    if not [lv for lv, _ in levels if lv >= 1]:
        E("Dokumentet saknar rubriker i rubrikformat (Rubrik 1–3). Navigeringsfönstret, innehållsförteckningen och skärmläsare fungerar inte.")
    prev = 0
    for lv, txt in levels:
        if lv == 0:
            continue
        if lv > prev + 1:
            E(f"Rubriknivå hoppar från {prev} till {lv} vid \"{txt}\". Använd Rubrik {prev + 1} i stället.")
        prev = lv
    if sum(1 for lv, _ in levels if lv == 0) > 1:
        W("Formatmallen Titel används mer än en gång. Använd den bara för dokumentets titel.")
    if fake_headings:
        W(f"{len(fake_headings)} stycken ser ut som rubriker men har formatet Normal med fetstil: "
          + "; ".join(f'"{t}"' for t in fake_headings[:5]) + ". Använd rubrikformat.")

    # ---- tomma stycken
    if max_empty_run >= 2:
        W(f"{empty_total} tomma stycken, som mest {max_empty_run} i följd. Använd avstånd före/efter i formatmallen "
          "eller sidbrytning i stället för tomma stycken.")
    elif empty_total > 5:
        I(f"{empty_total} tomma stycken.")

    # ---- direktformatering
    if direct:
        total = sum(direct.values())
        msg = ", ".join(f"{k} {v}" for k, v in direct.most_common())
        (W if total > 20 else I)(f"Direktformatering på {total} ställen ({msg}). Lägg formateringen i formatmallar "
                                 "så blir dokumentet enhetligt och lätt att ändra.")

    # ---- bilder
    no_alt, decorative, n_img = [], 0, 0
    for docpr in doc.element.body.iter(qn("wp:docPr")):
        n_img += 1
        descr = (docpr.get("descr") or "").strip()
        deco = any(child.tag.endswith("decorative") and child.get("val") in ("1", "true")
                   for child in docpr.iter())
        if deco:
            decorative += 1
        elif not descr:
            no_alt.append(docpr.get("name") or f"bild {n_img}")
    if no_alt:
        E(f"{len(no_alt)} av {n_img} bilder saknar alternativtext: {', '.join(no_alt[:6])}.")
    # ---- tabeller
    for i, t in enumerate(doc.tables, 1):
        first = t.rows[0]._tr if t.rows else None
        trpr = first.trPr if first is not None else None
        header = trpr is not None and trpr.find(qn("w:tblHeader")) is not None
        tblpr = t._tbl.tblPr
        style = tblpr.find(qn("w:tblStyle")).get(qn("w:val")) if tblpr is not None and tblpr.find(qn("w:tblStyle")) is not None else ""
        layout = "Layout" in style
        if layout:
            I(f"Tabell {i} är märkt som layouttabell ({style}). Kontrollera att läsordningen blir rätt rad för rad.")
            continue
        if not header:
            W(f"Tabell {i} saknar rubrikrad (Tabelldesign > Upprepa rubrikrader). Skärmläsare kan då inte koppla celler till kolumner.")
        if any(tc.find(f"{qn('w:tcPr')}/{qn('w:vMerge')}") is not None for tc in t._tbl.iter(qn("w:tc"))):
            W(f"Tabell {i} har sammanslagna celler i höjdled, vilket ofta läses fel av skärmläsare.")
        if tblpr is None or tblpr.find(qn("w:tblCaption")) is None:
            I(f"Tabell {i} saknar alternativ rubrik (Tabellegenskaper > Alternativ text).")

    # ---- läsbarhet och kontrast
    if long_sent:
        W(f"{len(long_sent)} meningar har fler än {max_sentence} ord, t.ex. {long_sent[0]}")
    if long_par:
        W(f"{len(long_par)} stycken har fler än {max_par} ord, t.ex. {long_par[0]}")
    if low_contrast:
        E(f"{len(low_contrast)} textavsnitt har för låg kontrast: " + "; ".join(low_contrast[:4]))
    # ---- övrigt
    xml = doc.element.body.xml
    if "TOC \\o" not in xml and "TOC \\" not in xml and len([lv for lv, _ in levels if lv == 1]) >= 4:
        I("Dokumentet har minst fyra huvudrubriker men ingen innehållsförteckning.")
    if doc.sections and not any(p.text.strip() or "PAGE" in p._p.xml for p in doc.sections[0].footer.paragraphs):
        I("Sidfoten saknar sidnummer.")
    res["statistik"] = {"stycken_med_text": n_par, "ord_brodtext": words_total, "rubriker": len(levels),
                        "bilder": n_img, "tabeller": len(doc.tables), "tomma_stycken": empty_total}
    return res


def print_report(res):
    s = res["statistik"]
    print(f"Granskning av {res['fil']}")
    print(f"  {s['stycken_med_text']} stycken, {s['ord_brodtext']} ord brödtext, {s['rubriker']} rubriker, "
          f"{s['bilder']} bilder, {s['tabeller']} tabeller")
    for x in res["fel"]:
        print(f"FEL       {x}")
    for x in res["varningar"]:
        print(f"VARNING   {x}")
    for x in res["info"]:
        print(f"INFO      {x}")
    print(f"\n{len(res['fel'])} fel, {len(res['varningar'])} varningar, {len(res['info'])} upplysningar.")
    print("Skriptet granskar struktur. Innehåll, klarspråk, läsordning i komplexa layouter och PDF-export kräver manuell kontroll.")


def main(argv=None):
    ap = argparse.ArgumentParser(description="Granska struktur, tillgänglighet och läsbarhet i en .docx-fil.")
    ap.add_argument("fil", help="Word-dokument (.docx).")
    ap.add_argument("--mening", type=int, default=30, help="Varna för meningar med fler ord än så (standard 30).")
    ap.add_argument("--stycke", type=int, default=150, help="Varna för stycken med fler ord än så (standard 150).")
    ap.add_argument("--json", action="store_true", help="Skriv resultatet som JSON.")
    args = ap.parse_args(argv)
    p = Path(args.fil)
    if not p.exists():
        sys.exit(f"FEL: hittar inte {p}")
    res = review(p, args.mening, args.stycke)
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        print_report(res)
    return 1 if res["fel"] else 0


if __name__ == "__main__":
    sys.exit(main())
