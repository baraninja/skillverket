# Causal reasoning review – method, criteria and verified sources

## Contents

1. What the review is (and is not)
2. Counterfactual thinking
3. Causal roles in a diagram: confounder, mediator, collider
4. Threat catalogue with signals
5. Adjustment review (confounding analysis)
6. Bradford Hill's viewpoints and their limits
7. Calibrated wording ladder
8. Quotations and attributions

## 1. What the review is (and is not)

A structured review of the reasoning from evidence to a causal conclusion. It draws on three established traditions: the **potential-outcomes (counterfactual)** framework from statistics and epidemiology (Rubin; Holland 1986; Hernán & Robins, *Causal Inference: What If*), **causal diagrams** (directed acyclic graphs, DAGs; Pearl 2009; Greenland, Pearl & Robins 1999), and **Bradford Hill's viewpoints** (1965) for judging observational evidence. The formal theory is well established; the review procedure is a structured application of it and has not itself been evaluated in controlled studies.

It does not estimate effects, re-run analyses or design evaluations. It finds where the claim outruns the evidence and what would close the gap.

## 2. Counterfactual thinking

- A causal effect of X on Y for a unit is the difference between the outcome with X and the outcome without X *for the same unit at the same time*. Only one of these is ever observed – Holland (1986) called this the fundamental problem of causal inference.
- All causal evidence therefore rests on a **comparison that stands in for the missing counterfactual**: a randomised control group, a comparable unit, the same unit earlier, a modelled trend. The review asks: *is the comparison a credible stand-in?*
- **Target trial thinking** (Hernán & Robins; Hernán 2018): describe the randomised trial you would ideally run – who is eligible, what is compared, when follow-up starts, which outcome. Then ask where the actual data depart from it. This makes vague causal questions precise and exposes design problems such as immortal-time bias or comparing users with non-users at different starting points.
- Make the causal question explicit. Hernán (2018) argues that hiding a causal aim behind "association" language does not make the analysis better; it makes the question vaguer. The opposite error – causal language for a design that cannot carry it – is equally common in reports.

## 3. Causal roles in a diagram

Write the assumed causal structure as arrows (A → B means A affects B). Three structures matter most:

| Structure | Pattern | Consequence |
|---|---|---|
| **Confounder** | X ← C → Y | C opens a non-causal ("back-door") path between X and Y. Adjusting for C closes it. |
| **Mediator** | X → M → Y | M carries part of the effect. Adjusting for M removes that part; do it only if the direct effect is the question, and then beware of mediator–outcome confounding. |
| **Collider** | X → K ← Y (or K affected by causes of X and Y) | The path is closed by default. Conditioning on K – adjusting, stratifying, or *selecting the sample* on K – opens it and creates a spurious association (Elwert & Winship 2014; Hernán et al. 2004). |

