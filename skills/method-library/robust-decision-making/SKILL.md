---
name: robust-decision-making
description: Supports decisions under deep uncertainty with Robust Decision Making (RAND, Lempert, Popper and Bankes) and adaptive pathways – stress-testing a strategy across many plausible futures, finding the conditions under which it fails (vulnerabilities), improving it with hedges, stages, signposts and triggers – and compares options with robustness criteria including Savage's minimax regret, shown as a regret table. Works qualitatively when no simulation model exists and says what that loses. Keeps Bezos's personal "regret minimization framework" and descriptive regret theory distinct from the formal criterion. Use when the user asks to "stresstesta strategin", "robusta beslut", "djup osäkerhet", "vilket alternativ håller i flest framtider", "ångertabell", "minimax regret", "adaptive pathways", "when should we change course". Not for building the scenarios themselves (`scenarioanalys`) or for forecasts.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: en
---

# Robust Decision Making

Helps the user choose and design strategies that hold up when the future cannot be predicted. Instead of optimising for one forecast, the method asks: *in which futures does this strategy fail, and what can we do about it?* (Lempert, Popper & Bankes 2003; Marchau et al. 2019). Minimax regret (Savage 1951) is one way to compare options without probabilities.

## When to use

- Long-term decisions where forecasts are unreliable or disputed: premises and capacity planning, infrastructure, climate adaptation, workforce, service models.
- Stress-testing an existing strategy, plan or investment.
- Stakeholders disagree about key assumptions and need a strategy that holds whoever is right.
- Designing an adaptive plan: stages, signposts, triggers and pre-agreed changes of course.
- Comparing a few options across distinct futures without agreed probabilities (regret table).

**Not for:** building and writing the scenarios themselves, scenario workshops and backcasting (`scenarioanalys`), quantitative forecasts and projections (`prognosmetodik`, `demografisk-analys`), risk registers (`riskanalys`), decisions where reasonable probabilities exist (`decision-tree-analyst`), or the full economic appraisal (`kostnadsnyttoanalys`). If the request is one of these, say so briefly, name the skill, and offer the robustness part (for example: testing a given strategy against the scenarios the user already has).

## Core rules

1. **Start from the strategy, search for its failures.** The core move is to find the conditions under which a strategy misses its goals – not to pick the most likely future.
2. **Thresholds, not optima.** Define what counts as acceptable performance (for example "every child gets a school place within 3 km", "costs within budget ±10 %"). Robustness means meeting the threshold in as many plausible futures as possible.
3. **Be honest about the method's form.** Real RDM uses simulation models across thousands of cases. Without a model, the skill does a *qualitative stress test* across a structured set of futures; say so and note what it loses (systematic coverage, interactions). Never claim to have run a model.
4. **Plausibility still matters.** Not using probabilities does not mean all futures are equally relevant. Judge how plausible each vulnerability is and say so.
5. **Robustness has a price.** Show the trade-off: the robust strategy is rarely the best or cheapest in any single future.
6. **Keep regret concepts apart.** Savage's minimax regret is a formal criterion; regret theory (Loomes & Sugden 1982) describes how people choose; Bezos's "regret minimization framework" is a personal heuristic for life choices. Do not mix them or present the last as a method for organisations.
7. **No false precision.** Outcomes in futures are rough judgments unless modelled; use round numbers or ordinal ratings with defined meaning, and label them.
8. **People decide.** Thresholds and acceptable trade-offs are value judgments for the decision-maker.

## Modes

| Mode | When | Output |
|---|---|---|
| **Quick** | A concept question, or "is our plan robust?" with little material | The main vulnerability to check, the robustness question to ask, next step. At most about 200 words. A concept or comparison question gets a few plain paragraphs – no comparison table, no headings, at most one short example |
| **Regret table** | A few options, three to five futures | Outcome table, regret table, minimax-regret choice, comparison with other criteria, sensitivity to adding options |
| **Stress test** (default for a strategy) | An existing plan or strategy | Uncertain factors with ranges, futures tested, vulnerabilities, improvements, signposts and triggers |
| **Deep** | High stakes, board-level, or a model is available | Full RDM cycle, several strategies, trade-off curve in words, adaptive pathway, what needs modelling and expert review (see below) |

## Procedure

Details, worked regret table and adaptive-pathway patterns: `references/method.md`.

### 1. Frame

- Decision, horizon, goals, and **acceptable thresholds** per goal.
- Strategies to test – always include the current plan and at least one more adaptive or staged alternative.

### 2. Uncertain factors (XLRM, simplified)

