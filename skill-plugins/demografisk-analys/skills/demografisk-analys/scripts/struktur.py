#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Åldersstruktur, demografisk försörjningskvot och åldersgruppernas utveckling – utfall och framskrivning åtskilda.

Läser en JSON-specifikation med folkmängd per ålder och kön för flera år, där varje år är märkt som
"utfall" eller "framskrivning" (med källa). Räknar åldersgrupper, index, andelar, medelålder och
försörjningskvot enligt SCB:s definition, jämför med publicerade värden och skriver xlsx, csv, png/pdf
och en specifikation för befolkningspyramid till avancerade-diagram.

Exempel:
  python struktur.py spec.json --out struktur.xlsx --out struktur.png
  python struktur.py spec.json --diagramspec ut/
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import demografi_karna as dk  # noqa: E402
from demografi_karna import KON, SpecFel, fmt, fmt_tecken  # noqa: E402

GRUPPER = [{"namn": "0–5 år", "fran": 0, "till": 5}, {"namn": "6–15 år", "fran": 6, "till": 15},
           {"namn": "16–19 år", "fran": 16, "till": 19}, {"namn": "20–64 år", "fran": 20, "till": 64},
           {"namn": "65–79 år", "fran": 65, "till": 79}, {"namn": "80 år och äldre", "fran": 80, "till": None}]


def berakna(spec: dict) -> dict:
    steg = int(spec.get("aldersindelning", 1))
    bef = spec.get("befolkning")
    if not bef:
        raise SpecFel("Specifikationen saknar 'befolkning'.")
    grupper = spec.get("aldersgrupper") or GRUPPER
    fk = spec.get("forsorjning", {})
    ung, gammal = int(fk.get("unga_till", 19)), int(fk.get("aldre_fran", 65))
    varn = []
    rader = []
    for ar in sorted(bef, key=int):
        p = bef[ar]
        typ = p.get("typ")
        if typ not in ("utfall", "framskrivning", "prognos"):
            raise SpecFel(f"År {ar}: ange typ 'utfall', 'framskrivning' eller 'prognos' – blanda aldrig omärkt.")
        for kon in KON:
            if kon not in p:
                raise SpecFel(f"År {ar} saknar '{kon}'.")
        g = [dk.grupp_summa([a + b for a, b in zip(p["man"], p["kvinnor"])], x["fran"], x.get("till"), steg) for x in grupper]
        f = dk.forsorjningskvot(p["man"], p["kvinnor"], steg, ung, gammal)
        tot = dk.total(p)
        rader.append({"ar": int(ar), "typ": typ, "kalla": p.get("kalla", ""), "grupper": g, "total": tot, "fk": f,
                      "medelalder": dk.medelalder(p["man"], p["kvinnor"], steg),
                      "andel_80": 100 * dk.grupp_summa([a + b for a, b in zip(p["man"], p["kvinnor"])], 80, None, steg) / tot})
    utfall = [r["ar"] for r in rader if r["typ"] == "utfall"]
    fram = [r for r in rader if r["typ"] != "utfall"]
    if utfall and fram:
        if min(r["ar"] for r in fram) <= max(utfall):
            varn.append("Det finns framskrivna år som inte ligger efter sista utfallsåret – utfall och framskrivning blandas. "
                        "Använd utfall där det finns.")
        kallor = {r["kalla"] for r in fram}
        if len(kallor) > 1:
            varn.append("De framskrivna åren kommer från olika källor: " + "; ".join(sorted(k or "okänd" for k in kallor)) + ".")
        if any(not r["kalla"] for r in fram):
            varn.append("Ange källa ('kalla') för framskrivna år – vem har gjort framskrivningen och när?")
    bas = int(spec.get("basar") or (max(utfall) if utfall else rader[0]["ar"]))
    basrad = next((r for r in rader if r["ar"] == bas), None)
    if basrad is None:
        raise SpecFel(f"Basåret {bas} finns inte i befolkningen.")
    for r in rader:
        r["index"] = [100 * x / b if b else None for x, b in zip(r["grupper"], basrad["grupper"])]
    pub = spec.get("publicerad") or {}
    for ar, v in (pub.get("total") or {}).items():
        r = next((x for x in rader if x["ar"] == int(ar) and x["typ"] == "utfall"), None)
        if r and v is not None and abs(r["fk"]["total"] - v) > 0.3:
            varn.append(f"{ar}: beräknad försörjningskvot {fmt(r['fk']['total'], 1)} avviker från publicerad {fmt(v, 1)} "
                        "– kontrollera åldersgränser, datum och SCB:s röjandeskydd (från 2025).")
    sm = [r["ar"] for r in rader if min(r["grupper"]) < 100]
    if sm:
        varn.append("Någon åldersgrupp har färre än 100 personer – procentuella förändringar blir slumpkänsliga; redovisa antal.")
    return {"spec": spec, "rader": rader, "grupper": grupper, "bas": bas, "steg": steg, "varningar": varn,
            "gränser": (ung, gammal)}


