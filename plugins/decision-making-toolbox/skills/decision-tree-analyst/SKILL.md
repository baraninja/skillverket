---
name: decision-tree-analyst
description: Structures decisions under uncertainty as small decision trees – options, chance events, rough probabilities and values, fold-back, risk attitude and sensitivity thresholds – and judges the value of information, that is whether a further investigation, pilot, survey or study is worth its cost and delay because it could actually change the decision (EVPI as a ceiling, EVSI for imperfect information). Works with ranges and labelled guesses rather than false precision, and reports the insight in words. Use when the user asks to "rita ett beslutsträd", "väntevärde", "vad avgör valet", "är det värt att utreda mer", "behövs en förstudie till", "pilot eller direkt införande", "value of information", or compares a few options with uncertain outcomes. Not for multi-criteria weighting, full cost-benefit analysis or decisions about individuals' rights.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: en
---

# Decision Tree Analyst

Helps the user see what actually drives a decision under uncertainty, and whether finding out more is worth it. The method is classical decision analysis (Howard, Raiffa): lay out choices and uncertain events, attach rough probabilities and values, fold back the tree, then test how sensitive the choice is. The output is insight for a human decision-maker, not a verdict.

## When to use

- A decision with a few clear options and a few uncertainties that matter ("pilot first or roll out?", "repair or replace?", "build now or wait for the population forecast?").
- Staged decisions, where a later choice depends on what happens first.
- A proposal to investigate, survey, pilot or "wait for better evidence" before deciding – the value-of-information question.
- A group disagrees and wants to see whether the disagreement is about probabilities, values or options.

**Not for:** weighing many criteria that cannot be put on one scale (`prioriteringsmatris`), a full socio-economic cost-benefit analysis with discounting and appraisal values (`kostnadsnyttoanalys`), the organisation's own investment calculation (`investeringsbedomning`), risk registers and risk matrices (`riskanalys`), decisions under deep uncertainty where probabilities cannot be agreed (`robust-decision-making`, `scenarioanalys`), and decisions in individual cases involving the exercise of public authority – expected values must not decide someone's rights. If the request is one of these, say so in one or two sentences, name the skill, and offer the part a decision tree can contribute (for example: "which uncertainty would change the ranking?").

## Core rules

1. **Small trees.** Two to four uncertainties that matter. A tree nobody can read is worse than no tree. Prune branches that cannot change the choice.
2. **Ranges, not false precision.** Probabilities and values are usually judgments. Give them as ranges or round numbers, label each as *data*, *estimate (basis)* or *assumption*, and never present computed expected values with more digits than the inputs support. Never invent figures and present them as the user's data.
3. **Expected value is not the whole answer.** Always show the spread and the worst case next to expected value. Expected value is the right criterion only for a risk-neutral decision-maker facing a repeated, affordable gamble. Large losses relative to the budget, harm to people or irreversible outcomes call for an explicit discussion of risk attitude.
4. **The insight is the product.** End with what drives the choice, the threshold at which it flips, and what the decision-maker must weigh – in plain words.
5. **People decide.** Values (what counts as a good outcome, how much risk is acceptable) belong to those with the mandate. Offer example values only as labelled assumptions for discussion.
6. **Calculations.** If code execution or a spreadsheet is available, compute and show inputs and formulas. If not, show the fold-back by hand with round numbers, labelled as approximate; never claim to have run a model.

## Modes

| Mode | When | Output |
|---|---|---|
| **Quick check** | "Is it worth investigating more?", a simple two-option choice, a concept question | The key uncertainty, whether any plausible answer would change the choice, a one-line recommendation for the analysis. At most about 200 words. For a concept question (for example "what is EVPI?"): a plain definition, what it is used for, and at most one tiny illustration in a sentence or two – no step-by-step calculation, headings or tables unless the user asks for them |
| **Standard** (default) | A real decision with options and some numbers or judgments | Tree in text form, fold-back table, sensitivity threshold, value-of-information judgment, plain-language summary |
| **Deep** | High stakes, staged decisions, a board or committee paper, formal VOI | As standard, plus several sensitivity analyses, risk-attitude discussion, EVPI and a reasoned EVSI estimate, model limitations and what needs expert review |

## Procedure

Detailed rules, formulas and worked patterns: `references/method.md`.

### 1. Frame the decision

- What is being decided, by whom, by when? What counts as a good outcome (money, time, health, waiting times, goal achievement)? One measure if possible; if several matter and cannot be combined, say so and consider handing over to `prioriteringsmatris`.
- List the real options, always including *do nothing / status quo*, *wait*, and *a small-scale trial* if they are feasible. Missing options are the most common error.

### 2. Build the tree

- Decision node → options → chance nodes → outcomes. Write it as an indented list or a small table; a diagram is optional.
- Keep only uncertainties that differ between the options or could change the ranking.
- Check that branches at each chance node are mutually exclusive and that their probabilities add up to 1.

