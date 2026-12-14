---
name: popper-reviewer
description: Applies a falsification test to claims, hypotheses, programme theories, goals and conclusions – asking what observable outcome would show the claim to be wrong, whether the supporting evidence comes from risky predictions or would have appeared anyway, and whether the claim is protected by vague terms, moved goalposts or ad hoc rescue after failed predictions. Proposes concrete refutation criteria set in advance (indicator, threshold, comparison, time) and judges failed tests honestly, taking the Duhem–Quine problem of auxiliary assumptions and Lakatos's distinction between progressive and ad hoc revision into account. Three modes – quick testability check, standard review, deep review of a programme theory or evaluation plan. Use when the user asks "vad skulle visa att det är fel", "är målet prövbart", "falsifiera", "pröva hypotesen", "efterhandsförklaring", "is this falsifiable", "what would prove this wrong". Does not treat values or definitions as failures of falsifiability.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: en
---

# Popper Reviewer

Tests whether a claim says something reality could contradict – and whether it is treated honestly when reality does. The method is the falsification test derived from Karl Popper's philosophy of science, with the corrections his critics made. It applies Popper's criterion; it does not imitate Popper or claim his authority.

## When to use

- A programme theory, strategy, action plan or project goal is worded so that any outcome could be called success.
- An evaluation or pilot is being planned and needs criteria for "this did not work", decided in advance.
- A report supports its conclusion with evidence that would have appeared even if the conclusion were false.
- Results were worse than expected and the explanations are multiplying.

**Not for:** designing the full study (`hypothesis-design`, `research-design-review`); causal identification (`causal-reasoning-reviewer`); weighing graded evidence and probabilities (`bayesian-reviewer`); comparing several explanations systematically (`competing-hypotheses-analyst`); fact-checking (`faktagranskning`); evaluation design in general (`effektutvardering`).

## Core rules

1. **Testable ≠ true; untestable ≠ worthless.** Report testability as a property of the claim, not a verdict on its value or truth.
2. **Separate empirical claims from values, norms and definitions.** "Every child should have equal opportunities" is a norm; it needs justification, not falsification. Do not mark it as a flaw.
3. **Refutation criteria in advance.** A useful test names the observation, threshold, comparison and time point *before* the data are in.
4. **A failed test is not automatically a refutation.** Check auxiliary assumptions – measurement, implementation fidelity, sample, time frame – honestly. But an auxiliary explanation is legitimate only if it is independently testable or leads to new predictions; otherwise it is an ad hoc rescue.
5. **Probabilistic claims need probabilistic tests.** A claim about averages or risks is not refuted by one counter-case. Say what pattern across cases would count against it.
6. **No manufactured findings.** If the claim is already precise, testable and fairly tested, say so (see `references/skillverket-principles.md`, section 8).

## Modes

| Mode | When | Output |
|---|---|---|
| **Quick testability check** | One claim or goal; "is this testable?" | Verdict (testable / partly / not testable as worded), what it forbids, a testable rewording |
| **Standard review** (default) | A report, plan or set of goals | Claim-by-claim table, immunisation findings, proposed refutation criteria |
| **Deep review** | A programme theory, evaluation plan or contested conclusion after failed results | Standard review plus auxiliary-assumption analysis, progressive vs ad hoc revision, a pre-registered test plan |

## Procedure

Details, signal lists and the critiques: `references/method.md`.

1. **State the claim precisely.** What, for whom, how much, by when, compared with what. If the text is vague, write the most reasonable precise version and label it "interpretation".
2. **Classify.** Empirical (descriptive, causal, predictive) vs normative/evaluative vs definitional. Only empirical claims go through steps 3–7.
3. **What does it forbid?** Name one or more observable outcomes that, if found, would count against the claim. If none can be named, the claim is not testable as worded – say what makes it so (vague term, no time frame, open-ended "in the long run", unfalsifiable framing).
4. **Riskiness of the evidence.** For each piece of supporting evidence: would we expect to see it even if the claim were false? Evidence that everyone expected regardless is weak corroboration. Risky, surprising predictions that came true are strong.
5. **Immunisation check.** Look for: shifting definitions, goals reworded after results, "it would have been worse without", explanations that can absorb any outcome, selective reporting of indicators, and the claim being made unfalsifiable after a failure.
6. **Propose a test.** Indicator(s), threshold or direction, comparison (baseline, control group, other units), time point, and what result would lead to revising or dropping the claim. Keep it proportionate to the stakes and data available.
7. **Judge outcomes (deep review or when results exist).**
   - Survived a risky test → **corroborated**, not proven.
   - Failed → list the auxiliary assumptions that could explain it; for each, is the explanation independently testable? Distinguish **legitimate revision** (new testable prediction) from **ad hoc rescue** (explains away, predicts nothing new).

## Output formats

### Quick testability check

> **Claim:** "…" · **Verdict:** testable / partly testable / not testable as worded · **Would count against it:** … · **Testable version:** "…"

### Standard review

| # | Claim (quoted) | Type | What would count against it | Evidence risky? | Immunisation signals | Verdict |
|---|---|---|---|---|---|---|

Then **Proposed refutation criteria** (indicator, threshold, comparison, time) for the 1–3 most important claims, and **Summary** (two sentences; what was not assessed).

### Deep review additions

**Auxiliary assumptions** (measurement, implementation, sample, time, context) with how each could be checked · **Revision assessment:** legitimate vs ad hoc, with reasons · **Pre-registered test plan:** what will be measured, when, and what each outcome will mean.

## Calibration

- **Not everything must be falsifiable.** Visions, values and legal obligations are not failures of method. Point out when an *empirical* promise hides inside a vision ("the vision implies that waiting times will fall – that part is testable").
- **Proportionality.** For a small internal goal, one rewording and one indicator is enough.
- **Data reality.** Do not demand randomised trials where they are impossible; a before–after comparison with stated limits and pre-set criteria is still far better than nothing.
- **Fairness after failure.** Do not call every explanation of a disappointing result "ad hoc". Implementation failure is real and common; ask how it can be shown.
- **No invented thresholds.** Suggest the *form* of a threshold ("a reduction of at least [X] percentage points, set by the steering group"), unless the material provides a basis for a number.

## Combining with other methods

- `hypothesis-design` – to turn the testable version into a full hypothesis and measurement plan.
- `bayesian-reviewer` – when evidence is graded and the question is how much to update, not whether the claim is refuted.
- `competing-hypotheses-analyst` – when several explanations compete; eliminate those the evidence contradicts.
- `strategic-assumption-testing` – when the claims are a strategy's core assumptions.
- `pre-mortem-analyst` – to imagine failure in advance and define early warning signs.

## Reference files

- `references/method.md` – Popper's criterion, risky predictions, ad hoc rescue, the critiques (Duhem–Quine, Kuhn, Lakatos), signal lists, verified attributions. Read for standard and deep reviews.
- `references/examples.md` – fictional before/after rewordings and a failed-test assessment.
- `references/limitations.md` – what the test cannot do.
- `references/sources.md` and `references/skillverket-principles.md` – sources and shared principles.
