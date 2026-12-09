#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Enkel, transparent kohortkomponentframskrivning för en kommun eller region – med scenarier och jämförelser.

Läser en JSON-specifikation med startbefolkning och antingen färdiga antaganden eller ett underlag
(folkmängd, födda, döda och flyttningar per ålder och kön för några år) som antagandena skattas ur.
Skriver tabeller (xlsx, csv), diagram (png, pdf) och diagramspecifikationer för avancerade-diagram.

Exempel:
  python framskrivning.py spec.json --out framskrivning.xlsx --out framskrivning.png --out befolkning.csv
  python framskrivning.py spec.json --diagramspec ut/   (befolkningspyramid och scenarier för diagram.py)
  python framskrivning.py spec.json --kontroll          (skattar och kontrollerar utan att skriva filer)

Modellen är en demonstrations- och analysmodell: antagandena är synliga och kan ändras, men resultatet
är inte en officiell befolkningsprognos. Se references/metodik.md och references/skript.md.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import demografi_karna as dk  # noqa: E402
from demografi_karna import KON, SpecFel, fmt, fmt_tecken  # noqa: E402

STANDARDGRUPPER = [
    {"namn": "0–5 år", "fran": 0, "till": 5}, {"namn": "6–15 år", "fran": 6, "till": 15},
    {"namn": "16–19 år", "fran": 16, "till": 19}, {"namn": "20–64 år", "fran": 20, "till": 64},
    {"namn": "65–79 år", "fran": 65, "till": 79}, {"namn": "80 år och äldre", "fran": 80, "till": None},
]
STANDARDGRUPPER_5 = [
    {"namn": "0–4 år", "fran": 0, "till": 4}, {"namn": "5–14 år", "fran": 5, "till": 14},
    {"namn": "15–19 år", "fran": 15, "till": 19}, {"namn": "20–64 år", "fran": 20, "till": 64},
    {"namn": "65–79 år", "fran": 65, "till": 79}, {"namn": "80 år och äldre", "fran": 80, "till": None},
]


def kor(spec: dict) -> dict:
    """Skattar antaganden och framskriver alla scenarier. Returnerar ett resultatobjekt."""
    varn: list[str] = []
    ar0, ar1 = int(spec["startar"]), int(spec["slutar"])
    steg = int(spec.get("aldersindelning", 1))
    if steg not in (1, 5):
        raise SpecFel("aldersindelning ska vara 1 (ettårsklasser) eller 5 (femårsklasser).")
    if "antaganden" in spec:
        ant = spec["antaganden"]
        ant.setdefault("steg", steg)
        ant.setdefault("n", len(ant["q"]["man"]))
        ant.setdefault("skattning", {"kalla": "angivna antaganden"})
        start = spec.get("startbefolkning")
        if not start:
            raise SpecFel("Med färdiga antaganden måste 'startbefolkning' anges.")
    else:
        if "underlag" not in spec:
            raise SpecFel("Specifikationen saknar både 'antaganden' och 'underlag'.")
        u = spec["underlag"]
        ant, v = dk.skatta(u, spec.get("skattning"), spec.get("referens"))
        varn += v
        u_kal = dk.kalibrera_underlag(u, [])
        start = spec.get("startbefolkning") or u_kal["befolkning"].get(str(ar0))
        if not start:
            raise SpecFel(f"Underlaget saknar folkmängd för startåret {ar0}.")
        if steg == 5:
            ant = dk.till_femar(ant, start, u)
            start = {k: dk.till_femarsklasser(start[k]) for k in KON}
        if dk.total(start) < 10000 and spec.get("skattning", {}).get("dodlighet", "egen") == "egen":
            varn.append("Befolkningen är under 10 000 – egna dödsrisker per ålder blir slumpartade. "
                        "Använd referensens dödsrisker (referens_smr).")
    grupper = spec.get("aldersgrupper") or (STANDARDGRUPPER if steg == 1 else STANDARDGRUPPER_5)
    if ar1 - ar0 > 15:
        varn.append(f"Horisonten är {ar1 - ar0} år. För en kommun växer osäkerheten snabbt efter 5–10 år; "
                    "redovisa scenarier och betona att det är en framskrivning.")
    scen_list = spec.get("scenarier") or [{"namn": "Huvudalternativ", "bas": True}]
    if not any(s.get("bas") for s in scen_list):
        scen_list[0]["bas"] = True
    resultat = []
    for s in scen_list:
        r = dk.framskriv(start, ant, ar0, ar1, s)
        varn += [f"{s['namn']}: {x}" for x in r["varningar"]]
        bal = dk.balanskontroll(r)
        if bal > 1e-6:
            varn.append(f"{s['namn']}: balanskontrollen avviker med {bal:.2g} personer (ska vara 0).")
        resultat.append({"scenario": s, "res": r, "balans": bal})
    return {"spec": spec, "ant": ant, "start": start, "steg": steg, "grupper": grupper, "scenarier": resultat,
            "varningar": varn, "ar0": ar0, "ar1": ar1}


