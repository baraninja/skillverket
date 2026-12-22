# SPDX-License-Identifier: Apache-2.0
"""Gemensam kärna för demografisk-analys: inläsning, skattning, kohortkomponentmodell, utdata och diagram.

Modulen används av komponenter.py, struktur.py, framskrivning.py och behov.py. Den använder bara
Pythons standardbibliotek, plus openpyxl för xlsx och matplotlib för PNG/PDF (båda valfria).
Inga nätverksanrop och ingen filradering.

Konventioner
------------
* Befolkning anges per kön ("man", "kvinnor") som listor per åldersklass. Ettårsklasser: 0, 1, …, 99, 100+
  (101 värden). Femårsklasser: 0–4, 5–9, …, sista klassen öppen (t.ex. 100+ eller 90+).
* Folkmängd avser den 31 december. Händelser (döda, flyttningar) anges efter ålder uppnådd under året,
  vilket är samma sak som ålder vid årets slut. Födda anges efter moderns ålder uppnådd under året.
* Alla antaganden är årliga tal: dödsrisk q, utflyttningsrisk (inrikes) och utvandringsrisk per person i
  kohorten vid årets början, inflyttade och invandrade som antal per år, och fruktsamhetstal per kvinna och år
  (födda per medelfolkmängd). Se references/metodik.md.
"""
from __future__ import annotations

import csv
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))


def _find_shared(rel: str) -> Path | None:
    for p in [HERE, *HERE.parents]:
        for c in (p / rel, p / "shared" / rel):
            if c.exists():
                return c
    return None


try:
    import skillverket_design as ad  # noqa: E402
except ImportError:  # källträdet: shared/scripts
    _p = _find_shared("scripts/skillverket_design.py")
    if _p is None:
        raise
    sys.path.insert(0, str(_p.parent))
    import skillverket_design as ad  # noqa: E402

KON = ("man", "kvinnor")
KON_NAMN = {"man": "Män", "kvinnor": "Kvinnor"}
FLODEN = ("inrikes_inflyttning", "invandring", "inrikes_utflyttning", "utvandring")
MARKNING = "Enkel kohortkomponentmodell (Skillverket) – inte en officiell prognos."


class SpecFel(Exception):
    """Fel i specifikationen eller underlaget."""


# ------------------------------------------------------------------ inläsning och formatering

def las_json(path: str | Path) -> dict:
    p = Path(path)
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise SpecFel(f"Hittar inte filen {p}.")
    except json.JSONDecodeError as e:
        raise SpecFel(f"{p.name} är inte giltig JSON: {e}")


def fmt(v, dec: int = 0, unit: str = "") -> str:
    """Svensk sifferformatering med typografiskt minus."""
    if v is None or (isinstance(v, float) and math.isnan(v)):
        return ".."
    s = ad.fmt_number(abs(v), dec, unit)
    return ("−" + s) if v < 0 and round(abs(v), dec) != 0 else s


def fmt_tecken(v, dec: int = 0) -> str:
    return ("+" if round(v, dec) > 0 else "") + fmt(v, dec)


def alder_etiketter(steg: int, n: int) -> list[str]:
    if steg == 1:
        return [str(a) if a < n - 1 else f"{a}+" for a in range(n)]
    return [f"{a * 5}–{a * 5 + 4}" if a < n - 1 else f"{a * 5}+" for a in range(n)]


def varde_for_ar(v, ar: int, standard: float = 1.0) -> float:
    """Ett tal eller en tidsbana {"2025": 1.0, "2035": 0.9} med linjär interpolation (konstant utanför)."""
    if v is None:
        return standard
    if isinstance(v, (int, float)):
        return float(v)
    if isinstance(v, dict):
        pts = sorted((int(k), float(x)) for k, x in v.items())
        if not pts:
            return standard
        if ar <= pts[0][0]:
            return pts[0][1]
        if ar >= pts[-1][0]:
            return pts[-1][1]
        for (a0, v0), (a1, v1) in zip(pts, pts[1:]):
            if a0 <= ar <= a1:
                return v0 + (v1 - v0) * (ar - a0) / (a1 - a0)
    raise SpecFel(f"Ogiltigt värde för antagande: {v!r} (ange tal eller {{år: värde}}).")


def summa(xs) -> float:
    return float(sum(x or 0 for x in xs))


def nollor(n: int) -> list[float]:
    return [0.0] * n


# ------------------------------------------------------------------ åldersindelning

