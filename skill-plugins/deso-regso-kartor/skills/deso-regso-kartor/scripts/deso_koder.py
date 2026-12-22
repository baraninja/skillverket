#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Kodlogik för SCB:s statistikområden DeSO och RegSO.

DeSO-kod (demografiskt statistikområde):  KKKK T NNNN, t.ex. 0380C1010
  KKKK  kommunkod (de två första siffrorna är länskoden)
  T     kategori A, B eller C enligt SCB:
        A = utanför större befolkningskoncentrationer och tätorter, B = inom en
        befolkningskoncentration eller tätort men utanför kommunens centralort,
        C = främst i kommunens centralort
  NNNN  löpnummer inom kommunen
RegSO-kod (regionalt statistikområde):     KKKK R NNN,  t.ex. 0380R055

I SCB:s statistikdatabas (PxWebApi) har koderna för 2025 års indelning ett suffix:
0380C1010_DeSO2025 och 0380R055_RegSO2025. Koder UTAN suffix i samma tabell avser den
äldre indelningen (DeSO 2018 respektive RegSO 2020) – samma kodsträng kan alltså avse olika
geografi i de två versionerna. Skriptet varnar därför när versionen inte framgår.

    python deso_koder.py 0380C1010 0380R055_RegSO2025 1280c1070
    python deso_koder.py tabell.csv --kolumn region --extrakt uppsala.json --rapport matchning.md
    python deso_koder.py tabell.csv --kolumn region --out normaliserad.csv

Endast Pythons standardbibliotek. Läser bara lokala filer.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import re
import sys
from pathlib import Path

_DESO = re.compile(r"^(\d{4})([ABC])(\d{4})$")
_REGSO = re.compile(r"^(\d{4})R(\d{3})$")
_SUFFIX = re.compile(r"_(DESO|REGSO)(\d{4})$")

TYP = {
    "A": "utanför större befolkningskoncentrationer och tätorter",
    "B": "inom befolkningskoncentration eller tätort, utanför centralorten",
    "C": "främst i kommunens centralort",
}
VERSIONER = {"DESO": {"2018", "2025"}, "REGSO": {"2020", "2025"}}


def parse(raw) -> dict:
    """Tolkar en kod. Returnerar dict med niva (deso/regso/kommun/lan/riket/okand), kod (utan suffix),
    kommun, lan, typ (A/B/C för DeSO), version (t.ex. '2025' om suffix finns, annars None),
    anmarkningar (lista med svenska meddelanden)."""
    s = str(raw if raw is not None else "").strip()
    notes: list[str] = []
    res = {"indata": s, "niva": "okand", "kod": None, "kommun": None, "lan": None, "typ": None,
           "version": None, "anmarkningar": notes}
    if not s:
        notes.append("Tom kod.")
        return res
    # Etikett som "0380C1010 Uppsala ..." eller "0380 Uppsala" – ta första ordet.
    token = s.split()[0].upper().replace("-", "").replace(" ", "")
    m = _SUFFIX.search(token)
    if m:
        typ, ar = m.group(1), m.group(2)
        token = token[: m.start()]
        if ar not in VERSIONER[typ]:
            notes.append(f"Okänd version {ar} i suffixet.")
        res["version"] = ar
        res["suffix_typ"] = typ.lower()
    first = s.split()[0].split("_")[0]
    if token != first and token == first.upper().replace("-", ""):
        notes.append(f"Normaliserad: '{first}' → '{token}'.")
    # Tappad inledande nolla (t.ex. 380C1010 från Excel).
    if re.fullmatch(r"\d{3}[ABC]\d{4}", token) or re.fullmatch(r"\d{3}R\d{3}", token):
        token = "0" + token
        notes.append("Inledande nolla återställd.")
    d = _DESO.match(token)
    r = _REGSO.match(token)
    if d:
        res.update(niva="deso", kod=token, kommun=d.group(1), lan=d.group(1)[:2], typ=d.group(2))
        if res.get("suffix_typ") == "regso":
            notes.append("Suffixet anger RegSO men koden har DeSO-format.")
    elif r:
        res.update(niva="regso", kod=token, kommun=r.group(1), lan=r.group(1)[:2])
        if res.get("suffix_typ") == "deso":
            notes.append("Suffixet anger DeSO men koden har RegSO-format.")
    elif re.fullmatch(r"\d{4}", token):
        res.update(niva="riket" if token == "0000" else "kommun", kod=token, kommun=token, lan=token[:2])
    elif re.fullmatch(r"\d{3}", token):
        res.update(niva="kommun", kod="0" + token, kommun="0" + token, lan="0" + token[:1])
        notes.append("Inledande nolla återställd i kommunkoden.")
    elif re.fullmatch(r"\d{2}", token):
        res.update(niva="riket" if token == "00" else "lan", kod=token, lan=token)
    else:
        notes.append("Känns inte igen som DeSO-, RegSO-, kommun- eller länskod.")
        return res
    if res["niva"] in ("deso", "regso") and res["version"] is None:
        notes.append("Versionen framgår inte (inget suffix _DeSO2025/_RegSO2025). I SCB:s databas avser "
                     "koder utan suffix den äldre indelningen (DeSO 2018/RegSO 2020) – kontrollera.")
    return res