def gruppvarden(pop: dict, grupper: list[dict], steg: int) -> list[float]:
    tot = [a + b for a, b in zip(pop["man"], pop["kvinnor"])]
    return [dk.grupp_summa(tot, g["fran"], g.get("till"), steg) for g in grupper]


def jamforelser(R: dict) -> list[dict]:
    """Jämförelser (t.ex. SCB:s regionala framskrivning eller riket) som totaler och åldersgrupper."""
    ut = []
    for j in R["spec"].get("jamforelser", []):
        bef = j.get("befolkning", {})
        steg_j = int(j.get("aldersindelning", 1))
        rad = {"namn": j["namn"], "kortnamn": j.get("kortnamn"), "endast_index": bool(j.get("endast_index")), "ar": [], "total": [], "grupper": {}}
        for ar in sorted(bef, key=int):
            p = bef[ar]
            if R["steg"] == 5 and steg_j == 1:
                p = {k: dk.till_femarsklasser(p[k]) for k in KON}
            rad["ar"].append(int(ar))
            rad["total"].append(dk.total(p))
            rad["grupper"][int(ar)] = gruppvarden(p, R["grupper"], R["steg"])
        ut.append(rad)
    return ut


# ------------------------------------------------------------------ utdata

def skriv_csv(R: dict, path: Path) -> None:
    rader = []
    et = dk.alder_etiketter(R["steg"], R["ant"]["n"])
    for s in R["scenarier"]:
        for ar, p in s["res"]["befolkning"].items():
            for kon in KON:
                for i, v in enumerate(p[kon]):
                    rader.append([s["scenario"]["namn"], ar, kon, et[i], round(v, 3),
                                  "utfall" if ar == R["ar0"] else "framskrivning"])
    dk.skriv_csv(path, ["scenario", "ar", "kon", "alder", "antal", "typ"], rader)


def antagande_text(R: dict) -> list[str]:
    a = R["ant"]
    sk = a.get("skattning", {})
    rader = []
    if sk.get("ar"):
        rader.append(f"Antagandena är skattade ur åren {sk['ar'][0]}–{sk['ar'][-1]} (poolade händelser och exponering).")
    d = {"egen": "kommunens egna dödsrisker per ålder och kön",
         "referens_smr": "referensens dödsrisker justerade med kommunens standardiserade dödlighetskvot (SMR)",
         "referens": "referensens dödsrisker utan justering"}.get(sk.get("dodlighet"), "angivna dödsrisker")
    rader.append(f"Dödlighet: {d}" + (f" – SMR män {fmt(sk['smr']['man'], 2)}, kvinnor {fmt(sk['smr']['kvinnor'], 2)}."
                                      if sk.get("smr") else "."))
    f = {"egen": "kommunens egna fruktsamhetstal", "referens_skalad": "referensens åldersmönster skalat till kommunens nivå"}.get(
        sk.get("fruktsamhet"), "angivna fruktsamhetstal")
    rader.append(f"Fruktsamhet: {f}; summerad fruktsamhet {fmt(dk.tfr(a), 2)} barn per kvinna.")
    inn = sum(sum(a["inrikes_inflyttning"][k]) + sum(a["invandring"][k]) for k in KON)
    rader.append(f"Flyttningar: inflyttade och invandrade som antal per år ({fmt(inn)} totalt i basåret), "
                 "utflyttning och utvandring som risker per ålder och kön.")
    rader.append("Antagandena hålls konstanta i huvudalternativet om inget annat anges; scenarierna ändrar dem med faktorer.")
    return rader


