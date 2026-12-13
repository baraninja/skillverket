# Robust decision making and regret minimisation – method

## Contents

1. Origin and status
2. Deep uncertainty
3. The RDM cycle and XLRM
4. Qualitative stress test without a model
5. Adaptive pathways: signposts, triggers, tipping points
6. Robustness criteria
7. Worked regret table
8. Three meanings of "regret" – keep them apart
9. Licence notes

## 1. Origin and status

- **Lempert, Popper & Bankes (2003)**, *Shaping the Next One Hundred Years* (RAND MR-1626): robust decision methods for long-term policy analysis – test near-term strategies against a large ensemble of plausible futures using computer models; use visualisation and statistics to find the conditions under which strategies fail; seek adaptive strategies.
- **RAND research brief RB-9701 (2013)**: RDM starts from a proposed plan, runs models across many assumptions and identifies "clusters of scenarios that illuminate the policies' vulnerabilities"; robust strategies are those "that perform well over a wide range of futures and that better manage surprise".
- **Marchau, Walker, Bloemen & Popper (eds, 2019)**, *Decision Making under Deep Uncertainty* (Springer, open access, CC BY): overview of RDM, Dynamic Adaptive Planning, Dynamic Adaptive Policy Pathways, Info-Gap and engineering options analysis.
- **Haasnoot et al. (2013)**: Dynamic Adaptive Policy Pathways – sequences of actions with tipping points, signposts and triggers (Rhine Delta water management).

Evidence class: **established practice** – documented methods and applications, few comparative evaluations.

## 2. Deep uncertainty

Deep uncertainty is present when the parties to a decision do not know, or cannot agree on, (a) the models that relate actions to outcomes, (b) the probability distributions of key inputs, or (c) how to value outcomes (Marchau et al. 2019, paraphrased). Signals: forecasts have repeatedly been wrong; experts disagree fundamentally; structural change (technology, policy, climate) makes history a weak guide.

If uncertainty is not deep – reasonable probabilities exist – a decision tree with sensitivity analysis is usually more informative.

## 3. The RDM cycle and XLRM

1. **Decision framing** with stakeholders: goals, thresholds, strategies, uncertainties.
2. **XLRM**: X – uncertain exogenous factors; L – policy levers; R – relationships (model); M – measures.
3. **Evaluate strategies across many futures** (with a model: hundreds to thousands of cases).
4. **Vulnerability analysis**: find the combinations of X under which a strategy misses its thresholds ("scenario discovery").
5. **Trade-off analysis**: compare strategies by robustness and cost.
6. **New futures and strategies**: improve strategies with hedges and adaptivity; iterate.

## 4. Qualitative stress test without a model

When no model exists (the usual case for the skill):

- Pick the two to four most influential uncertain factors with plausible ranges.
- Build futures from combinations of their high and low ends (2–4 factors → 4–16 combinations; prune implausible or redundant ones), plus any existing scenarios.
- Rate the strategy per future against each threshold: meets / borderline / fails, with a reason.
- Describe vulnerabilities as conditions.
- State the limits: coverage is coarse, interactions are judged rather than computed, and imagination bounds the futures. Recommend modelling for high-stakes decisions where data allow.

## 5. Adaptive pathways: signposts, triggers, tipping points

| Term | Meaning | Example |
|---|---|---|
| Tipping point | Condition under which an action no longer meets its objectives | School capacity exceeded in the area |
| Signpost | Indicator monitored to see whether a vulnerability is developing | Number of preschool children; building permits issued |
| Trigger | Pre-agreed value of a signpost that starts a predefined action | Preschool numbers above a set level two years running → start stage 2 |
| Pathway | Sequence of actions, with points where one can switch | Modular extension → second school → re-zoning |

Practical rules: signposts must be measurable and available early enough to act (lead time); triggers must be agreed in advance and tied to someone responsible; the actions they start should be prepared (designs, procurement routes) so that switching is realistic.

## 6. Robustness criteria

| Criterion | Question | Needs probabilities? |
|---|---|---|
| Satisficing / domain criterion | In how many plausible futures does the strategy meet the thresholds? | No |
| Maximin | Which strategy has the best worst case? | No |
| Minimax regret (Savage 1951) | Which strategy has the smallest maximum shortfall compared with the best strategy in each future? | No |
| Expected value with ranges | Which is best on average, under a range of probability assumptions? | Rough |

Report more than one where they differ; the disagreement is itself informative.

## 7. Worked regret table

Fictional example: three options for a health centre, three futures, outcome on a 0–10 scale (higher = better; judgments labelled as assumptions).

Outcomes:

| Option | Slow growth | Moderate | Fast growth |
|---|---|---|---|
| Small | 8 | 6 | 2 |
| Medium + option to extend | 6 | 7 | 6 |
| Large | 3 | 6 | 9 |

Best per column: 8, 7, 9.

Regret (best in column − outcome):

| Option | Slow | Moderate | Fast | Max regret |
|---|---|---|---|---|
| Small | 0 | 1 | 7 | 7 |
| Medium + option | 2 | 0 | 3 | 3 |
| Large | 5 | 1 | 0 | 5 |

Minimax regret → Medium + option (max regret 3). Maximin (best worst case: Small 2, Medium 6, Large 3) → also Medium. The criteria agree, so the choice is robust to the choice of criterion. Then check: adding a fourth option (for example "Very large") could change the best-in-column values and so the regrets; re-run if options change.

## 8. Three meanings of "regret" – keep them apart

| Concept | Source | Type | Use in the skill |
|---|---|---|---|
| Minimax regret | Savage, "The Theory of Statistical Decision", JASA 1951. Savage called the measure "loss"; "regret" was a later name | Formal decision criterion | Regret table for organisational decisions without probabilities |
| Regret theory | Loomes & Sugden, Economic Journal 1982 (also Bell 1982; Fishburn) | Descriptive theory of choice | Explains why people may prefer options that avoid regret; not a prescription |
| "Regret minimization framework" | Jeff Bezos, Academy of Achievement interview, 4 May 2001 | Personal heuristic | Mention only to distinguish; it concerns personal life choices (imagining oneself at 80) |

Verified wording (Academy of Achievement transcript): Bezos describes the framework he used as what he called – "which only a nerd would call" – a "regret minimization framework". Quote only this fragment, if at all; paraphrase the rest.

## 9. Licence notes

*Decision Making under Deep Uncertainty* (2019) is open access under a Creative Commons Attribution licence (CC BY); figures and text may be reused with attribution, but the skill paraphrases rather than reproduces. RAND publications are free to read but copyrighted; paraphrase with reference.
