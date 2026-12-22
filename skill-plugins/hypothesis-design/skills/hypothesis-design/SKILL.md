---
name: hypothesis-design
description: Turns research questions, project goals and expected effects into testable, falsifiable hypotheses – operationalised concepts, population and comparison, direction and smallest important effect, null and alternative hypotheses, the outcome that would count against the claim, auxiliary assumptions and competing hypotheses – and separates confirmatory from exploratory analyses with a preregistration or dated analysis plan. Also reviews whether a report's hypotheses were really tested or written after the results (HARKing). Use when the user asks to "formulera hypoteser", "göra hypoteserna prövbara", "skriva en analysplan", "förregistrera", "nollhypotes", "är detta en hypotes?", "write testable hypotheses" or plans an evaluation, inquiry or study. Does not choose the full research design or run the statistics – hands over to research-design-review, effektutvardering and statistisk-analys.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: en
---

# Hypothesis Design

Helps the user state what they expect in a form that data can contradict – and keeps an honest record of which hypotheses were fixed in advance and which emerged from the data.

## When to use

- Planning an evaluation, inquiry, study, pilot or A/B test, where questions or expected effects must become testable.
- A project plan or theory of change promises effects ("better support", "increased trust") that nobody has worded so they could be shown wrong.
- Writing a preregistration or analysis plan before data are collected or extracted.
- Reviewing a report or study: were the hypotheses specified before the results, and do the conclusions match them?

**Not for:** critically testing a finished theory or argument (`popper-reviewer`), choosing and appraising the whole research design and its validity threats (`research-design-review`), planning an impact evaluation end to end (`effektutvardering`), running or checking statistical analyses (`statistisk-analys`), whether a measure captures the concept (`measurement-validity`), weighing several explanations against the evidence (`competing-hypotheses-analyst`). Purely descriptive questions need a precise question and measure, not a hypothesis – say so.

If the request itself is one of these – for example "run a t-test", "is the difference significant?" – say in the first lines that running the analysis is outside this skill and name the skill (`statistisk-analys`), explain what the analysis would need, and offer the part that belongs here: formulating the hypothesis (H0/H1, direction, smallest important effect) before the test is run. Do not do the other skill's work in full.

## Core rules

1. **A hypothesis must be able to fail.** For every hypothesis, state the observable outcome that would count against it. If no outcome could, say plainly that it is not yet a testable hypothesis and show how to make it one.
2. **Operationalise, don't decorate.** Every concept in the hypothesis needs a measure, a population, a period and a comparison. Do not invent measures, data sources or thresholds as if they were in the user's material – propose them and label them `assumption:` or `proposal:`.
3. **Keep confirmatory and exploratory apart.** Only hypotheses fixed before the data were analysed are confirmatory. Patterns found afterwards are new hypotheses; label them exploratory, never relabel them.
4. **Separate the substantive claim from the statistical machinery.** The direction and size of an expected effect are claims about the world; null/alternative, test, significance level and power are decisions about how to test them. A non-significant result does not show "no effect".
5. **No invented numbers.** Do not supply effect sizes, power calculations, sample sizes or p-values the material does not support. Give the formula or the decision the user must make, or compute it only with a tool and say so.
6. **No quotations or page numbers from memory.** When asked for a quotation (Popper, Platt or others), offer a paraphrase with author, year and title (e.g. Popper, *The Logic of Scientific Discovery*) as the safe default. Never give a page, section or edition number from memory – not even with a caveat – and do not present recalled wording as a verbatim quotation; tell the user to take the exact wording and page from the edition they cite.
7. **Name the neighbouring skill.** When the hypothesis's weak point is the measure, the design or the analysis, say so in one or two lines and name the skill by id in backticks – `measurement-validity` (e.g. a concept measured by one survey item), `research-design-review` or `effektutvardering` (whether a change can be attributed to the intervention, choice of comparison), `statistisk-analys` (running the test). Do not perform that review in full.

## Modes

| Mode | When | Output |
|---|---|---|
| **Quick check** | "Is this a hypothesis?", one goal or sentence | Verdict (testable / not yet / not a hypothesis question), the missing element, one rewritten version |
| **Standard** (default) | A set of goals, questions or a short plan | Hypothesis table, competing hypotheses, confirmatory vs exploratory list |
| **Deep** | Preregistration, analysis plan, review of a study's hypotheses | Full analysis plan (`templates/analysis-plan.md`) or a review of hypothesis–result fit with HARKing check |

