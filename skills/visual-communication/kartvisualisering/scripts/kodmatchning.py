#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Kodmatchning: koppla användarens tabell till kommun- eller länskoder innan kartan ritas.

Läser CSV eller Excel (openpyxl eller pandas om de finns, annars bara CSV), hittar kolumnen med
områden, matchar koder och/eller namn mot SCB:s kodlista (290 kommuner, 21 län) och redovisar
täckningen: matchade, omatchade, dubbletter och kommuner/län som saknas i underlaget.

Hanterar bland annat:
- koder som tappat inledande nolla i Excel (114 -> 0114, 1 -> 01),
- Kolada-id för regioner (0001 -> 01), riket (00, 0000) som inte ritas,
- gamla koder enligt kodändringslistan (t.ex. Heby 1917 -> 0331 från 2007),
- namn med "kommun", "Region X", "X län", "Xs län", versaler, bindestreck och å/ä/ö-varianter
  (Goteborg, Malmo, "Upplands-Väsby"), samt "0180 Stockholm" och "Stockholm (0180)".

Gissar aldrig tyst: tvetydiga namn (t.ex. "Stockholm" som både kommun och län när nivån är okänd)
och namn som bara liknar ett område flaggas med förslag men matchas inte.

    python kodmatchning.py data.xlsx --out matchad.csv --rapport rapport.md
    python kodmatchning.py data.csv --niva lan --omrade Region --varden "Andel,Antal"

