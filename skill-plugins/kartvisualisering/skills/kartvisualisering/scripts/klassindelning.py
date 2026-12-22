#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Klassindelning för tematiska kartor (koropleter).

Metoder: kvantiler, lika intervall, naturliga brytpunkter (Fisher-Jenks, exakt optimering),
standardavvikelse, manuella gränser och divergerande klasser runt ett referensvärde (t.ex. riket).
Gränserna avrundas till läsbara tal och antalet områden per klass redovisas.

Delad modul (shared/scripts): används av kartvisualisering och deso-regso-kartor via shared_files.

Endast Pythons standardbibliotek. Kan användas som modul (från karta.py) eller fristående:

    python klassindelning.py data.csv --kolumn varde --metod jenks --klasser 5
    python klassindelning.py data.csv --kolumn andel --metod divergerande --referens 77 --klasser 6
    python klassindelning.py data.csv --kolumn andel --metod manuell --granser 60,70,80,90
    python klassindelning.py data.csv --kolumn andel --jamfor          # alla metoder sida vid sida

CSV-filen kan vara utdata från kodmatchning.py. Värden som "..", tomma celler och text räknas
inte (de redovisas som saknade eller skyddade i kartan, aldrig som noll).
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import statistics
import sys
from pathlib import Path

METODER = {
    "kvantiler": "Kvantiler – lika många områden i varje klass",
    "lika": "Lika intervall – lika breda klasser",
    "jenks": "Naturliga brytpunkter (Fisher-Jenks) – minimerar variationen inom klasserna",
    "stdav": "Standardavvikelse – klasser i steg om en standardavvikelse kring medelvärdet",
    "manuell": "Manuella gränser – angivna av användaren (t.ex. målvärden eller jämna tal)",
    "divergerande": "Divergerande – symmetriska klasser under och över ett referensvärde",
}
ALIAS = {"quantile": "kvantiler", "kvantil": "kvantiler", "equal": "lika", "lika-intervall": "lika",
         "naturliga": "jenks", "fisher": "jenks", "fisher-jenks": "jenks", "std": "stdav",
         "standardavvikelse": "stdav", "manual": "manuell", "diverging": "divergerande"}

MINUS = "−"
NBSP = " "


# ---------------------------------------------------------------- hjälpfunktioner

def to_number(v):
    """Tolkar tal med svensk eller engelsk formatering. Returnerar None för saknat/skyddat/text."""
    if v is None or isinstance(v, bool):
        return None
    if isinstance(v, (int, float)):
        return None if (isinstance(v, float) and math.isnan(v)) else float(v)
    s = str(v).strip().replace(NBSP, "").replace(" ", "").replace(MINUS, "-").replace(" ", "")
    if not s or s in {"..", ".", "-", "–", "x", "X", "*", "NA", "na", "saknas"}:
        return None
    if s.count(",") == 1 and s.count(".") == 0:
        s = s.replace(",", ".")
    elif s.count(",") >= 1 and s.count(".") == 1 and s.index(",") < s.index("."):
        s = s.replace(",", "")
    try:
        return float(s.rstrip("%"))
    except ValueError:
        return None


def data_decimals(values: list[float], max_dec: int = 3) -> int:
    """Antal decimaler som data faktiskt har (t.ex. 1 för 85,6)."""
    best = 0
    for v in values:
        for d in range(max_dec + 1):
            if abs(round(v, d) - v) < 1e-9 * max(1.0, abs(v)):
                best = max(best, d)
                break
        else:
            best = max_dec
    return best


def fmt(v: float, decimals: int) -> str:
    """Svensk sifferformatering: hårt mellanslag för tusental, decimalkomma, typografiskt minus."""
    if v is None:
        return ".."
    if abs(v) < 0.5 * 10 ** (-decimals):
        v = 0.0
    s = f"{abs(v):,.{decimals}f}".replace(",", NBSP).replace(".", ",")
    return (MINUS + s) if v < 0 else s


def _unit(decimals: int) -> float:
    return 10.0 ** (-decimals)


def _decimals_of(u: float) -> int:
    return max(0, -int(math.floor(math.log10(u) + 1e-9)))


# ---------------------------------------------------------------- metoder