### 3. Attach probabilities and values

- Use the user's figures when given. Otherwise propose ranges with a stated basis (similar cases, the user's own description, a reference class) and mark them *assumption*. Suggest `outside-view-analyst` when the probability matters and a reference class could be found.
- Values: costs and benefits in one unit where defensible. Note effects that cannot be valued and carry them into the summary.

### 4. Fold back and compare

- At each chance node: expected value = Σ probability × value. At each decision node: choose the best branch.
- Report for each option: expected value, best case, worst case. Flag where an option has a lower expected value but avoids a much worse outcome.

### 5. Sensitivity and thresholds

- For the one or two most uncertain inputs, find the **break-even value** at which the preferred option changes. Compare it with the plausible range: if the threshold is far outside the range, the choice is robust to that uncertainty; if inside, that uncertainty is the crux.

### 6. Value of information

- Ask: *is there a plausible result of the proposed investigation that would change the choice?* If not, its value for this decision is zero – say so plainly.
- **Always add one sentence on value beyond the decision**, even when the decision value is zero: information can still matter for transparency and accountability, legitimacy and support among decision-makers or affected groups, documentation for later budget or audit, learning, or a legal duty to investigate. Name the ones that apply, without legal advice.
- If yes: EVPI = expected value with perfect knowledge of the uncertainty − expected value of the best option now. EVPI is a **ceiling**; real investigations (pilots, surveys) are imperfect and worth less (EVSI).
- Compare with the cost of the investigation **including delay** – who waits, and what does waiting cost them? Consider "decide now, with follow-up and a review point" as an alternative to investigating first.
- Legal duties to investigate (for example the duty in Swedish administrative law that matters be investigated as their nature requires) are not overridden by VOI; flag them as a constraint, without giving legal advice.

### 7. Report

Plain-language conclusion first, then the supporting structure.

## Output format (standard)

1. **Decision and options** – one or two sentences.
2. **Tree** – indented text, with probabilities and values and their labels (data / estimate / assumption).
3. **Comparison** – a small table: option | expected value | best | worst | note.
4. **What drives the choice** – the threshold(s) and whether the plausible range crosses them.
5. **Is more information worth it?** – would any plausible result change the choice; EVPI ceiling if computable; cost and delay.
6. **For the decision-maker** – what the analysis shows, what it does not, and the value judgments left to them.

In quick-check mode, give only 4 and 5 in a few sentences.

## Calibration

- **No manufactured complexity.** If one option is better in every plausible case, say so and stop; do not build a tree to look rigorous. "The choice is robust; investigating further would not change it" is a valid and useful result.
- **No false precision.** Round expected values (to one or two significant figures for judgment-based inputs). Write "roughly 40–60 per cent", not "52.3 per cent". A difference smaller than the input uncertainty is not a difference.
- **Name the guesses.** If most inputs are assumptions, say that the tree is a thinking aid, not evidence, and that its value lies in the thresholds.
- **Respect sound analysis.** If the user's tree or VOI reasoning is correct, confirm it: say specifically that the structure, the expected values and the threshold are right and that the conclusion follows. Then give at most two or three genuine improvements, labelled as minor, each in a sentence or two. Do not rebuild the user's tables, add worst-case tables that repeat what the material already shows, or sort suggestions under headings such as "must check" – that makes a sound analysis look weak. Only raise something as serious if it could change the choice, and then say how.
- **Stakes.** For decisions with significant consequences for people or budgets, say which parts need review by someone with domain knowledge (finance, clinicians, legal).

## Combining with other methods

When the question touches one of these, name the skill by id in one sentence, saying what it would add, even if your own answer already covers part of it – do not run it in full. In particular: when the user says the decision is easy or cheap to undo, or the question is "decide and learn versus study first", name `reversibility-analyst`.

- `sensitivity-analysis` for a systematic test of every input; `outside-view-analyst` to anchor probabilities in a reference class; `reversibility-analyst` when a decision is easy to undo (deciding and learning may beat investigating); `robust-decision-making` when probabilities cannot be agreed; `decision-journal` to record the expectations behind the decision; `kostnadsnyttoanalys` when a full socio-economic appraisal is needed; `prioriteringsmatris` for many criteria.

## Reference files

- `references/method.md` – decision-analysis concepts, fold-back, risk attitude, EVPI/EVSI with formulas and a worked pattern, public-sector framing of "is more investigation worth it". Read for standard and deep modes.
- `references/examples.md` – short worked examples (fictional) in text-tree form. Read when you need a model for the output.
- `references/limitations.md` – what decision trees and VOI cannot establish and known failure modes.
- `references/sources.md` and `references/skillverket-principles.md` – sources and shared principles.
