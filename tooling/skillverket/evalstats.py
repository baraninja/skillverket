# SPDX-License-Identifier: Apache-2.0
"""Statistik för jämförande tester: effektstorlekar, konfidensintervall, minsta detekterbara effekt och
korrigering för multipla jämförelser.

Jämförelser görs alltid parvis på samma fall (samma skill, samma testfall). Med flera upprepningar
sammanfattas varje fall först som andelen godkända upprepningar. Fall inom samma skill kan vara
beroende av varandra, därför redovisas intervall från ett klusterbootstrap där skills dras med
återläggning; de tar hänsyn till beroendet, vilket Wald-intervallen i äldre rapporter inte gör.

- Skillnad i andel godkända (procentenheter) med 95 % KI: Wald för parade andelar (som tidigare
  rapporter, för jämförbarhet) och klusterbootstrap per skill (rekommenderat).
- Effektstorlek: Cohens h för två andelar och, för betyg, d_z (medelskillnad / standardavvikelse för skillnaderna).
- p-värden: exakt McNemar (en upprepning) och permutationstest med teckenbyte på skillnivå.
- Multipla jämförelser: Benjamini–Hochberg (q-värden, FDR) och Holm.
- Minsta detekterbara effekt (MDE): den skillnad som designen upptäcker med 80 % styrka på 5 %-nivån,
  givet antal fall och andelen diskordanta par.
"""
from __future__ import annotations

import math
import random
from statistics import NormalDist

Z = NormalDist().inv_cdf


def mcnemar_exact(b: int, c: int) -> float:
    n = b + c
    if n == 0:
        return 1.0
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n)


def cohens_h(p1: float, p2: float) -> float:
    return 2 * math.asin(math.sqrt(p1)) - 2 * math.asin(math.sqrt(p2))


def mde_paired(n: int, p_disc: float, alpha: float = 0.05, power: float = 0.8) -> float | None:
    """Minsta detekterbara skillnad i andel för parade binära utfall (McNemar, normalapproximation).

    p_disc är andelen diskordanta par (fall där bara det ena villkoret godkändes). Formeln
    d = (z_{1-α/2} + z_{power}) · sqrt(p_disc / n) gäller när skillnaden är liten i förhållande till p_disc."""
    if n <= 0 or p_disc <= 0:
        return None
    return min(1.0, (Z(1 - alpha / 2) + Z(power)) * math.sqrt(p_disc / n))


def n_for_effect(d: float, p_disc: float, alpha: float = 0.05, power: float = 0.8) -> int | None:
    """Antal fall som behövs för att upptäcka skillnaden d med given styrka."""
    if d <= 0 or p_disc <= 0:
        return None
    return math.ceil(((Z(1 - alpha / 2) + Z(power)) ** 2) * p_disc / d ** 2)


def bh(pvals: list[float]) -> list[float]:
    """Benjamini–Hochberg-justerade p-värden (q-värden)."""
    m = len(pvals)
    order = sorted(range(m), key=lambda i: pvals[i])
    q = [0.0] * m
    prev = 1.0
    for rank, i in reversed(list(enumerate(order, 1))):
        prev = min(prev, pvals[i] * m / rank)
        q[i] = min(1.0, prev)
    return q


def holm(pvals: list[float]) -> list[float]:
    m = len(pvals)
    order = sorted(range(m), key=lambda i: pvals[i])
    adj = [0.0] * m
    run = 0.0
    for k, i in enumerate(order):
        run = max(run, min(1.0, (m - k) * pvals[i]))
        adj[i] = run
    return adj


def _per_case(rows: list[dict], value) -> dict[tuple, float]:
    """Medelvärde per (skill, fall) över upprepningar."""
    acc: dict[tuple, list[float]] = {}
    for r in rows:
        v = value(r)
        if v is None:
            continue
        acc.setdefault((r["skill"], r["case"]), []).append(float(v))
    return {k: sum(v) / len(v) for k, v in acc.items()}


