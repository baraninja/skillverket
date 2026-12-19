# SPDX-License-Identifier: Apache-2.0
"""Omanalys av den breda körningen 2026-12-14–15 med testinfrastrukturen från 2026-12-19.

Läser råfilerna ur release testdata-2026-12-15 (kontrollera sha256 mot tests/comparative/arkiv.json) och
skriver tabellerna i docs/testresultat/2026-12-19-testinfrastruktur.md:

1. Skilleffekten på godkänt och på kvalitetsgodkänt (krav märkta origin: skill borträknade).
2. Andel uppfyllda kvalitetskrav och skillkrav per modell och villkor.
3. Per-skill-jämförelser: antal skills med p < 0,05 och med q < 0,05 (Benjamini–Hochberg), MDE.
4. Sifferkontroll som diagnostik, i alla fall med underlag och i fall där risken för tillfällig träff är låg.

  python tests/comparative/analyser/testinfra_2026_12_19.py <katalog med råfiler>

Inga modeller anropas. Märkningen av kravens ursprung läses från dagens tests/cases.yaml; den kan
tillämpas på körningen eftersom inga befintliga fall har ändrats sedan dess (se docs/testmetodik-jamforbarhet.md).
"""
from __future__ import annotations

import json
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from tooling.skillverket import core, evalmeta, evalstats, numcheck, evaluate as ev  # noqa: E402
from tooling.skillverket.modelcompare import merge  # noqa: E402

FILES = {
    "Opus": ["2026-12-14-230724-claude-cli-opus.json"],
    "Sonnet": ["2026-12-14-125013-claude-cli-sonnet.json", "2026-12-14-174544-claude-cli-sonnet.json"],
    "Haiku": ["2026-12-14-214456-claude-cli-haiku.json"],
    "Qwen4-35B-A3B": ["2026-12-14-171413-omlx-Qwen4-35B-A3B-oQ3e-mtp.json", "2026-12-15-022021-omlx-Qwen4-35B-A3B-oQ3e-mtp.json"],
    "Gemma4-26B": ["2026-12-14-151201-ollama-gemma4_26b.json", "2026-12-15-023525-ollama-gemma4_26b.json"],
}
LOW_CHANCE = 0.10


def pe(x: float) -> str:
    return f"{100 * x:+.1f}".replace(".", ",").replace("-", "−")


def ci(c) -> str:
    return f"{pe(c[0])} till {pe(c[1])}"


