#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Bygg en Excel-rapport med dashboard (.xlsx) från en JSON-specifikation och en CSV-fil.

Del av Skillverkets skill excel-rapport. Licens Apache-2.0.

Arbetsboken får:
  - ett datablad som formaterad Excel-tabell (pivotklar, med namngivna områden per kolumn)
  - rapportblad (matriser) där varje cell är en formel mot datat (AVERAGEIFS/SUMIFS), med förändring
    mot föregående period, ovägt medelvärde, villkorsstyrd formatering och inbyggda, redigerbara diagram
  - härledda matriser (t.ex. Utfall – Budget) som formler mellan blad
  - ett dashboardblad på ett rutnät med nyckeltalskort, en rullgardinslista som filter och diagram
    (linje, stapel, liggande stapel, cirkel, punkt och kombinerat med sekundäraxel)
  - ett blad "Om data" med källa, hämtdatum, definitioner, datakvalitet och instruktioner för
    pivottabeller och utsnitt (som openpyxl inte kan skapa)
  - fryst rubrikrad, utskriftsinställningar, svenska talformat (Excel visar mellanslag och decimalkomma
    enligt användarens språkinställning) och omräkning när filen öppnas

Exempel:
  python bygg_excel.py spec.json --ut rapport.xlsx
  python bygg_excel.py spec.json --ut rapport.xlsx --profil profil.json

Kräver openpyxl. Inga nätverksanrop. Skriver bara utfilen.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from skillverket_design import mix, readable_text, sequential, theme  # noqa: E402

try:
    from openpyxl import Workbook
    from openpyxl.chart import BarChart, LineChart, PieChart, Reference, ScatterChart, Series
    from openpyxl.chart.label import DataLabelList
    from openpyxl.chart.layout import Layout, ManualLayout
    from openpyxl.chart.shapes import GraphicalProperties
    from openpyxl.drawing.line import LineProperties
    from openpyxl.formatting.rule import (CellIsRule, ColorScaleRule, DataBarRule, FormulaRule,
                                          IconSetRule)
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import get_column_letter, quote_sheetname
    from openpyxl.workbook.defined_name import DefinedName
    from openpyxl.worksheet.datavalidation import DataValidation
    from openpyxl.worksheet.table import Table, TableStyleInfo
except ImportError:  # pragma: no cover
    sys.exit("FEL: openpyxl saknas.")

FMT = {"heltal": "#,##0", "tal1": "#,##0.0", "tal2": "#,##0.00", "procent": "0.0 %", "kr": '#,##0 "kr"',
       "andel": '0.0', "forandring": '"▲ "+0.0 %;"▼ "-0.0 %;0.0 %'}


def chart_title(text: str, width_cm: float = 16):
    """Diagramrubrik med teckenstorlek anpassad till bredden, så att den inte klipps (Excel och LibreOffice radbryter inte alltid)."""
    from openpyxl.chart.text import RichText, Text
    from openpyxl.chart.title import Title
    from openpyxl.drawing.text import CharacterProperties, Paragraph, ParagraphProperties, RegularTextRun
    # ungefär 0,21 cm per tecken vid 12 pt; krymp till minst 9 pt
    size = max(9, min(13, int(12 * width_cm / max(1, len(text) * 0.21 + 1))))
    cp = CharacterProperties(sz=size * 100, b=True)
    para = Paragraph(pPr=ParagraphProperties(defRPr=cp), r=[RegularTextRun(rPr=cp, t=text)])
    return Title(tx=Text(rich=RichText(p=[para])), overlay=False)


def labels(**on):
    """Dataetiketter med alla flaggor uttryckligen satta – utelämnade flaggor tolkas olika av Excel och LibreOffice."""
    from openpyxl.chart.label import DataLabelList
    flags = dict(showLegendKey=False, showVal=False, showCatName=False, showSerName=False, showPercent=False, showBubbleSize=False)
    flags.update(on)
    return DataLabelList(**flags)


def hx(h: str) -> str:
    return h.lstrip("#").upper()


def q(v) -> str:
    """Värde som formelkriterium."""
    if isinstance(v, (int, float)) and not isinstance(v, bool):
        return str(v)
    return '"' + str(v).replace('"', '""') + '"'


def safe_name(s: str) -> str:
    out = "".join(ch if ch.isalnum() else "_" for ch in s.replace("å", "a").replace("ä", "a").replace("ö", "o")
                  .replace("Å", "A").replace("Ä", "A").replace("Ö", "O"))
    return out if out[:1].isalpha() else "n_" + out