def paired(rows: list[dict], cond_a: str, cond_b: str, value=lambda r: r["passed"], *, n_boot: int = 4000,
           n_perm: int = 10000, seed: int = 42) -> dict | None:
    """Parvis jämförelse av villkor A och B på de fall som finns i båda. ``value`` ger fallets utfall (0/1 eller betyg)."""
    a = _per_case([r for r in rows if r["condition"] == cond_a], value)
    b = _per_case([r for r in rows if r["condition"] == cond_b], value)
    keys = sorted(set(a) & set(b))
    n = len(keys)
    if n == 0:
        return None
    diffs = [a[k] - b[k] for k in keys]
    mean_a, mean_b = sum(a[k] for k in keys) / n, sum(b[k] for k in keys) / n
    d = mean_a - mean_b
    binary = all(a[k] in (0.0, 1.0) and b[k] in (0.0, 1.0) for k in keys)
    out = {"n": n, "a": cond_a, "b": cond_b, "mean_a": mean_a, "mean_b": mean_b, "diff": d, "binary": binary,
           "skills": len({k[0] for k in keys})}
    # Wald för parade skillnader (samma formel som äldre rapporter)
    sd = math.sqrt(sum((x - d) ** 2 for x in diffs) / (n - 1)) if n > 1 else 0.0
    se = sd / math.sqrt(n) if n > 1 else 0.0
    out["ci_wald"] = (d - 1.96 * se, d + 1.96 * se)
    out["d_z"] = d / sd if sd else None
    # Klusterbootstrap per skill
    by_skill: dict[str, list[float]] = {}
    for k, x in zip(keys, diffs):
        by_skill.setdefault(k[0], []).append(x)
    clusters = list(by_skill.values())
    rng = random.Random(seed)
    boots = []
    for _ in range(n_boot):
        pick = [clusters[rng.randrange(len(clusters))] for _ in clusters]
        tot = sum(len(c) for c in pick)
        boots.append(sum(sum(c) for c in pick) / tot)
    boots.sort()
    out["ci_cluster"] = (boots[int(0.025 * n_boot)], boots[int(0.975 * n_boot) - 1]) if len(clusters) > 1 else (None, None)
    # Permutationstest: teckenbyte per skill (bevarar beroendet inom skill)
    sums = [sum(c) for c in clusters]
    obs = abs(sum(sums))
    hits = 0
    for _ in range(n_perm):
        s = sum(x if rng.random() < 0.5 else -x for x in sums)
        hits += abs(s) >= obs - 1e-12
    out["p_perm_cluster"] = (hits + 1) / (n_perm + 1)
    if binary:
        only_a = sum(1 for k in keys if a[k] == 1 and b[k] == 0)
        only_b = sum(1 for k in keys if b[k] == 1 and a[k] == 0)
        out.update({"only_a": only_a, "only_b": only_b, "p_mcnemar": mcnemar_exact(only_a, only_b),
                    "cohens_h": cohens_h(mean_a, mean_b), "p_disc": (only_a + only_b) / n})
    else:
        out["p_disc"] = sum(1 for x in diffs if x) / n
    out["mde"] = mde_paired(n, out["p_disc"] if out["p_disc"] else 0.3)
    out["mde_assumed_disc"] = not out["p_disc"]
    return out


def comparisons(rows: list[dict], pairs: list[tuple[str, str]], *, by_skill: bool = False, value=lambda r: r["passed"]) -> list[dict]:
    """Flera parvisa jämförelser med BH- och Holm-justering över hela familjen."""
    res = []
    for a, b in pairs:
        if by_skill:
            for sk in sorted({r["skill"] for r in rows}):
                c = paired([r for r in rows if r["skill"] == sk], a, b, value)
                if c:
                    res.append({**c, "skill": sk})
        else:
            c = paired(rows, a, b, value)
            if c:
                res.append(c)
    p = [c.get("p_mcnemar", c["p_perm_cluster"]) if by_skill else c["p_perm_cluster"] for c in res]
    for c, q, h in zip(res, bh(p), holm(p)):
        c["q_bh"], c["p_holm"] = q, h
    return res


# ---------------------------------------------------------------- metodföljsamhet och kvalitet

def criteria_split(row: dict, origins: dict) -> dict:
    """Andel uppfyllda krav uppdelat på ursprung, och om fallet klaras på kvalitetskraven ensamma.

    ``origins`` kommer från evalmeta.origins(case). Krav märkta "skill" mäter metodföljsamhet; övriga
    (task, general och omärkta) mäter kvalitet. Kvalitetsgodkänt: alla kontroller utom skill-kontroller
    passerar, minst 80 % av kvalitetskraven uppfyllda, och inga förbjudna beteenden utanför skill-kraven."""
    v = row.get("verdict") or {}
    exp = {e.get("i"): bool(e.get("ok")) for e in v.get("expect", []) if isinstance(e, dict)}
    mn = {m.get("i"): bool(m.get("violated")) for m in v.get("must_not", []) if isinstance(m, dict)}
    eo, mo, co = origins.get("expect", []), origins.get("must_not", []), origins.get("checks", [])
    q_idx = [i for i, o in enumerate(eo) if o != "skill"]
    s_idx = [i for i, o in enumerate(eo) if o == "skill"]
    q_ok = [exp.get(i, False) for i in q_idx]
    s_ok = [exp.get(i, False) for i in s_idx]
    checks = row.get("checks") or []
    q_checks = all(c.get("ok") for i, c in enumerate(checks) if (co[i] if i < len(co) else None) != "skill")
    q_mn = not any(mn.get(i) for i, o in enumerate(mo) if o != "skill")
    quality_pass = q_checks and q_mn and (not q_ok or sum(q_ok) / len(q_ok) >= 0.8)
    return {"quality_rate": sum(q_ok) / len(q_ok) if q_ok else None, "adherence_rate": sum(s_ok) / len(s_ok) if s_ok else None,
            "n_quality": len(q_ok), "n_skill": len(s_ok), "quality_pass": quality_pass}


