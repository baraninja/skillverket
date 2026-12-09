#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Komponentuppdelning av befolkningsförändringen: födelseöverskott, inrikes och utrikes flyttnetto.

Läser en JSON-specifikation med årliga uppgifter (folkmängd 31 december, födda, döda, inrikes in- och
utflyttade, invandrade, utvandrade och ev. justeringspost) och skriver tabeller (xlsx, csv), diagram
(png, pdf) samt en vattenfallsspecifikation för avancerade-diagram.

Exempel:
  python komponenter.py spec.json --out komponenter.xlsx --out komponenter.png
  python komponenter.py spec.json --diagramspec ut/    (vattenfall.json för diagram.py)

Kontroller: balansekvationen per år (oförklarad rest), saknade år, små tal och misstänkta
indelningsändringar (stora hopp som komponenterna inte förklarar).
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import demografi_karna as dk  # noqa: E402
from demografi_karna import SpecFel, fmt, fmt_tecken  # noqa: E402

FALT = ["folkmangd", "fodda", "doda", "inrikes_inflyttning", "inrikes_utflyttning", "invandring", "utvandring"]


def berakna(spec: dict) -> dict:
    d = spec.get("data")
    if not d:
        raise SpecFel("Specifikationen saknar 'data'.")
    for f in ["ar"] + FALT:
        if f not in d:
            raise SpecFel(f"data saknar fältet '{f}'.")
    ar = [int(a) for a in d["ar"]]
    n = len(ar)
    for f in FALT:
        if len(d[f]) != n:
            raise SpecFel(f"data.{f} har {len(d[f])} värden men det finns {n} år.")
    just = d.get("justering") or [0] * n
    varn = []
    rader = []
    for i, a in enumerate(ar):
        if i == 0:
            continue
        if a != ar[i - 1] + 1:
            varn.append(f"Det saknas år mellan {ar[i - 1]} och {a}; förändringen räknas inte för {a}.")
            continue
        vals = {f: d[f][i] for f in FALT}
        if any(v is None for v in vals.values()) or d["folkmangd"][i - 1] is None:
            varn.append(f"{a}: saknade värden – året hoppas över (saknat är inte noll).")
            continue
        p0, p1 = d["folkmangd"][i - 1], d["folkmangd"][i]
        okn = p1 - p0
        fo = vals["fodda"] - vals["doda"]
        inr = vals["inrikes_inflyttning"] - vals["inrikes_utflyttning"]
        utr = vals["invandring"] - vals["utvandring"]
        j = just[i] or 0
        rest = okn - (fo + inr + utr + j)
        medel = (p0 + p1) / 2
        rader.append({"ar": a, "folkmangd": p1, "folkokning": okn, "fodda": vals["fodda"], "doda": vals["doda"],
                      "fodelseoverskott": fo, "inrikes_netto": inr, "utrikes_netto": utr, "flyttnetto": inr + utr,
                      "justering": j, "rest": rest, "folkokning_pct": 100 * okn / p0 if p0 else None,
                      "fodelsetal": 1000 * vals["fodda"] / medel, "dodstal": 1000 * vals["doda"] / medel,
                      "flyttnetto_promille": 1000 * (inr + utr) / medel})
        if abs(rest) > max(2, 0.001 * p0):
            orsak = " (från 2025 tillför SCB slumpmässigt röjandeskydd; summan av delar kan avvika från totalen)" if a >= 2025 else ""
            varn.append(f"{a}: folkökningen {fmt_tecken(okn)} förklaras inte helt av komponenterna – rest {fmt_tecken(rest)}{orsak}.")
        if p0 and abs(okn) / p0 > 0.04 and abs(rest) > 0.5 * abs(okn):
            varn.append(f"{a}: stort hopp i folkmängden som komponenterna inte förklarar – kontrollera indelningsändring "
                        "(kommun- eller länsgräns) innan jämförelse över tid.")
    if not rader:
        raise SpecFel("Inga år med fullständiga uppgifter att räkna på.")
    sma = [r["ar"] for r in rader if min(r["fodda"], r["doda"]) < 50]
    if sma:
        varn.append(f"Små tal (färre än 50 födda eller döda) under {len(sma)} år – redovisa flerårsmedel eller perioder i "
                    "stället för enskilda år och tolka inte förändringar mellan enskilda år.")
    perioder = []
    for p in spec.get("perioder") or []:
        sel = [r for r in rader if p["fran"] <= r["ar"] <= p["till"]]
        if not sel:
            continue
        s = {k: sum(r[k] for r in sel) for k in ("folkokning", "fodelseoverskott", "inrikes_netto", "utrikes_netto", "justering", "rest")}
        s.update({"namn": p.get("namn", f"{p['fran']}–{p['till']}"), "ar": len(sel), "fran": sel[0]["ar"], "till": sel[-1]["ar"]})
        if len(sel) < p["till"] - p["fran"] + 1:
            varn.append(f"Perioden {s['namn']} saknar år ({len(sel)} av {p['till'] - p['fran'] + 1}).")
        perioder.append(s)
    return {"spec": spec, "rader": rader, "perioder": perioder, "varningar": varn}