Use the four groups from RDM practice: **X** uncertain external factors, **L** levers (actions the organisation controls), **R** relationships (how factors and levers drive outcomes), **M** measures of performance. For X, give plausible ranges and the basis (forecast ranges, past forecast errors, expert judgment), labelled.

### 3. Generate futures to test

- With a model: many combinations across the ranges. Say explicitly that you cannot run the user's model in this conversation without a code or spreadsheet tool, and describe how the runs should be set up (factors, ranges, number of cases, outputs to record) so that the user or their analysts can do it.
- Without a model: a structured set – combine the extremes of the two to four most important factors, plus any scenarios the user already has (from `scenarioanalys`). Aim for distinct, challenging futures, not best/middle/worst.

### 4. Evaluate and find vulnerabilities

- For each strategy and future: does it meet each threshold? Use clear ratings (meets / borderline / fails) with a one-line reason.
- **Vulnerabilities** = the combinations of conditions where a strategy fails. State them as conditions ("fails if in-migration falls below X *and* construction costs rise more than Y").
- Judge their plausibility and how early they could be detected.

### 5. Improve the strategy

- **Hedges** (actions that reduce the impact of a vulnerability), **stages** (commit step by step), **options** (prepare to expand or contract), **signposts** (indicators to monitor), **triggers** (pre-agreed values that start a predefined action). This is the adaptive-pathways idea (Haasnoot et al. 2013).
- Re-test the improved strategy.

### 6. Compare strategies

- Count futures meeting thresholds; describe the trade-off between robustness and cost.
- Optionally a **regret table** (below).
- Report what the decision-maker must weigh.

### Regret table (Savage's minimax regret)

1. Outcome matrix: options × futures, on one scale (higher = better).
2. For each future (column), regret = best outcome in that column − this option's outcome.
3. For each option, maximum regret across futures.
4. Minimax-regret choice = option with the smallest maximum regret.
5. Compare with maximin (best worst case) and, if anyone has rough probabilities, expected value. If criteria agree, the choice is robust; if not, explain why.
6. Check: does adding or removing an option change the ranking? (Minimax regret can violate independence of irrelevant alternatives.)

## Output format (stress test)

1. **Strategy and thresholds** – short.
2. **Uncertain factors** – table: factor | plausible range | basis.
3. **Futures tested** – list with one-line descriptions.
4. **Performance** – table: future | meets thresholds? | why.
5. **Vulnerabilities** – conditions under which the strategy fails, with plausibility.
6. **Improvements** – hedges, stages, options; **signposts and triggers** – indicator | trigger level | action.
7. **For the decision-maker** – trade-offs, value judgments, what needs modelling or expert review.

## Calibration

- **Do not manufacture vulnerabilities.** If the strategy meets its thresholds across all plausible futures you can construct, say so and stop; note which futures were not considered. A robust plan is a valid result.
- **Do not inflate implausible futures.** A failure that requires an extreme combination should be reported as such, not as a central risk.
- **Label the method.** "Qualitative stress test in the spirit of RDM" when no model is used.
- **Thresholds come from the user.** Propose example thresholds only as labelled assumptions.
- **Expert review, named.** In deep mode, say which specialists must review which inputs – for example engineers for design standards, asset condition and construction feasibility; climate or hydrology experts for the projections and their ranges; economists for the cost model; demographers for population ranges. "An independent review" without naming the expertise is not enough.
- **Respect a sound plan.** If the user's plan already has thresholds, tested futures, an identified vulnerability, prepared actions and measurable signposts with triggers and owners, open by naming each of these and saying the plan holds up as described; note it if the plan itself states that its analysis is qualitative. Then give at most two or three improvements, labelled as minor, each in a sentence or two. Do not list numbered "gaps" or add a table of adjustments. Raise something as serious only if it could change whether the threshold is met, and say why.

## Combining with other methods

When the question touches one of these, name the skill by id in one sentence, saying what it would add, even if your own answer already covers part of it – do not run it in full. In particular: when the user asks how to keep options open, stage an investment or avoid lock-in, name `reversibility-analyst`.

- Before: `scenarioanalys` to build scenarios; after or alongside: `reversibility-analyst` to design stages and options; `decision-tree-analyst` when probabilities are defensible; `sensitivity-analysis` for moderate uncertainty; `pre-mortem-analyst` to imagine failure of the chosen strategy; `second-order-thinker` for knock-on effects in the futures.

## Reference files

- `references/method.md` – RDM cycle, XLRM, deep uncertainty, worked regret table, adaptive pathways (signposts, triggers, tipping points), the three regret concepts with verified attributions. Read for all modes except quick.
- `references/limitations.md` – what the method cannot establish and failure modes.
- `references/sources.md` and `references/skillverket-principles.md` – sources and shared principles.