def scen_text(s: dict) -> str:
    if s.get("beskrivning"):
        return s["beskrivning"]
    delar = []
    namn = {"fruktsamhet": "fruktsamhet", "dodlighet": "dödlighet", "inrikes_inflyttning": "inrikes inflyttning",
            "invandring": "invandring", "inrikes_utflyttning": "inrikes utflyttning", "utvandring": "utvandring"}
    for k, n in namn.items():
        if k in s:
            delar.append(f"{n} × {s[k]}")
    if "tfr" in s:
        delar.append(f"summerad fruktsamhet {s['tfr']}")
    if "extra_inflyttning" in s:
        delar.append("extra inflyttning " + ", ".join(f"{k}: {v}" for k, v in s["extra_inflyttning"].items()))
    return "; ".join(delar) or "antagandena oförändrade"


def skriv_xlsx(R: dict, path: Path, tema: dict) -> None:
    spec = R["spec"]
    omr = spec.get("omrade", "området")
    gnamn = [g["namn"] for g in R["grupper"]]
    ar0, ar1 = R["ar0"], R["ar1"]
    ingress = [dk.MARKNING, spec.get("kalla", ""), *antagande_text(R)]
    # sammanfattning
    rader = []
    for s in R["scenarier"]:
        b = s["res"]["befolkning"]
        t0, t1 = dk.total(b[ar0]), dk.total(b[ar1])
        rader.append([s["scenario"]["namn"], round(t0), round(t1), round(t1 - t0), (t1 - t0) / t0, scen_text(s["scenario"])])
    for j in jamforelser(R):
        if ar1 in j["ar"] and not j["endast_index"]:
            t1 = j["total"][j["ar"].index(ar1)]
            t0 = j["total"][j["ar"].index(ar0)] if ar0 in j["ar"] else None
            rader.append([j["namn"], round(t0) if t0 else None, round(t1), round(t1 - t0) if t0 else None,
                          (t1 - t0) / t0 if t0 else None, "Jämförelse – annan källa och andra antaganden"])
    blad = [{"namn": "Sammanfattning", "rubrik": spec.get("titel", f"Befolkningsframskrivning {omr} {ar0}–{ar1}"),
             "ingress": ingress + [f"Obs: {v}" for v in R["varningar"][:6]],
             "kolumner": ["Scenario", f"Folkmängd {ar0}", f"Folkmängd {ar1}", "Förändring", "Förändring, %", "Antaganden"],
             "rader": rader, "format": {"Förändring, %": "0.0%"}}]
    # åldersgrupper
    rader = []
    for s in R["scenarier"]:
        for ar, p in s["res"]["befolkning"].items():
            fk = dk.forsorjningskvot(p["man"], p["kvinnor"], R["steg"])
            rader.append([s["scenario"]["namn"], ar, "utfall" if ar == ar0 else "framskrivning",
                          *[round(x) for x in gruppvarden(p, R["grupper"], R["steg"])], round(dk.total(p)), round(fk["total"], 1)])
    blad.append({"namn": "Åldersgrupper", "rubrik": f"Befolkning efter åldersgrupp, {omr}",
                 "ingress": [dk.MARKNING, "Försörjningskvot: (0–19 år + 65 år och äldre) per 100 i åldern 20–64 år (SCB:s definition)."],
                 "kolumner": ["Scenario", "År", "Typ", *gnamn, "Totalt", "Försörjningskvot"], "rader": rader,
                 "format": {"Försörjningskvot": "0.0"}})
    # komponenter
    rader = []
    for s in R["scenarier"]:
        b = s["res"]["befolkning"]
        for ar, k in s["res"]["komponenter"].items():
            prev = ar - R["steg"]
            netto = k["inrikes_inflyttning"] + k["invandring"] - k["inrikes_utflyttning"] - k["utvandring"]
            rader.append([s["scenario"]["namn"], f"{prev + 1}–{ar}" if R["steg"] > 1 else ar, round(k["fodda"]), round(k["doda"]),
                          round(k["fodda"] - k["doda"]), round(k["inrikes_inflyttning"]), round(k["inrikes_utflyttning"]),
                          round(k["invandring"]), round(k["utvandring"]), round(netto),
                          round(dk.total(b[ar]) - dk.total(b[prev])), round(k["tfr"], 2)])
    blad.append({"namn": "Komponenter", "rubrik": f"Befolkningsförändringens komponenter, {omr}",
                 "ingress": [dk.MARKNING, "Folkökning = födelseöverskott + flyttningsnetto (kontrollerat i varje steg)."],
                 "kolumner": ["Scenario", "År", "Födda", "Döda", "Födelseöverskott", "Inrikes inflyttade", "Inrikes utflyttade",
                              "Invandrade", "Utvandrade", "Flyttningsnetto", "Folkökning", "Summerad fruktsamhet"],
                 "rader": rader, "format": {"Summerad fruktsamhet": "0.00"}})
    # antaganden per ålder
    a = R["ant"]
    et = dk.alder_etiketter(R["steg"], a["n"])
    rader = []
    for i in range(a["n"]):
        rader.append([et[i], a["q"]["man"][i], a["q"]["kvinnor"][i], a["inrikes_utflyttning"]["man"][i],
                      a["inrikes_utflyttning"]["kvinnor"][i], a["utvandring"]["man"][i], a["utvandring"]["kvinnor"][i],
                      round(a["inrikes_inflyttning"]["man"][i], 2), round(a["inrikes_inflyttning"]["kvinnor"][i], 2),
                      round(a["invandring"]["man"][i], 2), round(a["invandring"]["kvinnor"][i], 2), a["f"][i]])
    kol = ["Ålder", "Dödsrisk män", "Dödsrisk kvinnor", "Utflyttningsrisk män", "Utflyttningsrisk kvinnor",
           "Utvandringsrisk män", "Utvandringsrisk kvinnor", "Inflyttade män/år", "Inflyttade kvinnor/år",
           "Invandrade män/år", "Invandrade kvinnor/år", "Fruktsamhetstal"]
    blad.append({"namn": "Antaganden", "rubrik": "Antaganden per ålder och kön (årliga tal)",
                 "ingress": antagande_text(R) + ["Ålder avser ålder vid årets slut (uppnådd under året). Risker per person i "
                                                  "kohorten vid årets början; fruktsamhet per kvinna och år."],
                 "kolumner": kol, "rader": rader,
                 "format": {k: "0.00000" for k in kol[1:7]} | {k: "0.0" for k in kol[7:11]} | {"Fruktsamhetstal": "0.00000"}})
    # befolkning per ålder, basscenario
    bas = next(s for s in R["scenarier"] if s["scenario"].get("bas"))
    ar_list = list(bas["res"]["befolkning"])
    rader = []
    for i in range(a["n"]):
        rader.append([et[i], *[round(bas["res"]["befolkning"][y]["man"][i] + bas["res"]["befolkning"][y]["kvinnor"][i], 1)
                               for y in ar_list]])
    blad.append({"namn": "Per ålder", "rubrik": f"Befolkning per ålder – {bas['scenario']['namn']} (män och kvinnor)",
                 "ingress": [dk.MARKNING, "Decimaler är modellvärden; avrunda vid redovisning."],
                 "kolumner": ["Ålder", *[str(y) for y in ar_list]], "rader": rader,
                 "format": {str(y): "0.0" for y in ar_list}})
    # jämförelse
    js = jamforelser(R)
    if js:
        rader = []
        b = bas["res"]["befolkning"]
        for j in js:
            for ar, tot in zip(j["ar"], j["total"]):
                if ar in b:
                    m = dk.total(b[ar])
                    rader.append([j["namn"], ar, round(m), round(tot), round(m - tot), (m - tot) / tot])
        blad.append({"namn": "Jämförelse", "rubrik": f"{bas['scenario']['namn']} jämfört med andra framskrivningar",
                     "ingress": ["Jämförelserna har andra antaganden och startår. Skillnader är väntade och ska förklaras, inte justeras bort.",
                                 "Riksframskrivningen kan inte brytas ner till kommuner; jämför den med index (åldersgruppernas förändring)."],
                     "kolumner": ["Jämförelse", "År", "Denna modell", "Jämförelsen", "Skillnad", "Skillnad, %"],
                     "rader": rader, "format": {"Skillnad, %": "0.0%"}})
    # kontroller
    rader = [[s["scenario"]["namn"], "Balanskontroll (folkökning = komponenter)", f"{s['balans']:.2g}"] for s in R["scenarier"]]
    for k, rest in (a.get("skattning", {}).get("balans") or {}).items():
        rader.append(["Underlag", f"Balansrest {k}", fmt(rest)])
    rader += [["Varning", v, ""] for v in R["varningar"]]
    blad.append({"namn": "Kontroller", "rubrik": "Kontroller och varningar", "ingress": [],
                 "kolumner": ["Del", "Kontroll", "Värde"], "rader": rader})
    dk.skriv_xlsx(path, blad, tema)


