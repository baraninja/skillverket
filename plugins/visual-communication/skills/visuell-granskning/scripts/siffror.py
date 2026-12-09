#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Plockar ut siffror ur visuellt material och jämför dem med ett källunderlag.

Läser pptx, docx, svg, html, md och txt. Känner igen svenska talformat: "12 345",
"12,5 %", "1,2 mnkr", "+3,4 procentenheter", "−1,9 %", "3 mdkr", "450 tkr". Årtal och datum
markeras separat och jämförs inte som mätvärden.

Jämförelse: en CSV- eller JSON-fil med förväntade värden (etikett, värde, enhet, tolerans,
källa, nyckelord). Rapporten visar
  - stämmer      – ett tal nära nyckelorden har förväntat värde inom toleransen
  - avviker      – nyckelorden finns men talet i närheten har ett annat värde
  - hittas inte  – varken nyckelord eller värde hittades i materialet
  - utan källa   – tal i materialet som inte motsvarar något värde i underlaget

Användning:
    python siffror.py presentation.pptx
    python siffror.py rapport.docx --kalla underlag.csv --json siffror.json
    python siffror.py diagram.svg --kalla underlag.json --tolerans 0.5

CSV-kolumner (semikolon eller komma, decimalkomma tillåtet):
    etikett;varde;enhet;tolerans;kalla;nyckelord
    Befolkning 2024;41822;;0;SCB;befolkning|invånare
JSON: {"varden": [{"etikett": ..., "varde": ..., "enhet": "%", "tolerans": 0.05, "kalla": ..., "nyckelord": [...]}]}