Rules of thumb: do not adjust for anything caused by the exposure (mediators, colliders) when estimating the total effect; do not adjust for descendants of the outcome; an adjustment set should block every back-door path without opening new ones (Pearl's back-door criterion; Greenland, Pearl & Robins 1999).

**Selection as a collider.** Studying only people who applied, stayed, were hospitalised, responded to a survey or were referred conditions on a variable that may be affected by both exposure and outcome. Classic signal: a surprising protective or reversed association that appears only in a selected group.

## 4. Threat catalogue with signals

| Threat | Signals in a text | Questions to ask |
|---|---|---|
| Confounding | Comparison of units that differ in many ways ("municipalities with X have better Y") | What common causes plausibly drive both? Were they measured? |
| Reverse causation | Exposure measured at the same time as or after the outcome; exposure that people choose in response to early symptoms | Which came first? Could early signs of Y lead to X? |
| Selection / collider | Analysis restricted to participants, completers, respondents, admitted patients | What determined inclusion, and could it depend on X and Y? |
| Regression to the mean | Units picked because they were worst/best; "after the intervention the worst schools improved" | Would the extreme units have moved toward the average anyway? Is there a comparison group selected the same way? (Barnett et al. 2005) |
| Secular trend / co-intervention | Single before-after comparison; national reforms in the same period | Was Y already changing? What else changed? Are there pre-period data? |
| Measurement change | New IT system, new definitions, new reporting incentives | Is the change in Y a change in recording? |
| Chance | Few units, few events, many comparisons | How many observations? Was the comparison chosen after seeing the data? |
| Generalisability | Effect found in pilots, volunteers, special settings | Does the claim extend beyond the population studied? |

## 5. Adjustment review (confounding analysis)

1. **List covariates** and assign each a role (confounder, mediator, collider, proxy, irrelevant) with a one-line reason. Mark the role as an *assumption* when it rests on your subject-matter reasoning.
2. **Missing confounders.** Which common causes are absent? Unmeasured confounding cannot be removed by any amount of modelling of the measured variables.
3. **Residual confounding.** A confounder measured coarsely or with error is only partly adjusted for. Simulations show that residual and unmeasured confounding alone can create associations of the size commonly reported in observational studies (Fewell, Davey Smith & Sterne 2007).
4. **Table 2 fallacy.** In a model built to estimate the effect of X, the coefficients of the control variables generally do not estimate their causal effects (Westreich & Greenland 2013). Flag reports that interpret every row of a regression table causally.
5. **Sensitivity.** Ask how strong an unmeasured confounder would need to be to explain the result away. The E-value (VanderWeele & Ding 2017) formalises this for risk ratios; compute it only if the estimate and interval are given, and present it as a sensitivity indicator, not as proof of robustness. Otherwise reason qualitatively.
6. **Effect modification vs confounding.** A variable can change the size of the effect across groups (modifier) without confounding it. Different questions, different handling.

## 6. Bradford Hill's viewpoints and their limits

In his 1965 lecture Austin Bradford Hill listed nine aspects of an association to consider before deciding that it is causal: **strength, consistency, specificity, temporality, biological gradient (dose–response), plausibility, coherence, experiment, analogy**.

How to use them:
- As **prompts** for what to look for and what would strengthen or weaken the case.
- **Temporality** is the only one that is logically necessary. **Experiment** (does changing the exposure change the outcome?) is often the most informative.
- **Strength** is evidence against confounding only to the extent that a confounder would have to be implausibly strong to explain it; weak associations can be causal and strong ones confounded.
- **Specificity** is weak evidence – many causes have many effects.
- **Plausibility and analogy** depend on current knowledge and the reviewer's imagination.

Limits: Hill presented viewpoints, not criteria, and explicitly denied that any of them is indispensable or decisive. Scoring them ("6 of 9 criteria met") misrepresents him. Modern causal inference adds what Hill's list lacks: an explicit counterfactual, explicit causal structure, and the distinction between confounding and selection.

## 7. Calibrated wording ladder

From weakest to strongest; choose the highest rung the design supports.

1. "Y changed after X was introduced." (time order only)
2. "Units with X had higher/lower Y." (association)
3. "The difference remained after accounting for A and B." (adjusted association; name what was not accounted for)
4. "X is likely to have contributed to Y; alternative explanations C and D cannot be ruled out." (judgement from several lines of evidence)
5. "X caused an estimated change in Y of …" (credible design: randomisation or a strong quasi-experiment with checked assumptions)

Recommendations should match the rung. A rung-2 finding can justify a better evaluation or a cautious pilot; it rarely justifies scaling up as if the effect were known.

## 8. Quotations and attributions

**Verified:**

- Hill (1965): "None of my nine viewpoints can bring indisputable evidence for or against the cause-and-effect hypothesis and none can be required as a sine qua non." – *Proceedings of the Royal Society of Medicine* 58:295–300; wording checked as quoted in Wakeford (2015). Use it to stop checklist scoring.

**Use with care:**

- "Correlation does not imply causation" is a proverb, not a method. It is true but unhelpful on its own: the review must say *which* non-causal explanation is plausible and how to check it.
- "Hill's criteria" – common, but Hill called them viewpoints. Prefer "Bradford Hill's viewpoints (often called criteria)".
- Do not attribute specific rule wordings to Pearl, Hernán or Robins unless quoted from their texts; describe their methods in your own words.
