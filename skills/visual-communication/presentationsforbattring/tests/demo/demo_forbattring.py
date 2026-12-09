#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Demonstration: bygger en dålig "innan"-presentation (fiktiv), analyserar den, gör säkra automatiska
rättningar och skriver ett specifikationsutkast för omarbetning med presentationsdesign.

Användning: python tests/demo/demo_forbattring.py --out MAPP
Ut: innan.pptx, analys-innan.md, analys-innan.json, efter-automatiskt.pptx, andringar.md,
    analys-efter.md, forbattringsspec-utkast.json
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
for cand in (HERE.parent.parent / "scripts", Path.cwd() / "scripts"):
    if cand.exists():
        sys.path.insert(0, str(cand))

import analysera_pptx  # noqa: E402
import bygg_daligt_deck  # noqa: E402
import forbattra_pptx  # noqa: E402


def main(argv=None):
    ap = argparse.ArgumentParser(description="Kör hela förbättringsflödet på en fiktiv demonstrationspresentation.")
    ap.add_argument("--out", required=True, help="utmapp")
    a = ap.parse_args(argv)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    innan = bygg_daligt_deck.build(out / "innan.pptx")
    analysera_pptx.main([str(innan), "--json", str(out / "analys-innan.json"), "--md", str(out / "analys-innan.md"),
                         "--spec-utkast", str(out / "forbattringsspec-utkast.json")])
    forbattra_pptx.main([str(innan), "--out", str(out / "efter-automatiskt.pptx"), "--logg", str(out / "andringar.md"),
                         "--brodtext-pt", "18"])
    analysera_pptx.main([str(out / "efter-automatiskt.pptx"), "--md", str(out / "analys-efter.md")])
    return 0


if __name__ == "__main__":
    sys.exit(main())