Inga nätverksanrop. Skriptet skriver bara till filen som anges med --json.
Källa: Skillverket, skills/visual-communication/visuell-granskning. Licens Apache-2.0.
"""
from __future__ import annotations

import argparse
import csv
import html
import json
import re
import sys
import zipfile
from html.parser import HTMLParser
from pathlib import Path
from xml.etree import ElementTree as ET

MINUS = "−"
SPACES = "    "

# Enheter och skalfaktorer. Värdet normaliseras till basenheten (kr, %, procentenheter, st).
UNITS = [
    (r"procentenheter|procentenhet|p\.?e\.?|%-enheter", "procentenheter", 1),
    (r"%|procent", "%", 1),
    (r"‰|promille", "‰", 1),
    (r"mdkr|miljarder kronor|mdr kr|md kr", "kr", 1e9),
    (r"mnkr|mkr|miljoner kronor|mn kr|milj\.? kr", "kr", 1e6),
    (r"tkr|tusen kronor", "kr", 1e3),
    (r"kronor|kr\b|sek\b", "kr", 1),
    (r"miljarder|mdr", "", 1e9),
    (r"miljoner|milj\.?|mn\b", "", 1e6),
    (r"tusen", "", 1e3),
    (r"personer|invånare|st\b|stycken", "st", 1),
    (r"timmar|tim\b", "timmar", 1),
    (r"dagar|dygn", "dagar", 1),
    (r"år\b", "år-enhet", 1),
]
_UNIT_RE = "|".join(f"(?:{u[0]})" for u in UNITS)

NUM_RE = re.compile(
    r"(?<![\w,.])"
    r"(?P<sign>[+\-" + MINUS + r"±]\s?)?"
    r"(?P<int>\d{1,3}(?:[" + SPACES + r"]\d{3})+|\d+)"
    r"(?:(?P<dec>,\d+)|(?P<dot>\.\d+))?"
    r"(?![\d])"
    r"(?:\s?(?P<unit>" + _UNIT_RE + r"))?",
    re.IGNORECASE,
)
DATE_RE = re.compile(r"\b(19|20)\d{2}-\d{2}-\d{2}\b")
RANGE_YEAR_RE = re.compile(r"\b(19|20)\d{2}\s?[–-]\s?(19|20)?\d{2}\b")


def unit_of(raw_unit: str | None):
    if not raw_unit:
        return "", 1.0
    for pat, unit, factor in UNITS:
        if re.fullmatch(pat, raw_unit.strip(), re.IGNORECASE):
            return unit, factor
    return raw_unit.strip(), 1.0


def parse_number(s: str) -> float | None:
    """Tolkar ett enskilt tal i svenskt format ("12 345,6", "−3,4", "1.5")."""
    m = NUM_RE.search(s.strip())
    if not m:
        return None
    return _value(m)[0]


def _value(m):
    intpart = re.sub(f"[{SPACES}]", "", m.group("int"))
    dec = m.group("dec") or ""
    dot = m.group("dot") or ""
    txt = intpart + ("." + dec[1:] if dec else (dot if dot else ""))
    v = float(txt)
    sign = (m.group("sign") or "").strip()
    if sign in ("-", MINUS):
        v = -v
    unit, factor = unit_of(m.group("unit"))
    return v * factor, unit, v, sign, bool(dot)


def extract_numbers(text: str, where: str = "", context_chars: int = 60) -> list[dict]:
    """Alla tal i en text med typ, normaliserat värde, enhet och sammanhang."""
    out = []
    if not text:
        return out
    dates = [(m.start(), m.end()) for m in DATE_RE.finditer(text)]
    for m in NUM_RE.finditer(text):
        if any(a <= m.start() < b for a, b in dates):
            continue
        try:
            value, unit, shown, sign, dot = _value(m)
        except ValueError:
            continue
        raw = m.group(0).strip()
        intpart = re.sub(f"[{SPACES}]", "", m.group("int"))
        kind = "värde"
        if not m.group("dec") and not dot and not unit and not sign and len(intpart) == 4 and 1900 <= int(intpart) <= 2099:
            kind = "årtal"
        elif unit == "procentenheter":
            kind = "förändring"
        elif sign in ("+", "±"):
            kind = "förändring"
        a, b = max(0, m.start() - context_chars), min(len(text), m.end() + context_chars)
        ctx = re.sub(r"\s+", " ", text[a:b]).strip()
        item = {"text": raw, "varde": round(value, 10), "visat_varde": shown, "enhet": unit, "typ": kind,
                "plats": where, "sammanhang": ctx}
        if dot:
            item["anmarkning"] = "punkt som decimaltecken – svensk standard är decimalkomma"
        if m.group("dec") and len(m.group("dec")) == 4 and len(intpart) <= 3 and not unit:
            item["anmarkning"] = "komma kan vara engelsk tusentalsavgränsare"
        out.append(item)
    return out


# ------------------------------------------------------------------ läsare

class _HTMLText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts, self.skip = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self.skip += 1
        if tag in ("p", "div", "li", "tr", "br", "h1", "h2", "h3", "h4", "td", "th", "figcaption", "title"):
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in ("script", "style") and self.skip:
            self.skip -= 1

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)


def read_segments(path: Path) -> list[tuple[str, str]]:
    """(plats, text)-segment ur en fil."""
    suf = path.suffix.lower()
    if suf == ".pptx":
        return _pptx_segments(path)
    if suf == ".docx":
        return _docx_segments(path)
    if suf == ".svg":
        root = ET.parse(str(path)).getroot()
        segs = []
        for i, el in enumerate(root.iter()):
            if el.tag.split("}")[-1] == "text":
                segs.append((f"text #{i}", "".join(el.itertext())))
            elif el.tag.split("}")[-1] in ("title", "desc"):
                segs.append((el.tag.split("}")[-1], "".join(el.itertext())))
        return segs
    if suf in (".html", ".htm"):
        p = _HTMLText()
        p.feed(path.read_text(encoding="utf-8", errors="replace"))
        text = html.unescape("".join(p.parts))
        return [(f"rad {i + 1}", line) for i, line in enumerate(text.splitlines()) if line.strip()]
    text = path.read_text(encoding="utf-8", errors="replace")
    return [(f"rad {i + 1}", line) for i, line in enumerate(text.splitlines()) if line.strip()]


def _pptx_segments(path: Path):
    from pptx import Presentation
    prs = Presentation(str(path))
    segs = []

    def shapes(coll, n, prefix=""):
        for sh in coll:
            name = f"bild {n}, {prefix}{sh.name}"
            try:
                if sh.shape_type is not None and int(sh.shape_type) == 6:  # grupp
                    shapes(sh.shapes, n, prefix + sh.name + " › ")
                    continue
            except Exception:
                pass
            if getattr(sh, "has_text_frame", False) and sh.has_text_frame:
                for pi, p in enumerate(sh.text_frame.paragraphs):
                    t = "".join(r.text for r in p.runs)
                    if t.strip():
                        segs.append((name, t))
            if getattr(sh, "has_table", False) and sh.has_table:
                for ri, row in enumerate(sh.table.rows):
                    cells = [c.text for c in row.cells]
                    segs.append((f"{name} (tabellrad {ri + 1})", " | ".join(cells)))
            if getattr(sh, "has_chart", False) and sh.has_chart:
                try:
                    ch = sh.chart
                    cats = list(ch.plots[0].categories) if ch.plots else []
                    for plot in ch.plots:
                        for s in plot.series:
                            for c, v in zip(cats, s.values):
                                if v is not None:
                                    segs.append((f"{name} (diagram, serie {s.name})",
                                                 f"{s.name} {c}: {str(v).replace('.', ',')}"))
                except Exception:
                    pass

    for n, slide in enumerate(prs.slides, 1):
        shapes(slide.shapes, n)
        try:
            if slide.has_notes_slide:
                t = slide.notes_slide.notes_text_frame.text
                if t.strip():
                    segs.append((f"bild {n}, anteckningar", t))
        except Exception:
            pass
    return segs


def _docx_segments(path: Path):
    try:
        import docx
        d = docx.Document(str(path))
        segs = [(f"stycke {i + 1}", p.text) for i, p in enumerate(d.paragraphs) if p.text.strip()]
        for ti, t in enumerate(d.tables):
            for ri, row in enumerate(t.rows):
                segs.append((f"tabell {ti + 1}, rad {ri + 1}", " | ".join(c.text for c in row.cells)))
        return segs
    except ImportError:
        with zipfile.ZipFile(path) as z:
            xml = z.read("word/document.xml").decode("utf-8")
        text = re.sub(r"<w:p[ >].*?</w:p>", lambda m: re.sub(r"<[^>]+>", "", m.group(0)) + "\n", xml, flags=re.S)
        return [(f"stycke {i + 1}", t) for i, t in enumerate(text.splitlines()) if t.strip()]


# ------------------------------------------------------------------ källunderlag

def read_expected(path: Path) -> list[dict]:
    if path.suffix.lower() == ".json":
        data = json.loads(path.read_text(encoding="utf-8"))
        rows = data.get("varden", data) if isinstance(data, dict) else data
    else:
        text = path.read_text(encoding="utf-8-sig")
        delim = ";" if text.count(";") >= text.count(",") else ","
        rows = list(csv.DictReader(text.splitlines(), delimiter=delim))
    out = []
    for r in rows:
        v = r.get("varde", r.get("värde", r.get("value")))
        if isinstance(v, str):
            pv = parse_number(v)
            if pv is None:
                continue
            v = pv
        if v is None:
            continue
        unit_raw = (r.get("enhet") or "").strip()
        unit, factor = unit_of(unit_raw) if unit_raw else ("", 1.0)
        tol = r.get("tolerans")
        tol = parse_number(str(tol)) if tol not in (None, "") else None
        kw = r.get("nyckelord") or []
        if isinstance(kw, str):
            kw = [k.strip() for k in re.split(r"[|]", kw) if k.strip()]
        label = r.get("etikett") or r.get("label") or ""
        out.append({"etikett": label, "varde": float(v) * factor, "enhet": unit, "tolerans": tol,
                    "kalla": r.get("kalla") or r.get("källa") or "", "nyckelord": kw or [label]})
    return out


def _close(a: float, b: float, tol: float | None) -> bool:
    if tol is None:
        # Standard: avrundning till visad precision (0,5 % relativt eller 0,05 absolut)
        tol = max(abs(b) * 0.005, 0.05)
    return abs(a - b) <= tol + 1e-9


def _unit_ok(found: str, exp: str) -> bool:
    if not exp or not found:
        return True
    return found == exp


def compare(numbers: list[dict], expected: list[dict], default_tol: float | None = None) -> dict:
    results = []
    used = set()
    for e in expected:
        tol = e["tolerans"] if e["tolerans"] is not None else default_tol
        kws = [k.lower() for k in e["nyckelord"] if k]
        near = [i for i, n in enumerate(numbers) if n["typ"] != "årtal" and any(k in n["sammanhang"].lower() for k in kws)]
        match = [i for i in near if _close(numbers[i]["varde"], e["varde"], tol) and _unit_ok(numbers[i]["enhet"], e["enhet"])]
        if match:
            used.update(match)
            results.append({"status": "stämmer", "forvantat": e, "hittat": [numbers[i] for i in match]})
            continue
        anywhere = [i for i, n in enumerate(numbers) if n["typ"] != "årtal" and _close(n["varde"], e["varde"], tol)
                    and _unit_ok(n["enhet"], e["enhet"])]
        if near:
            cand = [numbers[i] for i in near if _unit_ok(numbers[i]["enhet"], e["enhet"])] or [numbers[i] for i in near]
            results.append({"status": "avviker", "forvantat": e, "hittat": cand[:5],
                            "kommentar": "Nyckelorden finns men talet i närheten skiljer sig från underlaget."})
            used.update(anywhere)
        elif anywhere:
            used.update(anywhere)
            results.append({"status": "stämmer (värdet hittat utan nyckelord)", "forvantat": e,
                            "hittat": [numbers[i] for i in anywhere][:5]})
        else:
            results.append({"status": "hittas inte", "forvantat": e, "hittat": []})
    unsourced = []
    for i, n in enumerate(numbers):
        if i in used or n["typ"] == "årtal":
            continue
        if any(_close(n["varde"], e["varde"], e["tolerans"] if e["tolerans"] is not None else default_tol) for e in expected):
            continue
        unsourced.append(n)
    return {"jamforelser": results, "utan_kalla": unsourced}


def fmt(v: float) -> str:
    s = f"{v:,.2f}".rstrip("0").rstrip(".").replace(",", " ").replace(".", ",")
    return s


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Plockar ut siffror (svenska format) ur pptx/docx/svg/html/md/txt och "
                                             "jämför dem med ett källunderlag i CSV eller JSON.")
    ap.add_argument("fil", help="material att granska")
    ap.add_argument("--kalla", help="CSV/JSON med förväntade värden")
    ap.add_argument("--tolerans", type=float, help="standardtolerans (absolut) när underlaget saknar tolerans")
    ap.add_argument("--json", help="skriv fullständig rapport som JSON hit")
    ap.add_argument("--med-artal", action="store_true", help="lista även årtal")
    a = ap.parse_args(argv)
    path = Path(a.fil)
    if not path.exists():
        print(f"Fel: hittar inte {path}", file=sys.stderr)
        return 2
    try:
        segs = read_segments(path)
    except Exception as e:
        print(f"Fel: kunde inte läsa {path.name} ({e})", file=sys.stderr)
        return 2
    numbers = []
    for where, text in segs:
        numbers += extract_numbers(text, where)
    shown = [n for n in numbers if a.med_artal or n["typ"] != "årtal"]
    report = {"fil": path.name, "antal_tal": len(shown), "tal": shown}
    print(f"{path.name}: {len(shown)} tal hittade ({sum(1 for n in numbers if n['typ'] == 'årtal')} årtal ej medräknade).")
    notes = [n for n in shown if n.get("anmarkning")]
    for n in notes[:10]:
        print(f"  Obs ({n['plats']}): \"{n['text']}\" – {n['anmarkning']}")
    if a.kalla:
        exp = read_expected(Path(a.kalla))
        cmp_ = compare(numbers, exp, a.tolerans)
        report.update(cmp_)
        counts = {}
        for r in cmp_["jamforelser"]:
            counts[r["status"]] = counts.get(r["status"], 0) + 1
        print("Jämförelse med underlaget: " + ", ".join(f"{k}: {v}" for k, v in counts.items()))
        for r in cmp_["jamforelser"]:
            if r["status"] in ("avviker", "hittas inte"):
                e = r["forvantat"]
                found = "; ".join(f"\"{h['text']}\" ({h['plats']})" for h in r["hittat"][:3]) or "–"
                print(f"  [{r['status']}] {e['etikett']}: underlaget {fmt(e['varde'])} {e['enhet']}".rstrip()
                      + f" – i materialet: {found}")
        if cmp_["utan_kalla"]:
            print(f"Tal utan motsvarighet i underlaget: {len(cmp_['utan_kalla'])}")
            for n in cmp_["utan_kalla"][:15]:
                print(f"  - \"{n['text']}\" ({n['plats']}): …{n['sammanhang'][:70]}…")
    if a.json:
        Path(a.json).write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"Rapport: {a.json}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
