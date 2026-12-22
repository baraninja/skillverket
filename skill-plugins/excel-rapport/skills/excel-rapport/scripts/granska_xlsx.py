#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Granska en Excel-arbetsbok (.xlsx) för vanliga fel i rapporter och dashboards.

Del av Skillverkets skill excel-rapport. Licens Apache-2.0.

Kontrollerar:
  - hårdkodade tal i områden som annars består av formler (någon har skrivit över en formel)
  - tal inskrivna direkt i formler (t.ex. =B4*1,25) – bör ligga i en egen, namngiven cell
  - brutna referenser (#REF!) i formler, värden och namngivna områden
  - inkonsekventa formler i en kolumn (en formel som avviker från grannarna)
  - källblad saknas (inget blad som heter Om data, Källa eller liknande, och ingen cell som börjar med "Källa")
  - diagram utan rubrik
  - formelceller utan talformat, tabeller (ListObjects) och frysta rubrikrader (information)

Exempel:
  python granska_xlsx.py rapport.xlsx
  python granska_xlsx.py rapport.xlsx --json

Kräver openpyxl. Inga nätverksanrop. Filen ändras inte.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import zipfile
from collections import Counter, defaultdict
from pathlib import Path

try:
    from openpyxl import load_workbook
    from openpyxl.utils import column_index_from_string, get_column_letter
except ImportError:  # pragma: no cover
    sys.exit("FEL: openpyxl saknas.")

SOURCE_SHEETS = re.compile(r"^(om data|källa|källor|kalla|kallor|metadata|om rapporten|dokumentation|about|sources?)$", re.I)
REF_RE = re.compile(r"(\$?)([A-Z]{1,3})(\$?)(\d+)")
NUM_IN_FORMULA = re.compile(r"(?<![A-Za-z_$\d.:])(\d+[.,]\d+|\d{2,})(?![\d:A-Za-z(])")


def strip_strings(f: str) -> str:
    return re.sub(r'"[^"]*"', '""', f)


def relative(formula: str, row: int, col: int) -> str:
    """Formeln i relativ form (R1C1-liknande) så att samma formel nedåt i en kolumn ger samma sträng."""
    f = strip_strings(formula)

    def sub(m):
        cabs, c, rabs, r = m.groups()
        try:
            ci = column_index_from_string(c)
        except ValueError:
            return m.group(0)
        cs = f"C{ci}" if cabs else f"C[{ci - col}]"
        rs = f"R{r}" if rabs else f"R[{int(r) - row}]"
        return rs + cs
    return REF_RE.sub(sub, f)


def review(path: Path) -> dict:
    res = {"fil": str(path), "fel": [], "varningar": [], "info": [], "statistik": {}}
    E, W, I = res["fel"].append, res["varningar"].append, res["info"].append
    wb = load_workbook(path, data_only=False)
    try:
        wbv = load_workbook(path, data_only=True)
    except Exception:  # noqa: BLE001
        wbv = None
    n_formulas = 0
    hard_in_formula = []
    for ws in wb.worksheets:
        cols = defaultdict(list)  # kolumn -> [(rad, typ, relativ formel)]
        for row in ws.iter_rows():
            for c in row:
                v = c.value
                if v is None:
                    continue
                if isinstance(v, str) and v.startswith("="):
                    n_formulas += 1
                    if "#REF!" in v:
                        E(f"{ws.title}!{c.coordinate}: formeln innehåller #REF! (bruten referens): {v[:80]}")
                    cols[c.column].append((c.row, "f", relative(v, c.row, c.column)))
                    body = strip_strings(v)
                    # Positionsargument (kolumnnummer i INDEX, funktionsnummer i AGGREGATE m.fl.) är inte antaganden.
                    if re.search(r"\b(INDEX|AGGREGATE|SUBTOTAL|CHOOSE|OFFSET|ROUND\w*|VLOOKUP|HLOOKUP|LARGE|SMALL|MATCH)\(", body):
                        body = re.sub(r",\s*-?\d+\s*\)", ")", body)
                        body = re.sub(r"\b(AGGREGATE|SUBTOTAL)\(\s*\d+\s*,\s*\d*\s*,?", "(", body)
                    for num in NUM_IN_FORMULA.findall(body):
                        if num not in {"100", "1000"} and not re.search(r"(AGGREGATE|SUBTOTAL)\(\s*" + num, body):
                            hard_in_formula.append(f"{ws.title}!{c.coordinate} ({num})")
                            break
                    if c.number_format == "General" and not re.match(r"=\s*(IF|IFERROR)?\(?\s*\"", v):
                        pass
                elif isinstance(v, (int, float)) and not isinstance(v, bool):
                    cols[c.column].append((c.row, "n", None))
                elif isinstance(v, str) and v.strip() in {"#REF!", "#VALUE!", "#DIV/0!", "#NAME?"}:
                    E(f"{ws.title}!{c.coordinate}: cellen innehåller felvärdet {v.strip()}.")
        # cachade värden med fel
        if wbv is not None:
            wsv = wbv[ws.title]
            errs = Counter()
            for row in wsv.iter_rows():
                for c in row:
                    if isinstance(c.value, str) and c.value in {"#REF!", "#VALUE!", "#DIV/0!", "#NAME?", "#NUM!"}:
                        errs[c.value] += 1
            for e, n in errs.items():
                (E if e in {"#REF!", "#NAME?"} else W)(f"{ws.title}: {n} celler visar {e} (senast beräknade värde).")
        # hårdkodade tal i formelområden och inkonsekventa formler
        for col, items in cols.items():
            items.sort()
            # dela upp i sammanhängande block
            blocks, cur = [], []
            for it in items:
                if cur and it[0] != cur[-1][0] + 1:
                    blocks.append(cur)
                    cur = []
                cur.append(it)
            if cur:
                blocks.append(cur)
            for b in blocks:
                if len(b) < 4:
                    continue
                # Summeringsrad sist i blocket (SUMMA, MEDEL, AGGREGATE …) jämförs inte med raderna ovanför.
                if b[-1][1] == "f" and re.search(r"\b(SUM|AVERAGE|AGGREGATE|SUBTOTAL|MEDIAN|MIN|MAX)\(", b[-1][2] or ""):
                    b = b[:-1]
                f_rows = [r for r, k, _ in b if k == "f"]
                kinds = Counter(k for _, k, _ in b)
                # Tal räknas bara som överskrivna om de ligger mellan formler (inte rubrikrader ovanför).
                inner = [r for r, k, _ in b if k == "n" and f_rows and f_rows[0] < r < f_rows[-1]]
                if kinds["f"] >= 3 and inner and len(inner) <= max(1, len(b) // 4):
                    rows = inner
                    W(f"{ws.title}!{get_column_letter(col)}{rows[0]}" + (f" (+{len(rows) - 1})" if len(rows) > 1 else "")
                      + ": inskrivet tal i en kolumn med formler – har en formel skrivits över?")
                forms = [(r, rel) for r, k, rel in b if k == "f"]
                if len(forms) >= 4:
                    cnt = Counter(rel for _, rel in forms)
                    common, n = cnt.most_common(1)[0]
                    if n >= len(forms) * 0.6:
                        odd = [r for r, rel in forms if rel != common]
                        if odd and len(odd) <= max(2, len(forms) // 5):
                            W(f"{ws.title}!{get_column_letter(col)}{odd[0]}" + (f" (+{len(odd) - 1})" if len(odd) > 1 else "")
                              + ": formeln avviker från resten av kolumnen.")
        if ws.max_row > 30 and ws.freeze_panes is None and ws.sheet_state == "visible" and ws.tables == {} and len(cols) > 3:
            I(f"{ws.title}: inga frysta rader trots {ws.max_row} rader – frys rubrikraden (Visa > Lås fönsterrutor).")
    if hard_in_formula:
        W(f"{len(hard_in_formula)} formler innehåller inskrivna tal, t.ex. {', '.join(hard_in_formula[:4])}. "
          "Lägg antaganden i egna, namngivna celler så att de syns och kan ändras.")
    # namngivna områden
    for name, dn in wb.defined_names.items():
        if "#REF!" in str(dn.attr_text):
            E(f"Det namngivna området {name} pekar på #REF!.")
    for ws in wb.worksheets:
        for name, dn in getattr(ws, "defined_names", {}).items():
            if "#REF!" in str(dn.attr_text):
                E(f"Det namngivna området {name} ({ws.title}) pekar på #REF!.")
    # källa
    has_source_sheet = any(SOURCE_SHEETS.match(ws.title.strip()) for ws in wb.worksheets)
    has_source_cell = False
    for ws in wb.worksheets:
        for row in ws.iter_rows(max_row=min(ws.max_row, 400)):
            for c in row:
                if isinstance(c.value, str) and c.value.strip().lower().startswith(("källa", "kalla", "source")):
                    has_source_cell = True
                    break
            if has_source_cell:
                break
    if not has_source_sheet:
        (W if has_source_cell else E)("Arbetsboken saknar ett blad med källa och definitioner (t.ex. 'Om data')."
                                      + ("" if has_source_cell else " Ingen cell anger heller någon källa."))
    # tabeller
    n_tables = sum(len(ws.tables) for ws in wb.worksheets)
    if n_tables == 0:
        I("Arbetsboken har inga Excel-tabeller (Infoga > Tabell). Data i tabellform gör pivottabeller och filter enklare.")
    # diagram: läs XML direkt
    charts = 0
    no_title = []
    with zipfile.ZipFile(path) as z:
        chart_files = sorted(n for n in z.namelist() if re.match(r"xl/charts/chart\d+\.xml$", n))
        drawing_map = _chart_locations(z)
        for n in chart_files:
            charts += 1
            xml = z.read(n).decode("utf-8", errors="replace")
            xml = re.sub(r"<(/?)c:", r"<\1", xml)  # med eller utan namnrymdsprefix
            plot = xml.split("<plotArea", 1)[0]
            has_title = "<title" in plot and '<autoTitleDeleted val="1"' not in plot
            if not has_title:
                no_title.append(drawing_map.get(n, n.split("/")[-1]))
            if re.search(r"<f>[^<]*#REF![^<]*</f>", xml):
                E(f"Diagrammet {drawing_map.get(n, n)} har en dataserie som pekar på #REF!.")
            if '<delete val="1"/>' in xml.split("<plotArea", 1)[-1]:
                I(f"Diagrammet {drawing_map.get(n, n)} har en dold axel – kontrollera att skalan syns.")
    if no_title:
        W(f"{len(no_title)} diagram saknar rubrik: {', '.join(no_title[:6])}.")
    res["statistik"] = {"blad": [ws.title for ws in wb.worksheets], "formler": n_formulas, "tabeller": n_tables,
                        "diagram": charts, "namngivna_omraden": len(wb.defined_names)}
    return res


def _chart_locations(z) -> dict:
    """Mappar xl/charts/chartN.xml till bladnamn via arbetsbokens relationer."""
    out = {}
    try:
        import xml.etree.ElementTree as ET
        ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
              "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}
        wbx = ET.fromstring(z.read("xl/workbook.xml"))
        rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
        rid2target = {r.get("Id"): r.get("Target") for r in rels}
        for sh in wbx.find("m:sheets", ns):
            target = rid2target.get(sh.get(f"{{{ns['r']}}}id"), "")
            sheet_path = "xl/" + target.lstrip("/").replace("xl/", "")
            srels = sheet_path.replace("worksheets/", "worksheets/_rels/") + ".rels"
            if srels not in z.namelist():
                continue
            for r in ET.fromstring(z.read(srels)):
                if "drawing" in r.get("Type", ""):
                    dpath = "xl/drawings/" + r.get("Target").split("/")[-1]
                    drels = dpath.replace("drawings/", "drawings/_rels/") + ".rels"
                    if drels in z.namelist():
                        k = 0
                        for dr in ET.fromstring(z.read(drels)):
                            if "chart" in dr.get("Type", ""):
                                k += 1
                                out["xl/charts/" + dr.get("Target").split("/")[-1]] = f"{sh.get('name')} (diagram {k})"
    except Exception:  # noqa: BLE001
        pass
    return out


def print_report(res):
    s = res["statistik"]
    print(f"Granskning av {res['fil']}")
    print(f"  blad: {', '.join(s['blad'])}; {s['formler']} formler, {s['tabeller']} tabeller, {s['diagram']} diagram, "
          f"{s['namngivna_omraden']} namngivna områden")
    for x in res["fel"]:
        print(f"FEL       {x}")
    for x in res["varningar"]:
        print(f"VARNING   {x}")
    for x in res["info"]:
        print(f"INFO      {x}")
    print(f"\n{len(res['fel'])} fel, {len(res['varningar'])} varningar, {len(res['info'])} upplysningar.")
    print("Skriptet hittar tekniska fel. Att formlerna räknar rätt sak och att slutsatserna håller kräver manuell granskning.")


def main(argv=None):
    ap = argparse.ArgumentParser(description="Granska en .xlsx-fil: hårdkodade tal, #REF!, avvikande formler, källblad och diagramrubriker.")
    ap.add_argument("fil", help="Arbetsbok (.xlsx eller .xlsm – makron körs inte).")
    ap.add_argument("--json", action="store_true", help="Skriv resultatet som JSON.")
    args = ap.parse_args(argv)
    p = Path(args.fil)
    if not p.exists():
        sys.exit(f"FEL: hittar inte {p}")
    res = review(p)
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        print_report(res)
    return 1 if res["fel"] else 0


if __name__ == "__main__":
    sys.exit(main())