def skriv_xlsx(R: dict, path: Path, tema: dict) -> None:
    sp = R["spec"]
    gn = [g["namn"] for g in R["grupper"]]
    ung, gammal = R["gränser"]
    kol = ["År", "Typ", "Källa", *gn, "Totalt", "Försörjningskvot", "– unga", "– äldre", "Medelålder", "Andel 80+, %"]
    rader = [[r["ar"], r["typ"], r["kalla"], *[round(x) for x in r["grupper"]], round(r["total"]), round(r["fk"]["total"], 1),
              round(r["fk"]["unga"], 1), round(r["fk"]["aldre"], 1), round(r["medelalder"], 1), round(r["andel_80"], 1)]
             for r in R["rader"]]
    fm = {k: "0.0" for k in ["Försörjningskvot", "– unga", "– äldre", "Medelålder", "Andel 80+, %"]}
    blad = [{"namn": "Struktur", "rubrik": sp.get("titel", f"Åldersstruktur – {sp.get('omrade', '')}"),
             "ingress": [sp.get("kalla", ""),
                         f"Försörjningskvot = (0–{ung} år + {gammal} år och äldre) per 100 personer {ung + 1}–{gammal - 1} år (SCB:s definition).",
                         "Typ anger om året är utfall (registrerad folkmängd) eller framskrivning/prognos – blanda dem inte utan markering.",
                         "Medelålder beräknad med klassmitt; öppna klassen ger en liten underskattning."],
             "kolumner": kol, "rader": rader, "format": fm},
            {"namn": "Index", "rubrik": f"Åldersgrupper, index {R['bas']} = 100", "ingress": [],
             "kolumner": ["År", "Typ", *gn], "rader": [[r["ar"], r["typ"], *[round(x, 1) if x else None for x in r["index"]]] for r in R["rader"]],
             "format": {k: "0.0" for k in gn}}]
    pub = sp.get("publicerad")
    if pub:
        ar = sorted(set(pub.get("total", {})) | {str(r["ar"]) for r in R["rader"] if r["typ"] == "utfall"}, key=int)
        ber = {str(r["ar"]): r["fk"]["total"] for r in R["rader"] if r["typ"] == "utfall"}
        blad.append({"namn": "Kontroll mot SCB", "rubrik": "Beräknad och publicerad försörjningskvot",
                     "ingress": [pub.get("namn", "Publicerad serie")],
                     "kolumner": ["År", "Publicerad", "Beräknad här", "Skillnad"],
                     "rader": [[int(a), pub["total"].get(a), round(ber[a], 1) if a in ber else None,
                                round(ber[a] - pub["total"][a], 1) if a in ber and pub["total"].get(a) is not None else None] for a in ar],
                     "format": {"Publicerad": "0.0", "Beräknad här": "0.0", "Skillnad": "0.0"}})
    blad.append({"namn": "Kontroller", "rubrik": "Kontroller och varningar", "ingress": [], "kolumner": ["Varning"],
                 "rader": [[v] for v in R["varningar"]] or [["Inga anmärkningar."]]})
    dk.skriv_xlsx(path, blad, tema)


def skriv_csv(R: dict, path: Path) -> None:
    gn = [g["namn"] for g in R["grupper"]]
    dk.skriv_csv(path, ["ar", "typ", "kalla", *gn, "totalt", "forsorjningskvot", "fk_unga", "fk_aldre", "medelalder"],
                 [[r["ar"], r["typ"], r["kalla"], *r["grupper"], r["total"], r["fk"]["total"], r["fk"]["unga"],
                   r["fk"]["aldre"], r["medelalder"]] for r in R["rader"]])


