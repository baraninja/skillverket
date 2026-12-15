# SPDX-License-Identifier: Apache-2.0
"""Fördjupade analyser av den breda körningen 2026-12-14–15 (fem modeller, 262 fall per villkor).

Läser råfilerna (release testdata-2026-12-15) och skriver markdowntabellerna i avsnittet
"Fördjupade analyser" i docs/testresultat/2026-12-15-bred-korning-fem-modeller.md.

  python tests/comparative/analyser/fordjupning_2026_12_15.py [katalog med råfiler]

Parvisa skillnader: andel godkända A minus B på samma fall, med Wald-intervall för parade andelar
och exakt McNemar-test (tvåsidigt). Intervallen är ungefärliga och tar inte hänsyn till att fall
inom samma skill kan vara beroende.
"""
from __future__ import annotations

import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from tooling.skillverket.modelcompare import load, merge  # noqa: E402

FILES = {
    "Opus": ["2026-12-14-230724-claude-cli-opus.json"],
    "Sonnet": ["2026-12-14-125013-claude-cli-sonnet.json", "2026-12-14-174544-claude-cli-sonnet.json"],
    "Haiku": ["2026-12-14-214456-claude-cli-haiku.json"],
    "Qwen4-35B-A3B": ["2026-12-14-171413-omlx-Qwen4-35B-A3B-oQ3e-mtp.json", "2026-12-15-022021-omlx-Qwen4-35B-A3B-oQ3e-mtp.json"],
    "Gemma4-26B": ["2026-12-14-151201-ollama-gemma4_26b.json", "2026-12-15-023525-ollama-gemma4_26b.json"],
}
HELD_OUT = re.compile(r"-x\d+$")


def mcnemar(b: int, c: int) -> float:
    n = b + c
    if n == 0:
        return 1.0
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n)


def p_fmt(p: float) -> str:
    return "< 0,001" if p < 0.001 else f"{p:.3f}".replace(".", ",")


def num(x: float, d: int = 1) -> str:
    return f"{x:.{d}f}".replace(".", ",")