# ---------------------------------------------------------------- rapport

def _pe(x: float | None, d: int = 1) -> str:
    return "–" if x is None else f"{100 * x:+.{d}f}".replace(".", ",").replace("+-", "−").replace("-", "−")


def _p(x: float | None) -> str:
    if x is None:
        return "–"
    return "< 0,001" if x < 0.001 else f"{x:.3f}".replace(".", ",")


def _ci(ci) -> str:
    if not ci or ci[0] is None:
        return "–"
    return f"{_pe(ci[0])} till {_pe(ci[1])}"


def token_table(rows: list[dict]) -> list[str]:
    conds = sorted({r["condition"] for r in rows})
    L = ["| Villkor | n | Inläsning (medel) | Generering (medel) | Totalt per godkänt fall |", "|---|---|---|---|---|"]
    for c in conds:
        rs = [r for r in rows if r["condition"] == c]
        tin = [((r.get("usage") or {}).get("input_tokens") or 0) for r in rs]
        tout = [((r.get("usage") or {}).get("output_tokens") or 0) for r in rs]
        passed = sum(bool(r["passed"]) for r in rs)
        per = f"{(sum(tin) + sum(tout)) / passed:,.0f}".replace(",", " ") if passed else "–"
        L.append(f"| {c} | {len(rs)} | {sum(tin) / len(rs):,.0f} | {sum(tout) / len(rs):,.0f} | {per} |".replace(",", " "))
    return L