def main(runs: Path) -> str:
    by = {s.id: s for s in core.discover_skills()}
    cases: dict = {}

    def case(r):
        k = (r["skill"], r["case"])
        if k not in cases:
            cases[k] = next(c for c in evalmeta.skill_cases(by[r["skill"]]) if c["id"] == r["case"])
        return cases[k]

    eff = ["| Modell | Godkända utan | med | Skillnad (pe) | KI kluster | Kvalitetsgodkända utan | med | Skillnad (pe) | KI kluster | Andel av effekten kvar |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    adh = ["| Modell | Villkor | Kvalitetskrav uppfyllda | Skillkrav uppfyllda (53 fall) |", "|---|---|---|---|"]
    fdr = ["| Modell | Skills med p < 0,05 | Skills med q < 0,05 | MDE totalt (pe) | MDE per skill (pe) | Bredd KI Wald | Bredd KI kluster |", "|---|---|---|---|---|---|---|"]
    num = ["| Modell | Villkor | Ej spårade tal, alla fall med underlag | Svar med minst ett | Ej spårade tal, fall med låg träffrisk | Svar med minst ett |", "|---|---|---|---|---|---|"]
    chance: dict = {}
    for m, fs in FILES.items():
        d = merge([json.loads((runs / f).read_text(encoding="utf-8")) for f in fs])
        rows = [r for r in d["results"] if ev.is_valid(r) and r["condition"] in ("baseline", "skill") and r.get("repeat", 0) in (0, 1)]
        a = evalstats.paired(rows, "skill", "baseline")
        qrows = [{**r, "passed": evalstats.criteria_split(r, evalmeta.origins(case(r)))["quality_pass"]} for r in rows]
        q = evalstats.paired(qrows, "skill", "baseline")
        eff.append(f"| {m} | {100 * a['mean_b']:.0f} % | {100 * a['mean_a']:.0f} % | {pe(a['diff'])} | {ci(a['ci_cluster'])} | "
                   f"{100 * q['mean_b']:.0f} % | {100 * q['mean_a']:.0f} % | {pe(q['diff'])} | {ci(q['ci_cluster'])} | {100 * q['diff'] / a['diff']:.0f} % |")
        per = evalstats.comparisons(rows, [("skill", "baseline")], by_skill=True)
        fdr.append(f"| {m} | {sum(c['p_mcnemar'] < 0.05 for c in per)} av {len(per)} | {sum(c['q_bh'] < 0.05 for c in per)} av {len(per)} | "
                   f"{100 * a['mde']:.0f} | {100 * min(c['mde'] for c in per):.0f}–{100 * max(c['mde'] for c in per):.0f} | "
                   f"{100 * (a['ci_wald'][1] - a['ci_wald'][0]):.0f} | {100 * (a['ci_cluster'][1] - a['ci_cluster'][0]):.0f} |")
        for cond in ("baseline", "skill"):
            rs = [r for r in rows if r["condition"] == cond]
            sp = [evalstats.criteria_split(r, evalmeta.origins(case(r))) for r in rs]
            qr = [x["quality_rate"] for x in sp if x["quality_rate"] is not None]
            ar = [x["adherence_rate"] for x in sp if x["adherence_rate"] is not None]
            adh.append(f"| {m} | {cond} | {100 * sum(qr) / len(qr):.0f} % | {100 * sum(ar) / len(ar):.0f} % |")
            t_all, t_low = [0, 0, 0, 0], [0, 0, 0, 0]
            for r in rs:
                c = case(r)
                if not (c.get("context") or c.get("context_file")):
                    continue
                src = ev.user_prompt(by[r["skill"]], c)
                k = (r["skill"], r["case"])
                if k not in chance:
                    chance[k] = numcheck.chance_rate(src)
                res = numcheck.check(r["answer"], src)
                for t in ([t_all, t_low] if chance[k] <= LOW_CHANCE else [t_all]):
                    t[0] += 1
                    t[1] += len(res.checked)
                    t[2] += len(res.unsupported)
                    t[3] += bool(res.unsupported)
            num.append(f"| {m} | {cond} | {t_all[2]} av {t_all[1]} ({100 * t_all[2] / max(1, t_all[1]):.0f} %) | {t_all[3]} av {t_all[0]} | "
                       f"{t_low[2]} av {t_low[1]} ({100 * t_low[2] / max(1, t_low[1]):.0f} %) | {t_low[3]} av {t_low[0]} |")
    cr = sorted(chance.values())
    dec = lambda x: f"{x:.2f}".replace(".", ",")  # noqa: E731
    note = (f"Fall med underlag: {len(cr)}. Risk för tillfällig träff (numcheck.chance_rate): median {dec(statistics.median(cr))}, "
            f"{sum(x <= LOW_CHANCE for x in cr)} fall med högst {dec(LOW_CHANCE)}, {sum(x > 0.25 for x in cr)} fall över 0,25.")
    return "\n".join(["### Skilleffekt på godkänt och kvalitetsgodkänt", ""] + eff + ["", "### Kvalitetskrav och skillkrav", ""] + adh
                     + ["", "### Per skill med korrigering för multipla jämförelser", ""] + fdr
                     + ["", "### Sifferkontroll (diagnostik)", "", note, ""] + num + [""])


if __name__ == "__main__":
    print(main(Path(sys.argv[1]) if len(sys.argv) > 1 else Path("tests/comparative/runs")))
