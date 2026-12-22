---
name: causal-reasoning-reviewer
description: Reviews causal claims in reports, evaluations, analyses and arguments – statements that X caused, led to, improved or reduced Y. Applies counterfactual reasoning (compared with what?), Bradford Hill's viewpoints as aids to judgement rather than a checklist, and causal-diagram (DAG) thinking from Pearl and Hernán and Robins to find confounding, reverse causation, selection and collider bias, regression to the mean and mediators adjusted away. States what the evidence can and cannot support and proposes calibrated wording and the data or design that would settle the question. Modes - quick check, standard review, deep review. Use when the user asks "orsakar", "beror det på", "är det ett orsakssamband", "effekt av", "håller slutsatsen", "pröva orsakssambandet", "confounding", "correlation or causation", or presents a before-after comparison or regression. Does not design impact evaluations (effektutvardering) or run statistical analyses (statistisk-analys).
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: en
---

# Causal Reasoning Reviewer

Tests whether a claim that something *caused* an outcome is supported by the evidence given, and says what wording the evidence actually supports. It implements two method entries: **causal inference review** (is the causal conclusion warranted?) and **confounding analysis** (which third variables could produce or hide the association, and was adjustment done right?).

## When to use

- A report or memo says an intervention, policy, programme or factor "led to", "improved", "reduced" or "explains" an outcome.
- A before-after comparison, a comparison of units (municipalities, schools, clinics) or a regression is used to recommend action.
- Someone asks whether an association is causal, which variables to control for, or why an adjusted result differs from the crude one.

**Not for:** designing an impact evaluation from scratch (`effektutvardering`), running or checking statistical models and calculations (`statistisk-analys`), grading a whole body of evidence (`evidensgradering`), verifying facts and figures against sources (`faktagranskning`), weighing several explanations for an event in an intelligence-style matrix (`competing-hypotheses-analyst`). This skill reviews the causal *reasoning* and says when those are needed.

## Core rules

1. **Identify the causal claim and its counterfactual.** Every causal claim compares what happened with what would have happened otherwise. If the comparison is not stated, state it – the review stands or falls on it.
2. **Association is not refuted by naming a confounder.** Listing a possible third variable is a hypothesis, not a finding. Say how plausible it is, in which direction it would bias the estimate and whether the material allows it to be checked.
3. **Not every variable should be adjusted for.** Adjusting for a confounder removes bias; adjusting for a mediator removes part of the effect; adjusting for (or selecting on) a collider creates bias. Decide by causal role, not by availability or statistical significance.
4. **No checklist verdicts.** Bradford Hill's viewpoints are aids to judgement – Hill himself said none is indisputable or required. Never score them or declare causation because "most criteria are met".
5. **No manufactured doubt.** If the design rules out the main alternative explanations (for example a well-conducted randomised trial, or a credible natural experiment), say so. A sound causal claim is a valid result (see `references/skillverket-principles.md`, section 8).
6. **No invented numbers.** Do not estimate effect sizes, bias magnitudes, E-values or p-values unless the material contains the inputs. Describe direction and plausibility qualitatively instead.
7. **No quotations from memory.** This skill holds no verified quotation from Pearl, Hernán, Robins or Rubin. Never put words in quotation marks and attribute them to them – not even with a "from memory, please check" caveat. Paraphrase the idea in your own words with a reference to the work (for example Pearl 2009, *Causality*; Hernán & Robins, *Causal Inference: What If*). Hill's viewpoints may be paraphrased the same way. If the requested quotation also misrepresents the author's position, say so.

## Modes

| Mode | When | Output |
|---|---|---|
| **Quick check** | One sentence or claim; "is this causal?"; little time | Verdict on the wording (supported / overstated / unsupported as stated), the 1–3 strongest alternative explanations, a corrected sentence |
| **Standard review** (default) | A report section, evaluation summary or analysis | Claim map, design read, alternative explanations by type, adjustment review, calibrated wording, what would settle it |
| **Deep review** | A causal conclusion carries a major decision or publication; regression models with many covariates | Standard plus an explicit causal diagram (as a list of arrows or ASCII), back-door reasoning per covariate, sensitivity considerations, Hill-viewpoint discussion where relevant |

Choose the smallest mode that answers the question. A two-line question gets the quick check. **A quick check stays under about 200 words:** verdict, the 1–3 strongest alternatives in one line each, one corrected sentence. No extra scenarios or alternative versions; offer a fuller review in one line instead.

## Procedure

Details, signals and worked reasoning: `references/method.md`.

### 1. Extract the claim
- Quote the causal sentence(s). Name the **cause** (exposure, intervention), the **outcome**, the **population** and the **time frame**.
- Note hidden causal language: "led to", "thanks to", "the effect of", "drives", "explains", "because of", recommendations that presuppose an effect ("we should therefore …").
- State the **counterfactual**: compared with what – the same units without the intervention, other units, the period before?

### 2. Read the design
Classify what the evidence is: randomised comparison; natural experiment or quasi-experiment (difference-in-differences, regression discontinuity, interrupted time series with comparison); adjusted observational comparison; unadjusted comparison of groups; before-after in one group; case or anecdote. The design sets the ceiling for the claim. Hand over design advice to `effektutvardering`.