def rita(R: dict, path: Path, tema: dict) -> None:
    sp = R["spec"]
    omr = sp.get("omrade", "")
    rader = R["rader"]
    titel = sp.get("titel") or f"Åldersstrukturen i {omr}"
    under = sp.get("underrubrik") or "Demografisk försörjningskvot och åldersgruppernas utveckling."
    fig, (ax, ax2) = dk.figur(tema, titel, under, sp.get("kalla", ""), sp.get("fotnot", ""), bredd=13.3, hojd=7.0, ncols=2)
    ax.set_position([0.065, 0.2, 0.4, 0.56])
    ax2.set_position([0.56, 0.2, 0.3, 0.56])
    pub = sp.get("publicerad") or {}
    sista_utfall = max((r["ar"] for r in rader if r["typ"] == "utfall"), default=None)
    # vänster: försörjningskvot
    if pub.get("total"):
        xs = sorted(int(a) for a in pub["total"])
        ax.fill_between(xs, 0, [pub["aldre"][str(a)] for a in xs], color=tema["accent"], alpha=0.85, linewidth=0)
        ax.fill_between(xs, [pub["aldre"][str(a)] for a in xs], [pub["total"][str(a)] for a in xs], color=tema["accent2"],
                        alpha=0.75, linewidth=0)
        ax.plot(xs, [pub["total"][str(a)] for a in xs], color=tema["text"], linewidth=1.8)
        x_last = xs[-1]
    else:
        x_last = sista_utfall
    fr = [r for r in rader if r["typ"] != "utfall"]
    if fr:
        bas_r = next(r for r in rader if r["ar"] == sista_utfall) if sista_utfall else fr[0]
        fx = [bas_r["ar"]] + [r["ar"] for r in fr]
        fa = [pub.get("aldre", {}).get(str(bas_r["ar"]), bas_r["fk"]["aldre"])] + [r["fk"]["aldre"] for r in fr]
        ft = [pub.get("total", {}).get(str(bas_r["ar"]), bas_r["fk"]["total"])] + [r["fk"]["total"] for r in fr]
        ax.fill_between(fx, 0, fa, color=tema["accent"], alpha=0.35, linewidth=0, hatch="///", edgecolor=tema["bg"])
        ax.fill_between(fx, fa, ft, color=tema["accent2"], alpha=0.3, linewidth=0, hatch="///", edgecolor=tema["bg"])
        ax.plot(fx, ft, color=tema["text"], linewidth=1.8, linestyle=(0, (4, 2)))
        ax.annotate(f"{fx[-1]}: {fmt(ft[-1], 0)}", xy=(fx[-1], ft[-1]), xytext=(0, 8), textcoords="offset points",
                    ha="right", fontsize=9.5, fontweight="bold", color=tema["text"])
        ax.axvline(bas_r["ar"], color=tema["muted"], linewidth=0.8)
        ax.text(bas_r["ar"] + 0.4, 4, "Framskrivning", fontsize=9, color=tema["muted"])
    jm = sp.get("jamforelse_kvot")
    if jm:
        xs = sorted(int(a) for a in jm["total"])
        ax.plot(xs, [jm["total"][str(a)] for a in xs], color=tema["muted"], linewidth=1.6, linestyle=(0, (1, 1.5)))
        ax.annotate(jm["namn"], xy=(xs[-1], jm["total"][str(xs[-1])]), xytext=(4, -12), textcoords="offset points",
                    fontsize=9, color=tema["muted"])
    if pub.get("total"):
        v = pub["total"][str(x_last)]
        ax.annotate(f"{x_last}: {fmt(v, 0)}", xy=(x_last, v), xytext=(-4, 8), textcoords="offset points", ha="right",
                    fontsize=9.5, fontweight="bold", color=tema["text"])
        x0 = min(int(a) for a in pub["total"])
        ax.text(x0 + 0.5, pub["aldre"][str(x0)] / 2, f"{R['gränser'][1]} år och äldre", fontsize=9.5, color="white", va="center",
                fontweight="bold")
        ax.text(x0 + 0.5, (pub["aldre"][str(x0)] + pub["total"][str(x0)]) / 2, f"0–{R['gränser'][0]} år", fontsize=9.5,
                color="white", va="center", fontweight="bold")
    ax.set_ylim(0, None)
    ax.set_title("Försörjningskvot: personer 0–19 och 65+ per 100 i åldern 20–64", loc="left", fontsize=11.5,
                 color=tema["text"], fontweight="bold", pad=10)
    # höger: index per åldersgrupp
    pal = [tema["accent2"], "#E69F00", "#56B4E9", tema["text"], "#009E73", tema["accent"]]
    etik = []
    for gi, g in enumerate(R["grupper"]):
        u = [(r["ar"], r["index"][gi]) for r in rader if r["typ"] == "utfall"]
        f = [(r["ar"], r["index"][gi]) for r in rader if r["typ"] != "utfall" or r["ar"] == sista_utfall]
        farg = pal[gi % len(pal)]
        if u:
            ax2.plot([a for a, _ in u], [b for _, b in u], color=farg, linewidth=2.2)
        if len(f) > 1:
            ax2.plot([a for a, _ in f], [b for _, b in f], color=farg, linewidth=2.2, linestyle=(0, (4, 2)), marker="o",
                     markersize=3.5)
        last = (f or u)[-1]
        etik.append((last[0], last[1], f"{g['namn']}  {fmt(last[1], 0)}", farg))
    from matplotlib.ticker import MaxNLocator
    ax2.xaxis.set_major_locator(MaxNLocator(integer=True, nbins=6))
    ax.xaxis.set_major_locator(MaxNLocator(integer=True, nbins=9))
    ax2.axhline(100, color=tema["muted"], linewidth=0.9)
    if sista_utfall:
        ax2.axvline(sista_utfall, color=tema["muted"], linewidth=0.8)
    dk.direktetiketter(ax2, etik, tema, x_pos=max(r["ar"] for r in rader) + 0.6)
    ax2.set_title(f"Åldersgrupper, index {R['bas']} = 100 (streckat = framskrivning)", loc="left", fontsize=11.5,
                  color=tema["text"], fontweight="bold", pad=10)
    dk.spara_figur(fig, path)


