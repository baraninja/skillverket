#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Avancerade diagram från en JSON-specifikation: SVG, interaktiv HTML, PNG och PDF.

Diagramtyper: sankey, treemap, heatmap, kalender, befolkningspyramid, solfjader, scenarier, intervall,
slope, smamultiplar, beeswarm, bump, vattenfall, linje (annoterat).

Exempel:
  python diagram.py spec.json --out pyramid.svg
  python diagram.py spec.json --out pyramid.html --out pyramid.png --out pyramid.pdf
  python diagram.py spec.json --kontroll            # bara validering och integritetskontroller
  python diagram.py spec.json --alt                 # skriv ut alt-texten
  python diagram.py --typer                         # lista diagramtyper

Formatet styrs av filändelsen: .svg (vektor, direktetiketter), .html (fristående och interaktiv:
tooltips, tangentbordsnavigering, serieväxling, datatabell, CSV-nedladdning, ev. animering),
.png och .pdf (matplotlib – fungerar utan webbläsare, t.ex. i Microsoft 365 Copilots kodmiljö).

Endast Pythons standardbibliotek och matplotlib (för PNG/PDF). Inga nätverksanrop. Licens Apache-2.0.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from dv_backends import html_document, mpl_save, svg_document  # noqa: E402
from dv_core import SpecFel  # noqa: E402
from dv_render import TYPNAMN, render  # noqa: E402


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Avancerade diagram från JSON: SVG, interaktiv HTML, PNG och PDF.",
                                 epilog="Se references/specifikation.md för specifikationens fält per diagramtyp.")
    ap.add_argument("spec", nargs="?", help="JSON-specifikation")
    ap.add_argument("--out", "-o", action="append", default=[], help="utfil (.svg, .html, .png, .pdf); kan anges flera gånger")
    ap.add_argument("--kontroll", action="store_true", help="validera och kör integritetskontroller utan att skriva filer")
    ap.add_argument("--alt", action="store_true", help="skriv ut den genererade alt-texten")
    ap.add_argument("--typer", action="store_true", help="lista diagramtyper")
    ap.add_argument("--skala", type=float, default=2.0, help="upplösningsfaktor för PNG (standard 2)")
    ap.add_argument("--strikt", action="store_true", help="avsluta med felkod om integritetskontrollerna ger varningar")
    a = ap.parse_args(argv)

    if a.typer:
        for k, v in TYPNAMN.items():
            print(f"  {k:20} {v}")
        return 0
    if not a.spec:
        ap.error("ange en specifikation (JSON)")
    try:
        spec = json.loads(Path(a.spec).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        print(f"FEL: kunde inte läsa {a.spec}: {e}", file=sys.stderr)
        return 2
    try:
        res = render(spec)
    except SpecFel as e:
        print(f"FEL i specifikationen: {e}", file=sys.stderr)
        return 2
    except (KeyError, IndexError, TypeError) as e:
        print(f"FEL: specifikationen saknar eller har fel form på ett fält ({type(e).__name__}: {e}). "
              "Se references/specifikation.md.", file=sys.stderr)
        return 2

    print(f"{TYPNAMN[spec['typ']]}: {spec.get('titel', '(utan rubrik)')}")
    print(f"  Storlek {int(res.scene.w)}×{int(res.scene.h)} px, {len(res.scene.items)} element"
          + (f", {len(res.frames)} bildrutor" if res.frames else ""))
    if res.warnings:
        print("  Varningar (integritet och tillgänglighet):")
        for w in dict.fromkeys(res.warnings):
            print(f"   - {w}")
    else:
        print("  Integritetskontroller: inga anmärkningar.")
    if a.alt or a.kontroll:
        print(f"  Alt-text: {res.alt}")
    if a.kontroll:
        return 1 if (a.strikt and res.warnings) else 0
    if not a.out:
        print("Ingen utfil angiven (--out). Inget skrevs.", file=sys.stderr)
        return 1
    for out in a.out:
        p = Path(out)
        p.parent.mkdir(parents=True, exist_ok=True)
        ext = p.suffix.lower()
        if ext == ".svg":
            p.write_text(svg_document(res.scene, spec.get("titel", ""), res.alt, animate=bool(spec.get("animera"))), encoding="utf-8")
        elif ext in (".html", ".htm"):
            p.write_text(html_document(res, spec), encoding="utf-8")
        elif ext in (".png", ".pdf"):
            try:
                mpl_save(res.scene, str(p), a.skala)
            except ImportError:
                print("FEL: matplotlib saknas – PNG/PDF kan inte skapas. Välj .svg eller .html.", file=sys.stderr)
                return 3
        else:
            print(f"FEL: okänd filändelse '{ext}' (använd .svg, .html, .png eller .pdf).", file=sys.stderr)
            return 2
        print(f"  Skrev {p}")
    return 1 if (a.strikt and res.warnings) else 0


if __name__ == "__main__":
    sys.exit(main())