def main(runs: Path) -> str:
    data = {}
    for m, fs in FILES.items():
        d = merge([load(str(runs / f)) for f in fs])
        data[m] = {(r["skill"], r["case"], r["condition"]): r for r in d["results"] if r.get("repeat", 1) in (0, 1)}
    keys = sorted({(s, c) for (s, c, _) in data["Opus"]})
    if any({(s, c) for (s, c, _) in v} != set(keys) for v in data.values()):
        raise SystemExit("modellerna har inte samma fall")
    ok = lambda m, s, c, k: bool(data[m][(s, c, k)]["passed"])  # noqa: E731

    def paired(a, b, sub=lambda x: True):
        ks = [x for x in keys if sub(x)]
        n = len(ks)
        only_a = sum(ok(*a[:1], s, c, a[1]) and not ok(b[0], s, c, b[1]) for s, c in ks)
        only_b = sum(ok(b[0], s, c, b[1]) and not ok(a[0], s, c, a[1]) for s, c in ks)
        na = sum(ok(a[0], s, c, a[1]) for s, c in ks)
        nb = sum(ok(b[0], s, c, b[1]) for s, c in ks)
        d = (only_a - only_b) / n
        se = math.sqrt(only_a + only_b - (only_a - only_b) ** 2 / n) / n
        return n, na, nb, only_a, only_b, 100 * d, 100 * 1.96 * se, 100 * 1.645 * se, mcnemar(only_a, only_b)

    L = ["### Parvisa skillnader med konfidensintervall", "",
         "| A | B | A godkända | B godkända | Bara A | Bara B | A − B (pe) | 95 % KI | 90 % KI | p (McNemar) |", "|---|---|---|---|---|---|---|---|---|---|"]
    lab = {"baseline": "utan skill", "skill": "med skill"}
    for a, b in [(("Haiku", "skill"), ("Opus", "baseline")), (("Haiku", "skill"), ("Sonnet", "baseline")),
                 (("Qwen4-35B-A3B", "skill"), ("Sonnet", "baseline")), (("Qwen4-35B-A3B", "skill"), ("Opus", "baseline")),
                 (("Gemma4-26B", "skill"), ("Sonnet", "baseline")), (("Opus", "baseline"), ("Sonnet", "baseline")),
                 (("Opus", "skill"), ("Sonnet", "skill")), (("Sonnet", "skill"), ("Haiku", "skill")),
                 (("Qwen4-35B-A3B", "skill"), ("Gemma4-26B", "skill"))]:
        n, na, nb, oa, ob, d, h95, h90, p = paired(a, b)
        L.append(f"| {a[0]} {lab[a[1]]} | {b[0]} {lab[b[1]]} | {na}/{n} | {nb}/{n} | {oa} | {ob} | {num(d)} | "
                 f"{num(d - h95)} till {num(d + h95)} | {num(d - h90)} till {num(d + h90)} | {p_fmt(p)} |")

    L += ["", "### Omvandling och försämring per modell", "",
          "Omvandling: andel av de fall som underkändes utan skill och godkändes med skill. Försämring: andel av de fall som godkändes utan skill och underkändes med skill.", "",
          "| Modell | Underkända utan skill | Blev godkända | Omvandling | Godkända utan skill | Blev underkända | Försämring |", "|---|---|---|---|---|---|---|"]
    for m in data:
        bf = [x for x in keys if not ok(m, *x, "baseline")]
        bp = [x for x in keys if ok(m, *x, "baseline")]
        f2p = sum(ok(m, *x, "skill") for x in bf)
        p2f = sum(not ok(m, *x, "skill") for x in bp)
        L.append(f"| {m} | {len(bf)} | {f2p} | {round(100 * f2p / len(bf))} % | {len(bp)} | {p2f} | {round(100 * p2f / len(bp))} % |")

    L += ["", "### Effekt av skill på befintliga och osedda fall", "",
          "| Modell | Fall | Utan skill | Med skill | Skillnad (pe) | 95 % KI | p (McNemar) |", "|---|---|---|---|---|---|---|"]
    for m in data:
        for g, sub in (("befintliga", lambda x: not HELD_OUT.search(x[1])), ("osedda", lambda x: bool(HELD_OUT.search(x[1])))):
            n, na, nb, oa, ob, d, h95, _, p = paired((m, "skill"), (m, "baseline"), sub)
            L.append(f"| {m} | {g} | {nb}/{n} | {na}/{n} | {num(d)} | {num(d - h95)} till {num(d + h95)} | {p_fmt(p)} |")

    L += ["", "### Tokenåtgång: genererat och totalt", "",
          "Totalt = inmatade tokens (instruktioner, skill och fråga, inklusive cachade tokens) plus genererade tokens. Inmatade tokens är inte jämförbara mellan leverantörer: `claude -p` lägger till egna instruktioner.", "",
          "| Modell | Villkor | Inmatade per svar | Genererade per svar | Ord per svar | Genererade per godkänt | Totalt per godkänt | Sekunder per godkänt | Kostnad per godkänt (USD) |", "|---|---|---|---|---|---|---|---|---|"]
    for m in data:
        for k in ("baseline", "skill"):
            rows = [data[m][(s, c, k)] for s, c in keys]
            u = [r.get("usage") or {} for r in rows]
            tin = sum(x.get("input_tokens") or 0 for x in u)
            tout = sum(x.get("output_tokens") or 0 for x in u)
            sec = sum(x.get("seconds") or 0 for x in u)
            cost = sum(x.get("cost_usd") or 0 for x in u)
            npass = sum(bool(r["passed"]) for r in rows)
            words = sum(r.get("words", 0) for r in rows) / len(rows)
            L.append(f"| {m} | {lab[k]} | {round(tin / len(rows))} | {round(tout / len(rows))} | {round(words)} | {round(tout / npass)} | "
                     f"{round((tin + tout) / npass)} | {num(sec / npass)} | {num(cost / npass, 4) if cost else '–'} |")

    skills = sorted({s for s, _ in keys})
    rate = lambda m, sk, k: sum(ok(m, s, c, k) for s, c in keys if s == sk) / sum(1 for s, _ in keys if s == sk)  # noqa: E731
    beat = sum(rate("Haiku", sk, "skill") > rate("Opus", sk, "baseline") for sk in skills)
    q_up = sum(rate("Qwen4-35B-A3B", sk, "skill") > rate("Sonnet", sk, "baseline") for sk in skills)
    q_dn = sum(rate("Qwen4-35B-A3B", sk, "skill") < rate("Sonnet", sk, "baseline") for sk in skills)
    solved = [sum(ok(m, s, c, "skill") for m in data) for s, c in keys]
    none_base = sum(not any(ok(m, s, c, "baseline") for m in data) for s, c in keys)
    L += ["", "### Per skill och per fall", "",
          f"- Haiku med skill hade högre andel godkända än Opus utan skill i {beat} av {len(skills)} skills.",
          f"- Qwen4 med skill hade högre andel än Sonnet utan skill i {q_up} skills och lägre i {q_dn}.",
          f"- {none_base} av {len(keys)} fall klarades inte av någon modell utan skill.",
          f"- Med skill klarades {solved.count(len(data))} fall av alla fem modellerna och {solved.count(0)} av ingen."]

    # Skillens längd mätt som extra inmatade tokens för Sonnet (med minus utan skill, medel per skill) mot effekten per skill.
    extra = {sk: sum((data["Sonnet"][(s, c, "skill")]["usage"]["input_tokens"] - data["Sonnet"][(s, c, "baseline")]["usage"]["input_tokens"])
                     for s, c in keys if s == sk) / sum(1 for s, _ in keys if s == sk) for sk in skills}

    def corr(x, y):
        mx, my = sum(x) / len(x), sum(y) / len(y)
        return sum((a - mx) * (b - my) for a, b in zip(x, y)) / math.sqrt(sum((a - mx) ** 2 for a in x) * sum((b - my) ** 2 for b in y))
    L += ["", "### Skillens längd och effekten", "",
          f"Extra inmatade tokens med skill (Sonnet, medel per skill): {round(min(extra.values()))}–{round(max(extra.values()))}. "
          "Korrelation (Pearson, 18 skills) mellan extra tokens och skillens effekt i procentenheter:", "",
          "| Modell | r |", "|---|---|"]
    for m in data:
        gain = [rate(m, sk, "skill") - rate(m, sk, "baseline") for sk in skills]
        L.append(f"| {m} | {num(corr([extra[sk] for sk in skills], gain), 2)} |")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    runs = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "tests" / "comparative" / "runs"
    print(main(runs))
