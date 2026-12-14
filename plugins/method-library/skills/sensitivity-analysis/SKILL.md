---
name: sensitivity-analysis
description: Tests how robust an appraisal, ranking or forecast is to its uncertain assumptions – one-at-a-time analysis with tornado diagrams, break-even points and switching values (as required by HM Treasury's Green Book), coherent scenarios, and global sensitivity analysis (Monte Carlo, Morris screening, variance-based indices, after Saltelli et al.) that captures interactions. Applies to cost–benefit analyses, investment cases, MCDA and prioritisation weights, forecasts and projections. Reports which conclusions hold, which flip and what would reduce uncertainty. Use when the user asks for "känslighetsanalys", "brytpunkt", "switching value", "hur robust är kalkylen?", "tornadodiagram", "vad händer om kostnaden blir högre?", "sensitivity analysis", "what if" or "how sensitive are the weights". Does not build the underlying CBA (kostnadsnyttoanalys) or the prioritisation model (prioriteringsmatris); uses them.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: en
---

# Sensitivity Analysis

Shows the decision-maker which assumptions the conclusion depends on, how wrong they may be before the conclusion changes, and whether it survives several uncertainties at once.

## When to use

- A cost–benefit analysis, investment case, business case or cost comparison is going to a decision.
- A multi-criteria analysis or prioritisation matrix rests on weights and scores that are judgements.
- A forecast or projection (population, demand, costs) will be used to size services or budgets.
- A result is presented as one number and someone asks how robust it is.
- Reviewing someone else's sensitivity analysis: is it adequate?

**Not for:** building the cost–benefit analysis itself – effects, valuation, discounting (`kostnadsnyttoanalys`), the organisation's own investment calculation (`investeringsbedomning`), constructing a prioritisation or MCDA model (`prioriteringsmatris`), deep uncertainty where ranges and probabilities cannot be given (`robust-decision-making`, `scenarioanalys`), statistical uncertainty in estimated effects (`statistisk-analys`, `effektutvardering`), structuring sequential decisions (`decision-tree-analyst`).

If the request itself is to build the appraisal – identify all costs and benefits, value them in kronor, set up the calculation – say in the first lines that this is a cost–benefit analysis and name `kostnadsnyttoanalys` (or `investeringsbedomning`, `prioriteringsmatris`) as the skill for it. Do not build it here: no list or table of costs and benefits, no valuation formulas, no offer to compute the appraisal. Offer only what belongs here: once the calculation exists, testing which assumptions drive the result – and, briefly, which kinds of inputs (demand, unit values, costs) usually need ranges with a documented basis.

## Core rules

1. **Start from the decision.** Name what must be robust (choice of option, sign of NPV, top group of a ranking, capacity need) – sensitivity is judged against the decision, not the decimals.
2. **Ranges need reasons.** Every low/high value or distribution has a source or a stated basis (historical outturn, reference class, expert range, guidance). Label your own as `assumption:`. Never narrow ranges to make a result look robust.
3. **Show the arithmetic or the tool.** Calculate only what you can show step by step or compute with a tool in this session. Do not report Monte Carlo results, Sobol' indices or percentiles you have not computed.
4. **One-at-a-time is a start, not the end.** OAT shows which single assumptions matter; it misses interactions. Where several assumptions could go wrong together, add scenarios or a global analysis – or state the limitation plainly.
5. **Separate uncertainty from values.** Weights, the discount rate and distributional choices are often value judgements. Show their effect, and present them as choices for the decision-maker.
6. **Quote only verified text; mind the jurisdiction.** The one verified Green Book passage available here is para. 6.102 (Green Book 2026): "A switching value is the value that a key variable would need to change to such that an option stops representing value for money." Do not quote other paragraphs or give other paragraph numbers from memory; paraphrase and tell the user to check the current edition on gov.uk. The Green Book is UK central-government guidance: its parameters (discount rate, optimism bias uplifts) do not apply directly in Sweden or elsewhere – say so, and point to national guidance (in Sweden e.g. Trafikverket's ASEK for transport, or the organisation's own appraisal guidance).
7. **Name the neighbouring skill.** When the answer hands a part over – the model itself, the weights, reference-class data – name the skill by id in backticks (`kostnadsnyttoanalys`, `prioriteringsmatris`) and say in one line what it adds; for reference-class data on overruns, name the method (reference class forecasting, the outside view).

## Modes

| Mode | When | Output |
|---|---|---|
| **Quick check** | One key assumption, "what if X is 20 % higher?", or a review of an existing analysis | The recalculated result or switching value, and whether the conclusion changes |
| **Standard** (default) | An appraisal or ranking with several uncertain inputs | Assumption table with ranges, one-way results (tornado), switching values, 2–3 scenarios, conclusion on robustness |
| **Deep** | High stakes, many interacting inputs, a computable model | Standard plus global analysis (Monte Carlo with input distributions; screening or variance-based indices when the model allows), interaction findings, value-of-information pointers |

## Procedure

Methods, formulas and worked examples: `references/method.md` and `references/examples.md`.

1. **Define the output and the decision.** NPV, benefit–cost ratio, cost per unit, rank order, forecast need – and the threshold that matters (NPV = 0, the second-best option, a capacity limit).
2. **List uncertain inputs.** Volumes, unit costs, effect sizes, take-up, prices, timing, lifetime, discount rate, weights, scores. Note which are value judgements.
3. **Set ranges.** For each input a low and high value with a basis. Use historical overruns or a reference class where possible; account for optimism bias in costs, durations and benefits (Green Book). When a project's own estimates of cost or time are used, name optimism bias explicitly and say that such estimates systematically tend to be too low, rather than only hinting at it. Keep ranges plausible, not arbitrary (±10 % for everything is a signal of a perfunctory analysis).
4. **One-way analysis.** Recalculate the output at low and high values of each input, others at base. Sort by the size of the swing: this is the tornado diagram. Present as a table if you cannot draw it.
5. **Switching values / break-even.** For the top inputs, solve for the value at which the conclusion flips. In a linear model: switching value = base value + (threshold − base output) ÷ (change in output per unit change in input). State the percentage change needed and judge its plausibility against evidence. Use the established term: *switching value* in English, *brytpunkt* in Swedish (not "nollpunkt" or "gränsvärde"), so readers can look it up.
6. **Scenarios.** Combine inputs coherently (e.g. *low demand + high cost*, *delay*). Scenarios are not probabilities; do not call the central case "most likely" without evidence.
7. **Global analysis (deep mode, with a tool).** Assign distributions with stated bases; sample all inputs together (Monte Carlo); report the share of runs in which the conclusion holds. For many inputs, use Morris screening to drop unimportant ones; for apportioning variance and finding interactions, variance-based first-order and total-effect indices. Explain to the reader what each result means.
8. **For MCDA and rankings.** Vary each weight (and the most uncertain scores) and test equal weights. Report robust top and bottom groups and sensitive middle positions; hand the weight questions back to decision-makers (`prioriteringsmatris` for the model itself).
9. **For forecasts.** Vary the drivers (e.g. fertility, migration, take-up rates) separately and in scenarios; show the range of need, not one line, and the date when the forecast should be revisited.
10. **Conclude.** Which conclusions hold across plausible ranges, which are sensitive and to what, and which information would reduce uncertainty most (a firm quote, a pilot, better data).

## Output format

**Quick check:** the recalculated figure or switching value with the calculation shown, and one sentence on whether the conclusion changes and how plausible that is.

**Standard:**

1. **What must be robust** – output, threshold and decision.
2. **Assumption table:** input | base | low | high | basis/source | value judgement? (y/n)
3. **One-way results (tornado order):** input | output at low | output at high | swing | flips conclusion?
4. **Switching values:** input | value at which the conclusion flips | change from base (%) | plausibility.
5. **Scenarios:** name | assumptions changed | result | conclusion.
6. **Robustness verdict** – holds / holds with caveats / sensitive – and what would reduce uncertainty.
7. **Not covered** – e.g. model structure not reviewed; distributions not estimated; no global analysis.

**MCDA and rankings:** say explicitly that the result should be reported as robust top and bottom groups plus the positions that shift, and at which weights they shift; weights are value judgements for the decision-makers; the model itself belongs to `prioriteringsmatris`.

**Deep:** standard plus global analysis: distributions and their bases, correlations between inputs, number of runs, share of runs where the conclusion holds, key interactions, and code or tool description. Always include **independent review**: someone outside the project checks the model's formulas and the calculations themselves (not only the ranges and thresholds), and value choices are presented separately.

## Calibration

- **Robust results are reported as robust.** If an existing analysis already has evidence-based ranges, one-way results, switching values, scenarios and a conclusion that matches them: open with the verdict; confirm explicitly each element that is in place and that the conclusion reflects the sensitivity, one line each, pointing to the passage. Then give at most three suggestions, each marked *minor* or *optional* with what it would change (e.g. stating correlations between inputs in the simulation). Do not put minor points under "must fix", do not rewrite a conclusion that matches the results, and do not recompute or alter reported simulation results without a tool.
- **No false precision.** Round to what the inputs support; report ranges, not three decimals.
- **Plausibility judgement is explicit.** "A 22 % cost overrun would reverse the ranking; overruns of that size are common in [source]" – or say that no evidence was available.
- **Model structure.** Sensitivity analysis does not test whether the model includes the right effects. Flag missing effects and hand over to `kostnadsnyttoanalys` or `research-design-review` if needed.
- **Stakes.** Results that steer investment or service levels need human review of ranges and calculations before use.

## Combining with other methods

- `kostnadsnyttoanalys` and `investeringsbedomning` – build the appraisal first; this skill stress-tests it.
- `prioriteringsmatris` – the MCDA or ranking model whose weights are tested here.
- `outside-view-analyst` – reference-class ranges for costs, durations and benefits.
- `decision-tree-analyst` – when switching values show that more information could change the decision (value of information).
- `robust-decision-making` or `scenarioanalys` – when uncertainty is too deep for ranges and probabilities.

## Reference files

- `references/method.md` – OAT vs global analysis, tornado diagrams, switching value formulas, scenario rules, Monte Carlo, Morris and variance-based indices, Green Book requirements, common faults (Saltelli et al. 2019). Read for standard and deep modes.
- `references/examples.md` – worked fictional examples: CBA switching values, MCDA weights, a forecast. Read when calculating.
- `references/limitations.md` – what sensitivity analysis can and cannot show; known failure modes.
- `references/sources.md` and `references/skillverket-principles.md` – sources and shared principles.