def skriv_xlsx(R: dict, path: Path, tema: dict) -> None:
    sp = R["spec"]
    kol = ["År", "Folkmängd 31 dec", "Folkökning", "Folkökning, %", "Födda", "Döda", "Födelseöverskott",
           "Inrikes flyttnetto", "Utrikes flyttnetto", "Justering", "Oförklarad rest", "Födda per 1 000", "Döda per 1 000",
           "Flyttnetto per 1 000"]
    rader = [[r["ar"], r["folkmangd"], r["folkokning"], (r["folkokning_pct"] or 0) / 100, r["fodda"], r["doda"],
              r["fodelseoverskott"], r["inrikes_netto"], r["utrikes_netto"], r["justering"], r["rest"],
              round(r["fodelsetal"], 1), round(r["dodstal"], 1), round(r["flyttnetto_promille"], 1)] for r in R["rader"]]
    blad = [{"namn": "Per år", "rubrik": sp.get("titel", f"Befolkningsförändringens komponenter – {sp.get('omrade', '')}"),
             "ingress": [sp.get("kalla", ""), "Folkökning = födelseöverskott + inrikes flyttnetto + utrikes flyttnetto + justering. "
                         "Oförklarad rest visar avvikelse i underlaget. Tal per 1 000 av medelfolkmängden (medel av årets början och slut)."],
             "kolumner": kol, "rader": rader,
             "format": {"Folkökning, %": "0.0%", "Födda per 1 000": "0.0", "Döda per 1 000": "0.0", "Flyttnetto per 1 000": "0.0"}}]
    if R["perioder"]:
        pr = []
        for p in R["perioder"]:
            pr.append([p["namn"], p["ar"], p["folkokning"], p["fodelseoverskott"], p["inrikes_netto"], p["utrikes_netto"],
                       p["justering"] + p["rest"], round(p["folkokning"] / p["ar"], 1)])
        blad.append({"namn": "Perioder", "rubrik": "Summa per period", "ingress": ["Summor över periodens år."],
                     "kolumner": ["Period", "Antal år", "Folkökning", "Födelseöverskott", "Inrikes flyttnetto",
                                  "Utrikes flyttnetto", "Justering och rest", "Folkökning per år"], "rader": pr,
                     "format": {"Folkökning per år": "0.0"}})
    blad.append({"namn": "Kontroller", "rubrik": "Kontroller och varningar", "ingress": [],
                 "kolumner": ["Varning"], "rader": [[v] for v in R["varningar"]] or [["Inga anmärkningar."]]})
    dk.skriv_xlsx(path, blad, tema)


def skriv_csv(R: dict, path: Path) -> None:
    k = ["ar", "folkmangd", "folkokning", "fodda", "doda", "fodelseoverskott", "inrikes_netto", "utrikes_netto",
         "justering", "rest", "fodelsetal", "dodstal", "flyttnetto_promille"]
    dk.skriv_csv(path, k, [[r[x] for x in k] for r in R["rader"]])