def kommun_of(code: str) -> str | None:
    return parse(code)["kommun"]


def is_deso(code: str) -> bool:
    return parse(code)["niva"] == "deso"


def is_regso(code: str) -> bool:
    return parse(code)["niva"] == "regso"


def normalize(code: str) -> str | None:
    """Kod utan suffix och med versaler, eller None om koden inte känns igen."""
    return parse(code)["kod"]


# ---------------------------------------------------------------- tabellmatchning

def read_table(path: Path) -> tuple[list[str], list[list[str]]]:
    suf = path.suffix.lower()
    if suf in (".xlsx", ".xlsm"):
        try:
            import openpyxl  # noqa: PLC0415
        except ImportError:
            raise SystemExit("Excelfiler kräver openpyxl. Spara som CSV eller installera openpyxl.")
        ws = openpyxl.load_workbook(path, read_only=True, data_only=True).worksheets[0]
        rows = [["" if c is None else str(c) for c in r] for r in ws.iter_rows(values_only=True)]
        return rows[0], rows[1:]
    text = path.read_text(encoding="utf-8-sig")
    dialect = csv.Sniffer().sniff(text[:4000], delimiters=",;\t")
    rows = list(csv.reader(io.StringIO(text), dialect))
    return rows[0], rows[1:]


def match(codes: list[str], known: set[str] | None = None, expected_version: str = "2025") -> dict:
    """Matchar en lista koder mot ett extrakts koder. Returnerar sammanställning."""
    out = {"matchade": [], "omatchade": [], "andra_nivaer": [], "dubbletter": [], "fel_version": [],
           "utan_version": [], "tolkningar": [], "saknas_i_data": []}
    seen: dict[str, int] = {}
    for raw in codes:
        p = parse(raw)
        if p["niva"] not in ("deso", "regso"):
            (out["andra_nivaer"] if p["kod"] else out["omatchade"]).append(raw)
            continue
        if p["version"] and p["version"] != expected_version:
            out["fel_version"].append(raw)
            continue
        if p["version"] is None:
            out["utan_version"].append(raw)
        if any(n.startswith(("Inledande", "Versaler", "Normaliserad")) for n in p["anmarkningar"]):
            out["tolkningar"].append(f"{raw} → {p['kod']}")
        k = p["kod"]
        seen[k] = seen.get(k, 0) + 1
        if seen[k] == 2:
            out["dubbletter"].append(k)
        if known is not None and k not in known:
            out["omatchade"].append(raw)
        else:
            out["matchade"].append(k)
    if known is not None:
        out["saknas_i_data"] = sorted(known - set(out["matchade"]))
    return out


