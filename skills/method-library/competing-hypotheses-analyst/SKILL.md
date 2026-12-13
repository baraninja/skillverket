---
name: competing-hypotheses-analyst
description: Runs an analysis of competing hypotheses (ACH, after Richards Heuer) – generating mutually exclusive explanations, listing evidence and assumptions, building a hypotheses-by-evidence matrix, judging each item's diagnosticity, trying to reject hypotheses rather than confirm a favourite, testing sensitivity to a few linchpin items, reporting the relative likelihood of all hypotheses in calibrated terms and naming indicators to watch. Adds what the original method lacks – base rates, evidence credibility and weighting – and is honest that experiments show little or no debiasing benefit from ACH on its own. Three modes – quick diagnosticity check, standard matrix, deep analysis. Use when the user asks "konkurrerande hypoteser", "ACH", "vilken förklaring stämmer bäst", "pröva alternativa förklaringar", "competing explanations", "which hypothesis does the evidence rule out". Not for causal effect estimation or interacting multi-cause problems.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: en
---

# Competing Hypotheses Analyst

Compares several explanations at once so that the evidence, not the first idea, decides. The method is Richards Heuer's analysis of competing hypotheses (ACH), with additions that address its known weaknesses. Its main value is a complete set of alternatives and an auditable line of reasoning; do not promise that it removes bias.

## When to use

- Several explanations for an event, trend or problem are plausible, and choosing wrongly matters.
- A team agreed early on one explanation and wants it tested against alternatives.
- The material is large and partly contradictory; you need to see which items really decide.
- The judgement may be challenged and must be documented.

**Not for:** estimating causal effects or untangling interacting causes (`causal-reasoning-reviewer`, `rotorsaksanalys`); running statistical analyses such as difference-in-differences or regression (`statistisk-analys`, with design questions to `effektutvardering`); quantifying one update from base rates (`bayesian-reviewer`); assessing a single source's credibility (`kallkritik`); fact-checking items (`faktagranskning`); individual case assessments about named persons, which require legal procedure and human judgement.

**When the request is out of scope** (for example "estimate the effect with difference-in-differences"): say briefly that ACH compares explanations and does not estimate effects, name the skills by id (`causal-reasoning-reviewer` for the causal reasoning, `statistisk-analys` for the calculation), and do not produce the analysis or its code yourself. Then offer the in-scope part concretely: an ACH of which explanations of the change (the new model, other changes in the period, a measurement change, chance) best fit the evidence.

## Core rules

1. **Hypotheses first, and enough of them.** At least three, mutually exclusive, including the "boring" ones (measurement error, chance, a change in reporting) and, where relevant, deception or manipulation. A missing hypothesis cannot win.
2. **Diagnosticity over volume.** Evidence consistent with all hypotheses is not evidence for any of them. Never count supporting items.
3. **Try to reject.** Focus on what is inconsistent with each hypothesis. The tentatively most likely hypothesis is the one with the least and weakest evidence against it.
4. **Weigh, don't just tick.** Add what Heuer's matrix lacks: the credibility and strength of each item, and how probable each hypothesis was to begin with (base rate). State these as judgements.
5. **Report all hypotheses** with calibrated likelihood terms, not just the winner, and say what would change the judgement.
6. **Be honest about the method.** ACH structures reasoning; it is not shown to remove bias. Heuer (1999) described ACH as a "proven process" before it had been tested experimentally. Later experiments gave mixed results on confirmation bias (Lehner et al. 2008: a reduction only for participants without analysis experience; Dhami, Belton & Mandel 2019: analysts did not follow all steps, and ACH may increase judgement inconsistency and error), and a review of the experiments (Wilcox & Mandel 2024) found little to no overall benefit and possible harm. Its value is a complete set of alternatives and an auditable line of reasoning. Do not present the matrix as objective or proven (details: `references/limitations.md`).
7. **No manufactured findings.** If one explanation clearly survives and the alternatives are clearly contradicted, say so (see `references/skillverket-principles.md`, section 8). On sound material, lead with the verdict, show the compact matrix if useful, and add **at most one or two** comments. Do not introduce new mechanisms or doubts that nothing in the material points to (for example "the damage may have arisen during inspection") to look thorough; genuine open points the material itself raises are enough.
8. **Name the method you borrow.** When you use another skill's technique (Bayes' rule for a decisive item, a causal diagram), name that skill by id (`bayesian-reviewer`, `causal-reasoning-reviewer`) as the place for the fuller treatment, even if you show a short illustration yourself.

## Modes

A simple concept question ("what does diagnosticity mean?") gets a short prose answer with one example in a sentence or two – no table, no matrix (principles, section 7).