def till_femarsklasser(lst: list[float], sista_fran: int | None = None) -> list[float]:
    """Ettårsklasser (0..100+) till femårsklasser. sista_fran anger öppna klassens start (standard 100)."""
    n = len(lst)
    sista = sista_fran if sista_fran is not None else n - 1
    if sista % 5:
        raise SpecFel("Öppna åldersklassen måste börja på en jämn femårsgräns (t.ex. 90 eller 100).")
    g = sista // 5 + 1
    out = nollor(g)
    for a, v in enumerate(lst):
        out[min(a // 5, g - 1)] += v or 0
    return out


def grupp_summa(lst: list[float], fran: int, till: int | None, steg: int = 1) -> float:
    """Summerar åldrarna fran..till (inklusive; till=None betyder 'och äldre').

    Gränserna måste sammanfalla med klassgränserna, och en sluten grupp får inte skära den öppna klassen."""
    tot = 0.0
    n = len(lst)
    for i, v in enumerate(lst):
        lo = i * steg
        oppen = i == n - 1
        hi = float("inf") if oppen else lo + steg - 1
        if hi < fran or (till is not None and lo > till):
            continue
        inne = lo >= fran and (till is None or hi <= till)
        if not inne:
            raise SpecFel(f"Åldersgruppen {fran}–{'' if till is None else till} skär åldersklassen "
                          f"{lo}{'+' if oppen else '–' + str(int(hi))}. Välj gränser som följer klassindelningen.")
        tot += v or 0
    return tot


# ------------------------------------------------------------------ skattning av antaganden

def _utjamna(vals: list[float], fonster: int, vikter: list[float] | None = None) -> list[float]:
    """Glidande medelvärde över åldrar (öppna klassen utjämnas inte). Bevarar viktad summa."""
    if fonster <= 1:
        return list(vals)
    h = fonster // 2
    n = len(vals)
    out = list(vals)
    for i in range(n - 1):
        lo, hi = max(0, i - h), min(n - 2, i + h)
        out[i] = sum(vals[lo:hi + 1]) / (hi - lo + 1)
    w = vikter or [1.0] * n
    fore = sum(v * x for v, x in zip(vals, w))
    efter = sum(v * x for v, x in zip(out, w))
    if efter > 0:
        out = [v * fore / efter for v in out]
    return out


def _kohort_exponering(bef: dict, ar: int, kon: str) -> list[float]:
    """Antal personer som når åldern a under år `ar`: P(ar-1, a-1); öppna klassen P(99)+P(100+)."""
    prev = bef.get(str(ar - 1))
    if prev is None:
        raise SpecFel(f"Underlaget saknar folkmängd 31 december {ar - 1} (behövs som nämnare för {ar}).")
    p = prev[kon]
    n = len(p)
    ex = [0.0] + [p[a - 1] for a in range(1, n)]
    ex[n - 1] += p[n - 1]
    return ex


def _medelfolkmangd(bef: dict, ar: int, kon: str) -> list[float]:
    a, b = bef.get(str(ar - 1)), bef.get(str(ar))
    if a is None or b is None:
        raise SpecFel(f"Underlaget saknar folkmängd {ar - 1} eller {ar} (behövs för fruktsamheten).")
    return [(x + y) / 2 for x, y in zip(a[kon], b[kon])]


def _fodda_per_alder(post: dict, n: int) -> list[float]:
    """Födda per moderns ålder till en lista över 0..n-1. 'okand' fördelas proportionellt."""
    fran = int(post.get("moderns_alder_fran", 15))
    antal = [float(x or 0) for x in post["antal"]]
    out = nollor(n)
    for i, v in enumerate(antal):
        out[min(fran + i, n - 1)] += v
    okand = float(post.get("okand", 0) or 0)
    s = sum(out)
    if okand and s:
        out = [v * (1 + okand / s) for v in out]
    return out


def _fodda_kon(post: dict) -> tuple[float, float]:
    tot = float(post.get("pojkar", 0) or 0) + float(post.get("flickor", 0) or 0)
    if not tot:
        tot = sum(float(x or 0) for x in post["antal"]) + float(post.get("okand", 0) or 0)
        return tot * 0.512, tot * 0.488
    return float(post["pojkar"]), float(post["flickor"])


def skatta(underlag: dict, inst: dict | None = None, referens: dict | None = None) -> tuple[dict, list[str]]:
    """Skattar årliga antaganden (ettårsklasser) ur händelser och folkmängd för åren i underlag['ar'].

    Metoder (inst):
      dodlighet: "egen" (kommunens dödsrisker) | "referens_smr" (referensens dödsrisker × kommunens
                 standardiserade dödlighetskvot per kön) | "referens" (referensens dödsrisker oförändrade)
      fruktsamhet: "egen" | "referens_skalad" (referensens åldersmönster skalat till kommunens nivå)
      utjamning: fönster (udda antal år) för glidande medelvärde över åldrar för flyttningar och fruktsamhet
    """
    inst = inst or {}
    varn: list[str] = []
    underlag = kalibrera_underlag(underlag, varn)
    if referens:
        referens = kalibrera_underlag(referens, [])
    ar = [int(a) for a in underlag["ar"]]
    bef = underlag["befolkning"]
    n = len(bef[str(ar[-1])]["man"])
    fonster = int(inst.get("utjamning", 1))

    def poola(handelser: dict | None, kon: str, ref: dict | None = None) -> tuple[list[float], list[float], float]:
        src = ref or underlag
        b = src["befolkning"]
        ev, ex = nollor(n), nollor(n)
        for t in ar:
            h = (handelser or {}).get(str(t))
            if h is None:
                raise SpecFel(f"Underlaget saknar händelser för {t}.")
            e = _kohort_exponering(b, t, kon)
            e[0] = _fodda_kon(src["fodda"][str(t)])[0 if kon == "man" else 1]
            for a in range(n):
                ev[a] += float(h[kon][a] or 0)
                ex[a] += e[a]
        tot = sum(ev)
        return ev, ex, tot

    q, risker, antal = {}, {f: {} for f in ("inrikes_utflyttning", "utvandring")}, {f: {} for f in ("inrikes_inflyttning", "invandring")}
    metod_d = inst.get("dodlighet", "egen")
    for kon in KON:
        ev, ex, tot = poola(underlag["doda"], kon)
        if metod_d == "egen":
            q[kon] = [min(1.0, e / x) if x > 0 else 0.0 for e, x in zip(ev, ex)]
            if tot < 2000:
                varn.append(f"Dödsriskerna för {KON_NAMN[kon].lower()} bygger på {fmt(tot)} dödsfall – slumpen slår igenom per ålder. "
                            "Överväg dodlighet: referens_smr.")
        elif metod_d in ("referens", "referens_smr"):
            if not referens:
                raise SpecFel("Metoden för dödlighet kräver ett referensunderlag ('referens' i specifikationen).")
            rev, rex, _ = poola(referens["doda"], kon, referens)
            qref = [min(1.0, e / x) if x > 0 else 0.0 for e, x in zip(rev, rex)]
            faktor = 1.0
            if metod_d == "referens_smr":
                vantat = sum(qa * x for qa, x in zip(qref, ex))
                faktor = tot / vantat if vantat > 0 else 1.0
            q[kon] = [min(1.0, qa * faktor) for qa in qref]
            q.setdefault("_smr", {})[kon] = faktor
        else:
            raise SpecFel(f"Okänd metod för dödlighet: {metod_d}")
        for f in ("inrikes_utflyttning", "utvandring"):
            ev, ex, _ = poola(underlag.get(f), kon)
            r = [min(1.0, e / x) if x > 0 else 0.0 for e, x in zip(ev, ex)]
            risker[f][kon] = _utjamna(r, fonster, ex)
        for f in ("inrikes_inflyttning", "invandring"):
            ev = nollor(n)
            for t in ar:
                h = (underlag.get(f) or {}).get(str(t))
                if h is None:
                    raise SpecFel(f"Underlaget saknar {f.replace('_', ' ')} för {t}.")
                ev = [a + float(b or 0) for a, b in zip(ev, h[kon])]
            antal[f][kon] = _utjamna([v / len(ar) for v in ev], fonster)

    # fruktsamhet
    def fr(src: dict) -> tuple[list[float], float]:
        b_ev, w_ex = nollor(n), nollor(n)
        for t in ar:
            post = src["fodda"].get(str(t))
            if post is None:
                raise SpecFel(f"Underlaget saknar födda för {t}.")
            b_ev = [x + y for x, y in zip(b_ev, _fodda_per_alder(post, n))]
            w_ex = [x + y for x, y in zip(w_ex, _medelfolkmangd(src["befolkning"], t, "kvinnor"))]
        return [e / x if x > 0 else 0.0 for e, x in zip(b_ev, w_ex)], sum(b_ev)

    metod_f = inst.get("fruktsamhet", "egen")
    f_egen, n_fodda = fr(underlag)
    w_ex = nollor(n)
    for t in ar:
        w_ex = [x + y for x, y in zip(w_ex, _medelfolkmangd(bef, t, "kvinnor"))]
    if metod_f == "egen":
        f = _utjamna(f_egen, fonster, w_ex)
        if n_fodda < 1500:
            varn.append(f"Fruktsamheten bygger på {fmt(n_fodda)} födda – överväg fruktsamhet: referens_skalad.")
    elif metod_f == "referens_skalad":
        if not referens:
            raise SpecFel("fruktsamhet: referens_skalad kräver ett referensunderlag.")
        f_ref, _ = fr(referens)
        vantat = sum(a * b for a, b in zip(f_ref, w_ex))
        f = [a * (n_fodda / vantat) for a in f_ref] if vantat else f_ref
    else:
        raise SpecFel(f"Okänd metod för fruktsamhet: {metod_f}")

    balans = balans_underlag(underlag)
    avvik = [f"{t}: {fmt_tecken(rest)}" for t, rest in balans.items()
             if abs(rest) > max(3.0, 0.0005 * total(bef[str(t)]))]
    if avvik:
        varn.append("Balansekvationen går inte helt ihop i underlaget (folkökning minus födda − döda + flyttnetto) – "
                    + ", ".join(avvik) + ". Vanliga orsaker: justeringsposter, rättelser och SCB:s slumpmässiga "
                    "röjandeskydd från 2025 (summan av delar ≠ total). Små rester påverkar inte skattningen märkbart.")

    pojkar = sum(_fodda_kon(underlag["fodda"][str(t)])[0] for t in ar)
    flickor = sum(_fodda_kon(underlag["fodda"][str(t)])[1] for t in ar)
    smr = q.pop("_smr", None)
    ant = {
        "steg": 1, "n": n, "q": q, "f": f, "andel_pojkar": pojkar / (pojkar + flickor) if pojkar + flickor else 0.512,
        "inrikes_utflyttning": risker["inrikes_utflyttning"], "utvandring": risker["utvandring"],
        "inrikes_inflyttning": antal["inrikes_inflyttning"], "invandring": antal["invandring"],
        "skattning": {"ar": ar, "dodlighet": metod_d, "fruktsamhet": metod_f, "utjamning": fonster,
                      "smr": smr, "fodda": n_fodda, "balans": balans},
    }
    if fonster > 1:
        varn.append(f"Flyttningar och fruktsamhet är utjämnade över {fonster} åldrar (summan bevarad).")
    return ant, varn


def kalibrera(pop: dict, totaler: dict) -> dict:
    """Skalar en åldersfördelning per kön så att den summerar till publicerade totaler {"man": n, "kvinnor": n}."""
    ut = {}
    for kon in KON:
        s = sum(pop[kon])
        mal = totaler.get(kon)
        ut[kon] = [x * mal / s for x in pop[kon]] if mal and s else list(pop[kon])
    return ut


def kalibrera_underlag(underlag: dict, varn: list[str]) -> dict:
    """Kalibrerar folkmängden per år till 'totaler' om sådana anges (t.ex. vid SCB:s röjandeskydd från 2025)."""
    tot = underlag.get("totaler") or {}
    if not tot:
        return underlag
    u = dict(underlag)
    u["befolkning"] = dict(underlag["befolkning"])
    for ar, t in tot.items():
        if ar in u["befolkning"]:
            fore = total(u["befolkning"][ar])
            u["befolkning"][ar] = kalibrera(u["befolkning"][ar], t)
            efter = total(u["befolkning"][ar])
            if abs(fore - efter) >= 1:
                varn.append(f"Folkmängden {ar} per ålder summerade till {fmt(fore)}; kalibrerad till publicerad total {fmt(efter)}.")
    return u


def balans_underlag(underlag: dict) -> dict[int, float]:
    """Rest i balansekvationen per år: (P_t − P_t−1) − (födda − döda + inflyttade − utflyttade)."""
    ut = {}
    b = underlag["befolkning"]
    for t in underlag["ar"]:
        t = int(t)
        if str(t - 1) not in b or str(t) not in b:
            continue
        fodda = sum(_fodda_kon(underlag["fodda"][str(t)]))
        doda = sum(sum(underlag["doda"][str(t)][k]) for k in KON)
        netto = 0.0
        for f, tecken in (("inrikes_inflyttning", 1), ("invandring", 1), ("inrikes_utflyttning", -1), ("utvandring", -1)):
            h = (underlag.get(f) or {}).get(str(t))
            if h:
                netto += tecken * sum(sum(h[k]) for k in KON)
        ut[t] = (total(b[str(t)]) - total(b[str(t - 1)])) - (fodda - doda + netto)
    return ut


def till_femar(ant: dict, startbef: dict, underlag: dict) -> dict:
    """Aggregerar ettårsantaganden till femårsklasser, viktat med exponeringen i senaste årets folkmängd."""
    n = ant["n"]
    g = (n - 1) // 5 + 1
    ny = {"steg": 5, "n": g, "andel_pojkar": ant["andel_pojkar"], "skattning": dict(ant["skattning"], aldersindelning=5)}
    ny["q"], ny["inrikes_utflyttning"], ny["utvandring"] = {}, {}, {}
    for kon in KON:
        w = startbef[kon]
        for key in ("q", "inrikes_utflyttning", "utvandring"):
            src = ant[key][kon]
            num, den = nollor(g), nollor(g)
            for a in range(n):
                num[min(a // 5, g - 1)] += src[a] * (w[a] or 0)
                den[min(a // 5, g - 1)] += (w[a] or 0)
            ny[key][kon] = [x / y if y else 0.0 for x, y in zip(num, den)]
    for key in ("inrikes_inflyttning", "invandring"):
        ny[key] = {kon: till_femarsklasser(ant[key][kon]) for kon in KON}
    w = startbef["kvinnor"]
    num, den = nollor(g), nollor(g)
    for a in range(n):
        num[min(a // 5, g - 1)] += ant["f"][a] * (w[a] or 0)
        den[min(a // 5, g - 1)] += (w[a] or 0)
    ny["f"] = [x / y if y else 0.0 for x, y in zip(num, den)]
    return ny


def tfr(ant: dict) -> float:
    """Summerad fruktsamhet (barn per kvinna) för ett antagandeset."""
    return sum(ant["f"]) * ant["steg"]


# ------------------------------------------------------------------ kohortkomponentmodellen

def _medelretention(kvar: float, steg: int, fran: int) -> float:
    """Andel som är kvar i genomsnitt när händelser sprids jämnt över steget: medel av kvar**k, k = fran..fran+steg-1.

    Inflyttade under ett femårssteg är kvar 0–4 år (fran=0), nyfödda 1–5 år (fran=1), vilket ger samma
    resultat som ettårsmodellen när riskerna är konstanta."""
    kvar = max(0.0, kvar)
    return sum(kvar ** k for k in range(fran, fran + steg)) / steg


def framskriv(start: dict, ant: dict, ar0: int, ar1: int, scen: dict | None = None) -> dict:
    """Framskriver befolkningen från 31 dec ar0 till 31 dec ar1.

    Ettårssteg: P'(a) = P(a-1)·(1 − q(a) − u(a)) + I(a), öppna klassen (P(99)+P(100+))·(1 − q − u) + I.
    Nyfödda: B_kön·(1 − q(0) − u(0)) + I(0), där B = Σ f(a)·medelfolkmängd kvinnor(a).
    Femårssteg: samma ekvationer med årliga risker upphöjda till 5 och antal × 5; inflyttade och nyfödda
    under steget får genomsnittlig kvarvarotid (se metodik.md).

    scen kan innehålla faktorer (tal eller {år: värde}): fruktsamhet, tfr (målnivå), dodlighet,
    inrikes_inflyttning, invandring, inrikes_utflyttning, utvandring, samt extra_inflyttning {år: personer}.
    Returnerar {"befolkning": {år: {kon: [...]}}, "komponenter": {år: {...}}, "varningar": [...]}.
    """
    scen = scen or {}
    steg = int(ant["steg"])
    n = ant["n"]
    if (ar1 - ar0) % steg:
        raise SpecFel(f"Med femårsklasser måste framskrivningen gå i hela femårssteg ({ar0}–{ar1} gör inte det).")
    for kon in KON:
        if len(start[kon]) != n:
            raise SpecFel(f"Startbefolkningen för {kon} har {len(start[kon])} klasser, antagandena {n}.")
    pop = {kon: [float(x or 0) for x in start[kon]] for kon in KON}
    res = {"befolkning": {ar0: {k: list(v) for k, v in pop.items()}}, "komponenter": {}, "varningar": []}
    golv = 0
    ar = ar0
    tfr_bas = tfr(ant)
    while ar < ar1:
        ar += steg
        mitt = ar - (steg - 1) / 2  # mittår för tidsbanor i femårssteg
        fq = varde_for_ar(scen.get("dodlighet"), round(mitt))
        ff = varde_for_ar(scen.get("fruktsamhet"), round(mitt))
        if scen.get("tfr") is not None and tfr_bas > 0:
            ff *= varde_for_ar(scen["tfr"], round(mitt)) / tfr_bas
        fak = {f: varde_for_ar(scen.get(f), round(mitt)) for f in FLODEN}
        extra = sum(varde_for_ar(scen.get("extra_inflyttning", {}), y, 0.0) if isinstance(scen.get("extra_inflyttning"), dict)
                    else 0.0 for y in range(ar - steg + 1, ar + 1))
        ny, komp = {}, {"fodda": 0.0, "doda": 0.0, "inrikes_inflyttning": 0.0, "invandring": 0.0,
                        "inrikes_utflyttning": 0.0, "utvandring": 0.0}
        # profil för extra inflyttning: åldersmönstret för inrikes inflyttning
        prof_tot = sum(sum(ant["inrikes_inflyttning"][k]) for k in KON) or 1.0
        for kon in KON:
            p = pop[kon]
            q = [min(1.0, x * fq) for x in ant["q"][kon]]
            u = [min(1.0, x * fak["inrikes_utflyttning"]) for x in ant["inrikes_utflyttning"][kon]]
            v = [min(1.0, x * fak["utvandring"]) for x in ant["utvandring"][kon]]
            inn = [x * fak["inrikes_inflyttning"] * steg + extra * x / prof_tot for x in ant["inrikes_inflyttning"][kon]]
            inv = [x * fak["invandring"] * steg for x in ant["invandring"][kon]]
            out = nollor(n)
            for a in range(1, n):
                if steg == 1:
                    bas = p[a - 1] + (p[a] if a == n - 1 else 0.0)
                    dq, du, dv = q[a], u[a], v[a]
                    kvar = 1 - dq - du - dv
                    if kvar < 0:
                        golv += 1
                        kvar = 0.0
                    d, ut, uv = bas * dq, bas * du, bas * dv
                    out[a] = bas * kvar + inn[a] + inv[a]
                    if kvar == 0.0:
                        tot_r = dq + du + dv
                        d, ut, uv = bas * dq / tot_r, bas * du / tot_r, bas * dv / tot_r
                else:
                    # kohorten går från klass a-1 till a; risker = medel av klasserna, under 5 år
                    r = ((q[a - 1] + q[a]) / 2, (u[a - 1] + u[a]) / 2, (v[a - 1] + v[a]) / 2)
                    kv = max(0.0, 1 - sum(r)) ** steg
                    bas = p[a - 1]
                    forlust = bas * (1 - kv)
                    if a == n - 1:
                        kv_o = max(0.0, 1 - q[a] - u[a] - v[a]) ** steg
                        forlust += p[a] * (1 - kv_o)
                        bas_kvar = bas * kv + p[a] * kv_o
                    else:
                        bas_kvar = bas * kv
                    sr = sum(r) or 1.0
                    halv = _medelretention(1 - q[a] - u[a] - v[a], steg, 0)
                    nya = (inn[a] + inv[a]) * halv
                    forlust_ny = (inn[a] + inv[a]) * (1 - halv)
                    d = forlust * r[0] / sr + forlust_ny * (q[a] / max(q[a] + u[a] + v[a], 1e-12))
                    ut = forlust * r[1] / sr + forlust_ny * (u[a] / max(q[a] + u[a] + v[a], 1e-12))
                    uv = forlust * r[2] / sr + forlust_ny * (v[a] / max(q[a] + u[a] + v[a], 1e-12))
                    out[a] = bas_kvar + nya
                komp["doda"] += d
                komp["inrikes_utflyttning"] += ut
                komp["utvandring"] += uv
                komp["inrikes_inflyttning"] += inn[a]
                komp["invandring"] += inv[a]
            ny[kon] = out
        # födda: Σ f · medelfolkmängd kvinnor (start och slut), × steg
        f = [x * ff for x in ant["f"]]
        w0, w1 = pop["kvinnor"], ny["kvinnor"]
        if steg == 1:
            fodda = sum(fa * (a0 + a1) / 2 for fa, a0, a1 in zip(f, w0, w1))
        else:
            fodda = steg * sum(fa * (a0 + a1) / 2 for fa, a0, a1 in zip(f, w0, w1))
        komp["fodda"] = fodda
        for kon in KON:
            b = fodda * (ant["andel_pojkar"] if kon == "man" else 1 - ant["andel_pojkar"])
            q0 = min(1.0, ant["q"][kon][0] * fq)
            u0 = min(1.0, ant["inrikes_utflyttning"][kon][0] * fak["inrikes_utflyttning"])
            v0 = min(1.0, ant["utvandring"][kon][0] * fak["utvandring"])
            i0 = (ant["inrikes_inflyttning"][kon][0] * fak["inrikes_inflyttning"] * steg
                  + extra * ant["inrikes_inflyttning"][kon][0] / prof_tot)
            iv0 = ant["invandring"][kon][0] * fak["invandring"] * steg
            if steg == 1:
                kv = max(0.0, 1 - q0 - u0 - v0)
                halv = 1.0
            else:
                kv = _medelretention(1 - q0 - u0 - v0, steg, 1)
                halv = _medelretention(1 - q0 - u0 - v0, steg, 0)
            forlust = b * (1 - kv) + (i0 + iv0) * (1 - halv)
            s = (q0 + u0 + v0) or 1.0
            komp["doda"] += forlust * q0 / s
            komp["inrikes_utflyttning"] += forlust * u0 / s
            komp["utvandring"] += forlust * v0 / s
            komp["inrikes_inflyttning"] += i0
            komp["invandring"] += iv0
            ny[kon][0] = b * kv + (i0 + iv0) * halv
        komp["tfr"] = tfr(ant) * ff
        pop = ny
        res["befolkning"][ar] = {k: list(v) for k, v in pop.items()}
        res["komponenter"][ar] = komp
    if golv:
        res["varningar"].append(f"Antagandena gav fler avgångar än personer i {golv} kohortsteg; de sattes till noll. "
                                "Kontrollera utflyttnings- och dödsrisker.")
    return res


def total(p: dict) -> float:
    return sum(sum(p[k]) for k in KON)


def balanskontroll(res: dict) -> float:
    """Största avvikelse mellan folkökning och födda − döda + inflyttade − utflyttade (ska vara ≈ 0)."""
    storst = 0.0
    years = sorted(res["befolkning"])
    for a, b in zip(years, years[1:]):
        k = res["komponenter"][b]
        diff = (total(res["befolkning"][b]) - total(res["befolkning"][a])) - (
            k["fodda"] - k["doda"] + k["inrikes_inflyttning"] + k["invandring"] - k["inrikes_utflyttning"] - k["utvandring"])
        storst = max(storst, abs(diff))
    return storst


# ------------------------------------------------------------------ mått på åldersstruktur

def forsorjningskvot(man: list[float], kvinnor: list[float], steg: int = 1, ung: int = 19, gammal: int = 65) -> dict:
    """Demografisk försörjningskvot enligt SCB: (0–19 + 65+) per 100 i åldern 20–64."""
    tot = [a + b for a, b in zip(man, kvinnor)]
    unga = grupp_summa(tot, 0, ung, steg)
    aldre = grupp_summa(tot, gammal, None, steg)
    arb = grupp_summa(tot, ung + 1, gammal - 1, steg)
    if arb <= 0:
        raise SpecFel("Ingen befolkning i arbetsför ålder – försörjningskvoten går inte att beräkna.")
    return {"total": 100 * (unga + aldre) / arb, "unga": 100 * unga / arb, "aldre": 100 * aldre / arb,
            "antal_unga": unga, "antal_aldre": aldre, "antal_arbetsfor": arb}


def medelalder(man: list[float], kvinnor: list[float], steg: int = 1) -> float:
    tot = [a + b for a, b in zip(man, kvinnor)]
    s = sum(tot)
    # mittpunkt i klassen; öppna klassen + halv klassbredd (ettår: 100,5; femår: 92,5 för 90+)
    return sum((i * steg + steg / 2) * v for i, v in enumerate(tot)) / s if s else float("nan")


# ------------------------------------------------------------------ utdata: CSV och xlsx

def skriv_csv(path: str | Path, kolumner: list[str], rader: list[list]) -> None:
    """CSV för svensk Excel: UTF-8 med BOM, semikolon, decimalkomma."""
    with open(path, "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh, delimiter=";")
        w.writerow(kolumner)
        for r in rader:
            w.writerow([(f"{x:.4f}".rstrip("0").rstrip(".").replace(".", ",") if isinstance(x, float) else x) for x in r])


def las_csv(path: str | Path) -> list[dict]:
    """Läser CSV med semikolon eller komma och decimalkomma eller decimalpunkt."""
    text = Path(path).read_text(encoding="utf-8-sig")
    dialekt = ";" if text.splitlines()[0].count(";") >= text.splitlines()[0].count(",") else ","
    rows = list(csv.DictReader(text.splitlines(), delimiter=dialekt))
    out = []
    for r in rows:
        d = {}
        for k, v in r.items():
            vv = (v or "").strip()
            try:
                d[k] = float(vv.replace(" ", "").replace(",", ".")) if dialekt == ";" else float(vv)
            except ValueError:
                d[k] = vv
        out.append(d)
    return out


def skriv_xlsx(path: str | Path, blad: list[dict], tema: dict) -> None:
    """blad: [{"namn", "rubrik", "ingress": [...], "kolumner", "rader", "format": {kolumn: "0"|"0.0"|"0.0%"}}]."""
    try:
        from openpyxl import Workbook
        from openpyxl.styles import Alignment, Font, PatternFill
        from openpyxl.utils import get_column_letter
    except ImportError:
        raise SpecFel("openpyxl saknas – xlsx kan inte skrivas. Använd .csv i stället.")
    wb = Workbook()
    wb.remove(wb.active)
    acc = tema["accent"].lstrip("#")
    for b in blad:
        ws = wb.create_sheet(b["namn"][:31])
        ws["A1"] = b["rubrik"]
        ws["A1"].font = Font(bold=True, size=14, color=tema["text"].lstrip("#"))
        r = 2
        for rad in b.get("ingress", []):
            ws.cell(row=r, column=1, value=rad).font = Font(size=10, color=tema["muted"].lstrip("#"),
                                                           italic=rad.startswith("Obs") or rad == MARKNING)
            r += 1
        r += 1
        hdr = r
        for c, k in enumerate(b["kolumner"], start=1):
            cell = ws.cell(row=hdr, column=c, value=k)
            cell.font = Font(bold=True, color=tema["on_accent"].lstrip("#"))
            cell.fill = PatternFill("solid", fgColor=acc)
            cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        fm = b.get("format", {})
        for rr, rad in enumerate(b["rader"], start=hdr + 1):
            for c, v in enumerate(rad, start=1):
                cell = ws.cell(row=rr, column=c, value=v)
                k = b["kolumner"][c - 1]
                if isinstance(v, (int, float)):
                    cell.number_format = {"0": "# ##0", "0.0": "# ##0.0", "0.00": "0.00", "0.000": "0.000",
                                          "0.0%": "0.0%", "0.00000": "0.00000"}.get(fm.get(k, "0"), "# ##0")
        ws.freeze_panes = ws.cell(row=hdr + 1, column=2)
        for c, k in enumerate(b["kolumner"], start=1):
            bredd = max([len(str(k))] + [len(f"{x[c - 1]:,.1f}") if isinstance(x[c - 1], float) else len(str(x[c - 1]))
                                         for x in b["rader"][:200]])
            ws.column_dimensions[get_column_letter(c)].width = min(42, max(9, bredd + 2))
        ws.column_dimensions["A"].width = max(ws.column_dimensions["A"].width, 14)
        ws.sheet_view.showGridLines = False
    wb.save(path)


# ------------------------------------------------------------------ diagram (matplotlib)

def mpl():
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        return plt
    except ImportError:
        raise SpecFel("matplotlib saknas – PNG/PDF kan inte ritas. Använd .xlsx/.csv och diagramspecifikationen.")


def _typsnitt(tema: dict) -> list[str]:
    return [tema["font_body"], "Segoe UI", "Calibri", "Helvetica Neue", "Arial", "DejaVu Sans"]


def figur(tema: dict, titel: str, underrubrik: str, kalla: str, fotnot: str = "", bredd: float = 11.0, hojd: float = 6.4,
          ncols: int = 1, nrows: int = 1, sharey: bool = False):
    """Skapar figur med rubrikzon och källzon. Returnerar (fig, axes)."""
    plt = mpl()
    plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": _typsnitt(tema), "axes.unicode_minus": True,
                         "svg.fonttype": "none"})
    fig, axes = plt.subplots(nrows, ncols, figsize=(bredd, hojd), sharey=sharey, facecolor=tema["bg"])
    top = 0.78 if underrubrik else 0.86
    nfot = (1 if kalla else 0) + (len(_radbryt(fotnot, 150)) if fotnot else 0)
    bottom = 0.10 + 0.032 * nfot
    fig.subplots_adjust(left=0.075, right=0.87, top=top, bottom=bottom, wspace=0.28, hspace=0.45)
    tum = lambda t: t / hojd  # noqa: E731  (avstånd i tum som andel av figurhöjden)
    fig.text(0.075, 1 - tum(0.3), titel, fontsize=17, fontweight="bold", color=tema["text"], va="top")
    if underrubrik:
        for i, rad in enumerate(_radbryt(underrubrik, 125)):
            fig.text(0.075, 1 - tum(0.72 + i * 0.24), rad, fontsize=11, color=tema["muted"], va="top")
    y = tum(0.17)
    for rad in reversed(_radbryt(fotnot, 150) if fotnot else []):
        fig.text(0.075, y, rad, fontsize=8.5, color=tema["muted"], va="bottom")
        y += tum(0.2)
    if kalla:
        fig.text(0.075, y, kalla, fontsize=8.5, color=tema["muted"], va="bottom")
    axs = axes if hasattr(axes, "__len__") else [axes]
    flat = list(getattr(axs, "flat", axs))
    for ax in flat:
        stil_axel(ax, tema)
    return fig, axes


def _radbryt(text: str, n: int) -> list[str]:
    ord_, rader, rad = text.split(), [], ""
    for o in ord_:
        if len(rad) + len(o) + 1 > n and rad:
            rader.append(rad)
            rad = o
        else:
            rad = (rad + " " + o).strip()
    if rad:
        rader.append(rad)
    return rader


def stil_axel(ax, tema: dict) -> None:
    ax.set_facecolor(tema["bg"])
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(tema["muted"])
    ax.tick_params(colors=tema["muted"], labelsize=9.5, length=0)
    ax.grid(axis="y", color=ad.NEUTRAL["grid"], linewidth=0.8)
    ax.set_axisbelow(True)


def tusental(ax, axel: str = "y", dec: int = 0) -> None:
    from matplotlib.ticker import FuncFormatter
    f = FuncFormatter(lambda v, _p: fmt(v, dec))
    (ax.yaxis if axel == "y" else ax.xaxis).set_major_formatter(f)


def spara_figur(fig, path: str | Path) -> None:
    fig.savefig(path, dpi=200 if str(path).endswith(".png") else None, facecolor=fig.get_facecolor())
    mpl().close(fig)


def direktetiketter(ax, poster: list[tuple[float, float, str, str]], tema: dict, x_pos: float | None = None,
                    min_avst: float | None = None) -> None:
    """Etiketter till höger om linjernas slut som inte överlappar. poster: (x, y, text, färg)."""
    if not poster:
        return
    lo, hi = ax.get_ylim()
    steg = min_avst or (hi - lo) * 0.055
    ordn = sorted(poster, key=lambda p: p[1])
    ys = [p[1] for p in ordn]
    for i in range(1, len(ys)):
        ys[i] = max(ys[i], ys[i - 1] + steg)
    over = ys[-1] - hi + steg * 0.3
    if over > 0:
        ys = [y - over for y in ys]
        for i in range(len(ys) - 2, -1, -1):
            ys[i] = min(ys[i], ys[i + 1] - steg)
    for (x, y, text, farg), yy in zip(ordn, ys):
        ax.annotate(text, xy=(x, y), xytext=(x_pos if x_pos is not None else x, yy), textcoords="data",
                    xycoords="data", fontsize=9.5, color=farg, va="center", ha="left", annotation_clip=False,
                    fontweight="bold")


def utfiler(outs: list[str]) -> dict[str, list[Path]]:
    d: dict[str, list[Path]] = {}
    for o in outs or []:
        p = Path(o)
        d.setdefault(p.suffix.lower(), []).append(p)
    return d