def rita(R: dict, path: Path, tema: dict) -> None:
    spec = R["spec"]
    omr = spec.get("omrade", "området")
    ar0, ar1 = R["ar0"], R["ar1"]
    bas = next(s for s in R["scenarier"] if s["scenario"].get("bas"))
    js = jamforelser(R)
    titel = spec.get("titel") or f"Befolkningsframskrivning för {omr} {ar0}–{ar1}"
    under = spec.get("underrubrik") or f"Folkmängd 31 december och förändring per åldersgrupp {ar0}–{ar1}."
    at = antagande_text(R)
    fot = (dk.MARKNING + " " + at[0] + f" {bas['scenario']['namn']}: {scen_text(bas['scenario'])} " + at[1] + " " + at[2])
    fig, (ax, ax2) = dk.figur(tema, titel, under, spec.get("kalla", ""), fot, bredd=13.3, hojd=7.4, ncols=2)
    ax.set_position([0.065, 0.25, 0.43, 0.53])
    ax2.set_position([0.77, 0.25, 0.2, 0.53])
    pal = [tema["accent"], tema["accent2"], "#009E73", "#CC79A7", "#56B4E9", "#E69F00"]
    kort = lambda j: j.get("kortnamn") or j["namn"]
    etik = []
    hist = spec.get("historik")
    if hist:
        xs = [x for x, v in zip(hist["ar"], hist["folkmangd"]) if v is not None and x <= ar0]
        ys = [v for x, v in zip(hist["ar"], hist["folkmangd"]) if v is not None and x <= ar0]
        ax.plot(xs, ys, color=tema["text"], linewidth=2.2)
        ax.annotate(f"Utfall\n{fmt(ys[-1])}", xy=(xs[-1], ys[-1]), xytext=(-8, 14), textcoords="offset points",
                    ha="right", fontsize=9.5, color=tema["text"])
    for i, s in enumerate(R["scenarier"]):
        b = s["res"]["befolkning"]
        xs = sorted(b)
        ys = [dk.total(b[x]) for x in xs]
        farg = pal[0] if s["scenario"].get("bas") else pal[1 + (i - 1) % (len(pal) - 1)] if i else pal[1]
        lw = 2.6 if s["scenario"].get("bas") else 1.6
        ax.plot(xs, ys, color=farg, linewidth=lw, linestyle="-" if s["scenario"].get("bas") else (0, (5, 2)))
        etik.append((xs[-1], ys[-1], f"{s['scenario']['namn']}: {fmt(ys[-1])}", farg))
    for j in js:
        if j["endast_index"]:
            continue
        ax.plot(j["ar"], j["total"], color=tema["muted"], linewidth=1.6, linestyle=(0, (1, 2)))
        etik.append((j["ar"][-1], j["total"][-1], f"{kort(j)}: {fmt(j['total'][-1])}", tema["muted"]))
    ax.axvline(ar0, color=tema["muted"], linewidth=0.8, linestyle="-", alpha=0.6)
    lo, hi = ax.get_ylim()
    ax.text(ar0 + 0.3, hi - (hi - lo) * 0.02, "Framskrivning", fontsize=9, color=tema["muted"], va="top")
    ax.set_xlim(left=(hist["ar"][0] if hist else ar0) - 0.5, right=ar1 + 0.5)
    dk.tusental(ax)
    dk.direktetiketter(ax, etik, tema, x_pos=ar1 + 0.8)
    ax.set_title("Folkmängd 31 december", loc="left", fontsize=12, color=tema["text"], fontweight="bold", pad=10)
    # högerpanel: förändring per åldersgrupp
    g = R["grupper"]
    bas_b = bas["res"]["befolkning"]
    serier = [(f"{omr}: {bas['scenario']['namn']}", gruppvarden(bas_b[ar0], g, R["steg"]),
               gruppvarden(bas_b[ar1], g, R["steg"]), tema["accent"])]
    farger = ["#5C5C5C", "#A6A6A6", "#56B4E9"]
    for k, j in enumerate(js):
        if j["ar"] and ar1 in j["grupper"]:
            a0 = j["grupper"].get(ar0) or j["grupper"][j["ar"][0]]
            serier.append((kort(j) + ("" if ar0 in j["grupper"] else f" (från {j['ar'][0]})"), a0, j["grupper"][ar1],
                           farger[k % len(farger)]))
    n = len(serier)
    h = 0.8 / n
    import math
    maxabs = 0
    for si, (namn, v0, v1, farg) in enumerate(serier):
        for gi in range(len(g)):
            pct = 100 * (v1[gi] - v0[gi]) / v0[gi] if v0[gi] else math.nan
            y = gi + (si - (n - 1) / 2) * h
            ax2.barh(y, pct, height=h * 0.9, color=farg, edgecolor="white" if si >= 2 else "none",
                     hatch=None if si < 2 else "///", linewidth=0)
            if not math.isnan(pct):
                maxabs = max(maxabs, abs(pct))
                ax2.text(pct + (0.6 if pct >= 0 else -0.6), y, fmt_tecken(pct, 0) + " %", va="center",
                         ha="left" if pct >= 0 else "right", fontsize=8.2, color=tema["text"] if si == 0 else tema["muted"])
    ax2.set_yticks(range(len(g)))
    ax2.set_yticklabels([x["namn"] for x in g], fontsize=10, color=tema["text"])
    ax2.invert_yaxis()
    ax2.axvline(0, color=tema["text"], linewidth=0.9)
    ax2.grid(axis="y", visible=False)
    ax2.grid(axis="x", color=dk.ad.NEUTRAL["grid"], linewidth=0.8)
    ax2.set_xlim(-maxabs * 1.6 - 4, maxabs * 1.6 + 4)
    ax2.xaxis.set_major_formatter(__import__("matplotlib.ticker", fromlist=["FuncFormatter"]).FuncFormatter(
        lambda v, _p: fmt_tecken(v, 0) + " %"))
    ax2.set_title(f"Förändring {ar0}–{ar1} per åldersgrupp", loc="left", fontsize=12, color=tema["text"],
                  fontweight="bold", pad=10)
    from matplotlib.patches import Patch
    hand = [Patch(facecolor=f, label=nm, hatch=None if i < 2 else "///") for i, (nm, _a, _b, f) in enumerate(serier)]
    ax2.legend(handles=hand, loc="upper left", bbox_to_anchor=(-0.45, -0.08), frameon=False, fontsize=8.8, ncol=1,
               labelcolor=tema["text"])
    dk.spara_figur(fig, path)