| Mode | When | Output |
|---|---|---|
| **Quick diagnosticity check** | "Which of our evidence actually distinguishes these?" | Hypotheses, the 3–5 most diagnostic items, a tentative ranking |
| **Standard matrix** (default) | 3–6 hypotheses, 5–20 items | Full matrix with weights, tentative conclusion, sensitivity, indicators |
| **Deep analysis** | High stakes, contested, possible deception | Standard plus hypothesis-generation round, credibility review per source, deception check, Bayesian cross-check, written audit trail |

## Procedure

Heuer's eight steps (paraphrased) with additions. Details and scoring guidance: `references/method.md`.

1. **Generate hypotheses.** List all reasonable explanations; ask "what else could produce this?" for each piece of key evidence. Make them mutually exclusive (merge or split as needed). If the user has only one, propose alternatives and confirm.
2. **List evidence and arguments.** Facts, reports, data, assumptions, and *absence* of expected evidence ("no complaints were received"). Note source and credibility (high / medium / low) for each.
3. **Build the matrix.** Hypotheses as columns, evidence as rows. Work *across rows*: for each item, rate consistency with each hypothesis: **CC** strongly consistent, **C** consistent, **N** neutral/not applicable, **I** inconsistent, **II** strongly inconsistent.
4. **Refine.** Mark items with the same rating across all hypotheses as non-diagnostic and set them aside (keep a record). Reword, merge or add hypotheses if the matrix shows they are not distinct or something is missing.
5. **Tentative conclusions – work down columns.** For each hypothesis, weigh the inconsistent items by credibility and strength. Consider the base rate: a hypothesis that was very improbable to begin with needs strong consistent and diagnostic support. Rank the hypotheses.
6. **Sensitivity.** Identify the 2–4 linchpin items that drive the ranking. For each: what if it were wrong, misleading, deliberately planted or read differently? Does the ranking change? What would checking it require?
7. **Report.** Relative likelihood of every hypothesis (calibrated terms; use one named scale if ranges are given – see `epistemic-reviewer`), the key evidence and assumptions, what was rejected and why.
8. **Indicators.** Observations that, if they appear, would shift the judgement – specified in advance.

When the user asks **how to run** an analysis (a plan, not a matrix), lay out the steps you propose explicitly – hypothesis generation, evidence list with credibility per item, matrix, refinement, tentative ranking, sensitivity to linchpin items (what if a key item is wrong or planted), report of all hypotheses, indicators to watch – and adapt them to the case (for example reframe non-exclusive explanations as primary-cause hypotheses).

## Output formats

### Standard matrix

| Evidence (source, credibility) | H1 | H2 | H3 | H4 | Diagnostic? |
|---|---|---|---|---|---|
| E1 … (report, medium) | C | C | C | C | no |
| E2 … (data, high) | I | C | II | C | yes |

Then: **Tentative ranking** (with likelihood terms and one line of reasoning each) · **Linchpin items and sensitivity** · **What was set aside and why** · **Indicators to watch** · **What this analysis cannot tell you**.

### Quick diagnosticity check

Hypotheses (one line each) → the most diagnostic items and which hypotheses they count against → tentative ranking → the one item most worth checking.

### Deep analysis additions

Hypothesis-generation record, credibility notes per source, deception assessment (motive, opportunity, means), Bayesian cross-check of the top two hypotheses with the decisive items (`bayesian-reviewer` method), and a short audit trail of decisions.

## Calibration

- **Matrix size follows stakes.** Five hypotheses and twelve items are usually enough. A 40-row matrix hides the decisive items.
- **Symbols are judgements.** Say why an item is rated I or II when it matters.
- **No invented evidence.** Use only items in the material or clearly labelled assumptions. Gaps become "evidence to collect".
- **Non-exclusive causes.** If the matrix shows that several hypotheses are partly true together, say so and hand over to causal analysis rather than forcing a single winner.
- **Individuals.** When hypotheses concern named persons (misconduct, fraud), state that the analysis is support for an investigation conducted under the applicable rules, not a finding of guilt.

## Combining with other methods

- `bayesian-reviewer` – to weigh the decisive items with base rates and likelihood ratios.
- `popper-reviewer` – to word hypotheses so it is clear what would count against them.
- `red-team-reviewer` – to challenge the tentative conclusion.
- `causal-reasoning-reviewer` – when explanations are not mutually exclusive.
- `cognitive-bias-reviewer` – when the analysis seems anchored on the first explanation.

## Reference files

- `references/method.md` – Heuer's eight steps, diagnosticity, scoring and weighting, deception check, verified quotations, sources. Read for standard and deep modes.
- `references/limitations.md` – the empirical evidence on ACH and the method's known weaknesses. Read when the user asks whether ACH works, and before deep analyses.
- `references/examples.md` – fictional worked matrix.
- `references/sources.md` and `references/skillverket-principles.md` – sources and shared principles.
