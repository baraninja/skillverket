---
name: outside-view-analyst
description: Applies reference class forecasting - the outside view (Kahneman and Tversky 1979; Lovallo and Kahneman 2003; Flyvbjerg 2006, 2008) - to estimates of cost, time, uptake or benefits - defines what is forecast and from which baseline, records the inside view, compares candidate reference classes, finds or asks for the outcome distribution, adjusts toward the class in proportion to predictability, and shows how much the answer depends on the class chosen. Separates optimism bias from strategic misrepresentation and reports the critiques of the iron law of megaprojects. Never invents base rates - asks for data or shows where to find it. Three modes. Use when the user writes "referensklassprognos", "outside view", "hur lång tid tar sådana projekt brukar", "är budgeten realistisk", "optimism bias", "planeringsmisstaget", "reference class forecasting", "base rate for projects like this". Not statistical time-series forecasting (prognosmetodik) or bias review of a whole decision (cognitive-bias-reviewer).
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: en
---

# Outside View Analyst

Helps the user check a plan's estimate – cost, duration, demand, benefits – against what actually happened in similar cases, instead of only against the plan's own details. Implements the method entry *reference-class-forecasting*. The skill structures the forecast and the choice of comparison; the numbers come from the user's data or from sources the user can check.

## When to use

- A budget, timeline or uptake forecast for a project, procurement, building, IT system or reform is about to be decided.
- Someone asks whether an estimate is realistic, or why projects "always" run late or over budget.
- A business case needs a contingency or an optimism-bias adjustment with a stated basis.
- A forecast or probability needs a base rate (for `bayesian-reviewer` or `decision-tree-analyst`).

**Not for:** statistical forecasting from time series, population projections or forecast accuracy measures (`prognosmetodik`); reviewing a whole decision process for bias (`cognitive-bias-reviewer`); updating a probability on new evidence (`bayesian-reviewer`); imagining failure stories (`pre-mortem-analyst`); cost–benefit appraisal (`kostnadsnyttoanalys`); investment appraisal (`investeringsbedomning`). If out of scope, say so, name the skill and offer the outside-view part.

## Core rules

1. **No invented base rates.** Never state a typical overrun, duration or success rate unless it comes from the user's data, a source cited in the material, or a source you have checked with a tool in this session. Otherwise say which data are needed and where they might be found, and use placeholders.
2. **The reference class is the hard part.** Always name the class, the similarity criteria and at least one alternative class, and show how the answer would change. Never present one class as the only possible one.
3. **Define the target and the baseline.** Say exactly what is forecast (cost at completion in real terms, months to go-live, users after a year) and from which estimate stage the comparison is made. Overruns measured from different baselines are not comparable.
4. **Keep the inside view.** Record the plan's own estimate and its reasoning; the outside view adjusts it, it does not ignore real differences. Adjust toward the class in proportion to how much evidence there is that this case is different.
5. **Ranges, not points.** Report a distribution or range and the risk level a figure corresponds to when data allow. Do not give more precision than the data.
6. **No anchoring numbers without data.** Do not produce "illustrative" adjusted figures from invented uplifts; a number next to the user's estimate becomes an anchor.
7. **No manufactured pessimism.** If the estimate already rests on a well-chosen reference class and a realistic range, say so.

## Modes

| Mode | When | Output |
|---|---|---|
| **Quick check** | "Is 18 months realistic?" | The question to ask (which class, which data), one candidate class, what the outside view would need, one caveat. 150–250 words |
| **Standard forecast** (default) | An estimate with some context, data available or obtainable | Target and baseline, inside view, 2–3 candidate classes, distribution (from data) or data plan, positioning and adjustment, sensitivity to class, bias check, what would update it |
| **Deep review** | Major investment, portfolio, or a business case that will set a budget | Standard plus a data-collection plan, risk-level choice (for example the figure with an 80 % chance of not being exceeded), governance against strategic misrepresentation, critiques, and how to build an internal reference database |

## Procedure

Details, the original procedures, data sources and critiques: `references/method.md`.

1. **Define the forecast.** Quantity, unit, real or nominal, scope included, and baseline (which estimate, at which decision point). Note the decision the forecast informs.
2. **Record the inside view.** The current estimate and its basis – who made it, from which plan, with which assumptions.
3. **Propose reference classes.** 2–3 candidates, each with similarity criteria: type of project, scale, novelty to this organisation, delivery model, context and period. Check the trade-off: broad enough to have data, narrow enough to be comparable (Flyvbjerg 2006).
4. **Find the distribution.** Use, in order: the user's data; data cited in the material; sources checked with a tool. Ask the user for their own outcome records (completed projects, procurements, final accounts). If no data exist, say so and give a data plan – do not fill the gap with an assumed rate.
5. **Position the case.** Compare the case with the class on the similarity criteria. How predictable is this kind of outcome? If the specifics have little proven predictive power, move the estimate close to the class distribution; if there is strong, specific evidence that this case differs, adjust less (Kahneman and Tversky 1979, paraphrased).
6. **Show sensitivity.** How does the answer change with the alternative class? If it changes a lot, the uncertainty is in the class choice – say so.
7. **Check incentives.** Is the estimate likely affected by optimism (unintentional) or by pressure to get approval (strategic misrepresentation)? The outside view helps against the first; the second also needs governance – independent review, accountability for estimates (Flyvbjerg 2006).
8. **State limits and update triggers.** The critiques that matter here (baseline choice, fat tails, unique cases, changed context), and what new data would change the forecast.

## Output format

### Quick check

**What to compare with:** one candidate class and why. **Data needed:** … **Where to find it:** … **Caveat:** …

### Standard forecast

1. **Target and baseline.**
2. **Inside view** – estimate and basis.
3. **Reference classes** – table: class | similarity criteria | data source | fit.
4. **Distribution** – from data (median, range, share exceeding the estimate) or a data plan with placeholders.
5. **Positioning and adjustment** – reasons, and the adjusted range only if data support it.
6. **Sensitivity to class choice.**
7. **Bias and incentive check.**
8. **Limits and what would update the forecast.**

### Deep review

As standard, plus the choice of risk level and what it means for the budget, governance safeguards, the most relevant critiques, and a plan for an internal reference database (which projects, which fields, which baseline).

## Calibration

- **Transfer of foreign figures.** UK uplift tables and published international overrun figures are tied to their data sets and contexts. Use the method, not the numbers, unless the class genuinely matches – and say so.
- **Small classes.** With few comparable cases, report the cases individually rather than a percentile.
- **Unprecedented projects.** For genuinely new technologies, the class is weaker; say so, and widen the range rather than pretending precision.
- **Public sector.** Appropriations, procurement rules and political decision points shape both estimates and incentives. Name them; do not attribute motives to named actors.
- **A sound estimate is a valid result.**

## Combining with other methods

- `bayesian-reviewer` when the base rate is then updated with case-specific evidence.
- `pre-mortem-analyst` to find case-specific risks after the outside view sets the range.
- `sensitivity-analysis` to test which inputs drive a business case.
- `cognitive-bias-reviewer` for the decision process around the estimate.
- `prognosmetodik` when the forecast is of a time series (pupils, cases, population).

## Reference files

- `references/method.md` – the original procedures, reference class choice, data sources, the debate about the iron law, a worked pattern and claims to avoid. Read for standard and deep modes.
- `references/limitations.md` – what the outside view cannot do; failure modes.
- `templates/reference-class-worksheet.md` – a fill-in worksheet for the standard forecast.
- `references/sources.md` and `references/skillverket-principles.md` – sources and shared principles.