def diagramspecar(R: dict, mapp: Path) -> list[Path]:
    """Specifikationer för avancerade-diagram (scripts/diagram.py): befolkningspyramid och scenarier."""
    mapp.mkdir(parents=True, exist_ok=True)
    spec = R["spec"]
    omr = spec.get("omrade", "området")
    ar0, ar1 = R["ar0"], R["ar1"]
    bas = next(s for s in R["scenarier"] if s["scenario"].get("bas"))
    b = bas["res"]["befolkning"]
    p0 = b[ar0]
    p1 = b[ar1]
    if R["steg"] == 1:
        p0 = {k: dk.till_femarsklasser(p0[k]) for k in KON}
        p1 = {k: dk.till_femarsklasser(p1[k]) for k in KON}
    et = dk.alder_etiketter(5, len(p0["man"]))
    kalla = spec.get("kalla", "")
    pyr = {"typ": "befolkningspyramid", "designuttryck": spec.get("designuttryck", "datadriven"),
           "titel": spec.get("pyramid_titel", f"Åldersstrukturen i {omr} {ar0} och {ar1}"),
           "underrubrik": f"Andel av befolkningen per åldersgrupp och kön (%). Staplar: {ar0} (utfall). Linje: {ar1} "
                          f"({bas['scenario']['namn']}, egen framskrivning).",
           "kalla": kalla, "fotnot": dk.MARKNING, "format": {"decimaler": 1},
           "data": {"matt": "andel", "aldersgrupper": et,
                    "serier": [{"namn": str(ar0), "man": [round(x) for x in p0["man"]], "kvinnor": [round(x) for x in p0["kvinnor"]], "typ": "utfall"},
                               {"namn": f"{ar1} (framskrivning)", "man": [round(x) for x in p1["man"]],
                                "kvinnor": [round(x) for x in p1["kvinnor"]], "typ": "overlay"}]}}
    hist = spec.get("historik") or {"ar": [ar0], "folkmangd": [dk.total(b[ar0])]}
    x = sorted(set([a for a in hist["ar"] if a <= ar0] + list(b)))
    hv = dict(zip(hist["ar"], hist["folkmangd"]))
    scen = {"typ": "scenarier", "designuttryck": spec.get("designuttryck", "institutionell"),
            "titel": spec.get("scenario_titel", f"Folkmängden i {omr} {ar1} beror på flyttningarna"),
            "underrubrik": f"Folkmängd 31 december, utfall och egen framskrivning i {len(R['scenarier'])} scenarier.",
            "kalla": kalla, "fotnot": dk.MARKNING, "format": {"decimaler": 0},
            "data": {"x": x, "historik": {"namn": "Utfall", "varden": [hv.get(a) if a <= ar0 else None for a in x]},
                     "scenarier": [{"namn": s["scenario"]["namn"], "bas": bool(s["scenario"].get("bas")),
                                    "varden": [round(dk.total(s["res"]["befolkning"][a])) if a in s["res"]["befolkning"] else None for a in x]}
                                   for s in R["scenarier"]],
                     "antaganden": " ".join(f"{s['scenario']['namn']}: {scen_text(s['scenario'])}." for s in R["scenarier"]),
                     "y_titel": "Personer"}}
    ut = []
    for namn, d in (("befolkningspyramid.json", pyr), ("scenarier.json", scen)):
        p = mapp / namn
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
        ut.append(p)
    return ut


