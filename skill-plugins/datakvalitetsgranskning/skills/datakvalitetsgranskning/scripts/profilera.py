#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Profilera en lokal CSV- eller Excelfil och skriv en datakvalitetsrapport i markdown.

Del av Skillverkets skill `datakvalitetsgranskning`. Skriptet:
- läser endast filen som anges som argument (ingen nätverksåtkomst),
- skriver endast till standard output eller till den fil som anges med --output,
- kräver bara pandas (och openpyxl för .xlsx).

Resultatet är en första maskinell profilering. Det ersätter inte en
bedömning av om data är tillräckligt bra för analysfrågan.

Exempel:
    python profilera.py data.csv
    python profilera.py data.xlsx --sheet Blad1 --output rapport.md
    python profilera.py data.csv --sep ";" --decimal "," --key kommunkod ar
"""
from __future__ import annotations

import argparse
import numbers
import sys
from datetime import date
from pathlib import Path

try:
    import pandas as pd
    from pandas.api import types as ptypes
except ImportError:  # pragma: no cover
    sys.stderr.write("Fel: pandas saknas. Installera med: pip install pandas openpyxl\n")
    sys.exit(2)

# Värden som ofta används som dolda markeringar för saknat eller skyddat värde.
SENTINEL_TEXT = {"", "..", ".", "-", "--", "x", "na", "n/a", "nan", "null", "none",
                 "saknas", "uppgift saknas", "okänd", "okänt", "ej angivet", "*", "?"}
SENTINEL_NUM = {-1, -9, -99, -999, -9999, 99, 999, 9999, 99999}
MAX_FILE_MB = 200


def las_in(path: Path, sep: str | None, decimal: str, sheet: str | None, encoding: str | None):
    """Läs filen som text först, så att inget tolkas bort innan profileringen."""
    suffix = path.suffix.lower()
    if suffix in {".xlsx", ".xlsm"}:
        df = pd.read_excel(path, sheet_name=sheet or 0, dtype=str, keep_default_na=False)
        return df, {"format": "Excel", "blad": sheet or "första bladet"}
    if suffix not in {".csv", ".txt", ".tsv"}:
        raise ValueError(f"Filtypen {suffix} stöds inte (använd .csv, .txt, .tsv eller .xlsx).")
    encodings = [encoding] if encoding else ["utf-8-sig", "cp1252", "latin-1"]
    last_err = None
    for enc in encodings:
        try:
            df = pd.read_csv(path, sep=sep, engine="python", dtype=str,
                             keep_default_na=False, encoding=enc)
            return df, {"format": "CSV", "teckenkodning": enc,
                        "avgränsare": sep or "automatiskt identifierad"}
        except UnicodeDecodeError as e:
            last_err = e
    raise ValueError(f"Kunde inte läsa filen med teckenkodningarna {encodings}: {last_err}")


def till_tal(s: pd.Series, decimal: str) -> pd.Series:
    t = s.astype(str).str.strip().str.replace("\u00a0", "", regex=False).str.replace(" ", "", regex=False)
    if decimal == ",":
        t = t.str.replace(".", "", regex=False).str.replace(",", ".", regex=False)
    return pd.to_numeric(t, errors="coerce")


def klassa_kolumn(s: pd.Series, decimal: str):
    """Returnera (typ, numerisk serie eller None, datumserie eller None)."""
    icke_tomma = s[~s.str.strip().str.lower().isin(SENTINEL_TEXT)]
    if len(icke_tomma) == 0:
        return "tom", None, None
    num = till_tal(icke_tomma, decimal)
    andel_num = num.notna().mean()
    if andel_num >= 0.9:
        return "numerisk", till_tal(s, decimal), None
    datum = pd.to_datetime(icke_tomma, errors="coerce", format="mixed", dayfirst=False)
    if datum.notna().mean() >= 0.9:
        return "datum", None, pd.to_datetime(s, errors="coerce", format="mixed")
    return "text", None, None


def fmt(x, dec=2):
    if x is None or (isinstance(x, float) and pd.isna(x)):
        return "–"
    if isinstance(x, numbers.Integral) or (isinstance(x, float) and float(x).is_integer() and abs(x) < 1e15):
        return f"{int(x):,}".replace(",", " ")
    return f"{x:,.{dec}f}".replace(",", " ").replace(".", ",")


def md_tabell(rubriker, rader):
    out = ["| " + " | ".join(rubriker) + " |", "|" + "---|" * len(rubriker)]
    for r in rader:
        out.append("| " + " | ".join(str(c).replace("|", "\\|").replace("\n", " ") for c in r) + " |")
    return "\n".join(out)


def profilera(df: pd.DataFrame, info: dict, path: Path, decimal: str, small: int, key: list[str] | None):
    n_rader, n_kol = df.shape
    rapport = []
    varningar = []
    rapport.append(f"# Profileringsrapport: {path.name}\n")
    rapport.append(f"Skapad {date.today().isoformat()} med `profilera.py` (pandas {pd.__version__}). "
                   "Maskinell profilering – bedömningen av lämplighet görs av människa.\n")
    rapport.append("## Översikt\n")
    rapport.append(md_tabell(["Egenskap", "Värde"], [
        ["Fil", path.name], *[[k.capitalize(), v] for k, v in info.items()],
        ["Rader (exkl. rubrikrad)", fmt(n_rader)], ["Kolumner", fmt(n_kol)],
        ["Decimaltecken som antagits", decimal],
        ["Gräns för små tal", f"värden 1–{small - 1} flaggas"],
    ]))

    # Kolumnnamn
    dubbla_namn = [c for c in df.columns if list(df.columns).count(c) > 1 or str(c).startswith("Unnamed")]
    if dubbla_namn:
        varningar.append(f"Kolumnnamn som saknas eller förekommer flera gånger: {sorted(set(map(str, dubbla_namn)))}.")

    # Per kolumn
    kolrader, numrader, dolda_rader, kategorirader = [], [], [], []
    numeriska = {}
    for col in df.columns:
        s = df[col].astype(str)
        stripped = s.str.strip()
        lower = stripped.str.lower()
        typ, num, datum = klassa_kolumn(s, decimal)
        tomma = int((stripped == "").sum())
        sentinel_mask = lower.isin(SENTINEL_TEXT) & (stripped != "")
        dolda = int(sentinel_mask.sum())
        saknade = tomma + dolda
        unika = int(stripped[stripped != ""].nunique())
        exempel = ", ".join(map(str, stripped[stripped != ""].drop_duplicates().head(3).tolist()))
        kolrader.append([col, typ, fmt(n_rader - saknade), fmt(saknade),
                         fmt(100 * saknade / n_rader if n_rader else 0, 1) + " %", fmt(unika), exempel[:60]])
        if dolda:
            vc = lower[sentinel_mask].value_counts()
            dolda_rader.append([col, ", ".join(f"'{k}' ({v})" for k, v in vc.items())])

        mellanslag = int(((s != stripped) & (stripped != "")).sum())
        if mellanslag:
            varningar.append(f"`{col}`: {mellanslag} värden har inledande eller avslutande mellanslag.")

        if typ == "numerisk":
            numeriska[col] = num
            ej_tal = int((num.isna() & ~lower.isin(SENTINEL_TEXT)).sum())
            if ej_tal:
                ex = stripped[num.isna() & ~lower.isin(SENTINEL_TEXT)].head(3).tolist()
                varningar.append(f"`{col}`: {ej_tal} värden kunde inte tolkas som tal, t.ex. {ex}.")
            if decimal == "." and stripped.str.match(r"^-?\d+,\d+$").sum() > 0:
                varningar.append(f"`{col}`: värden med decimalkomma hittades – kontrollera --decimal.")
            if decimal == "," and stripped.str.match(r"^-?\d+\.\d{1,2}$").sum() > 0:
                varningar.append(f"`{col}`: värden med decimalpunkt hittades trots --decimal ',' – de kan ha "
                                 "tolkats som tusental (28.4 → 284). Kontrollera decimaltecknet.")
            v = num.dropna()
            if len(v):
                q1, q3 = v.quantile(0.25), v.quantile(0.75)
                iqr = q3 - q1
                extrema = int(((v < q1 - 3 * iqr) | (v > q3 + 3 * iqr)).sum()) if iqr > 0 else 0
                misstankta = int(v.isin(SENTINEL_NUM).sum())
                numrader.append([col, fmt(len(v)), fmt(v.mean()), fmt(v.std()), fmt(v.min()),
                                 fmt(v.median()), fmt(v.max()), fmt(int((v < 0).sum())),
                                 fmt(int((v == 0).sum())), fmt(extrema)])
                if extrema:
                    varningar.append(f"`{col}`: {extrema} extremvärden (utanför kvartil ± 3 × IQR) – kontrollera, ta inte bort automatiskt.")
                if misstankta:
                    varningar.append(f"`{col}`: {misstankta} värden som ofta används som felkoder (t.ex. 99, 999, -9).")
                namn = str(col).lower()
                if ("kod" in namn or "kommun" in namn or namn in {"kn", "lan", "län"}) and (v.dropna() < 1000).any() \
                        and (v.dropna() == v.dropna().round()).all():
                    varningar.append(f"`{col}`: ser ut som en kod (t.ex. kommunkod) men har värden under 1000 – "
                                     "inledande nollor kan ha tappats (0180 → 180).")
                heltal = (v == v.round()).all() and (v >= 0).all()
                if heltal:
                    sma = int(((v >= 1) & (v < small)).sum())
                    if sma:
                        varningar.append(f"`{col}`: {sma} celler med värden 1–{small - 1}. Om kolumnen är antal personer "
                                         "kan det finnas röjanderisk vid publicering.")
        elif typ == "datum":
            d = datum.dropna()
            if len(d):
                framtid = int((d > pd.Timestamp.today()).sum())
                if framtid:
                    varningar.append(f"`{col}`: {framtid} datum ligger i framtiden.")
                kolrader[-1][-1] = f"{d.min().date()} – {d.max().date()}"
        elif typ == "text" and unika <= 50:
            # varianter av samma kategori som bara skiljer sig i skiftläge eller mellanslag
            norm = stripped[stripped != ""].str.lower().str.replace(r"\s+", " ", regex=True)
            grupper = stripped[stripped != ""].groupby(norm).nunique()
            varianter = grupper[grupper > 1]
            if len(varianter):
                varningar.append(f"`{col}`: kategorier som bara skiljer sig i skiftläge eller mellanslag: "
                                 f"{list(varianter.index[:5])}.")
            vc = stripped[stripped != ""].value_counts()
            sma_kat = vc[vc < small]
            if len(sma_kat) and n_rader >= 20:
                kategorirader.append([col, fmt(len(vc)), ", ".join(f"{k} ({v})" for k, v in sma_kat.head(5).items())])

    rapport.append("\n## Kolumner och saknade värden\n")
    rapport.append("Saknade = tomma celler + dolda markeringar (t.ex. '..', '-', 'saknas').\n")
    rapport.append(md_tabell(["Kolumn", "Tolkad typ", "Ifyllda", "Saknade", "Andel saknade", "Unika", "Exempel"], kolrader))
    if dolda_rader:
        rapport.append("\n### Dolda markeringar för saknat eller skyddat värde\n")
        rapport.append("Kontrollera i metadata vad markeringarna betyder (t.ex. sekretess, uppgift saknas, noll). "
                       "Behandla dem aldrig som noll.\n")
        rapport.append(md_tabell(["Kolumn", "Markering (antal)"], dolda_rader))

    # Dubbletter
    rapport.append("\n## Dubbletter\n")
    norm_df = df.apply(lambda c: c.astype(str).str.strip())
    hela = int(norm_df.duplicated().sum())
    rader = [["Helt identiska rader (utöver första förekomst)", fmt(hela)]]
    if key:
        saknas = [k for k in key if k not in df.columns]
        if saknas:
            varningar.append(f"Nyckelkolumner finns inte i filen: {saknas}.")
        else:
            nyckel = int(norm_df.duplicated(subset=key).sum())
            rader.append([f"Rader med samma nyckel ({', '.join(key)})", fmt(nyckel)])
            if nyckel:
                ex = norm_df[norm_df.duplicated(subset=key, keep=False)][key].drop_duplicates().head(5)
                rader.append(["Exempel på dubblerade nycklar", "; ".join(" / ".join(map(str, r)) for r in ex.values)])
    rapport.append(md_tabell(["Kontroll", "Resultat"], rader))
    if hela:
        varningar.append(f"{hela} helt identiska rader – kontrollera om de är verkliga upprepningar eller inläsningsfel.")

    if numrader:
        rapport.append("\n## Numeriska kolumner\n")
        rapport.append(md_tabell(["Kolumn", "Antal", "Medel", "Std", "Min", "Median", "Max", "Negativa", "Nollor", "Extremvärden"], numrader))

    if kategorirader:
        rapport.append("\n## Små kategorier i textkolumner\n")
        rapport.append(f"Kategorier med färre än {small} rader. I mikrodata kan ovanliga kombinationer göra personer identifierbara.\n")
        rapport.append(md_tabell(["Kolumn", "Antal kategorier", "Små kategorier (antal rader)"], kategorirader))

    rapport.append("\n## Varningar att följa upp\n")
    rapport.append("\n".join(f"- {v}" for v in varningar) if varningar else "- Inga automatiska varningar.")
    rapport.append("\n## Detta har skriptet inte bedömt\n")
    rapport.append("- Om värdena är korrekta i förhållande till verkligheten (kräver jämförelse med källa).\n"
                   "- Definitioner, populationsavgränsning, klassificeringsbyten och jämförbarhet över tid.\n"
                   "- Bortfallets mekanism (MCAR, MAR, MNAR) och täckningsfel.\n"
                   "- Om data är lämpliga för analysfrågan – det görs i skillens lämplighetsbedömning.\n")
    return "\n".join(rapport) + "\n"


def main(argv=None):
    p = argparse.ArgumentParser(description="Profilera en lokal CSV- eller Excelfil (datakvalitet).")
    p.add_argument("fil", help="Sökväg till lokal .csv, .txt, .tsv eller .xlsx")
    p.add_argument("--output", help="Valfri sökväg för markdownrapporten (annars standard output)")
    p.add_argument("--sep", default=None, help="Avgränsare för CSV (standard: identifieras automatiskt)")
    p.add_argument("--decimal", default=".", choices=[".", ","], help="Decimaltecken i filen (standard: .)")
    p.add_argument("--sheet", default=None, help="Bladnamn i Excelfil (standard: första bladet)")
    p.add_argument("--encoding", default=None, help="Teckenkodning (standard: prövar utf-8, cp1252, latin-1)")
    p.add_argument("--small", type=int, default=5, help="Tal under denna gräns flaggas som små (standard: 5)")
    p.add_argument("--key", nargs="+", default=None, help="Kolumner som tillsammans ska vara unika (t.ex. kommunkod ar)")
    a = p.parse_args(argv)

    path = Path(a.fil).expanduser()
    if not path.is_file():
        sys.stderr.write(f"Fel: filen {path} finns inte.\n")
        return 2
    if path.stat().st_size > MAX_FILE_MB * 1024 * 1024:
        sys.stderr.write(f"Fel: filen är större än {MAX_FILE_MB} MB. Profilera ett urval i stället.\n")
        return 2
    if a.small < 2:
        sys.stderr.write("Fel: --small måste vara minst 2.\n")
        return 2
    try:
        df, info = las_in(path, a.sep, a.decimal, a.sheet, a.encoding)
    except Exception as e:  # noqa: BLE001 – rapportera läsfel begripligt
        sys.stderr.write(f"Fel vid inläsning: {e}\n")
        return 2
    text = profilera(df, info, path, a.decimal, a.small, a.key)
    if a.output:
        out = Path(a.output).expanduser()
        if out.resolve() == path.resolve():
            sys.stderr.write("Fel: --output får inte vara samma fil som indata.\n")
            return 2
        out.write_text(text, encoding="utf-8")
        print(f"Rapport skriven till {out}")
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