def quantile_breaks(vals: list[float], k: int) -> list[float]:
    s = sorted(vals)
    n = len(s)
    inner = []
    for i in range(1, k):
        pos = i * n / k
        lo = s[max(0, math.ceil(pos) - 1)]
        hi = s[min(n - 1, math.ceil(pos))]
        inner.append((lo + hi) / 2)
    return [s[0]] + inner + [s[-1]]


def equal_breaks(vals: list[float], k: int) -> list[float]:
    lo, hi = min(vals), max(vals)
    w = (hi - lo) / k
    return [lo + i * w for i in range(k)] + [hi]


def jenks_breaks(vals: list[float], k: int, max_n: int = 2000) -> tuple[list[float], str | None]:
    """Fisher-Jenks: exakt optimal indelning i k klasser (minsta kvadratsumma inom klasser).

    Dynamisk programmering O(k·n²). För n > max_n används ett jämnt fördelat urval av de sorterade
    värdena (redovisas i varningen)."""
    s = sorted(vals)
    note = None
    if len(s) > max_n:
        idx = [round(i * (len(s) - 1) / (max_n - 1)) for i in range(max_n)]
        s = [s[i] for i in idx]
        note = f"Jenks beräknades på ett jämnt urval om {max_n} av {len(vals)} sorterade värden."
    n = len(s)
    k = min(k, n)
    pre = [0.0] * (n + 1)
    pre2 = [0.0] * (n + 1)
    for i, v in enumerate(s):
        pre[i + 1] = pre[i] + v
        pre2[i + 1] = pre2[i] + v * v

    def ssd(i, j):  # inklusive i..j
        m = j - i + 1
        t = pre[j + 1] - pre[i]
        return (pre2[j + 1] - pre2[i]) - t * t / m

    INF = float("inf")
    cost = [[INF] * n for _ in range(k)]
    back = [[0] * n for _ in range(k)]
    for j in range(n):
        cost[0][j] = ssd(0, j)
    for c in range(1, k):
        for j in range(c, n):
            best, arg = INF, c
            for i in range(c, j + 1):  # klass c börjar på i
                v = cost[c - 1][i - 1] + ssd(i, j)
                if v < best:
                    best, arg = v, i
            cost[c][j], back[c][j] = best, arg
    starts = []
    j = n - 1
    for c in range(k - 1, 0, -1):
        i = back[c][j]
        starts.append(i)
        j = i - 1
    starts.reverse()
    inner = [(s[i - 1] + s[i]) / 2 for i in starts]
    return [s[0]] + inner + [s[-1]], note