def sammanfattning(R: dict) -> str:
    rader = [f"Framskrivning {R['spec'].get('omrade', '')} {R['ar0']}–{R['ar1']} ({'ettårsklasser' if R['steg'] == 1 else 'femårsklasser'})"]
    rader += ["  " + x for x in antagande_text(R)]
    for s in R["scenarier"]:
        b = s["res"]["befolkning"]
        t0, t1 = dk.total(b[R["ar0"]]), dk.total(b[R["ar1"]])
        rader.append(f"  {s['scenario']['namn']}: {fmt(t0)} → {fmt(t1)} ({fmt_tecken(t1 - t0)}), balanskontroll {s['balans']:.1g}")
    for j in jamforelser(R):
        if R["ar1"] in j["ar"] and not j["endast_index"]:
            rader.append(f"  Jämförelse {j['namn']}: {fmt(j['total'][j['ar'].index(R['ar1'])])} år {R['ar1']}")
    rader += [f"  Varning: {v}" for v in R["varningar"]]
    rader.append("  " + dk.MARKNING)
    return "\n".join(rader)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Kohortkomponentframskrivning med scenarier (demografisk-analys).",
                                 epilog="Utfiler: .xlsx, .csv (lång tabell), .png, .pdf. Se references/skript.md.")
    ap.add_argument("spec", help="JSON-specifikation")
    ap.add_argument("--out", action="append", default=[], help="Utfil; ändelsen styr formatet. Kan upprepas.")
    ap.add_argument("--diagramspec", help="Mapp för specifikationer till avancerade-diagram (pyramid och scenarier)")
    ap.add_argument("--kontroll", action="store_true", help="Skatta och kontrollera utan att skriva filer")
    args = ap.parse_args(argv)
    try:
        spec = dk.las_json(args.spec)
        R = kor(spec)
        tema = dk.ad.theme(spec.get("designuttryck", "institutionell"))
        print(sammanfattning(R))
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
                    raise SpecFel(f"Okänt utformat: {p.name} (använd .xlsx, .csv, .png, .pdf eller .svg).")
                print(f"Skrev {p}")
        if args.diagramspec:
            for p in diagramspecar(R, Path(args.diagramspec)):
                print(f"Skrev {p} (kör med avancerade-diagram: python scripts/diagram.py {p.name} --out diagram.svg)")
        return 0
    except SpecFel as e:
        print(f"Fel: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
