#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Kontrast enligt WCAG 2.2 och särskiljbarhet vid nedsatt färgseende för färgpar och paletter.

Användning:
    python kontrast.py "#1F4E79:#FFFFFF" "#999999:#FFFFFF"        # par förgrund:bakgrund
    python kontrast.py --palett "#0072B2,#E69F00,#009E73" --bakgrund "#FFFFFF"
    python kontrast.py --profil profil.json                          # grafisk profil (se grafisk-profil)
    python kontrast.py --uttryck institutionell --json kontrast.json  # designuttryck i skillverket_design

Bedömning:
  - Text (WCAG 2.2, 1.4.3): minst 4,5:1, stor text (minst 18 pt eller 14 pt fet) minst 3:1. AAA: 7:1 / 4,5:1.
  - Grafiska objekt och gränssnittskomponenter (1.4.11): minst 3:1 mot angränsande färg.
  - Palett: par som riskerar att förväxlas vid protanopi/deuteranopi/tritanopi (simulering enligt
    Machado m.fl. 2009 och färgskillnad ΔE i Lab, skillverket_design.confusable_pairs). Riktvärde ΔE ≥ 12.
    Kriterium 1.4.1: information får inte förmedlas med enbart färg – direktetiketter eller mönster behövs ändå.

Inga nätverksanrop. Skriver bara till filen som anges med --json.
Källa: Skillverket, skills/visual-communication/visuell-granskning. Licens Apache-2.0.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from skillverket_design import (confusable_pairs, contrast_ratio, cvd_delta_e, load_profile, simulate_cvd,  # noqa: E402
                        theme, wcag_level)

HEX = re.compile(r"^#?[0-9A-Fa-f]{6}$|^#?[0-9A-Fa-f]{3}$")
NAMED = {"white": "#FFFFFF", "black": "#000000", "vit": "#FFFFFF", "svart": "#000000"}


def norm(c: str) -> str:
    c = c.strip()
    if c.lower() in NAMED:
        return NAMED[c.lower()]
    if not HEX.match(c):
        raise ValueError(f"Ogiltig färg '{c}' (ange hex, t.ex. #1F4E79)")
    c = c.lstrip("#")
    if len(c) == 3:
        c = "".join(ch * 2 for ch in c)
    return "#" + c.upper()


def pair_report(fg: str, bg: str, label: str = "") -> dict:
    r = contrast_ratio(fg, bg)
    return {"etikett": label, "forgrund": fg, "bakgrund": bg, "kontrast": r,
            "text_normal": wcag_level(r, False), "text_stor": wcag_level(r, True),
            "grafik_1_4_11": "godkänd" if r >= 3 else "underkänd"}