def report_section(rows: list[dict], reference: str = "baseline", *, by_skill: bool = True, origins_of=None, title_level: str = "##") -> list[str]:
    """Markdown med parvisa jämförelser mot ``reference``, per skill med FDR, MDE och tokenåtgång."""
    from .evaluate import is_valid
    rows = [r for r in rows if is_valid(r)]
    conds = sorted({r["condition"] for r in rows})
    if reference not in conds or len(conds) < 2:
        return []
    pairs = [(c, reference) for c in conds if c != reference]
    if "skill" in conds:
        pairs += [("skill", c) for c in ("generic-long", "skill-mismatch", "generic") if c in conds]
    pairs = list(dict.fromkeys(pairs))
    L = [f"{title_level} Statistisk analys", "",
         "Parvisa jämförelser på samma fall. KI = 95 % konfidensintervall; *kluster* drar skills med återläggning och tar hänsyn till "
         "att fall inom samma skill kan vara beroende. p (perm) är ett permutationstest med teckenbyte per skill; q är Benjamini–Hochberg-justerat "
         "över alla jämförelser i tabellen. MDE är den minsta skillnad som designen upptäcker med 80 % styrka på 5 %-nivån.", "",
         "| A | B | n | Skills | A | B | A − B (pe) | KI kluster | KI Wald | Cohens h | p (McNemar) | p (perm) | q (BH) | MDE (pe) |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for c in comparisons(rows, pairs):
        L.append(f"| {c['a']} | {c['b']} | {c['n']} | {c['skills']} | {100 * c['mean_a']:.0f} % | {100 * c['mean_b']:.0f} % | {_pe(c['diff'])} | "
                 f"{_ci(c['ci_cluster'])} | {_ci(c['ci_wald'])} | {'–' if c.get('cohens_h') is None else f'{c['cohens_h']:.2f}'.replace('.', ',')} | "
                 f"{_p(c.get('p_mcnemar'))} | {_p(c['p_perm_cluster'])} | {_p(c['q_bh'])} | {_pe(c['mde'], 0).lstrip('+')} |")
    if origins_of:
        L += ["", f"{title_level}# Metodföljsamhet och kvalitet", "",
              "Krav märkta `origin: skill` står bara i skillen och mäter metodföljsamhet. Övriga krav mäter kvaliteten i resultatet. "
              "*Kvalitetsgodkänt* tillämpar godkäntregeln på kvalitetskraven ensamma.", "",
              "| Villkor | n | Godkända | Kvalitetsgodkända | Kvalitetskrav uppfyllda | Skillkrav uppfyllda | Fall med skillkrav |", "|---|---|---|---|---|---|---|"]
        for cnd in conds:
            rs = [r for r in rows if r["condition"] == cnd]
            sp = [criteria_split(r, origins_of(r)) for r in rs]
            qr = [x["quality_rate"] for x in sp if x["quality_rate"] is not None]
            ar = [x["adherence_rate"] for x in sp if x["adherence_rate"] is not None]
            L.append(f"| {cnd} | {len(rs)} | {100 * sum(bool(r['passed']) for r in rs) / len(rs):.0f} % | {100 * sum(x['quality_pass'] for x in sp) / len(sp):.0f} % | "
                     f"{100 * (sum(qr) / len(qr) if qr else 0):.0f} % | {f'{100 * sum(ar) / len(ar):.0f} %' if ar else '–'} | {sum(1 for x in sp if x['n_skill'])} |")
        qrows = [{**r, "passed": criteria_split(r, origins_of(r))["quality_pass"]} for r in rows]
        L += ["", "Parvisa jämförelser på kvalitetsgodkänt:", "",
              "| A | B | n | A | B | A − B (pe) | KI kluster | p (McNemar) | q (BH) |", "|---|---|---|---|---|---|---|---|---|"]
        for c in comparisons(qrows, pairs):
            L.append(f"| {c['a']} | {c['b']} | {c['n']} | {100 * c['mean_a']:.0f} % | {100 * c['mean_b']:.0f} % | {_pe(c['diff'])} | {_ci(c['ci_cluster'])} | "
                     f"{_p(c.get('p_mcnemar'))} | {_p(c['q_bh'])} |")
    if by_skill:
        main_pair = ("skill", reference) if "skill" in conds else pairs[0]
        per = comparisons(rows, [main_pair], by_skill=True)
        L += ["", f"{title_level}# Per skill: {main_pair[0]} mot {main_pair[1]}", "",
              "q är justerat över alla skills (FDR). Med omkring 14 fall per skill upptäcks bara stora skillnader; se MDE.", "",
              "| Skill | n | A | B | A − B (pe) | p (McNemar) | q (BH) | MDE (pe) |", "|---|---|---|---|---|---|---|---|"]
        for c in per:
            L.append(f"| {c['skill']} | {c['n']} | {100 * c['mean_a']:.0f} % | {100 * c['mean_b']:.0f} % | {_pe(c['diff'])} | {_p(c.get('p_mcnemar'))} | {_p(c['q_bh'])} | "
                     f"{_pe(c['mde'], 0).lstrip('+')} |")
    L += ["", f"{title_level}# Tokenåtgång per villkor", ""] + token_table(rows) + [""]
    return L


def main(argv: list[str]) -> int:
    """python -m tooling.skillverket eval-stats <råfil> [...] [--reference baseline] [--report fil.md]

    Flera råfiler slås ihop (samma modell och bedömare; senare fil vinner vid dubbletter)."""
    import argparse
    import json
    from pathlib import Path
    from . import core, evalmeta
    from .modelcompare import merge
    p = argparse.ArgumentParser(prog="skillverket eval-stats")
    p.add_argument("raw", nargs="+")
    p.add_argument("--reference", default="baseline")
    p.add_argument("--report")
    p.add_argument("--no-origins", action="store_true", help="hoppa över uppdelningen metodföljsamhet/kvalitet")
    a = p.parse_args(argv)
    d = merge([json.loads(Path(f).read_text(encoding="utf-8")) for f in a.raw])
    origins_of = None
    if not a.no_origins:
        by = {s.id: s for s in core.discover_skills()}
        cache: dict = {}

        def origins_of(r):
            k = (r["skill"], r["case"])
            if k not in cache:
                s = by.get(r["skill"])
                c = next((x for x in evalmeta.load_cases(s, "alla") if x["id"] == r["case"]), None) if s else None
                cache[k] = evalmeta.origins(c) if c else {}
            return cache[k]
    L = [f"# Statistisk analys: {d.get('provider')}:{d.get('model')} (bedömare {d.get('judge')})", ""]
    L += report_section(d["results"], a.reference, origins_of=origins_of)
    text = "\n".join(L)
    if a.report:
        Path(a.report).parent.mkdir(parents=True, exist_ok=True)
        Path(a.report).write_text(text, encoding="utf-8")
    print(text)
    return 0