def pyramidspec(R: dict) -> dict:
    sp = R["spec"]
    bef = sp["befolkning"]
    ar = sorted(bef, key=int)
    a0 = next((a for a in ar if int(a) == R["bas"]), ar[0])
    a1 = ar[-1]
    steg = R["steg"]
    conv = (lambda x: dk.till_femarsklasser(x)) if steg == 1 else (lambda x: x)
    p0 = {k: conv(bef[a0][k]) for k in KON}
    p1 = {k: conv(bef[a1][k]) for k in KON}
    return {"typ": "befolkningspyramid", "designuttryck": sp.get("designuttryck", "datadriven"),
            "titel": sp.get("pyramid_titel", f"Åldersstrukturen i {sp.get('omrade', '')} {a0} och {a1}"),
            "underrubrik": f"Andel av befolkningen per åldersgrupp och kön (%). Staplar: {a0} ({bef[a0]['typ']}). Linje: {a1} ({bef[a1]['typ']}"
                           + (f", {bef[a1].get('kalla')}" if bef[a1].get("kalla") else "") + ").",
            "kalla": sp.get("kalla", ""), "format": {"decimaler": 1},
            "data": {"matt": "andel", "aldersgrupper": dk.alder_etiketter(5, len(p0["man"])),
                     "serier": [{"namn": str(a0), "man": [round(x) for x in p0["man"]], "kvinnor": [round(x) for x in p0["kvinnor"]], "typ": "utfall"},
                                {"namn": f"{a1} ({bef[a1]['typ']})", "man": [round(x) for x in p1["man"]],
                                 "kvinnor": [round(x) for x in p1["kvinnor"]], "typ": "overlay"}]}}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Åldersstruktur och försörjningskvot (demografisk-analys).",
                                 epilog="Utfiler: .xlsx, .csv, .png, .pdf. Se references/skript.md.")
    ap.add_argument("spec", help="JSON-specifikation")
    ap.add_argument("--out", action="append", default=[], help="Utfil; ändelsen styr formatet. Kan upprepas.")
    ap.add_argument("--diagramspec", help="Mapp för befolkningspyramid.json till avancerade-diagram")
    ap.add_argument("--kontroll", action="store_true", help="Räkna och kontrollera utan att skriva filer")
    args = ap.parse_args(argv)
    try:
        spec = dk.las_json(args.spec)
        R = berakna(spec)
        tema = dk.ad.theme(spec.get("designuttryck", "institutionell"))
        print(f"Åldersstruktur {spec.get('omrade', '')}:")
        for r in R["rader"]:
            print(f"  {r['ar']} ({r['typ']}): {fmt(r['total'])} invånare, försörjningskvot {fmt(r['fk']['total'], 1)} "
                  f"(unga {fmt(r['fk']['unga'], 1)}, äldre {fmt(r['fk']['aldre'], 1)}), medelålder {fmt(r['medelalder'], 1)}")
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
            p = m / "befolkningspyramid.json"
            p.write_text(json.dumps(pyramidspec(R), ensure_ascii=False, indent=1), encoding="utf-8")
            print(f"Skrev {p} (kör med avancerade-diagram: python scripts/diagram.py befolkningspyramid.json --out pyramid.svg)")
        return 0
    except SpecFel as e:
        print(f"Fel: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