def palette_report(colors: list[str], bg: str, min_de: float = 12.0) -> dict:
    out = {"bakgrund": bg, "farger": [], "forvaxlingsrisk": {}}
    for c in colors:
        out["farger"].append({"farg": c, "mot_bakgrund": contrast_ratio(c, bg),
                              "grafik_1_4_11": "godkänd" if contrast_ratio(c, bg) >= 3 else "underkänd",
                              "simulerad_deutan": simulate_cvd(c, "deutan"), "simulerad_protan": simulate_cvd(c, "protan")})
    for kind in ("deutan", "protan", "tritan"):
        out["forvaxlingsrisk"][kind] = [[a, b, d] for a, b, _, d in confusable_pairs(colors, min_de, (kind,))]
    out["normalt_seende"] = [[a, b, round(cvd_delta_e(a, b, None), 1)] for i, a in enumerate(colors)
                             for b in colors[i + 1:] if cvd_delta_e(a, b, None) < min_de]
    gray = [(a, b) for i, a in enumerate(colors) for b in colors[i + 1:] if contrast_ratio(a, b) < 1.25]
    out["liknande_ljushet"] = [list(p) for p in gray]
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="WCAG 2.2-kontrast för färgpar och paletter samt förväxlingsrisk vid "
                                             "nedsatt färgseende.")
    ap.add_argument("par", nargs="*", help='färgpar "förgrund:bakgrund", t.ex. "#1F4E79:#FFFFFF"')
    ap.add_argument("--palett", help="kommaseparerade färger för diagramserier/kategorier")
    ap.add_argument("--bakgrund", default="#FFFFFF", help="bakgrund för paletten (standard vit)")
    ap.add_argument("--profil", help="grafisk profil i JSON (colors, palette)")
    ap.add_argument("--uttryck", help="designuttryck i skillverket_design (t.ex. institutionell)")
    ap.add_argument("--min-de", type=float, default=12.0, help="minsta färgskillnad (ΔE) mellan kategorier (standard 12)")
    ap.add_argument("--json", help="skriv rapport som JSON hit")
    a = ap.parse_args(argv)

    report = {"par": [], "palett": None, "kalla": "WCAG 2.2: 1.4.3, 1.4.6, 1.4.11, 1.4.1"}
    try:
        for p in a.par:
            if ":" not in p:
                raise ValueError(f"Paret '{p}' saknar kolon (förgrund:bakgrund)")
            fg, bg = (norm(x) for x in p.split(":", 1))
            report["par"].append(pair_report(fg, bg, p))
        pal = [norm(c) for c in a.palett.split(",")] if a.palett else None
        bg = norm(a.bakgrund)
        if a.profil or a.uttryck:
            prof = load_profile(a.profil) if a.profil else None
            t = theme(a.uttryck or "institutionell", prof)
            for fg, b, label in [(t["text"], t["bg"], "brödtext/bakgrund"), (t["muted"], t["bg"], "dämpad text/bakgrund"),
                                 (t["on_accent"], t["accent"], "text på accent"), (t["accent"], t["bg"], "accent/bakgrund"),
                                 (t["accent2"], t["bg"], "accent 2/bakgrund"), (t["text"], t["panel"], "text/panel")]:
                report["par"].append(pair_report(fg, b, label))
            pal = pal or [norm(c) for c in t["palette"]]
            bg = norm(t["bg"])
        if pal:
            report["palett"] = palette_report(pal, bg, a.min_de)
    except ValueError as e:
        print(f"Fel: {e}", file=sys.stderr)
        return 2
    if not report["par"] and not report["palett"]:
        ap.print_help()
        return 1

    def ratio_txt(r):
        return f"{r:.2f}".replace(".", ",") + ":1"

    if report["par"]:
        print(f"{'Par':34} {'Kontrast':>9}  Text  Stor text  Grafik")
        for p in report["par"]:
            print(f"{p['etikett'][:34]:34} {ratio_txt(p['kontrast']):>9}  {p['text_normal']:9} {p['text_stor']:9} {p['grafik_1_4_11']}")
    if report["palett"]:
        pr = report["palett"]
        print(f"\nPalett mot {pr['bakgrund']}:")
        for f in pr["farger"]:
            print(f"  {f['farg']}  {ratio_txt(f['mot_bakgrund']):>9}  grafik: {f['grafik_1_4_11']}")
        for kind, sv in (("deutan", "deuteranopi"), ("protan", "protanopi"), ("tritan", "tritanopi")):
            risk = pr["forvaxlingsrisk"][kind]
            print(f"  Förväxlingsrisk vid {sv}: " + (", ".join(f"{x}/{y} (ΔE {str(d).replace('.', ',')})"
                                                            for x, y, d in risk) if risk else "inga par"))
        if pr["normalt_seende"]:
            print("  Svåra att skilja även vid normalt färgseende: " + ", ".join(f"{x}/{y}" for x, y, _ in pr["normalt_seende"]))
        if pr["liknande_ljushet"]:
            print("  Nästan samma ljushet (svårt i gråskala): " + ", ".join(f"{x}/{y}" for x, y in pr["liknande_ljushet"]))
        print("  Påminnelse (1.4.1): komplettera färg med direktetiketter, mönster eller form.")
    if a.json:
        Path(a.json).write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"\nRapport: {a.json}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