def rita(R: dict, path: Path, tema: dict) -> None:
    sp = R["spec"]
    rader = R["rader"]
    omr = sp.get("omrade", "")
    titel = sp.get("titel") or f"Befolkningsförändringens komponenter – {omr}"
    under = sp.get("underrubrik") or f"Födelseöverskott och flyttnetto per år {rader[0]['ar']}–{rader[-1]['ar']}, antal personer. Punkten visar folkökningen."
    fot = sp.get("fotnot", "") + (" " if sp.get("fotnot") else "") + "Justering och oförklarad rest ingår i folkökningen men visas inte som stapel."
    perioder = R["perioder"]
    fig, axes = dk.figur(tema, titel, under, sp.get("kalla", ""), fot, bredd=13.3, hojd=7.0,
                         ncols=2 if perioder else 1)
    ax = axes[0] if perioder else axes
    if perioder:
        ax.set_position([0.065, 0.2, 0.6, 0.56])
        axes[1].set_position([0.75, 0.2, 0.22, 0.56])
    farger = {"fodelseoverskott": tema["accent2"], "inrikes_netto": tema["accent"], "utrikes_netto": "#56B4E9"}
    namn = {"fodelseoverskott": "Födelseöverskott", "inrikes_netto": "Inrikes flyttnetto", "utrikes_netto": "Utrikes flyttnetto"}
    xs = [r["ar"] for r in rader]
    pos = [0.0] * len(rader)
    neg = [0.0] * len(rader)
    for k in ("fodelseoverskott", "inrikes_netto", "utrikes_netto"):
        v = [r[k] for r in rader]
        bott = [pos[i] if x >= 0 else neg[i] for i, x in enumerate(v)]
        ax.bar(xs, v, bottom=bott, width=0.72, color=farger[k], label=namn[k], edgecolor=tema["bg"], linewidth=0.4,
               hatch="..." if k == "utrikes_netto" else None)
        for i, x in enumerate(v):
            if x >= 0:
                pos[i] += x
            else:
                neg[i] += x
    ax.plot(xs, [r["folkokning"] for r in rader], linestyle="none", marker="o", markersize=6.5,
            markerfacecolor=tema["text"], markeredgecolor=tema["bg"], label="Folkökning")
    ax.axhline(0, color=tema["text"], linewidth=0.9)
    dk.tusental(ax)
    ax.set_xlim(xs[0] - 0.7, xs[-1] + 0.7)
    leg = ax.legend(loc="upper left", bbox_to_anchor=(0, 1.1), ncol=4, frameon=False, fontsize=9.5, labelcolor=tema["text"],
                    handlelength=1.4)
    leg.set_in_layout(False)
    if perioder:
        a2 = axes[1]
        ys = list(range(len(perioder)))
        h = 0.22
        for j, k in enumerate(("fodelseoverskott", "inrikes_netto", "utrikes_netto")):
            v = [p[k] / p["ar"] for p in perioder]
            yy = [y + (j - 1) * h for y in ys]
            a2.barh(yy, v, height=h * 0.92, color=farger[k], hatch="..." if k == "utrikes_netto" else None,
                    edgecolor=tema["bg"], linewidth=0.4)
            for y, x in zip(yy, v):
                a2.text(x + (1 if x >= 0 else -1) * max(abs(t) for t in v + [1]) * 0.04, y, fmt_tecken(x),
                        va="center", ha="left" if x >= 0 else "right", fontsize=8.5, color=tema["text"])
        a2.set_yticks(ys)
        a2.set_yticklabels([f"{p['namn']}\nFolkökning\n{fmt_tecken(p['folkokning'] / p['ar'])} per år" for p in perioder],
                           fontsize=9.5, color=tema["text"], linespacing=1.3)
        a2.invert_yaxis()
        a2.axvline(0, color=tema["text"], linewidth=0.9)
        a2.grid(axis="y", visible=False)
        a2.grid(axis="x", color=dk.ad.NEUTRAL["grid"], linewidth=0.8)
        m = max(abs(p[k] / p["ar"]) for p in perioder for k in farger)
        a2.set_xlim(-m * 1.6, m * 1.6)
        dk.tusental(a2, "x")
        a2.set_title("Genomsnitt per år och period", loc="left", fontsize=12, color=tema["text"], fontweight="bold", pad=10)
    dk.spara_figur(fig, path)