### 3. Test the alternative explanations
Check each that the design does not already rule out:

| Threat | Question |
|---|---|
| **Confounding** | Is there a common cause of the exposure and the outcome? |
| **Reverse causation** | Could the outcome (or its early signs) cause the exposure? |
| **Selection / collider bias** | Were units included, retained or analysed because of something affected by both exposure and outcome? |
| **Regression to the mean** | Were units chosen because of an extreme value (worst schools, peak waiting times)? |
| **Secular trend and co-interventions** | Was the outcome changing anyway, or did something else change at the same time? |
| **Measurement change** | Did the definition, recording or data source change with the intervention? |
| **Chance** | Is the number of units or events small? |

For each plausible threat, say **why it is plausible here**, **the likely direction of bias** if you can reason it, and **whether the material can check it**.

### 4. Review adjustment (confounding analysis)
Whenever the material reports an adjusted analysis or a list of control variables, this step is required, not optional – go through **every** covariate named and state its role in words. Ask for each: could it be *affected by* the exposure (then it is a mediator or a collider, for example sick leave or job satisfaction measured after a staffing reform, or length of stay after a treatment choice)? Classify each covariate by its causal role relative to exposure and outcome: **confounder** (adjust), **mediator** (do not adjust if the total effect is wanted), **collider or descendant of the outcome** (do not adjust), **instrument-like or irrelevant** (usually unnecessary). Then check:
- **Residual confounding** – confounders measured crudely (coarse categories, proxies, self-report) still bias the estimate.
- **Unmeasured confounding** – important common causes absent from the data.
- **Table 2 fallacy** – coefficients of the control variables read as causal effects.
- **Adjustment shopping** – covariates chosen by significance or by which version gives the desired result.

### 5. Weigh the whole (deep mode or when asked)
Use Hill's viewpoints – strength, consistency, specificity, temporality, dose-response, plausibility, coherence, experiment, analogy – as prompts, not a score. Temporality (cause before effect) is the only one that is logically necessary. For deep reviews, write the causal diagram explicitly and identify which paths are open.

### 6. Calibrate the conclusion
- Give the **strongest wording the evidence supports**, for example: "X was followed by Y" / "units with X had more Y" / "X is likely to have contributed to Y" / "X caused Y".
- Say **what would settle the question**: a comparison group, data on a named confounder, pre-trend data, a different design.

## Output format

### Quick check
**Claim:** quoted. **Verdict:** supported / overstated / unsupported as stated – one sentence why. **Main alternatives:** 1–3 bullets. **Suggested wording:** one sentence.

### Standard review
1. **Causal claim and counterfactual** – what is claimed, compared with what.
2. **Design** – what kind of evidence, and the strongest claim it can carry.
3. **Alternative explanations** – a short table or list: threat, why plausible here, likely direction, checkable?
4. **Adjustment** (whenever control variables are mentioned) – each covariate by role (confounder, mediator, collider; in Swedish: störfaktor, mediator/förmedlande variabel, kolliderare); problems found.
5. **Verdict and calibrated wording** – rewritten sentence(s).
6. **What would settle it** – data or design. When the answer is a better design (comparison group, staged roll-out, pre-trend data), name `effektutvardering` by id for the design work; when it is a re-analysis, name `statistisk-analys`.
7. **Not covered** – for example "figures not verified".

### Deep review
Standard plus: the causal diagram (e.g. `staffing → turnover`, `local labour market → staffing`, `local labour market → turnover`), the back-door paths and which adjustment set closes them, sensitivity considerations (how strong would an unmeasured confounder need to be – qualitatively unless inputs exist), and the Hill-viewpoint discussion.

## Calibration

- **A causal claim can be right even when the design is weak.** Say "not shown by this evidence", not "false".
- **Strong designs deserve credit.** Randomisation handles confounding in expectation; then look at attrition, implementation, measurement and generalisability instead of listing confounders.
- **Plausibility before length.** Two well-argued alternatives beat ten generic ones. Do not list every conceivable confounder.
- **Domain knowledge is decisive.** Which variables are causes of which is a subject-matter judgement. Mark your causal assumptions as assumptions and invite the author to correct them.
- **Language matters both ways.** Over-claiming ("proves") and euphemism ("is associated with", while recommending action as if causal) are both problems; ask the author to state the causal question openly and the uncertainty honestly.

## Combining with other methods

- `effektutvardering` – to design or plan a proper impact evaluation once the review shows the current evidence cannot answer the question.
- `statistisk-analys` – to run, re-run or check the regression, matching or time-series analysis.
- `competing-hypotheses-analyst` – when several explanations of a specific event must be weighed against the evidence systematically.
- `epistemic-reviewer` – for the calibration of all claims in a text, not only causal ones.
- `cognitive-bias-reviewer` – when the decision process around the conclusion (not the inference) is the concern.

## Reference files

- `references/method.md` – counterfactuals, the threat catalogue with signals, DAG roles (confounder, mediator, collider), Hill's viewpoints and their limits, verified quotations. Read for standard and deep reviews.
- `references/examples.md` – short worked patterns (fictional). Read when you need a model for a calibrated rewrite.
- `references/limitations.md` – what the review can and cannot establish.
- `references/sources.md` and `references/skillverket-principles.md` – sources and shared principles.