def fmt_report(res: dict, src: str, n_known: int | None) -> str:
    L = [f"# Kodmatchning DeSO/RegSO: {src}", ""]
    L.append(f"- Matchade: {len(set(res['matchade']))}" + (f" av {n_known} områden i extraktet" if n_known else ""))
    for key, lab in [("omatchade", "Omatchade (finns inte i extraktet eller okänt format)"),
                     ("fel_version", "Annan version än den förväntade (ritas inte)"),
                     ("utan_version", "Utan versionssuffix (kontrollera att de avser 2025 års indelning)"),
                     ("dubbletter", "Dubbletter"), ("andra_nivaer", "Kommun-, läns- eller rikskoder (ritas inte som områden)"),
                     ("tolkningar", "Tolkningar"), ("saknas_i_data", "Områden i extraktet utan rad i tabellen")]:
        v = res.get(key) or []
        if v:
            L.append(f"- {lab}: {len(v)} – " + ", ".join(map(str, v[:12])) + (" …" if len(v) > 12 else ""))
    return "\n".join(L) + "\n"


def main(argv=None):
    a = argparse.ArgumentParser(description="Tolka och matcha DeSO- och RegSO-koder (SCB).")
    a.add_argument("indata", nargs="+", help="Koder, eller en CSV/Excel-fil med en kodkolumn")
    a.add_argument("--kolumn", help="Kolumn med koder (standard: första kolumnen där koderna känns igen)")
    a.add_argument("--extrakt", help="Områdesextrakt (JSON från deso_extrakt.py) att matcha mot")
    a.add_argument("--version", default="2025", help="Förväntad version (standard 2025)")
    a.add_argument("--out", help="Skriv tabellen med normaliserad kod (kolumn 'kod') som CSV")
    a.add_argument("--rapport", help="Skriv matchningsrapport (Markdown)")
    x = a.parse_args(argv)
    p0 = Path(x.indata[0])
    if len(x.indata) == 1 and p0.suffix.lower() in (".csv", ".txt", ".xlsx", ".xlsm") and p0.exists():
        header, rows = read_table(p0)
        if x.kolumn:
            if x.kolumn not in header:
                raise SystemExit(f"Kolumnen '{x.kolumn}' finns inte. Kolumner: {', '.join(header)}")
            ci = header.index(x.kolumn)
        else:
            scores = [sum(parse(r[i])["niva"] in ("deso", "regso") for r in rows if i < len(r)) for i in range(len(header))]
            ci = max(range(len(header)), key=lambda i: scores[i])
            if scores[ci] == 0:
                raise SystemExit("Hittar ingen kolumn med DeSO- eller RegSO-koder. Ange --kolumn.")
        codes = [r[ci] if ci < len(r) else "" for r in rows]
        src = p0.name
    else:
        header, rows, ci, codes, src = None, None, None, x.indata, "kommandoraden"
        for c in codes:
            p = parse(c)
            extra = f", typ {p['typ']} ({TYP[p['typ']]})" if p["typ"] else ""
            print(f"{c}: {p['niva']} {p['kod'] or ''} kommun {p['kommun'] or '–'} län {p['lan'] or '–'}"
                  f"{extra}, version {p['version'] or 'okänd'}")
            for n in p["anmarkningar"]:
                print(f"    {n}")
    known = None
    if x.extrakt:
        ex = json.loads(Path(x.extrakt).read_text(encoding="utf-8"))
        known = {f["properties"]["kod"] for f in ex["features"]}
    res = match(codes, known, x.version)
    rep = fmt_report(res, src, len(known) if known else None)
    print(rep)
    if x.rapport:
        Path(x.rapport).write_text(rep, encoding="utf-8")
        print(f"Rapport: {x.rapport}")
    if x.out and rows is not None:
        with open(x.out, "w", encoding="utf-8", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(["kod"] + header)
            for r in rows:
                w.writerow([parse(r[ci])["kod"] or "" if ci < len(r) else ""] + r)
        print(f"Skrev {x.out}")


if __name__ == "__main__":
    main()
