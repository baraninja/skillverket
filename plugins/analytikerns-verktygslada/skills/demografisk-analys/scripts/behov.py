#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Behovsberäkning per verksamhet: befolkning i målgruppen × täckningsgrad, med scenarier.

Befolkningen hämtas från en framskrivning (kör framskrivning.py internt), en CSV från framskrivning.py
eller anges direkt. Täckningsgraden kan vara ett tal, en tidsbana {år: värde} eller värden per ålder.
Demografiska scenarier visas som ett band; alternativa täckningsgrader som egna linjer.

Exempel:
  python behov.py spec.json --out behov.xlsx --out behov.png --out behov.csv

Behovet är ett räkneexempel på vad demografin innebär om täckningsgraden är den antagna. Det är inte ett
beslut om platser: utbud, regler, efterfrågan, pendling och fristående huvudmän påverkar.
"""
from __future__ import annotations

import argparse
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import demografi_karna as dk  # noqa: E402
from demografi_karna import KON, SpecFel, fmt, fmt_tecken  # noqa: E402


def las_befolkning(spec: dict, specfil: Path) -> tuple[dict, int, str]:
    """Returnerar ({scenario: {år: {kon: [...]}}}, steg, beskrivning)."""
    b = spec.get("befolkning")
    if not b:
        raise SpecFel("Specifikationen saknar 'befolkning'.")
    if "framskrivning" in b:
        import framskrivning as fs
        f = (specfil.parent / b["framskrivning"]).resolve()
        R = fs.kor(dk.las_json(f))
        out = {s["scenario"]["namn"]: s["res"]["befolkning"] for s in R["scenarier"]}
        val = b.get("scenarier") or list(out)
        saknas = [v for v in val if v not in out]
        if saknas:
            raise SpecFel(f"Scenarierna {saknas} finns inte i framskrivningen ({', '.join(out)}).")
        bas = next(s["scenario"]["namn"] for s in R["scenarier"] if s["scenario"].get("bas"))
        return {k: out[k] for k in [bas] + [v for v in val if v != bas]}, R["steg"], f"framskrivning ({f.name})"
    if "csv" in b:
        rows = dk.las_csv(specfil.parent / b["csv"])
        data: dict = {}
        etiketter = []
        for r in rows:
            sc = r.get("scenario") or "Huvudalternativ"
            ar = int(r["ar"])
            if r["alder"] not in etiketter:
                etiketter.append(r["alder"])
            data.setdefault(sc, {}).setdefault(ar, {k: [] for k in KON})[r["kon"]].append(float(r["antal"]))
        steg = 5 if "–" in str(etiketter[0]) else 1
        val = b.get("scenarier") or list(data)
        return {k: data[k] for k in val}, steg, f"CSV ({b['csv']})"
    if "ar" in b:
        return {b.get("scenario", "Angiven befolkning"): {int(k): v for k, v in b["ar"].items()}}, int(b.get("aldersindelning", 1)), "angiven"
    raise SpecFel("befolkning ska ha 'framskrivning', 'csv' eller 'ar'.")


def malgrupp(pop: dict, fran: int, till: int | None, steg: int, tg, ar: int) -> tuple[float, float]:
    """(antal i målgruppen, behov). tg: tal, {år: värde} eller {"per_alder": {ålder: värde}}."""
    tot = [a + b for a, b in zip(pop["man"], pop["kvinnor"])]
    n = dk.grupp_summa(tot, fran, till, steg)
    if isinstance(tg, dict) and "per_alder" in tg:
        if steg != 1:
            raise SpecFel("Täckningsgrad per ålder kräver ettårsklasser.")
        beh = 0.0
        for a, v in tg["per_alder"].items():
            a = int(a)
            if a < fran or (till is not None and a > till):
                raise SpecFel(f"Täckningsgrad för ålder {a} ligger utanför målgruppen {fran}–{till}.")
            beh += tot[min(a, len(tot) - 1)] * float(v)
        return n, beh
    return n, n * dk.varde_for_ar(tg, ar)


def berakna(spec: dict, specfil: Path) -> dict:
    pops, steg, kalla_bef = las_befolkning(spec, specfil)
    varn = []
    vs = spec.get("verksamheter")
    if not vs:
        raise SpecFel("Ange minst en verksamhet under 'verksamheter'.")
    bas_scen = next(iter(pops))
    res = []
    for v in vs:
        fran, till = v["aldrar"][0], v["aldrar"][1]
        tg = v.get("tackningsgrad")
        if tg is None:
            raise SpecFel(f"{v['namn']}: täckningsgrad saknas. Hämta den från Kolada eller verksamhetens statistik – gissa inte.")
        for x in ([tg] if not isinstance(tg, dict) else ([] if "per_alder" in tg else list(tg.values()))):
            if not 0 <= float(x) <= 1:
                raise SpecFel(f"{v['namn']}: täckningsgraden {x} ska anges som andel 0–1 (t.ex. 0,886 för 88,6 %).")
        if not v.get("kalla"):
            varn.append(f"{v['namn']}: ange källa och år för täckningsgraden.")
        alt = [{"namn": v.get("bas_namn", "Oförändrad täckningsgrad"), "tackningsgrad": tg}] + list(v.get("alternativ", []))
        serier = []
        for sc, pop in pops.items():
            for ai, a in enumerate(alt):
                if sc != bas_scen and ai > 0:
                    continue
                pts = []
                for ar in sorted(pop):
                    n, beh = malgrupp(pop[ar], fran, till, steg, a["tackningsgrad"], ar)
                    pts.append((ar, n, beh))
                serier.append({"scenario": sc, "alternativ": a["namn"], "punkter": pts, "bas": sc == bas_scen and ai == 0,
                               "alt_index": ai})
        bas = next(s for s in serier if s["bas"])
        if bas["punkter"][0][1] < 50:
            varn.append(f"{v['namn']}: målgruppen har färre än 50 personer – behovet är mycket slumpkänsligt.")
        if v.get("utfall"):
            for ar, faktiskt in v["utfall"].items():
                p = next((x for x in bas["punkter"] if x[0] == int(ar)), None)
                if p and faktiskt and abs(p[2] - faktiskt) / faktiskt > 0.05:
                    varn.append(f"{v['namn']} {ar}: beräknat {fmt(p[2])} men utfallet är {fmt(faktiskt)} – stäm av definitionen "
                                "(folkbokförda eller inskrivna, egen regi eller alla huvudmän, mättidpunkt).")
        res.append({"v": v, "serier": serier})
    return {"spec": spec, "res": res, "steg": steg, "varningar": varn, "kalla_bef": kalla_bef, "scenarier": list(pops)}


def skriv_xlsx(R: dict, path: Path, tema: dict) -> None:
    sp = R["spec"]
    rader = []
    for r in R["res"]:
        v = r["v"]
        for s in r["serier"]:
            for ar, n, beh in s["punkter"]:
                rader.append([v["namn"], s["scenario"], s["alternativ"], ar, round(n), beh / n if n else None, round(beh),
                              v.get("enhet", "")])
    sammanf = []
    for r in R["res"]:
        v = r["v"]
        for s in r["serier"]:
            (a0, _n0, b0), (a1, _n1, b1) = s["punkter"][0], s["punkter"][-1]
            sammanf.append([v["namn"], s["scenario"], s["alternativ"], round(b0), round(b1), round(b1 - b0),
                            (b1 - b0) / b0 if b0 else None, v.get("kalla", "")])
    a0 = R["res"][0]["serier"][0]["punkter"][0][0]
    a1 = R["res"][0]["serier"][0]["punkter"][-1][0]
    ingress = [dk.MARKNING if "framskrivning" in R["kalla_bef"] else "", sp.get("kalla", ""),
               "Behov = befolkning i målgruppen × täckningsgrad. Det visar demografins effekt om täckningsgraden är den antagna – "
               "inte ett beslut om platser.", f"Befolkning: {R['kalla_bef']}."]
    blad = [{"namn": "Sammanfattning", "rubrik": sp.get("titel", f"Behov per verksamhet {a0}–{a1}"),
             "ingress": [x for x in ingress if x] + [f"Obs: {w}" for w in R["varningar"]],
             "kolumner": ["Verksamhet", "Befolkningsscenario", "Täckningsgrad", f"Behov {a0}", f"Behov {a1}", "Förändring",
                          "Förändring, %", "Källa för täckningsgrad"],
             "rader": sammanf, "format": {"Förändring, %": "0.0%"}},
            {"namn": "Per år", "rubrik": "Målgrupp, täckningsgrad och behov per år", "ingress": [],
             "kolumner": ["Verksamhet", "Befolkningsscenario", "Täckningsgrad", "År", "Målgrupp", "Täckningsgrad, andel",
                          "Behov", "Enhet"], "rader": rader, "format": {"Täckningsgrad, andel": "0.0%"}}]
    dk.skriv_xlsx(path, blad, tema)


def skriv_csv(R: dict, path: Path) -> None:
    rader = []
    for r in R["res"]:
        for s in r["serier"]:
            for ar, n, beh in s["punkter"]:
                rader.append([r["v"]["namn"], s["scenario"], s["alternativ"], ar, n, beh])
    dk.skriv_csv(path, ["verksamhet", "scenario", "tackningsgrad", "ar", "malgrupp", "behov"], rader)


def rita(R: dict, path: Path, tema: dict) -> None:
    sp = R["spec"]
    n = len(R["res"])
    cols = 2 if n > 1 else 1
    rows = math.ceil(n / cols)
    titel = sp.get("titel") or "Behov per verksamhet"
    under = sp.get("underrubrik") or "Befolkning i målgruppen × täckningsgrad."
    fot = (dk.MARKNING + " " if "framskrivning" in R["kalla_bef"] else "") + (sp.get("fotnot") or "")
    fig, axes = dk.figur(tema, titel, under, sp.get("kalla", ""), fot, bredd=13.3, hojd=4.0 + 3.0 * rows, ncols=cols, nrows=rows)
    flat = list(getattr(axes, "flat", [axes]))
    top = 0.80 if rows == 1 else 0.81
    fig.subplots_adjust(left=0.075, right=0.9, top=top, hspace=0.62, wspace=0.32)
    for ax, r in zip(flat, R["res"]):
        v = r["v"]
        bas = next(s for s in r["serier"] if s["bas"])
        xs = [p[0] for p in bas["punkter"]]
        demo = [s for s in r["serier"] if s["alt_index"] == 0]
        if len(demo) > 1:
            lo = [min(s["punkter"][i][2] for s in demo) for i in range(len(xs))]
            hi = [max(s["punkter"][i][2] for s in demo) for i in range(len(xs))]
            ax.fill_between(xs, lo, hi, color=tema["accent"], alpha=0.13, linewidth=0)
        etik = []
        alt_namn = []
        ys = [p[2] for p in bas["punkter"]]
        ax.plot(xs, ys, color=tema["accent"], linewidth=2.4)
        etik.append((xs[-1], ys[-1], f"{fmt(ys[-1])}", tema["accent"]))
        for k, s in enumerate([s for s in r["serier"] if s["alt_index"] > 0]):
            farg = [tema["accent2"], "#009E73", "#CC79A7"][k % 3]
            y2 = [p[2] for p in s["punkter"]]
            ax.plot(xs, y2, color=farg, linewidth=1.8, linestyle=(0, (4, 2)))
            etik.append((xs[-1], y2[-1], f"{fmt(y2[-1])}", farg))
            alt_namn.append(s["alternativ"])
        ax.annotate(fmt(ys[0]), xy=(xs[0], ys[0]), xytext=(4, 9) if ys[-1] <= ys[0] else (8, -15), textcoords="offset points",
                    ha="left", fontsize=9.5,
                    color=tema["text"], fontweight="bold")
        allt = [p[2] for s in r["serier"] for p in s["punkter"]]
        spann = max(allt) - min(allt)
        ax.set_ylim(min(allt) - spann * 0.25 - 1, max(allt) + spann * 0.3 + 1)
        dk.tusental(ax)
        from matplotlib.ticker import MaxNLocator
        ax.xaxis.set_major_locator(MaxNLocator(integer=True, nbins=6))
        dk.direktetiketter(ax, etik, tema, x_pos=xs[-1] + (xs[-1] - xs[0]) * 0.03)
        pct = 100 * (ys[-1] - ys[0]) / ys[0] if ys[0] else 0
        tg = v["tackningsgrad"]
        tgtxt = ("täckningsgrad per ålder" if isinstance(tg, dict) and "per_alder" in tg
                 else f"täckningsgrad {fmt(100 * dk.varde_for_ar(tg, xs[0]), 1)} %")
        ald = f"{v['aldrar'][0]}–{v['aldrar'][1]} år" if v["aldrar"][1] is not None else f"{v['aldrar'][0]} år och äldre"
        ax.set_title(f"{v['namn']} ({ald}): "
                     f"{fmt_tecken(pct, 0)} %", loc="left", fontsize=11.5, color=tema["text"], fontweight="bold", pad=18)
        rad2 = f"{v.get('enhet', 'personer').capitalize()}, {tgtxt}" + (f". Streckat: {'; '.join(alt_namn)}" if alt_namn else "")
        ax.text(0, 1.03, rad2, transform=ax.transAxes, fontsize=9, color=tema["muted"])
    for ax in flat[n:]:
        ax.set_visible(False)
    if len(R["scenarier"]) > 1:
        fig.text(0.075, 0.87 if rows > 1 else 0.845, f"Linje: {R['scenarier'][0]}. Band: spridning mellan befolkningsscenarierna "
                 f"({', '.join(R['scenarier'][1:])}). Streckat: annan täckningsgrad.", fontsize=10.5, color=tema["muted"])
    dk.spara_figur(fig, path)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Behovsberäkning per verksamhet utifrån befolkning och täckningsgrad (demografisk-analys).",
                                 epilog="Utfiler: .xlsx, .csv, .png, .pdf. Se references/behovsprognos.md och references/skript.md.")
    ap.add_argument("spec", help="JSON-specifikation")
    ap.add_argument("--out", action="append", default=[], help="Utfil; ändelsen styr formatet. Kan upprepas.")
    ap.add_argument("--kontroll", action="store_true", help="Räkna och kontrollera utan att skriva filer")
    args = ap.parse_args(argv)
    try:
        sf = Path(args.spec)
        spec = dk.las_json(sf)
        R = berakna(spec, sf)
        tema = dk.ad.theme(spec.get("designuttryck", "institutionell"))
        print(f"Behovsberäkning ({R['kalla_bef']}):")
        for r in R["res"]:
            b = next(s for s in r["serier"] if s["bas"])
            (a0, _x, b0), (a1, _y, b1) = b["punkter"][0], b["punkter"][-1]
            print(f"  {r['v']['namn']}: {fmt(b0)} ({a0}) → {fmt(b1)} ({a1}), {fmt_tecken(100 * (b1 - b0) / b0 if b0 else 0, 1)} %")
        for w in R["varningar"]:
            print(f"  Varning: {w}")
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
        return 0
    except SpecFel as e:
        print(f"Fel: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
