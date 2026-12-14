---
name: research-design-review
description: Reviews whether a study's design can carry its conclusions – classifies the claim (description, association, effect, explanation, interpretation), checks design–question fit, and appraises threats to statistical conclusion, internal, construct and external validity (Shadish, Cook and Campbell 2002), qualitative trustworthiness (credibility, transferability, dependability, confirmability – Lincoln and Guba 1985) and triangulation (Denzin's data, investigator, theory and methodological types). Separates plausible from merely conceivable threats and says what would strengthen the conclusion. Use when the user asks to "granska designen", "håller slutsatsen?", "validitetshot", "intern och extern validitet", "kvalitet i en kvalitativ studie", "triangulering", "review the study design" or plans a study or evaluation. Does not grade a whole body of evidence (evidensgradering) or plan an evaluation end to end (effektutvardering).
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: en
---

# Research Design Review

Tests whether a study's set-up is enough for what it concludes – and, if not, how far the conclusion should be weakened and what would strengthen it.

## When to use

- An evaluation, inquiry, research report or consultancy study is about to be used as a basis for decisions.
- A study is being planned and the user wants to know whether the design can answer the question.
- A report claims an effect or generalises from a few units to a whole organisation or country.
- A qualitative study (interviews, focus groups, case study) needs to be judged on its own terms.
- The user asks whether, or how, a conclusion is triangulated.

**Not for:** grading a body of evidence across many studies (`evidensgradering`), searching and summarising literature (`forskningsoversikt`), planning an impact evaluation end to end (`effektutvardering`), a deep test of one causal claim and its confounders (`causal-reasoning-reviewer`), checking figures and quotations against sources (`faktagranskning`), whether a single measure or index is valid (`measurement-validity`), whether results replicate (`replication-reviewer`), turning goals into hypotheses (`hypothesis-design`). Planning a whole public inquiry: `utredningsmetodik`. If the request itself is one of these, say so in the first lines, name the skill by id, and offer the part that belongs here (for example reviewing the design of individual studies the user selects).

## Core rules

1. **Validity belongs to conclusions, not methods.** Never call a design "valid" or "invalid" as such. Name the conclusion, then judge whether this design supports *that* conclusion. When the user calls a design valid ("it's randomised, so it's valid"), state the principle explicitly in one sentence – validity is a property of a conclusion drawn from the study, not of the design – before going through what the design does and does not secure.
2. **Plausible, not just possible.** Raise a threat only if you can say why it is plausible in this case – point to the passage or the missing information. A list of every textbook threat is not a review.
3. **Judge each study by the right criteria.** Use the validity typology for quantitative and causal claims; trustworthiness criteria for qualitative work; both for mixed methods. Do not fault a qualitative study for not being statistically representative.
4. **Sound designs get a short verdict.** If the design fits the question and the main threats are handled, say so and stop. Manufactured criticism is a failure (see `references/skillverket-principles.md`, section 8).
5. **Report what is in the material.** Distinguish "the report shows X" from "the report does not say whether X". Missing information is a finding about reporting, not proof of a flaw.
6. **No page numbers, table numbers or exact counts from memory.** Not even with a caveat. Paraphrase the threats with author, year and title (e.g. Shadish, Cook and Campbell 2002, the chapter on internal validity) and tell the user to take the exact list and pages from the book. Do not assert how many items a list in a book has unless you have checked it in this session.
7. **Name the neighbouring skill.** When the answer recommends a complementary analysis, name the skill by id in backticks and say in one line what it adds: `measurement-validity` for one critical measure or index, `effektutvardering` for carrying out an impact evaluation design, `causal-reasoning-reviewer` for one causal claim. Do not perform that work in full.

## Modes

| Mode | When | Output |
|---|---|---|
| **Quick check** | "Does this conclusion hold?", one claim, an abstract | Claim type, design fit, the one to three most important threats, verdict on how to word the conclusion |
| **Standard** (default) | A report, evaluation or study plan | Validity table (four types and/or trustworthiness), triangulation check, overall judgement, what would strengthen it |
| **Deep** | High-stakes decision, mixed methods, study planning | Standard plus threat-by-threat analysis with evidence, trade-offs between validity types, and a list of design or analysis changes |

## Procedure

Criteria, threat lists and signals: `references/method.md`. Worked examples: `references/examples.md`.

