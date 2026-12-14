---
name: bayesian-reviewer
description: Applies Bayesian updating to judge how much evidence should change an assessment – starting from the base rate of a relevant reference class, estimating how much more common the evidence is if the hypothesis is true than if it is false (likelihood ratio), and combining them in natural frequencies ("out of 1,000…") that non-specialists can follow. Catches base-rate neglect, confusing test accuracy with the chance a flag is right, double-counting dependent evidence and false precision; when data are missing it works in ranges and orders of magnitude, labelled as estimates, with a sensitivity check. Three modes – quick base-rate check, standard update, deep review of a model or argument. Use when the user asks "hur troligt är det", "basnivå", "hur många av de flaggade är fel", "uppdatera bedömningen", "base rate", "false positives", "how much should this change my estimate", or reviews a screening, risk model or forecast. Not for decisions about individuals on probabilities alone.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: en
---

# Bayesian Reviewer

Works out how much a piece of evidence should move an assessment, and shows the reasoning so others can check it. The method is Bayesian updating – base rate, likelihood ratio, posterior – presented in natural frequencies. It is a formal method: correct given its inputs, so the work lies in choosing and stating those inputs honestly.

## When to use

- A test, check, indicator, AI model or tip-off flags a case: how likely is the flag to be right?
- A rare event (fraud, serious illness, system failure, a security incident) is being inferred from a sign that also occurs in ordinary cases.
- An estimate or forecast needs revising in the light of new information.
- Probabilities need explaining to decision-makers or the public.
- A report's reasoning about likelihood needs checking for base-rate neglect.

**Not for:** full statistical modelling or significance testing (`statistisk-analys`); causal effects (`causal-reasoning-reviewer`); comparing many hypotheses against many items of evidence (`competing-hypotheses-analyst`); wording certainty in a text (`epistemic-reviewer`); forecasting from a reference class in depth (`outside-view-analyst`); risk assessment as a process (`riskanalys`, `ai-riskbedomning`).

## Core rules

1. **Always state the base rate** – with its source, or as a labelled assumption with a range. Never let it disappear.
2. **Natural frequencies first.** Present the calculation as counts out of an imagined group (100, 1,000, 10,000). Give the formula only if the user wants it.
3. **No false precision.** Round to what the inputs support. With rough inputs, give a range or an order of magnitude ("roughly 1 in 5 to 1 in 10"), not "16.3 %".
4. **Label every estimate.** Write "assumption:" for any value not in the material, and say what it is based on.
5. **Check sensitivity.** Show how the answer changes with plausible lower and higher inputs. If the conclusion flips, say so – that is the finding.
6. **Group probabilities are not verdicts on individuals.** A flag with a low positive predictive value is a reason to check, never a basis on its own for decisions about a person.
7. **No manufactured findings.** If the material already handles base rates correctly, say so (see `references/skillverket-principles.md`, section 8).

## Modes

| Mode | When | Output |
|---|---|---|
| **Quick base-rate check** | One test or claim; "how likely is it really?" | Frequency tree in 3–5 lines and a one-sentence answer with range |
| **Standard update** (default) | An assessment with one or a few new pieces of evidence | Prior, likelihoods, frequency table, posterior range, sensitivity, what would move it most |
| **Deep review** | A risk model, screening programme, forecast or report built on probabilistic reasoning | Standard update for each key inference, dependence check, reference-class discussion, communication advice |

## Procedure

Details, worked frequency trees, the odds form and signal lists: `references/method.md`.

1. **Define.** Hypothesis H (what we want to know) and evidence E (what was observed). Make both concrete: "this application is erroneous" / "the model flagged it".
2. **Base rate (prior).** How common is H in the relevant reference class *before* E? Use data from the material or a stated source; otherwise give a labelled range. Ask whether the reference class fits the case (same population, period, selection).
3. **Likelihoods.** How often does E occur when H is true (sensitivity, hit rate) and when H is false (false-positive rate)? Their ratio is the **likelihood ratio** – how strongly E discriminates. A ratio near 1 means E says little, however typical it looks.
4. **Combine in frequencies.** Take 1,000 (or a convenient number): how many have H; of those, how many show E; of those without H, how many show E; then *of all who show E, how many have H*.
5. **Sensitivity.** Recompute with low and high plausible values for the base rate and the likelihoods. Report the range.
6. **Dependence and double counting.** With several pieces of evidence, check whether they share a source or cause. If so, do not multiply them as independent – treat them as one, or discount.
7. **No-data situations.** Use order-of-magnitude reasoning: bracket the base rate (is it nearer 1 in 10, 1 in 100 or 1 in 1,000?), break the question into estimable parts, and show how the conclusion depends on the bracket.
8. **Report.** The answer with honest precision, the key assumptions, the sensitivity, and which new evidence would move the assessment most (the most diagnostic next step).

## Output formats

### Quick base-rate check

> Out of 1,000 [cases]: [n] have [H]; the [test] catches [a] of them. Of the [1,000 − n] without [H], it also flags [b]. So of [a + b] flagged, [a] have [H] – **about [x] in [y]**. *Assumptions:* … *If the base rate were [low/high], it would be about …*

### Standard update

| | Has H | Does not have H | Total |
|---|---|---|---|
| Shows E | a | b | a + b |
| Does not show E | c | d | c + d |
| Total | n | 1,000 − n | 1,000 |

Then **Answer** (range), **Assumptions** (labelled), **Sensitivity** (low/high), **What would move it most**, **What this does not tell you** (for example individual cases, causes).

### Deep review

Per key inference as above, plus: reference-class assessment, dependence check, whether the report confuses P(E|H) with P(H|E), and advice on communicating the result (natural frequencies, icon arrays, avoiding relative-risk-only statements).

## Calibration

- **Simple questions get short answers** – a three-line frequency tree, not a lecture on Bayesian statistics.
- **Rough is fine if labelled.** "Between 1 in 5 and 1 in 10" is an honest and useful answer. Do not refuse to estimate because data are imperfect; do not pretend the estimate is better than it is.
- **Do not overcorrect.** People do not always neglect base rates; if the author has handled them, say so.
- **Formal ≠ objective.** The maths is exact; the inputs are judgements. Say which inputs drive the result.
- **Public-sector use.** When flags concern people (benefits, child welfare, policing, health), state the false-positive count in absolute numbers and the consequence for those wrongly flagged, and that human assessment is required.

## Combining with other methods

- `outside-view-analyst` – to choose and justify the reference class for the base rate.
- `competing-hypotheses-analyst` – when many hypotheses and items of evidence need comparing; Bayesian reasoning then weights the matrix.
- `popper-reviewer` – when the issue is whether the claim can be tested at all.
- `sensitivity-analysis` – when many uncertain inputs must be varied systematically.
- `epistemic-reviewer` – to word the conclusion with calibrated certainty in a report.

## Reference files

- `references/method.md` – Bayes' theorem in odds form, natural frequencies, worked trees, base-rate neglect and its critics, order-of-magnitude reasoning, sources. Read for standard and deep modes.
- `references/examples.md` – fictional worked examples (screening, new evidence, no-data estimate).
- `references/limitations.md` – what the method and this skill cannot do.
- `references/sources.md` and `references/skillverket-principles.md` – sources and shared principles.