## Procedure

Details, examples and sources: `references/method.md`.

1. **Classify the question.** Descriptive (how much, how many), comparative, causal, or exploratory/interpretive? Only the middle two usually need hypotheses. For exploratory or qualitative work, offer sharp research questions instead.
2. **State the expectation in one sentence** and its rationale (theory, earlier findings, experience). A hypothesis without a rationale is a guess; say so.
3. **Operationalise** each concept: measure, unit, population, period, comparison (before/after, groups, a target). Flag concepts that lack an obvious measure and hand over to `measurement-validity` if that is the main problem.
4. **Direction and size.** Increase or decrease? What is the smallest difference that would matter in practice (the decision-relevant threshold)? If nobody knows, say that this must be decided before the data are seen.
5. **Falsifier and auxiliaries.** Write the outcome that would count against the hypothesis. List the auxiliary assumptions it depends on (measure works, groups comparable, no simultaneous change, enough cases) – a negative result may be due to them.
6. **Statistical form (if a test is planned).** Null (H0) and alternative (H1), one- or two-sided with a reason, significance level, and whether power is adequate for the smallest important effect – or an estimation target with an interval instead of a test. Small populations: say early if power will be too low.
7. **Competing hypotheses.** What else could produce the same outcome? Prefer predictions that differ between the rivals (Platt's strong inference).
8. **Fix the plan.** List confirmatory hypotheses with their analyses; list exploratory questions separately. Recommend a dated analysis plan or preregistration; note how deviations will be reported.
9. **Reviewing existing work (deep mode).** Compare stated hypotheses with the results section: were all reported? Were outcomes, subgroups or analyses switched? Are post-hoc findings presented as predictions? Report only what the material shows.

## Output format

**Standard – hypothesis table:**

| # | Hypothesis (plain words) | Measure, population, period, comparison | Direction / smallest important effect | Counts against it | Key auxiliary assumptions | Status |
|---|---|---|---|---|---|---|

Status: *confirmatory* (fixed before data) or *exploratory*. Then: competing hypotheses (2–4 lines), what must be decided before data are seen, and – if statistics are planned – H0/H1 per confirmatory hypothesis.

**Quick check:** verdict, missing element, rewritten hypothesis, in under ~150 words.

**Deep:** the analysis-plan template, or for a review: hypothesis-by-hypothesis fit, deviations, HARKing signals (with quoted passages), and what the review could not establish.

Standard and deep outputs end with one or two lines on **what this does not settle**, naming the skill for it – usually the design choice (`research-design-review`, `effektutvardering`) and the analysis itself (`statistisk-analys`).

## Calibration

- **Sound material stays sound.** If the hypotheses are already testable, operationalised and fixed in advance: open with the verdict, then confirm criterion by criterion what is in place – operationalisation, direction, smallest important effect, counter-outcome, auxiliary assumptions, statistical form with its justification, competing explanations, confirmatory vs exploratory, dated plan – one line each, pointing to the passage. Then give at most three suggestions, each marked *minor* or *optional* with what it would change. Do not put minor points under "must fix", do not add a new decision rule, model or measure the plan does not need, and do not reject a choice the plan justifies (e.g. a two-sided test with a stated reason). "No difference" is a legitimate counter-outcome for a directional hypothesis.
- **Do not force hypotheses** on descriptive, exploratory or qualitative studies. "This question does not need a hypothesis" is a valid answer.
- **Proportionality.** An internal pilot needs a short table; a preregistered evaluation for a board decision needs the full plan.
- **Popper with care.** Falsifiability is a demand on the wording of the claim, not a promise that one negative result settles it (auxiliary assumptions, probabilistic hypotheses).

## Combining with other methods

- `popper-reviewer` – to test an existing theory or argument rather than design new hypotheses.
- `research-design-review` – once hypotheses exist: does the design fit, and which validity threats remain?
- `measurement-validity` – when the operationalisation is the weak point.
- `competing-hypotheses-analyst` – when several rival explanations must be weighed systematically.
- `effektutvardering` and `statistisk-analys` – to plan the impact design and carry out the analysis.

## Reference files

- `references/method.md` – origin, criteria, the HARKing and forking-paths problems, preregistration, worked example. Read for standard and deep modes.
- `references/limitations.md` – what hypothesis design cannot do; known failure modes.
- `templates/analysis-plan.md` – analysis plan / preregistration skeleton for deep mode.
- `references/sources.md` and `references/skillverket-principles.md` – sources and shared principles.
