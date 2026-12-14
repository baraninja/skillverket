# Sensitivity analysis – methods, formulas and sources

## Contents

1. Uncertainty analysis vs sensitivity analysis
2. One-at-a-time (OAT) analysis and tornado diagrams
3. Switching values and break-even points
4. Scenario analysis
5. Global sensitivity analysis
6. Applying it to CBA, MCDA and forecasts
7. Common faults
8. Green Book requirements
9. Sources and verified quotations

## 1. Uncertainty analysis vs sensitivity analysis

Saltelli et al. (2008, 2019) distinguish **uncertainty analysis** – how uncertain is the output, given uncertain inputs? – from **sensitivity analysis** – how much of that output uncertainty is due to each input? In practice both are done together. In appraisal, the question that matters most is usually *decision sensitivity*: does the preferred option, the sign of the net present value or the ranking change?

## 2. One-at-a-time (OAT) analysis and tornado diagrams

- Keep all inputs at base values; move one input to its low and high value; record the output. Repeat for each input.
- **Tornado diagram**: horizontal bars, one per input, showing the output range when that input moves; sorted with the widest bar on top. A vertical line marks the base output and, where relevant, the decision threshold (e.g. NPV = 0).
- **Strengths**: transparent, easy to explain, shows which inputs matter one by one.
- **Weaknesses**: explores only lines through the base case, not the space of combinations; misses interactions and non-linear effects; results depend on the chosen ranges. With many inputs, OAT explores a vanishing share of the possible combinations (Saltelli et al. 2019).
- **Equal-percentage ranges** (e.g. ±10 % on everything) are a warning sign: real uncertainty differs by input.

## 3. Switching values and break-even points

A switching value is the value an input must reach for the conclusion to change. The Green Book (2026, para. 6.102) defines it as "the value that a key variable would need to change to such that an option stops representing value for money", and gives two typical questions: what value would make the preferred option less attractive than another shortlisted option, and what value would make its net present social value negative.

**Linear model.** If output Y changes by *b* per unit change in input X, the base output is Y₀ and the threshold is T:

  X_switch = X₀ + (T − Y₀) ÷ b

Express the result also as a percentage change from base: (X_switch − X₀) ÷ X₀.

**Non-linear model.** Solve numerically (goal seek) with a tool, or bracket the value by recalculating at several points and say that it is approximate.

**Two options.** For "A stops being better than B", set T as the difference A − B = 0 and use the change in the difference per unit of X.

**Unmonetised benefits.** The Green Book (para. 6.104) suggests estimating the monetary value an unmonetisable benefit would need for NPSV to exceed zero, and then judging whether that is likely given past evidence.

**Interpretation.** A switching value is not a forecast; it tells the decision-maker how wrong an assumption may be. Pair it with evidence on how often such deviations occur (e.g. cost overrun data, reference classes – see `outside-view-analyst`).

## 4. Scenario analysis

- Change several inputs together in coherent combinations that could plausibly occur together (e.g. a recession scenario with lower demand and higher unemployment-related costs).
- Typical set: base, downside, upside, plus one or two specific risk scenarios (delay, cost overrun, low take-up).
- The Green Book (para. 6.73) describes scenario analysis as examining a range of plausible future outcomes and considering value for money under each; for low-cost, low-risk proposals, simple what-if questions may suffice.
- Scenarios are not a probability distribution; the base case is not automatically the most likely.

## 5. Global sensitivity analysis

Global methods vary all uncertain inputs simultaneously over their ranges or distributions.

- **Monte Carlo uncertainty analysis.** Assign each input a distribution (with a stated basis), sample many combinations, compute the output each time, and summarise: distribution of NPV, share of runs where the preferred option stays preferred. The Green Book (para. 6.76) mentions Monte Carlo analysis for high-cost, high-risk proposals with several significantly uncertain variables. Correlations between inputs must be specified if they exist.
- **Screening – elementary effects (Morris).** Computes the effect of changing each input from many different starting points across the input space; ranks inputs by importance and flags non-linearity or interaction. Useful with many inputs, to "fix" unimportant ones.
- **Variance-based indices (Sobol').** The *first-order index* of an input is the share of output variance it explains alone; the *total-effect index* adds its interactions with all other inputs. A large gap between them signals interactions. Requires many model runs and a computable model.
- **Settings** (Saltelli et al. 2008): *factor prioritisation* – which input, if known, would reduce output variance most? (first-order index); *factor fixing* – which inputs can be fixed at any value without affecting the output? (total-effect index near zero).

Do not run or report these without a tool. Without a tool, explain the design (inputs, distributions, number of runs) and provide code or a spreadsheet outline if useful.

## 6. Applying it to CBA, MCDA and forecasts

**Cost–benefit and investment appraisal** (`kostnadsnyttoanalys`, `investeringsbedomning`): typical drivers are volumes and take-up, unit values, construction and operating costs, timing and delays, lifetime and residual value, and the discount rate. Apply optimism-bias adjustments before testing ranges; test the effect of timing (benefits later than planned). Swedish sector guidance (e.g. ASEK for transport) sets its own sensitivity conventions – check the current version.

**MCDA and prioritisation matrices** (`prioriteringsmatris`): vary each weight (with others rescaled to sum to one), test equal weights and the extreme of each stakeholder's preferred weights; vary the most uncertain scores by one step. Report robust top and bottom groups and which positions flip with which weights. Weight sensitivity is a value question: show it, do not resolve it. HM Treasury's MCDA guidance (2024) accompanies the Green Book on this.

**Forecasts and projections**: vary each driver separately and together; present a range or fan rather than one line; identify the threshold that matters (capacity, budget limit) and the driver value at which it is crossed; set a review date.

## 7. Common faults

- Only OAT around the base case, presented as proof of robustness.
- Arbitrary, equal ranges for all inputs.
- Ranges narrowed until the conclusion holds.
- Omitting the inputs that are hardest to estimate (often the benefits).
- Treating value choices (weights, discount rate) as technical uncertainty – or not testing them at all.
- Monte Carlo with invented distributions reported with spurious precision.
- Sensitivity analysis placed in an annex and not reflected in the conclusion.

Saltelli et al. (2019) found in a review of published modelling studies that many sensitivity analyses failed to explore the input space properly, typically by moving one factor at a time.

## 8. Green Book requirements (2026)

- Practitioners should conduct sensitivity analysis to examine how changes in key assumptions might affect the summary metrics, and calculate switching values (para. 2.27).
- At a minimum, sensitivity analysis and switching values for the preferred option, included in the presentation of shortlist results (para. 6.103).
- Optimism bias – the systematic tendency to be over-optimistic about costs, benefits and durations – should be adjusted for (paras. 6.77 onwards).
- Advanced methods for high-cost, high-risk proposals include scenario analysis, decision trees, real options and Monte Carlo analysis (paras. 6.73–6.76).

UK parameters (discount rate, values) do not apply in Sweden; the method logic does.

## 9. Sources and verified quotations

- Green Book (2026), para. 6.102: "A switching value is the value that a key variable would need to change to such that an option stops representing value for money." Verified against the 2026 PDF in this session (Open Government Licence v3.0).
- Saltelli et al. (2019), abstract: "The misuse of sensitivity analysis in mathematical modelling is at least as serious as the misuse of the p-test." Verified against the arXiv abstract in this session (CC BY).
- Saltelli et al. (2008) – paraphrased; no quotations used.