class XL:
    def __init__(self, spec: dict, base: Path, profile: dict | None):
        self.spec = spec
        self.base = base
        self.t = theme(spec.get("expression", "datadriven"), profile)
        self.wb = Workbook()
        self.warnings: list[str] = []
        self.matrices: dict[str, dict] = {}
        self.font = self.t["font_body"] if self.t["font_body"] not in {"Segoe UI"} else "Calibri"
        self.hfont = self.t["font_heading"] if self.t["font_heading"] not in {"Segoe UI"} else self.font
        t = self.t
        self.c = {"accent": hx(t["accent"]), "accent2": hx(t["accent2"]), "text": hx(t["text"]), "muted": hx(t["muted"]),
                  "panel": hx(t["panel"]), "grid": "D9D9D9", "on_accent": hx(readable_text(t["accent"])),
                  "light": hx(mix(t["accent"], "#FFFFFF", 0.86)), "missing": "9E9E9E"}
        self.palette = [hx(p) for p in t["palette"]]
        self.cache: dict[tuple[str, str], object] = {}   # förberäknade värden: (blad, cell) -> värde

    def setf(self, ws, row, col, formula, value):
        """Skriver en formel och sparar det värde Python räknat fram (läggs in som cachat värde i filen)."""
        c = ws.cell(row, col, formula)
        self.cache[(ws.title, c.coordinate)] = value
        return c

    # ---------------------------------------------------------- stilhjälp
    def f(self, size=10, bold=False, color=None, italic=False, heading=False):
        return Font(name=self.hfont if heading else self.font, size=size, bold=bold, italic=italic,
                    color=color or self.c["text"])

    def title_block(self, ws, title, subtitle=None, width_cols=10, row=1):
        ws.cell(row, 1, title).font = self.f(18, True, self.c["accent"], heading=True)
        ws.row_dimensions[row].height = 28
        if subtitle:
            ws.cell(row + 1, 1, subtitle).font = self.f(11, color=self.c["muted"])
        src = self.spec.get("source", {})
        line = f"Källa: {src.get('name', 'ange källa')}"
        if src.get("retrieved"):
            line += f", hämtad {src['retrieved']}"
        ws.cell(row + 2, 1, line).font = self.f(9, color=self.c["muted"])

    # ---------------------------------------------------------- data
    def load_data(self):
        d = self.spec["data"]
        path = Path(d["csv"])
        if not path.is_absolute():
            path = self.base / path
        if not path.exists():
            sys.exit(f"FEL: hittar inte datafilen {path}")
        sep = d.get("sep", ",")
        dec = d.get("decimal", ".")
        types = d.get("types", {})
        with open(path, encoding=d.get("encoding", "utf-8-sig"), newline="") as fh:
            rows = list(csv.reader(fh, delimiter=sep))
        header, body = rows[0], [r for r in rows[1:] if any(c.strip() for c in r)]
        out = []
        missing = 0
        for r in body:
            rec = {}
            for i, col in enumerate(header):
                v = r[i].strip() if i < len(r) else ""
                typ = types.get(col)
                if typ == "text" or (typ is None and not _looks_num(v, dec)):
                    rec[col] = v
                elif v in ("", "..", "-", "NA"):
                    rec[col] = None
                    missing += 1
                else:
                    num = float(v.replace(" ", "").replace(" ", "").replace(dec, ".")) if dec != "." else float(v)
                    rec[col] = int(num) if typ == "int" or (typ is None and num.is_integer() and "." not in v and dec not in v) else num
            out.append(rec)
        self.header, self.data = header, out
        if missing:
            self.warnings.append(f"{missing} saknade värden i datat – de visas som tomma celler (inte noll).")

    def sheet_data(self):
        d = self.spec["data"]
        ws = self.wb.create_sheet(d.get("sheet", "Data"))
        self.data_ws = ws
        ws.append(self.header)
        for rec in self.data:
            ws.append([rec.get(h) for h in self.header])
        n = len(self.data) + 1
        ref = f"A1:{get_column_letter(len(self.header))}{n}"
        tab = Table(displayName=d.get("table", "tblData"), ref=ref)
        tab.tableStyleInfo = TableStyleInfo(name=d.get("table_style", "TableStyleMedium2"), showRowStripes=True)
        ws.add_table(tab)
        formats = d.get("formats", {})
        for i, h in enumerate(self.header, 1):
            letter = get_column_letter(i)
            width = max(len(str(h)), *(len(str(r.get(h) or "")) for r in self.data[:300])) + 2
            ws.column_dimensions[letter].width = min(max(width, 8), 60)
            fmt = formats.get(h)
            if fmt:
                for row in ws.iter_rows(min_row=2, max_row=n, min_col=i, max_col=i):
                    row[0].number_format = FMT.get(fmt, fmt)
        for cell in ws[1]:
            cell.font = self.f(10, True, "FFFFFF")
        ws.freeze_panes = "A2"
        self.col_ref = {}
        names = d.get("names") or {}
        for i, h in enumerate(self.header, 1):
            letter = get_column_letter(i)
            rng = f"{quote_sheetname(ws.title)}!${letter}$2:${letter}${n}"
            self.col_ref[h] = rng
        for nm, col in names.items():
            if col not in self.header:
                self.warnings.append(f"Namnet {nm} pekar på kolumnen {col}, som inte finns i datat.")
                continue
            self._name(nm, self.col_ref[col])
            self.col_ref[col] = nm
        self._print(ws, landscape=True, title_rows="1:1")

    def _name(self, name, ref):
        dn = DefinedName(name, attr_text=ref)
        self.wb.defined_names[name] = dn

    def uniques(self, field):
        seen = []
        for r in self.data:
            v = r.get(field)
            if v is not None and v not in seen:
                seen.append(v)
        return seen

    # ---------------------------------------------------------- matriser
    def sheet_matrix(self, m: dict):
        ws = self.wb.create_sheet(m["name"][:31])
        rows_field = m["rows"]["field"]
        cols_field = m["columns"]["field"]
        row_vals = m["rows"].get("order") or self.uniques(rows_field)
        col_vals = m["columns"].get("order") or sorted(self.uniques(cols_field), key=lambda x: (str(type(x)), x))
        if m["columns"].get("last"):
            col_vals = col_vals[-int(m["columns"]["last"]):]
        self.title_block(ws, m.get("title", m["name"]), m.get("subtitle"))
        hr = 5
        first_row = hr + 1
        ws.cell(hr, 1, m["rows"].get("label", rows_field))
        for j, cv in enumerate(col_vals, 2):
            ws.cell(hr, j, cv)
        last_col = 1 + len(col_vals)
        change = m.get("change", ["prev"]) if m.get("change", ["prev"]) else []
        extra = []
        if m.get("total_column"):
            extra.append(("total", m.get("total_label", "Summa")))
        if "prev" in change and len(col_vals) >= 2:
            extra.append(("prev", f"Förändring {col_vals[-2]}–{col_vals[-1]}"))
        if "first" in change and len(col_vals) >= 3:
            extra.append(("first", f"Förändring {col_vals[0]}–{col_vals[-1]}"))
        for k, (_, lab) in enumerate(extra):
            ws.cell(hr, last_col + 1 + k, lab)
        fmt = FMT.get(m.get("number_format", "heltal"), m.get("number_format", "#,##0"))
        derived = m.get("formula")
        agg = m.get("agg", "average")
        val_col = m.get("value")
        filters = m.get("filters", {})
        for f_field in list(filters) + [rows_field, cols_field] + ([val_col] if val_col else []):
            if not derived and f_field not in self.header:
                sys.exit(f"FEL: matrisen {m['name']} använder kolumnen '{f_field}', som inte finns i datat.")
        grid = []
        totals = []
        for i, rv in enumerate(row_vals):
            r = first_row + i
            ws.cell(r, 1, rv)
            grid.append([])
            for j, cv in enumerate(col_vals, 2):
                col_letter = get_column_letter(j)
                if derived:
                    expr = derived
                    for other in self.matrices:
                        expr = expr.replace("{" + other + "}", f"{quote_sheetname(self.matrices[other]['ws'].title)}!{col_letter}{r}")
                    formula = f"=IFERROR({expr},NA())"
                else:
                    crit = [(self.col_ref[rows_field], f"$A{r}"), (self.col_ref[cols_field], f"{col_letter}${hr}")]
                    crit += [(self.col_ref[k], q(v)) for k, v in filters.items()]
                    cs = ",".join(f"{a},{b}" for a, b in crit)
                    vr = self.col_ref[val_col]
                    if agg == "sum":
                        formula = f'=IF(COUNTIFS({cs},{vr},"<>")=0,NA(),SUMIFS({vr},{cs}))'
                    else:
                        formula = f"=IFERROR(AVERAGEIFS({vr},{cs}),NA())"
                if derived:
                    val = self._eval_derived(derived, i, j - 2)
                else:
                    sel = [rec.get(val_col) for rec in self.data
                           if rec.get(rows_field) == rv and rec.get(cols_field) == cv
                           and all(rec.get(k) == v for k, v in filters.items()) and rec.get(val_col) is not None]
                    val = (sum(sel) if agg == "sum" else sum(sel) / len(sel)) if sel else None
                grid[-1].append(val)
                c = self.setf(ws, r, j, formula, "#N/A" if val is None else val)
                c.number_format = fmt
            for k, (kind, _) in enumerate(extra):
                last = f"{get_column_letter(last_col)}{r}"
                if kind == "total":
                    vals_ = [v for v in grid[-1] if v is not None]
                    c = self.setf(ws, r, last_col + 1 + k, f"=IFERROR(AGGREGATE(9,6,B{r}:{last}),NA())",
                                  sum(vals_) if vals_ else "#N/A")
                    c.number_format = fmt
                    totals.append(sum(vals_) if vals_ else None)
                    continue
                base = f"{get_column_letter(last_col - 1)}{r}" if kind == "prev" else f"B{r}"
                lv_, bv_ = grid[-1][-1], (grid[-1][-2] if kind == "prev" else grid[-1][0])
                if m.get("change_type", "relativ") == "absolut":
                    c = self.setf(ws, r, last_col + 1 + k, f'=IFERROR({last}-{base},"..")',
                                  ".." if lv_ is None or bv_ is None else lv_ - bv_)
                    c.number_format = '+#,##0.0;-#,##0.0;0.0'
                else:
                    c = self.setf(ws, r, last_col + 1 + k, f'=IFERROR({last}/{base}-1,"..")',
                                  ".." if lv_ is None or not bv_ else lv_ / bv_ - 1)
                    c.number_format = FMT["forandring"]
                c.alignment = Alignment(horizontal="right")
        last_row = first_row + len(row_vals) - 1
        has_total = bool(totals)
        if has_total:
            for row_, tv in zip(grid, totals):
                row_.append(tv)
        compare = m.get("compare_row")
        avg_row = None
        if m.get("average_row", True):
            avg_row = last_row + 1
            excl = [i for i, rv in enumerate(row_vals) if rv == compare]
            label = m.get("average_label", "Ovägt medelvärde" + (f" (utom {compare})" if excl else ""))
            ws.cell(avg_row, 1, label)
            for j in range(2, last_col + 1 + (1 if has_total else 0)):
                L = get_column_letter(j)
                rng = ",".join(f"{L}{first_row + i}" for i in range(len(row_vals)) if i not in excl)
                colv = [grid[i][j - 2] for i in range(len(row_vals)) if i not in excl and grid[i][j - 2] is not None]
                c = self.setf(ws, avg_row, j, f"=IFERROR(AGGREGATE(1,6,{rng}),NA())",
                              sum(colv) / len(colv) if colv else "#N/A")
                c.number_format = fmt
        # formatering
        thin = Side(style="thin", color=self.c["grid"])
        thick = Side(style="medium", color=self.c["text"])
        for j in range(1, last_col + 1 + len(extra)):
            h = ws.cell(hr, j)
            h.font = self.f(10, True)
            h.alignment = Alignment(horizontal="left" if j == 1 else "right", vertical="bottom", wrap_text=True)
            h.border = Border(bottom=thick)
            h.fill = PatternFill("solid", fgColor=self.c["panel"])
            if j > 1 and isinstance(ws.cell(hr, j).value, (int, float)):
                h.number_format = "0"
        for r in range(first_row, (avg_row or last_row) + 1):
            is_cmp = compare is not None and ws.cell(r, 1).value == compare
            for j in range(1, last_col + 1 + len(extra)):
                c = ws.cell(r, j)
                c.border = Border(bottom=thin)
                c.font = self.f(10, bold=is_cmp or r == avg_row, italic=r == avg_row)
            if r == avg_row:
                for j in range(1, last_col + 1 + len(extra)):
                    ws.cell(r, j).border = Border(top=Side(style="thin", color=self.c["text"]), bottom=thin)
        ws.column_dimensions["A"].width = max(18, max(len(str(v)) for v in row_vals) + 3, len(str(m["rows"].get("label", ""))) + 2)
        for j in range(2, last_col + 1):
            ws.column_dimensions[get_column_letter(j)].width = m.get("col_width", 11)
        for k in range(len(extra)):
            ws.column_dimensions[get_column_letter(last_col + 1 + k)].width = 15
        ws.row_dimensions[hr].height = 30
        ws.freeze_panes = ws.cell(first_row, 2)
        val_rng = f"B{first_row}:{get_column_letter(last_col)}{last_row}"
        # saknade värden (#N/A) i grått, aldrig som noll
        ws.conditional_formatting.add(f"B{first_row}:{get_column_letter(last_col)}{avg_row or last_row}",
                                      FormulaRule(formula=[f"ISNA(B{first_row})"], font=Font(color=self.c["missing"], italic=True)))
        cf = m.get("conditional") or {}
        ctype = cf.get("type")
        if ctype == "color_scale":
            seq = sequential(3, self.t["sequential_base"])
            ws.conditional_formatting.add(val_rng, ColorScaleRule(start_type="min", start_color=hx(seq[0]),
                                                                  mid_type="percentile", mid_value=50, mid_color=hx(seq[1]),
                                                                  end_type="max", end_color=hx(seq[2])))
            self.warnings.append(f"{m['name']}: färgskala används – kontrollera att texten är läsbar på de mörkaste cellerna.")
        elif ctype == "data_bar":
            col = get_column_letter(last_col)
            ws.conditional_formatting.add(f"{col}{first_row}:{col}{last_row}",
                                          DataBarRule(start_type="num", start_value=0, end_type="max",
                                                      color=self.c["accent"], showValue=True))
        if cf.get("compare_highlight") and compare in row_vals:
            cr = first_row + row_vals.index(compare)
            ws.conditional_formatting.add(val_rng, FormulaRule(
                formula=[f'AND(ISNUMBER(B{first_row}),ROW(B{first_row})<>{cr},B{first_row}>B${cr})'],
                fill=PatternFill("solid", fgColor=self.c["light"]), font=Font(bold=True, color=self.c["text"])))
        if cf.get("rule"):
            rule = cf["rule"]
            ws.conditional_formatting.add(val_rng, CellIsRule(operator=rule.get("operator", "greaterThan"),
                                                              formula=[str(rule["value"])],
                                                              fill=PatternFill("solid", fgColor=hx(rule.get("fill", "#FBE3D6")))))
        for k, (kind, _) in enumerate(extra):
            col = get_column_letter(last_col + 1 + k)
            if cf.get("icons_on_change", True) and kind != "total":
                ws.conditional_formatting.add(f"{col}{first_row}:{col}{last_row}",
                                              IconSetRule("3Arrows", "num", [-1e9, -0.005, 0.005], showValue=None, reverse=False))
        # anteckningar under tabellen
        nr = (avg_row or last_row) + 2
        notes = list(m.get("notes", []))
        notes.append("#N/A betyder att uppgift saknas i källan – värdet är inte noll. Förändring visas då som '..'.")
        for note in notes:
            ws.cell(nr, 1, note).font = self.f(9, color=self.c["muted"])
            nr += 1
        info = {"ws": ws, "grid": grid, "has_total": has_total, "rows": row_vals, "cols": col_vals, "first_row": first_row, "last_row": last_row,
                "header_row": hr, "last_col": last_col, "fmt": fmt, "spec": m, "avg_row": avg_row}
        self.matrices[m["name"]] = info
        sn = safe_name(m["name"])
        self._name(f"m_{sn}_rader", f"{quote_sheetname(ws.title)}!$A${first_row}:$A${last_row}")
        self._name(f"m_{sn}_varden", f"{quote_sheetname(ws.title)}!$B${first_row}:${get_column_letter(last_col + (1 if has_total else 0))}${last_row}")
        self._name(f"m_{sn}_ar", f"{quote_sheetname(ws.title)}!$B${hr}:${get_column_letter(last_col)}${hr}")
        if m.get("chart"):
            ch = self.chart_for_matrix(info, m["chart"])
            if ch is not None:
                ws.add_chart(ch, f"A{nr + 1}")
        self._print(ws, landscape=True, title_rows=f"{hr}:{hr}")
        return info

    def _eval_derived(self, expr, i, j):
        """Räknar ut en härledd matriscell ({A}-{B}, {A}/{B} …) i Python för det cachade värdet."""
        py = expr
        for other, inf in self.matrices.items():
            if "{" + other + "}" in py:
                try:
                    v = inf["grid"][i][j]
                except IndexError:
                    v = None
                if v is None:
                    return None
                py = py.replace("{" + other + "}", repr(float(v)))
        if "{" in py:
            return None
        return _arith(py)

    def lookup(self, mname, who, colidx):
        mi = self.matrices[mname]
        if who not in mi["rows"]:
            return None
        return mi["grid"][mi["rows"].index(who)][colidx - 1]

    # ---------------------------------------------------------- diagram
    def _style_chart(self, ch, title, y_title=None, x_title=None, y_fmt=None, legend="b"):
        ch.title = chart_title(title, 16) if title else None
        ch.style = 2
        ch.height = 7.5
        ch.width = 16
        if legend:
            ch.legend.position = legend
        else:
            ch.legend = None
        for ax, ttl in ((getattr(ch, "y_axis", None), y_title), (getattr(ch, "x_axis", None), x_title)):
            if ax is None:
                continue
            ax.delete = False
            if ttl:
                ax.title = ttl
        if hasattr(ch, "y_axis"):
            ch.y_axis.majorGridlines.spPr = GraphicalProperties(ln=LineProperties(solidFill=self.c["grid"]))
            if y_fmt:
                ch.y_axis.number_format = y_fmt
                ch.y_axis.numFmt.sourceLinked = False if ch.y_axis.numFmt is not None else None

    def _color_series(self, s, color, kind="line", width=2.25, dash=None):
        if kind == "line":
            s.graphicalProperties.line.solidFill = color
            s.graphicalProperties.line.width = int(width * 12700)
            if dash:
                s.graphicalProperties.line.dashStyle = dash
            s.smooth = False
            s.marker.symbol = "circle"
            s.marker.size = 5
            s.marker.graphicalProperties = GraphicalProperties(solidFill=color)
            s.marker.graphicalProperties.line.solidFill = color
        else:
            s.graphicalProperties.solidFill = color
            s.graphicalProperties.line.solidFill = color

    def chart_for_matrix(self, info, spec):
        ws = info["ws"]
        typ = spec.get("type", "line")
        hr, fr, lr, lc = info["header_row"], info["first_row"], info["last_row"], info["last_col"]
        title = spec.get("title") or info["spec"].get("title")
        y_fmt = info["fmt"]
        rows = spec.get("rows")
        compare = info["spec"].get("compare_row")
        if typ in ("line", "column"):
            ch = LineChart() if typ == "line" else BarChart()
            if typ == "column":
                ch.type = "col"
                ch.grouping = "clustered"
                ch.overlap = -10
            cats = Reference(ws, min_col=2, max_col=lc, min_row=hr)
            idx = [i for i, rv in enumerate(info["rows"]) if rows is None or rv in rows]
            for n, i in enumerate(idx):
                r = fr + i
                data = Reference(ws, min_col=1, max_col=lc, min_row=r)
                s = Series(Reference(ws, min_col=2, max_col=lc, min_row=r), title_from_data=False)
                from openpyxl.chart.series import SeriesLabel
                from openpyxl.chart.data_source import StrRef
                s.tx = SeriesLabel(strRef=StrRef(f"{quote_sheetname(ws.title)}!$A${r}"))
                del data
                is_cmp = info["rows"][i] == compare
                color = self.c["text"] if is_cmp else self.palette[n % len(self.palette)]
                self._color_series(s, color, "line" if typ == "line" else "bar", 2.75 if is_cmp else 2.0,
                                   "dash" if is_cmp and typ == "line" else None)
                ch.series.append(s)
            ch.set_categories(cats)
            self._style_chart(ch, title, spec.get("y_title"), spec.get("x_title"), y_fmt)
            if typ == "line":
                ch.dispBlanksAs = "gap"
            return ch
        if typ in ("bar", "pie"):
            colspec = spec.get("column", "latest")
            col = lc if colspec == "latest" else (lc + 1 if colspec == "total" and info.get("has_total")
                                                  else 2 + info["cols"].index(colspec))
            excl = spec.get("exclude", [])
            if excl:
                self.warnings.append(f"{info['spec']['name']}: diagrammet visar alla rader; exkludering stöds inte för {typ}.")
            ch = BarChart() if typ == "bar" else PieChart()
            if typ == "bar":
                ch.type = "bar"
                ch.varyColors = False
            data = Reference(ws, min_col=col, min_row=hr, max_row=lr)
            cats = Reference(ws, min_col=1, min_row=fr, max_row=lr)
            ch.add_data(data, titles_from_data=True)
            ch.set_categories(cats)
            s = ch.series[0]
            if typ == "bar":
                self._color_series(s, self.c["accent"], "bar")
                from openpyxl.chart.marker import DataPoint
                if compare in info["rows"]:
                    dp = DataPoint(idx=info["rows"].index(compare))
                    dp.graphicalProperties.solidFill = self.c["muted"]
                    s.dPt.append(dp)
                ch.x_axis.scaling.orientation = "maxMin"
                self._style_chart(ch, title, spec.get("y_title"), None, y_fmt, legend=None)
                s.dLbls = labels(showVal=True)
                s.dLbls.numFmt = y_fmt
            else:
                from openpyxl.chart.marker import DataPoint
                for i in range(len(info["rows"])):
                    dp = DataPoint(idx=i)
                    dp.graphicalProperties.solidFill = self.palette[i % len(self.palette)]
                    dp.graphicalProperties.line.solidFill = "FFFFFF"
                    s.dPt.append(dp)
                s.dLbls = labels(showPercent=True, showCatName=True, showLeaderLines=True)
                ch.title = chart_title(title, 12)
                ch.height, ch.width = 9, 12
                ch.legend = None
                if len(info["rows"]) > 6:
                    self.warnings.append(f"{info['spec']['name']}: cirkeldiagram med fler än sex delar är svårläst – överväg liggande stapel.")
            return ch
        self.warnings.append(f"Okänd diagramtyp '{typ}' i {info['spec']['name']}.")
        return None

    # ---------------------------------------------------------- dashboard
    def sheet_dashboard(self, d: dict):
        ws = self.wb.create_sheet(d.get("name", "Översikt"), 0)
        self.dash = ws
        ws.sheet_view.showGridLines = False
        ws.column_dimensions["A"].width = 2.5
        for j in range(2, 15):
            ws.column_dimensions[get_column_letter(j)].width = 11.5
        ws.cell(2, 2, d.get("title", self.spec.get("title", "Översikt"))).font = self.f(22, True, self.c["accent"], heading=True)
        ws.row_dimensions[2].height = 34
        if d.get("subtitle") or self.spec.get("subtitle"):
            ws.cell(3, 2, d.get("subtitle", self.spec.get("subtitle"))).font = self.f(11, color=self.c["muted"])
        src = self.spec.get("source", {})
        ws.cell(4, 2, f"Källa: {src.get('name', '')}" + (f", hämtad {src['retrieved']}" if src.get("retrieved") else "")
                + ". Se bladet Om data.").font = self.f(9, color=self.c["muted"])
        # urval
        sel = d.get("selector")
        sel_cell = None
        if sel:
            mi = self.matrices[sel["matrix"]]
            ws.cell(6, 2, sel.get("label", "Välj")).font = self.f(10, True)
            ws.cell(6, 2).alignment = Alignment(horizontal="right", vertical="center")
            ws.merge_cells("C6:E6")
            c = ws.cell(6, 3, sel.get("default", mi["rows"][0]))
            c.font = self.f(12, True, self.c["accent"])
            c.fill = PatternFill("solid", fgColor=self.c["light"])
            c.alignment = Alignment(vertical="center", indent=1)
            box = Side(style="medium", color=self.c["accent"])
            for col in "CDE":
                ws[f"{col}6"].border = Border(top=box, bottom=box, left=box if col == "C" else None, right=box if col == "E" else None)
            dv = DataValidation(type="list", formula1=f"=m_{safe_name(sel['matrix'])}_rader", allow_blank=False,
                                showDropDown=False, showErrorMessage=True, errorTitle="Ogiltigt val",
                                error="Välj ett värde i listan.", promptTitle=sel.get("label", "Välj"),
                                prompt="Välj i listan. Nyckeltal och diagram uppdateras.")
            ws.add_data_validation(dv)
            dv.add("C6")
            ws.cell(6, 6, "◂ välj i listan – nyckeltal och diagram uppdateras").font = self.f(9, italic=True, color=self.c["muted"])
            ws.row_dimensions[6].height = 24
            self._name("val_urval", f"{quote_sheetname(ws.title)}!$C$6")
            sel_cell = "val_urval"
        compare = d.get("compare_row")
        # nyckeltalskort: 4 per rad, 3 kolumner breda
        r0 = 8
        cards = d.get("kpis", [])
        for k, kp in enumerate(cards):
            row = r0 + (k // 4) * 5
            col = 2 + (k % 4) * 3
            mi = self.matrices[kp["matrix"]]
            sn = safe_name(kp["matrix"])
            kcol = kp.get("column", "latest")
            if kcol == "total" and mi.get("has_total"):
                colidx = len(mi["cols"]) + 1
                yr = mi["spec"].get("total_label", "summa").lower()
            else:
                colidx = len(mi["cols"]) if kcol == "latest" else mi["cols"].index(kcol) + 1
                yr = mi["cols"][colidx - 1]
            who = sel_cell if (kp.get("row", "selected") == "selected" and sel_cell) else q(kp.get("row"))
            val = f"INDEX(m_{sn}_varden,MATCH({who},m_{sn}_rader,0),{colidx})"
            prev = f"INDEX(m_{sn}_varden,MATCH({who},m_{sn}_rader,0),{colidx - 1})" if 1 < colidx <= len(mi["cols"]) else None
            L1, L3 = get_column_letter(col), get_column_letter(col + 2)
            fill = PatternFill("solid", fgColor=self.c["panel"])
            for rr in range(row, row + 4):
                for cc in range(col, col + 3):
                    ws.cell(rr, cc).fill = fill
            top = Side(style="thick", color=self.c["accent"])
            for cc in range(col, col + 3):
                ws.cell(row, cc).border = Border(top=top)
            ws.merge_cells(f"{L1}{row}:{L3}{row}")
            lab = ws.cell(row, col, f"{kp['label']} ({yr})")
            lab.font = self.f(9, True, self.c["text"])
            lab.alignment = Alignment(wrap_text=True, vertical="top", indent=1)
            ws.row_dimensions[row].height = 30
            ws.merge_cells(f"{L1}{row + 1}:{L3}{row + 2}")
            who_val = (sel or {}).get("default", self.matrices[sel["matrix"]]["rows"][0]) if (kp.get("row", "selected") == "selected" and sel_cell) else kp.get("row")
            cur_v = self.lookup(kp["matrix"], who_val, colidx)
            prev_v = self.lookup(kp["matrix"], who_val, colidx - 1) if prev else None
            v = self.setf(ws, row + 1, col, f"=IFERROR({val},\"..\")", ".." if cur_v is None else cur_v)
            v.font = self.f(26, True, self.c["accent"], heading=True)
            v.number_format = FMT.get(kp.get("format"), kp.get("format") or mi["fmt"])
            v.alignment = Alignment(horizontal="left", vertical="center", indent=1)
            if prev:
                d1 = self.setf(ws, row + 3, col, f'=IFERROR({val}/{prev}-1,"..")',
                               ".." if cur_v is None or not prev_v else cur_v / prev_v - 1)
                d1.number_format = FMT["forandring"]
                d1.font = self.f(9, color=self.c["text"])
                d1.alignment = Alignment(horizontal="left", indent=1)
                ws.cell(row + 3, col + 1, f"mot {mi['cols'][colidx - 2]}").font = self.f(9, color=self.c["muted"])
            if compare and compare in mi["rows"]:
                cmp_v = self.lookup(kp["matrix"], compare, colidx)
                cv = self.setf(ws, row + 3, col + 2, f"=IFERROR(INDEX(m_{sn}_varden,MATCH({q(compare)},m_{sn}_rader,0),{colidx}),\"..\")",
                               ".." if cmp_v is None else cmp_v)
                cv.number_format = FMT.get(kp.get("format"), kp.get("format") or mi["fmt"])
                cv.font = self.f(9, color=self.c["muted"])
                cv.alignment = Alignment(horizontal="right")
                ws.cell(row + 4, col + 2, compare).font = self.f(8, color=self.c["muted"])
                ws.cell(row + 4, col + 2).alignment = Alignment(horizontal="right")
        n_card_rows = (len(cards) + 3) // 4
        chart_row = r0 + n_card_rows * 5 + 1
        # diagramdata (synlig tabell längre ned – öppen redovisning och tillgänglig datatabell)
        helper_row = chart_row + 18 * ((len(d.get("charts", [])) + 1) // 2) + 1
        ws.cell(helper_row, 2, "Diagramdata (uppdateras när du gör ett val ovan)").font = self.f(11, True, self.c["accent"], heading=True)
        hr = helper_row + 1
        series_cols = {}
        col = 2
        needed = []
        for chs in d.get("charts", []):
            for key in ("series", "bars", "lines"):
                for s in chs.get(key, []):
                    if (s["matrix"], s.get("row", "selected")) not in needed:
                        needed.append((s["matrix"], s.get("row", "selected")))
        ws.cell(hr, col, "Period").font = self.f(9, True)
        periods = None
        for mname, who in needed:
            mi = self.matrices[mname]
            if periods is None:
                periods = mi["cols"]
                for i, p in enumerate(periods):
                    ws.cell(hr + 1 + i, col, p).font = self.f(9)
            col += 1
            default_who = sel.get("default", self.matrices[sel["matrix"]]["rows"][0]) if sel else None
            if who == "selected" and sel_cell:
                self.setf(ws, hr, col, f"=val_urval&\" – {mname}\"", f"{default_who} – {mname}")
            else:
                ws.cell(hr, col, f"{who} – {mname}")
            ws.cell(hr, col).font = self.f(9, True)
            real_who = default_who if who == "selected" and sel_cell else who
            ws.cell(hr, col).alignment = Alignment(wrap_text=True, vertical="bottom")
            sn = safe_name(mname)
            whoref = sel_cell if who == "selected" and sel_cell else q(who)
            for i, p in enumerate(periods):
                if p in mi["cols"]:
                    ci = mi["cols"].index(p) + 1
                    hv = self.lookup(mname, real_who, ci)
                    c = self.setf(ws, hr + 1 + i, col, f"=IFERROR(INDEX(m_{sn}_varden,MATCH({whoref},m_{sn}_rader,0),{ci}),NA())",
                                  "#N/A" if hv is None else hv)
                else:
                    c = self.setf(ws, hr + 1 + i, col, "=NA()", "#N/A")
                c.number_format = mi["fmt"]
                c.font = self.f(9)
            series_cols[(mname, who)] = col
        ws.row_dimensions[hr].height = 42
        if periods:
            for j in range(2, col + 1):
                ws.cell(hr, j).border = Border(bottom=Side(style="thin", color=self.c["text"]))
            ws.conditional_formatting.add(f"C{hr + 1}:{get_column_letter(col)}{hr + len(periods)}",
                                          FormulaRule(formula=[f"ISNA(C{hr + 1})"], font=Font(color=self.c["missing"])))
        # diagram
        # Bredden räknas från kolumnerna B–G (vänster) och H–M (höger) så att diagrammen inte överlappar.
        def cols_cm(first, last):
            # Excel: teckenbredd w ≈ (w * 7 + 5) px vid Calibri 11, 96 dpi
            return sum(((ws.column_dimensions[get_column_letter(c)].width or 8.43) * 7 + 5) / 96 * 2.54 for c in range(first, last + 1))
        chart_w = min(cols_cm(2, 7), cols_cm(8, 13)) - 0.3
        for k, chs in enumerate(d.get("charts", [])):
            anchor = f"{'B' if k % 2 == 0 else 'H'}{chart_row + (k // 2) * 18}"
            ch = self._dash_chart(chs, ws, hr, periods or [], series_cols, sel_cell)
            if ch is not None:
                ch.width = chart_w
                ch.height = 8.6
                if chs.get("title"):
                    ch.title = chart_title(chs["title"], chart_w)
                ws.add_chart(ch, anchor)
        ws.freeze_panes = "A7" if sel else None
        self._print(ws, landscape=True)
        ws.print_area = f"A1:N{helper_row + (len(periods or []) + 2)}"

    def _dash_chart(self, chs, ws, hr, periods, series_cols, sel_cell):
        typ = chs.get("type", "line")
        n = len(periods)
        cats = Reference(ws, min_col=2, min_row=hr + 1, max_row=hr + n)
        from openpyxl.chart.series import SeriesLabel
        from openpyxl.chart.data_source import StrRef

        def series_from(s, idx, kind):
            col = series_cols[(s["matrix"], s.get("row", "selected"))]
            ser = Series(Reference(ws, min_col=col, min_row=hr + 1, max_row=hr + n), title_from_data=False)
            ser.tx = SeriesLabel(strRef=StrRef(f"{quote_sheetname(ws.title)}!${get_column_letter(col)}${hr}"))
            is_cmp = s.get("row", "selected") != "selected"
            color = self.c["muted"] if is_cmp else self.palette[idx % len(self.palette)]
            self._color_series(ser, color, kind, 2.0 if is_cmp else 2.75, "dash" if is_cmp and kind == "line" else None)
            return ser

        if typ == "line":
            ch = LineChart()
            for i, s in enumerate(chs["series"]):
                ch.series.append(series_from(s, i, "line"))
            ch.set_categories(cats)
            ch.dispBlanksAs = "gap"
            self._style_chart(ch, chs["title"], chs.get("y_title"), None, self.matrices[chs["series"][0]["matrix"]]["fmt"])
            return ch
        if typ == "column":
            ch = BarChart()
            ch.type = "col"
            for i, s in enumerate(chs["series"]):
                ch.series.append(series_from(s, i, "bar"))
            ch.set_categories(cats)
            self._style_chart(ch, chs["title"], chs.get("y_title"), None, self.matrices[chs["series"][0]["matrix"]]["fmt"])
            return ch
        if typ == "combo":
            bar = BarChart()
            bar.type = "col"
            for i, s in enumerate(chs["bars"]):
                bar.series.append(series_from(s, i, "bar"))
            bar.set_categories(cats)
            self._style_chart(bar, chs["title"], chs.get("y_title"), None, self.matrices[chs["bars"][0]["matrix"]]["fmt"])
            line = LineChart()
            for i, s in enumerate(chs["lines"]):
                ser = series_from(s, i + len(chs["bars"]) + 1, "line")
                line.series.append(ser)
            line.y_axis.axId = 200
            line.y_axis.title = chs.get("y2_title")
            line.y_axis.crosses = "max"
            line.y_axis.delete = False
            line.y_axis.majorGridlines = None
            line.y_axis.number_format = self.matrices[chs["lines"][0]["matrix"]]["fmt"]
            bar += line
            return bar
        if typ in ("bar", "pie"):
            mi = self.matrices[chs["matrix"]]
            return self.chart_for_matrix(mi, {"type": typ, "title": chs["title"], "y_title": chs.get("y_title"),
                                              "column": chs.get("column", "latest"), "exclude": chs.get("exclude", [])})
        if typ == "scatter":
            mx, my = self.matrices[chs["x"]["matrix"]], self.matrices[chs["y"]["matrix"]]
            sc = ScatterChart()
            sc.style = 2
            sc.title = chart_title(chs["title"], 15.8)
            xs = Reference(mx["ws"], min_col=mx["last_col"], min_row=mx["first_row"], max_row=mx["last_row"])
            ys = Reference(my["ws"], min_col=my["last_col"], min_row=my["first_row"], max_row=my["last_row"])
            s = Series(ys, xs, title=chs.get("series_title", "Kommuner"))
            s.marker.symbol = "circle"
            s.marker.size = 8
            s.marker.graphicalProperties = GraphicalProperties(solidFill=self.c["accent"])
            s.marker.graphicalProperties.line.solidFill = self.c["accent"]
            s.graphicalProperties.line.noFill = True
            s.dLbls = None
            sc.series.append(s)
            sc.x_axis.title = chs.get("x_title")
            sc.y_axis.title = chs.get("y_title")
            sc.x_axis.delete = False
            sc.y_axis.delete = False
            sc.x_axis.number_format = mx["fmt"]
            sc.y_axis.number_format = my["fmt"]
            sc.legend = None
            self.warnings.append("Punktdiagrammet saknar punktetiketter med kommunnamn (stöds inte av openpyxl) – "
                                 "lägg till dem i Excel via Dataetiketter > Värde från celler.")
            return sc
        self.warnings.append(f"Okänd diagramtyp '{typ}' på dashboarden.")
        return None

    # ---------------------------------------------------------- om data
    def sheet_about(self):
        ws = self.wb.create_sheet("Om data")
        ws.sheet_view.showGridLines = False
        ws.column_dimensions["A"].width = 2.5
        ws.column_dimensions["B"].width = 30
        ws.column_dimensions["C"].width = 95
        src = self.spec.get("source", {})
        r = 2
        ws.cell(r, 2, "Om data").font = self.f(20, True, self.c["accent"], heading=True)
        r += 2

        def h(text):
            nonlocal r
            ws.cell(r, 2, text).font = self.f(12, True, self.c["accent"], heading=True)
            ws.cell(r, 2).border = Border(bottom=Side(style="thin", color=self.c["accent"]))
            ws.cell(r, 3).border = Border(bottom=Side(style="thin", color=self.c["accent"]))
            r += 1

        def kv(k, v, link=None):
            nonlocal r
            ws.cell(r, 2, k).font = self.f(10, True)
            c = ws.cell(r, 3, v)
            c.font = self.f(10, color="0563C1" if link else None)
            c.alignment = Alignment(wrap_text=True, vertical="top")
            ws.cell(r, 2).alignment = Alignment(vertical="top")
            if link:
                c.hyperlink = link
            r += 1

        h("Källa")
        kv("Källa", src.get("name", "Ange källa"))
        if src.get("url"):
            kv("Webbadress", src["url"], src["url"])
        kv("Hämtad", src.get("retrieved", "Ange datum"))
        if src.get("terms"):
            kv("Villkor", src["terms"])
        if src.get("citation"):
            kv("Källangivelse", src["citation"])
        kv("Arbetsboken skapad", self.spec.get("created", date.today().isoformat()))
        if self.spec.get("fictional"):
            kv("OBS", "Fiktiva data – endast för demonstration.")
        r += 1
        h("Blad i arbetsboken")
        for wsx in self.wb.worksheets:
            if wsx.title == "Om data":
                continue
            desc = "Dashboard med nyckeltal, val och diagram" if wsx is getattr(self, "dash", None) else \
                ("Rådata som Excel-tabell – underlag för pivottabeller och egna analyser" if wsx is getattr(self, "data_ws", None)
                 else self.matrices.get(wsx.title, {}).get("spec", {}).get("title", "Rapportblad"))
            kv(wsx.title, desc)
        kv("Om data", "Källa, definitioner, datakvalitet och instruktioner")
        r += 1
        defs = self.spec.get("definitions", [])
        if defs:
            h("Definitioner")
            for dd in defs:
                kv(dd["term"], dd["definition"] + (f" Källa: {dd['source']}." if dd.get("source") else ""))
            r += 1
        h("Datakvalitet och tolkning")
        for note in self.spec.get("quality_notes", []) + [
                "Saknade värden visas som #N/A i rapportbladen och som tomma celler i databladet. De är inte noll.",
                "Alla tal i rapportbladen och på dashboarden är formler mot databladet. Byt data i tabellen så räknas allt om."]:
            ws.cell(r, 2, "•").alignment = Alignment(horizontal="right", vertical="top")
            c = ws.cell(r, 3, note)
            c.alignment = Alignment(wrap_text=True, vertical="top")
            c.font = self.f(10)
            r += 1
        r += 1
        h("Pivottabell och utsnitt (görs i Excel)")
        tab = self.spec["data"].get("table", "tblData")
        steps = [
            f"Klicka i tabellen {tab} på bladet {self.data_ws.title}.",
            "Infoga > Pivottabell > Nytt kalkylblad > OK.",
            "Dra fälten till Rader, Kolumner och Värden. Ändra Värden till Medel eller Summa via Värdefältsinställningar.",
            "Infoga utsnitt: Pivottabellanalys > Infoga utsnitt, välj t.ex. kommun eller år.",
            "Med Copilot i Excel kan du skriva: \"Skapa en pivottabell från " + tab + " med kommun som rader, år som kolumner "
            "och medelvärdet av Värde, och lägg till ett utsnitt för nyckeltal.\"",
        ]
        for i, s in enumerate(steps, 1):
            ws.cell(r, 2, f"Steg {i}").font = self.f(10, True)
            c = ws.cell(r, 3, s)
            c.alignment = Alignment(wrap_text=True, vertical="top")
            c.font = self.f(10)
            r += 1
        ws.cell(r + 1, 2, "Skapad med Skillverkets excel-rapport (bygg_excel.py). Granska siffror och slutsatser före spridning.") \
            .font = self.f(9, italic=True, color=self.c["muted"])
        self._print(ws, landscape=False)

    # ---------------------------------------------------------- utskrift
    def _print(self, ws, landscape=True, title_rows=None):
        ws.page_setup.orientation = "landscape" if landscape else "portrait"
        ws.page_setup.paperSize = ws.PAPERSIZE_A4
        ws.page_setup.fitToWidth = 1
        ws.page_setup.fitToHeight = 0
        ws.sheet_properties.pageSetUpPr.fitToPage = True
        ws.print_options.horizontalCentered = False
        ws.page_margins.left = ws.page_margins.right = 0.5
        ws.page_margins.top = ws.page_margins.bottom = 0.6
        if title_rows:
            ws.print_title_rows = title_rows
        ws.oddFooter.left.text = self.spec.get("title", "")
        ws.oddFooter.left.size = 8
        ws.oddFooter.right.text = "Sida &P av &N"
        ws.oddFooter.right.size = 8
        ws.oddHeader.right.text = "&A"
        ws.oddHeader.right.size = 8

    # ---------------------------------------------------------- bygg
    def build(self, out: Path):
        self.wb.remove(self.wb.active)
        self.load_data()
        self.sheet_data()
        for m in self.spec.get("sheets", []):
            self.sheet_matrix(m)
        if self.spec.get("dashboard"):
            self.sheet_dashboard(self.spec["dashboard"])
        # databladet sist före Om data
        self.wb.move_sheet(self.data_ws, offset=len(self.wb.worksheets) - 1 - self.wb.index(self.data_ws))
        self.sheet_about()
        self.wb.active = 0
        p = self.wb.properties
        p.title = self.spec.get("title", "")
        p.subject = self.spec.get("subtitle", "")
        p.creator = self.spec.get("organisation") or "Skillverket excel-rapport"
        p.keywords = ", ".join(self.spec.get("keywords", []))
        p.language = "sv-SE"
        p.description = "Skapad med Skillverkets excel-rapport. Formler räknas om när filen öppnas."
        self.wb.calculation.fullCalcOnLoad = True
        self.wb.save(out)
        inject_cached_values(out, self.wb, self.cache)


def _arith(text: str):
    """Räknar ett enkelt aritmetiskt uttryck (tal, + - * / och parenteser) utan eval. None om det inte går."""
    import ast
    import operator
    ops = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv}

    def ev(node):
        if isinstance(node, ast.Expression):
            return ev(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return float(node.value)
        if isinstance(node, ast.BinOp) and type(node.op) in ops:
            return ops[type(node.op)](ev(node.left), ev(node.right))
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
            v = ev(node.operand)
            return -v if isinstance(node.op, ast.USub) else v
        raise ValueError("otillåtet uttryck")
    try:
        return ev(ast.parse(text, mode="eval"))
    except (ValueError, SyntaxError, ZeroDivisionError):
        return None


def _chart_alt_text(zin, n: str, data: bytes) -> bytes:
    """Sätter diagrammets rubrik som alternativtext (descr) på varje diagram i ritningen.
    openpyxl saknar stöd för alt-text på diagram; texten bör kompletteras med budskapet i Excel."""
    import re
    from xml.sax.saxutils import quoteattr
    try:
        rels = zin.read(f"xl/drawings/_rels/drawing{n}.xml.rels").decode("utf-8")
    except KeyError:
        return data
    targets = {}
    for rel in re.findall(r"<Relationship [^>]*>", rels):
        rid = re.search(r'Id="([^"]+)"', rel)
        tgt = re.search(r'Target="([^"]+)"', rel)
        if rid and tgt and "/charts/" in tgt.group(1):
            targets[rid.group(1)] = tgt.group(1).lstrip("/").replace("../", "xl/")
    xml = data.decode("utf-8")

    def frame(mm):
        block = mm.group(0)
        rid = re.search(r'r:id="([^"]+)"', block)
        if not rid or rid.group(1) not in targets or " descr=" in block:
            return block
        try:
            chart = zin.read(targets[rid.group(1)]).decode("utf-8")
        except KeyError:
            return block
        tm = re.search(r"<(?:c:)?title>(.*?)</(?:c:)?title>", chart, flags=re.S)
        title = " ".join(re.findall(r"<a:t>([^<]*)</a:t>", tm.group(1))) if tm else ""
        if not title:
            return block
        return re.sub(r"<cNvPr ([^>]*?)/>", lambda c: f"<cNvPr {c.group(1)} descr={quoteattr('Diagram: ' + title)}/>",
                      block, count=1)
    xml = re.sub(r"<graphicFrame>.*?</graphicFrame>", frame, xml, flags=re.S)
    return xml.encode("utf-8")


def inject_cached_values(path: Path, wb, cache: dict):
    """Lägger in förberäknade värden (<v>) i formelcellerna så att filen visar siffror även i program som inte
    räknar om (förhandsvisning, Python-läsare). Excel räknar ändå om allt när filen öppnas (fullCalcOnLoad)."""
    import re
    import shutil
    import tempfile
    import zipfile
    from xml.sax.saxutils import escape
    by_sheet: dict[str, dict] = {}
    for (title, coord), v in cache.items():
        by_sheet.setdefault(title, {})[coord] = v
    idx = {ws.title: i + 1 for i, ws in enumerate(wb.worksheets)}
    tmp = Path(tempfile.mkstemp(suffix=".xlsx", dir=path.parent)[1])
    with zipfile.ZipFile(path) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            m = re.match(r"xl/worksheets/sheet(\d+)\.xml$", item.filename)
            if m:
                title = next((t for t, i in idx.items() if i == int(m.group(1))), None)
                vals = by_sheet.get(title, {})
                if vals:
                    xml = data.decode("utf-8")

                    def sub(mm):
                        attrs, formula = mm.group(1), mm.group(2)
                        r = re.search(r'r="([A-Z]+\d+)"', attrs).group(1)
                        if r not in vals:
                            return mm.group(0)
                        v = vals[r]
                        attrs = re.sub(r'\st="[^"]*"', "", attrs)
                        if isinstance(v, str) and v.startswith("#"):
                            return f'<c{attrs} t="e"><f>{formula}</f><v>{v}</v></c>'
                        if isinstance(v, str):
                            return f'<c{attrs} t="str"><f>{formula}</f><v>{escape(v)}</v></c>'
                        return f"<c{attrs}><f>{formula}</f><v>{repr(float(v))}</v></c>"
                    xml = re.sub(r"<c([^>]*)><f>(.*?)</f>(?:<v\s*/>|<v></v>)?</c>", sub, xml)
                    data = xml.encode("utf-8")
            md = re.match(r"xl/drawings/drawing(\d+)\.xml$", item.filename)
            if md:
                data = _chart_alt_text(zin, md.group(1), data)
            zout.writestr(item, data)
    mode = path.stat().st_mode & 0o777
    shutil.move(str(tmp), str(path))
    path.chmod(mode)


def _looks_num(v: str, dec: str) -> bool:
    t = v.replace(" ", "").replace(" ", "")
    if dec != ".":
        t = t.replace(dec, ".")
    try:
        float(t)
        return True
    except ValueError:
        return v in ("", "..", "-")


def main(argv=None):
    ap = argparse.ArgumentParser(description="Bygg en Excel-rapport med dashboard, formler, tabeller och inbyggda diagram från JSON + CSV.")
    ap.add_argument("spec", help="Specifikation i JSON (se references/spec-format.md).")
    ap.add_argument("--ut", required=True, help="Utfil (.xlsx).")
    ap.add_argument("--profil", help="Grafisk profil i JSON (se grafisk-profil) – ersätter färger och typsnitt.")
    args = ap.parse_args(argv)
    sp = Path(args.spec)
    if not sp.exists():
        sys.exit(f"FEL: hittar inte {sp}")
    spec = json.loads(sp.read_text(encoding="utf-8"))
    profile = None
    pp = args.profil or spec.get("profile")
    if pp:
        ppath = Path(pp) if Path(pp).is_absolute() or Path(pp).exists() else sp.parent / pp
        profile = {k: v for k, v in json.loads(ppath.read_text(encoding="utf-8")).items() if not k.startswith("_")}
    x = XL(spec, sp.parent, profile)
    out = Path(args.ut)
    out.parent.mkdir(parents=True, exist_ok=True)
    x.build(out)
    print(f"Skrev {out}")
    print(f"  blad: {', '.join(ws.title for ws in x.wb.worksheets)}")
    print(f"  {len(x.data)} datarader, {len(x.matrices)} rapportblad, "
          f"{sum(len(ws._charts) for ws in x.wb.worksheets)} diagram, {len(x.wb.defined_names)} namngivna områden")
    print("  Formlerna räknas ut när filen öppnas i Excel. Pivottabeller och utsnitt skapas i Excel – se bladet Om data.")
    for w in dict.fromkeys(x.warnings):
        print(f"VARNING  {w}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