def stddev_breaks(vals: list[float], k: int) -> list[float]:
    m = statistics.fmean(vals)
    sd = statistics.pstdev(vals) or 1.0
    if k % 2:
        offs = [(i + 0.5) for i in range(k // 2)]
        inner = sorted([m - o * sd for o in offs] + [m + o * sd for o in offs])
    else:
        offs = list(range(1, k // 2))
        inner = sorted([m - o * sd for o in offs] + [m] + [m + o * sd for o in offs])
    lo, hi = min(vals), max(vals)
    inner = [b for b in inner if lo < b < hi]
    return [lo] + inner + [hi]


def diverging_breaks(vals: list[float], k: int, ref: float) -> tuple[list[float], list[int]]:
    """Symmetriska lika breda klasser kring ref. Returnerar gränser och index i den fulla
    symmetriska färgskalan (så att färgintensiteten motsvarar avståndet till ref även när
    yttre klasser saknar områden och tas bort)."""
    lo, hi = min(vals), max(vals)
    d = max(abs(lo - ref), abs(hi - ref)) or 1.0
    full = [ref - d + 2 * d * i / k for i in range(k + 1)]
    keep = [i for i in range(k) if not (full[i + 1] < lo or full[i] > hi)]
    edges = [full[i] for i in keep] + [full[keep[-1] + 1]]
    edges[0], edges[-1] = min(edges[0], lo), max(edges[-1], hi)
    return edges, keep


# ---------------------------------------------------------------- avrundning och etiketter

def rounding_unit(vals: list[float], k: int) -> float:
    """Avrundningsenhet för inre gränser: ett jämnt tal som är högst halva klassbredden."""
    span = (max(vals) - min(vals)) or abs(max(vals)) or 1.0
    return 10 ** math.floor(math.log10(span / max(k, 1) / 2))


def round_edges(edges: list[float], vals: list[float], decimals_data: int, keep_ref: float | None = None) -> list[float]:
    """Avrundar inre gränser till läsbara tal; yttre gränser blir datas min och max
    (avrundade utåt i dataprecisionen) så att hela omfånget täcks."""
    k = len(edges) - 1
    q = _unit(decimals_data)
    u = max(rounding_unit(vals, k), q)
    lo, hi = min(vals), max(vals)
    low = math.floor(lo / q + 1e-9) * q
    high = math.ceil(hi / q - 1e-9) * q
    for _ in range(6):
        inner = [round(b / u) * u for b in edges[1:-1]]
        if keep_ref is not None:
            inner = [keep_ref if abs(b - keep_ref) < u / 2 else b for b in inner]
        out = [low] + inner + [high]
        if all(out[i] < out[i + 1] for i in range(len(out) - 1)):
            return [round(x, decimals_data + 3) for x in out]
        u /= 10
        if u < q:
            break
    return edges


def assign(v: float, edges: list[float]) -> int | None:
    """Klassindex för v: [gräns_i, gräns_i+1), sista klassen sluten. None om utanför."""
    if v is None:
        return None
    if v < edges[0] - 1e-9 or v > edges[-1] + 1e-9:
        return None
    for i in range(len(edges) - 1):
        if v < edges[i + 1] - 1e-12:
            return i
    return len(edges) - 2


def labels(edges: list[float], decimals_data: int, unit: str = "") -> tuple[list[str], int]:
    """Etiketter som "70,0–74,9" när gränserna går jämnt upp i dataprecisionen,
    annars "70,05–<74,95". Returnerar (etiketter, decimaler)."""
    q = _unit(decimals_data)
    dec_edges = max(data_decimals(edges, 4), 0)
    out = []
    if dec_edges <= decimals_data:
        dec = decimals_data
        for i in range(len(edges) - 1):
            a = edges[i]
            b = edges[i + 1] if i == len(edges) - 2 else edges[i + 1] - q
            if b < a:
                b = a
            sep = " – " if (a < 0 or b < 0) else "–"
            out.append(f"{fmt(a, dec)}{sep}{fmt(b, dec)}")
    else:
        dec = dec_edges
        for i in range(len(edges) - 1):
            a, b = edges[i], edges[i + 1]
            last = i == len(edges) - 2
            out.append(f"{fmt(a, dec)} – {'' if last else 'under '}{fmt(b, dec)}")
    if unit:
        out = [f"{s} {unit}".replace(" %", NBSP + "%") for s in out]
    return out, dec


def gvf(vals: list[float], edges: list[float]) -> float:
    """Goodness of variance fit (0–1): hur mycket av variationen klasserna fångar."""
    m = statistics.fmean(vals)
    sdam = sum((v - m) ** 2 for v in vals)
    if sdam == 0:
        return 1.0
    groups: dict[int, list[float]] = {}
    for v in vals:
        groups.setdefault(assign(v, edges), []).append(v)
    sdcm = sum(sum((v - statistics.fmean(g)) ** 2 for v in g) for g in groups.values())
    return round(1 - sdcm / sdam, 3)


# ---------------------------------------------------------------- huvudfunktion

def classify(values, method: str = "kvantiler", k: int = 5, breaks=None, reference: float | None = None,
             round_breaks: bool = True, unit: str = "", decimals: int | None = None) -> dict:
    """Klassindelar värden. values: lista eller dict kod→värde (icke-numeriska ignoreras).

    decimals: visningsprecision. Värdena avrundas till den före klassningen så att klasserna
    stämmer med de tal läsaren ser i tabeller och verktygstips. Standard: härleds ur data.

    Returnerar dict med edges, labels, counts, color_index, method, warnings, gvf, decimals."""
    method = ALIAS.get(method, method)
    if method not in METODER:
        raise ValueError(f"Okänd metod '{method}'. Välj bland: {', '.join(METODER)}")
    raw = list(values.values()) if isinstance(values, dict) else list(values)
    vals = [x for x in (to_number(v) for v in raw) if x is not None]
    warnings: list[str] = []
    if not vals:
        raise ValueError("Inga numeriska värden att klassindela.")
    n = len(vals)
    dd = data_decimals(vals)
    if decimals is None:
        # Visningsprecision: högst en decimal finare än avrundningsenheten (t.ex. 85,6 %).
        decimals = min(dd, _decimals_of(rounding_unit(vals, k)) + 1)
    if decimals < dd:
        vals = [round(v, decimals) for v in vals]
        dd = decimals
    distinct = len(set(vals))
    if method != "manuell":
        kmax = max(2, min(7, distinct, n // 3 if n >= 6 else 2))
        if k > 7:
            warnings.append("Fler än 7 klasser går inte att skilja åt med färg – använder 7.")
            k = 7
        if k > kmax:
            warnings.append(f"{k} klasser är för många för {n} värden ({distinct} unika) – använder {kmax}.")
            k = kmax
        if n < 15:
            warnings.append(f"Endast {n} områden: överväg ett stapeldiagram eller en tabell i stället för, eller som komplement till, kartan.")
    color_index = None
    note = None
    if method == "kvantiler":
        edges = quantile_breaks(vals, k)
    elif method == "lika":
        edges = equal_breaks(vals, k)
    elif method == "jenks":
        edges, note = jenks_breaks(vals, k)
    elif method == "stdav":
        edges = stddev_breaks(vals, k)
        if len(edges) - 1 != k:
            warnings.append(f"Standardavvikelseklasser gav {len(edges) - 1} klasser inom dataomfånget.")
    elif method == "divergerande":
        if reference is None:
            reference = statistics.median(vals)
            warnings.append(f"Inget referensvärde angivet – medianen {fmt(reference, dd)} används. Ange helst riket eller ett målvärde.")
        edges, color_index = diverging_breaks(vals, k, reference)
        if len(color_index) < k:
            warnings.append(f"{k - len(color_index)} yttre klass(er) saknar områden och visas inte; färgerna behåller sin plats i den symmetriska skalan.")
    else:  # manuell
        if not breaks:
            raise ValueError("Manuell klassindelning kräver gränser (breaks).")
        b = sorted(float(x) for x in breaks)
        lo, hi = min(vals), max(vals)
        inner = [x for x in b if lo < x < hi]
        dropped = [x for x in b if not (lo < x < hi)]
        edges = [min(lo, b[0]) if b[0] <= lo else lo] + inner + [max(hi, b[-1]) if b[-1] >= hi else hi]
        if b[0] <= lo:
            edges[0] = b[0]
        if b[-1] >= hi:
            edges[-1] = b[-1]
        if dropped and not (b[0] <= lo and b[-1] >= hi and len(dropped) == 2):
            extra = [x for x in dropped if x not in (b[0], b[-1])]
            if extra:
                warnings.append(f"Gränserna {', '.join(fmt(x, dd) for x in extra)} ligger utanför dataomfånget och används inte.")
        q = _unit(dd)
        edges[0] = min(edges[0], math.floor(lo / q + 1e-9) * q)
        edges[-1] = max(edges[-1], math.ceil(hi / q - 1e-9) * q)
        if b[0] > lo:
            edges[0] = round(math.floor(lo / q + 1e-9) * q, dd + 3)
        if b[-1] < hi:
            edges[-1] = round(math.ceil(hi / q - 1e-9) * q, dd + 3)
        round_breaks = False
    if note:
        warnings.append(note)
    if round_breaks:
        edges = round_edges(edges, vals, dd, keep_ref=reference if method == "divergerande" else None)
    # säkerställ att hela omfånget täcks
    edges[0] = min(edges[0], min(vals))
    edges[-1] = max(edges[-1], max(vals))
    kk = len(edges) - 1
    counts = [0] * kk
    outside = 0
    for v in vals:
        c = assign(v, edges)
        if c is None:
            outside += 1
        else:
            counts[c] += 1
    if outside:
        warnings.append(f"{outside} värden hamnar utanför klasserna – kontrollera gränserna.")
    empty = [i + 1 for i, c in enumerate(counts) if c == 0]
    if empty:
        warnings.append(f"Klass {', '.join(map(str, empty))} är tom – överväg färre klasser eller andra gränser.")
    if method == "kvantiler" and n / kk < 3:
        warnings.append("Kvantiler med färre än tre områden per klass ger instabila gränser.")
    if method == "kvantiler" and distinct < n * 0.4:
        warnings.append("Många lika värden: kvantilklasserna kan bli olika stora.")
    if method == "divergerande" and color_index is None:
        color_index = list(range(kk))
    labs, dec = labels(edges, dd, unit)
    return {
        "method": method, "method_sv": METODER[method], "k": kk, "edges": edges, "labels": labs,
        "counts": counts, "n": n, "decimals": dec, "data_decimals": dd, "reference": reference,
        "color_index": color_index, "gvf": gvf(vals, edges), "min": min(vals), "max": max(vals),
        "warnings": warnings,
    }


def report(res: dict, title: str = "") -> str:
    lines = [f"Klassindelning{': ' + title if title else ''}",
             f"Metod: {res['method_sv']}",
             f"Antal värden: {res['n']}  (min {fmt(res['min'], res['data_decimals'])}, max {fmt(res['max'], res['data_decimals'])})"]
    if res.get("reference") is not None:
        lines.append(f"Referensvärde: {fmt(res['reference'], res['data_decimals'])}")
    lines.append(f"Variansanpassning (GVF): {fmt(res['gvf'], 2)}")
    lines.append("Klasser:")
    for i, (lab, c) in enumerate(zip(res["labels"], res["counts"])):
        lines.append(f"  {i + 1}. {lab:<24} {c:>4} områden")
    for w in res["warnings"]:
        lines.append(f"VARNING: {w}")
    return "\n".join(lines)


def read_column(path: Path, column: str | None) -> tuple[list, str]:
    text = path.read_text(encoding="utf-8-sig")
    dialect = csv.Sniffer().sniff(text[:4000], delimiters=",;\t") if text else csv.excel
    rows = list(csv.DictReader(text.splitlines(), dialect=dialect))
    if not rows:
        raise SystemExit("Filen innehåller inga rader.")
    cols = list(rows[0].keys())
    if column is None:
        cand = [c for c in cols if c.lower() not in {"kod", "namn", "kommun", "lan", "län", "region"}]
        num = [c for c in cand if sum(to_number(r[c]) is not None for r in rows) >= len(rows) * 0.5]
        if not num:
            raise SystemExit(f"Hittar ingen numerisk kolumn. Ange --kolumn bland: {', '.join(cols)}")
        column = num[0]
    if column not in cols:
        raise SystemExit(f"Kolumnen '{column}' finns inte. Kolumner: {', '.join(cols)}")
    return [r[column] for r in rows], column


def main(argv=None):
    ap = argparse.ArgumentParser(description="Klassindelning för koropletkartor (kvantiler, lika intervall, Jenks, standardavvikelse, manuell, divergerande).")
    ap.add_argument("fil", help="CSV-fil med värden (t.ex. från kodmatchning.py)")
    ap.add_argument("--kolumn", help="Kolumn med värden (standard: första numeriska kolumnen)")
    ap.add_argument("--metod", default="kvantiler", help=f"Metod: {', '.join(METODER)} (standard kvantiler)")
    ap.add_argument("--klasser", type=int, default=5, help="Antal klasser (standard 5, högst 7)")
    ap.add_argument("--granser", help="Manuella gränser, kommaseparerade (punkt som decimaltecken), t.ex. 60,70,80")
    ap.add_argument("--referens", type=float, help="Referensvärde för divergerande klasser, t.ex. rikets värde")
    ap.add_argument("--enhet", default="", help="Enhet i etiketterna, t.ex. %%")
    ap.add_argument("--decimaler", type=int, help="Visningsprecision (decimaler); värdena avrundas till den före klassningen")
    ap.add_argument("--ej-avrunda", action="store_true", help="Avrunda inte gränserna")
    ap.add_argument("--jamfor", action="store_true", help="Jämför kvantiler, lika intervall, Jenks och standardavvikelse")
    ap.add_argument("--out", help="Skriv resultatet som JSON till denna fil")
    a = ap.parse_args(argv)
    vals, col = read_column(Path(a.fil), a.kolumn)
    breaks = [float(x) for x in a.granser.split(",")] if a.granser else None
    if a.jamfor:
        out = {}
        for m in ["kvantiler", "lika", "jenks", "stdav"]:
            r = classify(vals, m, a.klasser, unit=a.enhet, decimals=a.decimaler)
            out[m] = r
            print(report(r, col) + "\n")
        best = max(out, key=lambda m: out[m]["gvf"])
        print(f"Högst variansanpassning: {METODER[best]} (GVF {fmt(out[best]['gvf'], 2)}). "
              "Välj ändå metod efter syftet – se references/metodik.md.")
        res = out
    else:
        res = classify(vals, a.metod, a.klasser, breaks, a.referens, not a.ej_avrunda, a.enhet, a.decimaler)
        print(report(res, col))
    if a.out:
        Path(a.out).write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"Skrev {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
