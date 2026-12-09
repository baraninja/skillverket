# SPDX-License-Identifier: Apache-2.0
"""Andelar med Wilson-intervall och flaggning av små grupper.

Användning:
    python andelar.py fil.csv --grupp enhet --fraga nojd --positiva 4,5 [--min-n 10]

Läser en CSV med ett svar per rad. Räknar för varje grupp antal giltiga svar (n),
antal positiva, andel och 95 %-Wilson-intervall. Grupper med n under --min-n
redovisas inte (röjandeskydd); grupper med n under 30 märks som osäkra.
Tomma värden och värden i --saknas räknas som saknade och ingår inte i n.

Endast standardbiblioteket. Skriptet läser bara den angivna filen och skriver till stdout.
Intervallet förutsätter sannolikhetsurval och fångar inte bortfallsbias.
"""
from __future__ import annotations

import argparse
import csv
import math
from collections import defaultdict


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if n == 0:
        return (float("nan"), float("nan"))
    p = k / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return (max(0.0, centre - half), min(1.0, centre + half))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("fil")
    ap.add_argument("--fraga", required=True, help="kolumn med svaret")
    ap.add_argument("--positiva", required=True, help="kommaseparerade värden som räknas som positiva, t.ex. 4,5")
    ap.add_argument("--grupp", default=None, help="kolumn att gruppera på (valfri)")
    ap.add_argument("--saknas", default="vet ej,ej aktuellt,9,99", help="värden som räknas som saknade")
    ap.add_argument("--min-n", type=int, default=10, help="röjandegräns: grupper under denna storlek redovisas inte")
    ap.add_argument("--sep", default=",")
    a = ap.parse_args()

    positiva = {v.strip().lower() for v in a.positiva.split(",")}
    saknas = {v.strip().lower() for v in a.saknas.split(",")} | {""}
    n = defaultdict(int)
    k = defaultdict(int)
    with open(a.fil, newline="", encoding="utf-8-sig") as fh:
        for row in csv.DictReader(fh, delimiter=a.sep):
            svar = (row.get(a.fraga) or "").strip().lower()
            if svar in saknas:
                continue
            g = (row.get(a.grupp) or "(saknas)").strip() if a.grupp else "Totalt"
            n[g] += 1
            if svar in positiva:
                k[g] += 1

    print("grupp;n;positiva;andel_%;ki95_lag_%;ki95_hog_%;kommentar")
    for g in sorted(n):
        if n[g] < a.min_n:
            print(f"{g};<{a.min_n};–;–;–;–;för få svar – redovisas inte")
            continue
        lo, hi = wilson(k[g], n[g])
        note = "osäkert (n < 30)" if n[g] < 30 else ""
        print(f"{g};{n[g]};{k[g]};{100 * k[g] / n[g]:.0f};{100 * lo:.0f};{100 * hi:.0f};{note}")
    print("# Kontrollera att ingen undertryckt grupp kan räknas fram ur totalen (sekundär röjning).")


if __name__ == "__main__":
    main()