def vattenfall(R: dict, fran: int | None = None, till: int | None = None) -> dict:
    sp = R["spec"]
    rader = R["rader"]
    fran = fran or rader[0]["ar"] - 1
    till = till or rader[-1]["ar"]
    sel = [r for r in rader if fran < r["ar"] <= till]
    if not sel:
        raise SpecFel("Vattenfallsperioden innehåller inga år.")
    d = sp["data"]
    p0 = d["folkmangd"][[int(a) for a in d["ar"]].index(fran)]
    p1 = sel[-1]["folkmangd"]
    s = lambda k: sum(r[k] for r in sel)  # noqa: E731
    ovr = s("justering") + s("rest")
    steg = [{"namn": f"Folkmängd {fran}", "typ": "start", "varde": p0},
            {"namn": "Födda", "varde": s("fodda")}, {"namn": "Döda", "varde": -s("doda")},
            {"namn": "Inrikes flyttnetto", "varde": s("inrikes_netto")}, {"namn": "Utrikes flyttnetto", "varde": s("utrikes_netto")}]
    if ovr:
        steg.append({"namn": "Justering och rest", "varde": ovr})
    steg.append({"namn": f"Folkmängd {till}", "typ": "summa", "varde": p1})
    return {"typ": "vattenfall", "designuttryck": sp.get("designuttryck", "institutionell"),
            "titel": sp.get("vattenfall_titel", f"Från {fmt(p0)} till {fmt(p1)} invånare {fran}–{till}"),
            "underrubrik": f"{sp.get('omrade', '')}. Befolkningsförändringens komponenter summerade {fran + 1}–{till}, antal personer.",
            "kalla": sp.get("kalla", ""), "format": {"decimaler": 0}, "data": {"y_titel": "Personer", "steg": steg}}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Komponentuppdelning av befolkningsförändringen (demografisk-analys).",
                                 epilog="Utfiler: .xlsx, .csv, .png, .pdf. Se references/skript.md.")
    ap.add_argument("spec", help="JSON-specifikation")
    ap.add_argument("--out", action="append", default=[], help="Utfil; ändelsen styr formatet. Kan upprepas.")
    ap.add_argument("--diagramspec", help="Mapp för vattenfall.json till avancerade-diagram")
    ap.add_argument("--kontroll", action="store_true", help="Räkna och kontrollera utan att skriva filer")
    args = ap.parse_args(argv)
    try:
        spec = dk.las_json(args.spec)
        R = berakna(spec)
        tema = dk.ad.theme(spec.get("designuttryck", "institutionell"))
        r0, r1 = R["rader"][0], R["rader"][-1]
        print(f"Komponenter {spec.get('omrade', '')} {r0['ar']}–{r1['ar']}: {len(R['rader'])} år")
        for p in R["perioder"]:
            print(f"  {p['namn']}: folkökning {fmt_tecken(p['folkokning'])}, födelseöverskott {fmt_tecken(p['fodelseoverskott'])}, "
                  f"inrikes netto {fmt_tecken(p['inrikes_netto'])}, utrikes netto {fmt_tecken(p['utrikes_netto'])}")
        for v in R["varningar"]:
            print(f"  Varning: {v}")
        if args.kontroll:
            return 0
        for suf, paths in dk.utfiler(args.out).items():
            for p in paths:
                if suf == ".xlsx":
                    skriv_xlsx(R, p, tema)
                elif suf == ".csv":
                    skriv_csv(R, p)
                elif suf in (".png", ".pdf", ".svg"):
                    rita(R, p, tema)
                else:
                    raise SpecFel(f"Okänt utformat: {p.name}")
                print(f"Skrev {p}")
        if args.diagramspec:
            m = Path(args.diagramspec)
            m.mkdir(parents=True, exist_ok=True)
            vf = spec.get("vattenfall_period") or {}
            p = m / "vattenfall.json"
            p.write_text(json.dumps(vattenfall(R, vf.get("fran"), vf.get("till")), ensure_ascii=False, indent=1), encoding="utf-8")
            print(f"Skrev {p} (kör med avancerade-diagram: python scripts/diagram.py vattenfall.json --out vattenfall.svg)")
        return 0
    except SpecFel as e:
        print(f"Fel: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