Inga nätverksanrop. Skriver bara de filer som anges.
"""
from __future__ import annotations

import argparse
import csv
import difflib
import io
import re
import sys
import unicodedata
from pathlib import Path

NBSP = " "
SKYDDAT = {"..", "x", "X", "*", "sekretess", "röjanderisk", "Privacy", "privacy", "skyddat"}
RIKET = {"riket", "sverige", "hela landet", "hela riket", "totalt", "riket totalt", "samtliga kommuner"}
SAKNAS = {"", "-", "–", "saknas", "NA", "na", "N/A", "Missing", "missing", "."}


# ---------------------------------------------------------------- resurser

def find_resource(rel: str) -> Path:
    """Hittar en paketresurs (t.ex. assets/geodata/kommuner.json) relativt skriptets plats.

    I ett byggt paket ligger den i <paket>/<rel>. I Skillverkets källträd ligger den under
    shared/<rel>; då söks uppåt i katalogträdet."""
    here = Path(__file__).resolve().parent
    cands = [here.parent / rel, here / rel]
    for p in [here, *here.parents]:
        cands.append(p / "shared" / rel)
    for c in cands:
        if c.exists():
            return c
    raise FileNotFoundError(f"Hittar inte {rel}. Den ska ligga i paketets {rel} (följer med skillen).")


def load_codes() -> dict[str, dict]:
    """Kodlistan: kod -> rad (kod, namn, niva, lanskod, lan, kolada_id, kolada_namn, x, y …)."""
    text = find_resource("assets/geodata/omradeskoder.csv").read_text(encoding="utf-8-sig")
    return {r["kod"]: r for r in csv.DictReader(io.StringIO(text))}


def load_changes() -> dict[str, tuple[str, str]]:
    """Gamla koder som ersatts av en ny (tidigare_kod -> (ny_kod, beskrivning)), bara 1:1-byten."""
    out = {}
    text = find_resource("assets/geodata/kodandringar.csv").read_text(encoding="utf-8-sig")
    for r in csv.DictReader(io.StringIO(text)):
        old, new = r["tidigare_kod"].strip(), r["ny_kod"].strip()
        if old and new and ";" not in new and old != new and "flyttas" in r["beskrivning"]:
            out[old] = (new, f"{r['datum']}: {r['beskrivning']}")
    return out


# ---------------------------------------------------------------- normalisering

def fold(s: str) -> str:
    """Gemener, utan diakritiska tecken, bindestreck eller extra blanksteg."""
    s = unicodedata.normalize("NFKD", str(s).replace(NBSP, " ")).encode("ascii", "ignore").decode()
    s = s.lower().replace("-", " ").replace("_", " ").replace(".", " ")
    return re.sub(r"\s+", " ", s).strip()


def name_variants(name: str) -> set[str]:
    """Möjliga skrivningar av ett namn efter att 'kommun', 'län', 'region' tagits bort."""
    f = fold(name)
    out = {f, f.replace(" ", "")}
    stripped = re.sub(r"^(region|landstinget|landsting)\s+", "", f)
    stripped = re.sub(r"\s+(kommun|stad|stads kommun|lan|region|regionen|kommune)$", "", stripped)
    stripped = re.sub(r"regionen$", "", stripped).strip()
    out |= {stripped, stripped.replace(" ", "")}
    if stripped.endswith("s") and len(stripped) > 4:  # genitiv: "stockholms" -> "stockholm"
        out |= {stripped[:-1], stripped[:-1].replace(" ", "")}
    return {o for o in out if o}


def build_index(codes: dict[str, dict]):
    """Namnindex per nivå: variant -> set(koder)."""
    idx = {"kommun": {}, "lan": {}}
    for kod, r in codes.items():
        niva = r["niva"]
        names = {r["namn"], r.get("kolada_namn") or ""}
        if niva == "lan":
            names |= {r["namn"].replace(" län", ""), r.get("kolada_namn", "").replace("Region ", "")}
            if kod == "14":
                names |= {"Västra Götaland", "VGR", "Västra Götalandsregionen"}
            if kod == "04":
                names |= {"Sörmland", "Södermanland"}
            if kod == "23":
                names |= {"Jämtland", "Jämtland Härjedalen"}
        for n in names:
            for v in name_variants(n) if n else []:
                idx[niva].setdefault(v, set()).add(kod)
    return idx


def parse_code(raw: str) -> tuple[str | None, str | None]:
    """Plockar ut en kod ur en cell: '0180', '180', '0180 Stockholm', 'Stockholm (0180)', 180.0."""
    s = str(raw).strip().replace(NBSP, " ")
    m = re.fullmatch(r"(\d{1,4})(?:\.0+)?", s)
    if m:
        return m.group(1), None
    m = re.match(r"^(\d{2,4})\s+[-–:]?\s*(\D.*)$", s)
    if m:
        return m.group(1), m.group(2).strip()
    m = re.match(r"^(\D.*?)\s*[\(\[]\s*(\d{2,4})\s*[\)\]]$", s)
    if m:
        return m.group(2), m.group(1).strip()
    return None, s if s else None


def normalize_code(code: str, niva: str | None, codes: dict, changes: dict) -> tuple[str | None, str | None, list[str]]:
    """Returnerar (kod, nivå, anmärkningar). Kod None = matchar inte."""
    notes = []
    c = code
    if c in {"00", "0000", "0"}:
        return "riket", "riket", ["Riket – ritas inte på kartan men kan användas som referensvärde."]
    if len(c) == 4 and c.startswith("00") and c[2:] in codes and codes[c[2:]]["niva"] == "lan" and niva != "kommun":
        notes.append(f"Kolada-id {c} tolkat som län {c[2:]}.")
        c = c[2:]
    if len(c) == 3 and niva != "lan":
        notes.append(f"Inledande nolla återställd: {code} -> 0{c}.")
        c = "0" + c
    if len(c) == 1:
        notes.append(f"Inledande nolla återställd: {code} -> 0{c}.")
        c = "0" + c
    if c in changes and c not in codes:
        new, why = changes[c]
        notes.append(f"Gammal kod {c} ersatt med {new} ({why}).")
        c = new
    if c in codes:
        lvl = codes[c]["niva"]
        if niva and lvl != niva:
            return None, None, notes + [f"Koden {c} är ett {'län' if lvl == 'lan' else 'kommun'}, men nivån är {niva}."]
        return c, lvl, notes
    return None, None, notes + [f"Koden {code} finns inte i kodlistan för 2026."]


def match_name(name: str, niva: str | None, idx, codes) -> tuple[str | None, str | None, list[str], list[str]]:
    """Returnerar (kod, nivå, anmärkningar, förslag)."""
    variants = name_variants(name)
    levels = [niva] if niva else ["kommun", "lan"]
    hits = {}
    for lvl in levels:
        for v in variants:
            for kod in idx[lvl].get(v, ()):
                hits[kod] = lvl
    explicit_lan = bool(re.search(r"\b(lan|region)\b|regionen$", fold(name)))
    explicit_kommun = bool(re.search(r"\b(kommun|stad)\b", fold(name)))
    if len(hits) > 1 and not niva:
        if explicit_lan:
            hits = {k: v for k, v in hits.items() if v == "lan"}
        elif explicit_kommun:
            hits = {k: v for k, v in hits.items() if v == "kommun"}
    if len(hits) == 1:
        kod, lvl = next(iter(hits.items()))
        notes = []
        if fold(name) != fold(codes[kod]["namn"]):
            notes.append(f"Namnet '{name}' tolkat som {codes[kod]['namn']} ({kod}).")
        return kod, lvl, notes, []
    if len(hits) > 1:
        alts = [f"{codes[k]['namn']} ({k})" for k in sorted(hits)]
        return None, None, [f"Tvetydigt namn '{name}': kan vara {' eller '.join(alts)}. Ange nivå (--niva) eller kod."], alts
    if niva:
        other = "lan" if niva == "kommun" else "kommun"
        oh = sorted({k for v in variants for k in idx[other].get(v, ())})
        if oh:
            what = "ett län" if other == "lan" else "en kommun"
            alts = [f"{codes[k]['namn']} ({k})" for k in oh]
            return None, None, [f"'{name}' är {what} ({', '.join(alts)}), inte på nivån {niva}. Raden matchas inte."], []
    pool = {}
    for lvl in levels:
        for v, ks in idx[lvl].items():
            for k in ks:
                pool.setdefault(v, k)
    best = difflib.get_close_matches(max(variants, key=len), list(pool), n=3, cutoff=0.78)
    sugg = sorted({f"{codes[pool[b]]['namn']} ({pool[b]})" for b in best})
    msg = f"Namnet '{name}' matchar inget område."
    if sugg:
        msg += f" Menar du {' eller '.join(sugg)}? (inte matchat automatiskt)"
    return None, None, [msg], sugg


# ---------------------------------------------------------------- inläsning

def read_table(path: Path, sheet: str | None = None) -> tuple[list[str], list[list[str]]]:
    suf = path.suffix.lower()
    if suf in {".xlsx", ".xlsm"}:
        try:
            import openpyxl  # noqa: PLC0415
        except ImportError:
            try:
                import pandas as pd  # noqa: PLC0415
                df = pd.read_excel(path, sheet_name=sheet or 0, dtype=str)
                return [str(c) for c in df.columns], df.fillna("").astype(str).values.tolist()
            except ImportError:
                raise SystemExit("Excelfiler kräver openpyxl eller pandas. Spara som CSV och försök igen.")
        wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
        ws = wb[sheet] if sheet else wb.worksheets[0]
        rows = [["" if c is None else (str(int(c)) if isinstance(c, float) and c.is_integer() else str(c)) for c in r]
                for r in ws.iter_rows(values_only=True)]
        rows = [r for r in rows if any(x.strip() for x in r)]
        return rows[0], rows[1:]
    raw = path.read_bytes()
    for enc in ("utf-8-sig", "cp1252"):
        try:
            text = raw.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    try:
        dialect = csv.Sniffer().sniff(text[:5000], delimiters=",;\t")
    except csv.Error:
        dialect = csv.excel
    rows = [r for r in csv.reader(io.StringIO(text), dialect) if any(x.strip() for x in r)]
    return rows[0], rows[1:]


def detect_area_column(header, rows, idx, codes) -> int:
    hints = ["kod", "kommunkod", "lanskod", "länskod", "regionkod", "region", "kommun", "län", "lan", "namn", "område", "omrade", "municipality", "id"]
    best, score_best = 0, -1.0
    for j, h in enumerate(header):
        vals = [r[j] for r in rows if j < len(r)][:400]
        if not vals:
            continue
        ok = 0
        for v in vals:
            c, n = parse_code(v)
            if c and (c in codes or "0" + c in codes or (c.startswith("00") and c[2:] in codes) or c in ("00", "0000")):
                ok += 1
            elif n and any(vv in idx["kommun"] or vv in idx["lan"] for vv in name_variants(n)):
                ok += 1
        hf = fold(h)
        score = ok / len(vals)
        if hf in [fold(x) for x in hints] or any(fold(x) in hf for x in ("kod", "kommun", "lan", "region", "omrade")):
            score += 0.3
        if any(w in hf for w in ("varde", "antal", "andel", "value", "procent", "summa", "ar ", "år")) or hf in ("ar", "year"):
            score -= 0.5
        if score > score_best:
            best, score_best = j, score
    return best


def parse_value(v: str):
    s = str(v).strip()
    if s in SKYDDAT:
        return ".."
    if s in SAKNAS:
        return None
    t = s.replace(NBSP, "").replace(" ", "").replace("−", "-")
    if t.count(",") == 1 and "." not in t:
        t = t.replace(",", ".")
    try:
        return float(t.rstrip("%"))
    except ValueError:
        return s  # text lämnas orörd


# ---------------------------------------------------------------- matchning

def match_table(header, rows, niva=None, area_col=None, value_cols=None, name_col=None):
    codes = load_codes()
    changes = load_changes()
    idx = build_index(codes)
    j = header.index(area_col) if area_col else detect_area_column(header, rows, idx, codes)
    jn = header.index(name_col) if name_col else None
    if niva in (None, "auto"):
        lens = [len(parse_code(r[j])[0] or "") for r in rows if j < len(r)]
        four = sum(1 for n in lens if n in (3, 4))
        two = sum(1 for n in lens if n in (1, 2))
        niva = "kommun" if four > max(two, len(rows) * 0.3) else ("lan" if two > len(rows) * 0.3 else None)
    if value_cols:
        vcols = [header.index(c) for c in value_cols]
    else:
        vcols = [k for k in range(len(header)) if k not in (j, jn)
                 and sum(isinstance(parse_value(r[k]), float) or parse_value(r[k]) in ("..", None)
                         for r in rows if k < len(r)) >= len(rows) * 0.6]
    matched, unmatched, notes, riket = {}, [], [], {}
    for i, r in enumerate(rows, start=2):
        cell = r[j] if j < len(r) else ""
        code, name = parse_code(cell)
        if jn is not None and not name:
            name = r[jn]
        kod = lvl = None
        nts, sugg = [], []
        if code:
            kod, lvl, nts = normalize_code(code, niva, codes, changes)
            if kod and kod != "riket" and name and fold(name) not in name_variants(codes[kod]["namn"]) \
                    and not (name_variants(name) & name_variants(codes[kod]["namn"])) \
                    and not (name_variants(name) & name_variants(codes[kod].get("kolada_namn", ""))):
                nts.append(f"Rad {i}: koden {kod} heter {codes[kod]['namn']} men raden säger '{name}' – koden används; kontrollera.")
        elif name and fold(name) in RIKET:
            kod, nts = "riket", ["Riket – ritas inte på kartan men kan användas som referensvärde."]
        elif name:
            kod, lvl, nts, sugg = match_name(name, niva, idx, codes)
        vals = {header[k]: parse_value(r[k]) if k < len(r) else None for k in vcols}
        if kod == "riket":
            riket = vals
            notes += [f"Rad {i}: {n}" for n in nts]
            continue
        if kod:
            notes += [f"Rad {i}: {n}" for n in nts if not n.startswith("Rad ")] + [n for n in nts if n.startswith("Rad ")]
            matched.setdefault(kod, []).append((i, vals))
        else:
            unmatched.append({"rad": i, "varde": cell, "orsak": " ".join(nts), "forslag": sugg})
    if niva is None and matched:
        lv = [codes[k]["niva"] for k in matched]
        top = max(set(lv), key=lv.count)
        if lv.count(top) >= 0.8 * len(lv):
            # Nivån avgörs av de entydiga namnen; matcha om så att tvetydiga namn får rätt nivå.
            res = match_table(header, rows, top, header[j], [header[k] for k in vcols], name_col)
            res["notes"].insert(0, f"Nivån bedömdes som {'län' if top == 'lan' else 'kommun'} utifrån {lv.count(top)} av {len(lv)} entydiga namn.")
            return res
        niva = "blandat"
    dups = {k: v for k, v in matched.items() if len(v) > 1}
    expected = [k for k, r in codes.items() if r["niva"] == niva] if niva in ("kommun", "lan") else []
    missing = [k for k in expected if k not in matched]
    return {"niva": niva, "area_col": header[j], "value_cols": [header[k] for k in vcols], "matched": matched,
            "unmatched": unmatched, "duplicates": dups, "missing": missing, "notes": notes, "riket": riket,
            "codes": codes, "n_rows": len(rows), "expected": len(expected)}


def write_csv(res, out: Path):
    codes = res["codes"]
    with out.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["kod", "namn"] + res["value_cols"])
        for kod in sorted(res["matched"]):
            if kod in res["duplicates"]:
                continue  # dubbletter skrivs inte – de måste lösas först
            vals = res["matched"][kod][0][1]
            w.writerow([kod, codes[kod]["namn"]] + [("" if vals[c] is None else (repr(vals[c]) if isinstance(vals[c], float) else vals[c])) for c in res["value_cols"]])


def fmt_report(res, src: str) -> str:
    c = res["codes"]
    m, u, d, miss = res["matched"], res["unmatched"], res["duplicates"], res["missing"]
    nivasv = {"kommun": "kommuner", "lan": "län"}.get(res["niva"], str(res["niva"]))
    L = [f"# Kodmatchning: {src}", "",
         f"- Rader i underlaget: {res['n_rows']}",
         f"- Områdeskolumn: {res['area_col']} · nivå: {nivasv}",
         f"- Värdekolumner: {', '.join(res['value_cols']) or '(inga hittade)'}",
         f"- Matchade områden: {len(m)}" + (f" av {res['expected']}" if res["expected"] else ""),
         f"- Omatchade rader: {len(u)}",
         f"- Dubbletter (samma kod flera gånger): {len(d)}",
         f"- {nivasv.capitalize()} som saknas i underlaget: {len(miss)}"]
    if res["riket"]:
        L.append(f"- Riket hittades och ritas inte: {', '.join(f'{k} = {v}' for k, v in res['riket'].items())}")
    skydd = sum(1 for rows in m.values() for _, vals in rows for v in vals.values() if v == "..")
    tom = sum(1 for rows in m.values() for _, vals in rows for v in vals.values() if v is None)
    if skydd or tom:
        L.append(f"- Skyddade värden (..): {skydd} · saknade värden: {tom} (ritas med egna markeringar, aldrig som noll)")
    if u:
        L += ["", "## Omatchade rader (matchas inte förrän de rättats)", "", "| Rad | Värde | Orsak |", "|---|---|---|"]
        L += [f"| {x['rad']} | {x['varde']} | {x['orsak']} |" for x in u]
    if d:
        L += ["", "## Dubbletter (utesluts ur utfilen tills de lösts)", ""]
        for k, rows in sorted(d.items()):
            L.append(f"- {k} {c[k]['namn']}: rad {', '.join(str(i) for i, _ in rows)}"
                     + (" – olika värden!" if len({str(v) for _, v in rows}) > 1 else " – samma värden"))
    if miss and len(miss) <= 60:
        L += ["", f"## {nivasv.capitalize()} som saknas i underlaget", "", ", ".join(f"{k} {c[k]['namn']}" for k in miss)]
    elif miss:
        L += ["", f"{len(miss)} {nivasv} saknas – kontrollera att hela underlaget kommit med."]
    if res["notes"]:
        L += ["", "## Tolkningar som gjorts (kontrollera)", ""] + [f"- {n}" for n in res["notes"]]
    L += ["", "Matchningen är gjord mot SCB:s kodlista för 2026 (290 kommuner, 21 län). "
          "Rader som inte kunnat matchas säkert har inte gissats fram."]
    return "\n".join(L)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Matcha en tabell mot kommun- eller länskoder och redovisa täckningen.")
    ap.add_argument("fil", help="CSV- eller Excelfil")
    ap.add_argument("--niva", choices=["kommun", "lan", "auto"], default="auto", help="Geografisk nivå (standard: avgörs ur data)")
    ap.add_argument("--omrade", help="Kolumn med koder eller namn (standard: hittas automatiskt)")
    ap.add_argument("--namnkolumn", help="Valfri kolumn med namn som kontroll av koderna")
    ap.add_argument("--varden", help="Kommaseparerade värdekolumner (standard: alla numeriska)")
    ap.add_argument("--blad", help="Bladnamn i Excel")
    ap.add_argument("--out", help="Skriv matchad tabell (kod, namn, värden) som CSV")
    ap.add_argument("--rapport", help="Skriv rapporten i markdown till denna fil")
    ap.add_argument("--strikt", action="store_true", help="Avsluta med felkod om något inte kunde matchas")
    a = ap.parse_args(argv)
    header, rows = read_table(Path(a.fil), a.blad)
    header = [str(h).strip() for h in header]
    res = match_table(header, rows, None if a.niva == "auto" else a.niva, a.omrade,
                      [x.strip() for x in a.varden.split(",")] if a.varden else None, a.namnkolumn)
    rep = fmt_report(res, Path(a.fil).name)
    print(rep)
    if a.out:
        write_csv(res, Path(a.out))
        print(f"\nSkrev {a.out}")
    if a.rapport:
        Path(a.rapport).write_text(rep + "\n", encoding="utf-8")
        print(f"Skrev {a.rapport}")
    if a.strikt and (res["unmatched"] or res["duplicates"]):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