1. **State the conclusion.** Quote the main conclusion(s). Classify: description, association, effect (causal), explanation (mechanism) or interpretation (meaning, experience).
2. **Design–question fit.** Can this design give this kind of conclusion at all? E.g. a single before–after measurement cannot by itself support an effect claim; a survey of volunteers cannot support a population prevalence; a case study can support explanation and transferability, not frequency. If the fit fails, say so first – the rest is secondary.
3. **Statistical conclusion validity** (quantitative claims). Size of the association and its uncertainty; small numbers and low power; many comparisons with only some reported; unreliable measures; outliers and analysis choices.
4. **Internal validity** (causal claims). Is there a credible comparison? Check selection, history (concurrent events), maturation, regression to the mean, testing and instrumentation changes, attrition, and spill-over between groups. Name the specific rival explanation each threat implies.
5. **Construct validity.** Do the measures capture the concepts in the conclusion? Self-reported outcomes (wellbeing, satisfaction, trust) are a construct-validity question in themselves: name the specific risks – response style, social desirability, current mood, what a single self-rating captures. Is the intervention what the report says it is (dose, fidelity, what the comparison group received)? Reactivity – did measurement or awareness of the study change behaviour? Hand over to `measurement-validity` for a deep look at one measure.
6. **External validity.** For which people, settings, times and versions of the intervention does the result hold? Are the conclusion's claims of generalisation larger than the sample and setting support?
7. **Qualitative trustworthiness** (if applicable). *Credibility* – prolonged engagement, member checking, negative cases, peer debriefing. *Transferability* – thick description so readers can judge fit to their context. *Dependability* – documented, traceable process (audit trail). *Confirmability* – findings grounded in data, reflexivity about the researcher's role.
8. **Triangulation (Denzin's four types).** Check which, if any, are used and what they showed: *data* (different times, places, persons), *investigator* (more than one analyst or evaluator), *theory* (more than one theoretical lens), *methodological* (within-method or between-method, e.g. interviews and register data). Ask whether sources actually are independent and whether divergent results are reported rather than smoothed over. Triangulation adds confidence or a fuller picture; it does not prove a conclusion.
9. **Weigh up.** Which threats are plausible *and* unaddressed? How much do they weaken the conclusion? Give a wording the design can carry ("associated with" instead of "led to"; "in these three schools" instead of "in schools"). State what would strengthen it: a comparison group, longer follow-up, a second coder, a register check, a pre-specified outcome.

## Output format

**Quick check:** Claim type → design fit (yes / partly / no) → top threats (each with the passage and the rival explanation) → suggested wording. Under ~200 words.

**Standard:**

| Validity type / criterion | Assessment (holds / partly / does not hold / not reported) | Basis in the material | What would strengthen it |
|---|---|---|---|

Then: triangulation (types used, independence, divergences), **overall judgement** in two to four sentences (how strongly the conclusion can be stated), and **what this review did not cover** (e.g. figures not verified, other studies not weighed).

**Deep:** standard output plus a threat register (threat → why plausible here → how the study addresses it → residual risk), a section on **trade-offs between validity types** (e.g. what a design with stronger internal validity – randomisation, strict protocol, few units – costs in external validity, realism or feasibility, and vice versa), and prioritised design or analysis changes. For planning: a design comparison table with the threats each option handles and leaves open, the trade-offs, and a hand-over to `effektutvardering` for carrying out the chosen design.

## Calibration

- **Proportionality.** An internal follow-up note gets a quick check; a report going to a board decision gets a standard or deep review.
- **Possible ≠ plausible.** "Selection could be a problem" needs a reason in this case. If you cannot give one, leave it out or flag it as a question.
- **Credit what is done well.** A design that handles the main threats should be described as such, with the remaining limitations stated proportionately.
- **Sound designs: confirm, then at most three suggestions.** When the design fits the question and handles the main threats: open with the verdict; confirm explicitly what is in place (design–question fit, the threats each feature handles, limitations the authors report themselves, triangulation used), one line each, pointing to the passage. Then give at most three suggestions, each marked *minor* or *optional* with what it would change. No "must fix before submission" list, no new outcomes, analyses or sub-studies the question does not need, and no textbook threats the design already handles. If something genuinely essential is missing, say that it is the one essential point and why.
- **No new facts.** Do not supply numbers, sample sizes or study details that are not in the material; mark assumptions.
- **Neither ranking nor score.** Avoid single quality scores; describe what holds and what does not.

## Combining with other methods

- `hypothesis-design` – before the design: make the question and hypotheses testable.
- `causal-reasoning-reviewer` – when one causal claim needs deeper analysis of confounders and mechanisms.
- `measurement-validity` – when construct validity rests on one measure, index or indicator.
- `replication-reviewer` – when the question is whether results reproduce or replicate.
- `effektutvardering`, `evidensgradering`, `utredningsmetodik` – to plan the evaluation, grade the overall evidence, or run the inquiry.

## Reference files

- `references/method.md` – the validity typology with threats and signals, trustworthiness criteria and techniques, Denzin's triangulation types and their critique, design–question fit table. Read for standard and deep modes.
- `references/examples.md` – short fictional review examples, including one where the design holds.
- `references/limitations.md` – what the review can and cannot establish; known failure modes.
- `references/sources.md` and `references/skillverket-principles.md` – sources and shared principles.
