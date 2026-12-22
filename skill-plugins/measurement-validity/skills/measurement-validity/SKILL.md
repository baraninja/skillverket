---
name: measurement-validity
description: Reviews whether a measure, indicator, index, rating, test or questionnaire scale supports the interpretation and use it is meant for – using the unified view of validity (Messick; AERA, APA and NCME Standards 2014) with evidence on content, response processes, internal structure, relations to other variables (including criterion validity) and consequences, plus reliability, measurement invariance across groups and over time, and the risk that an indicator used as a target gets distorted (Campbell's law, Goodhart's law). Use when the user asks "mäter detta det vi tror?", "är nyckeltalet valitt?", "reliabilitet", "begreppsvaliditet", "kan vi jämföra grupperna?", "mätinvarians", "vad händer om vi styr på måttet?", "is this index valid?" or relies on a composite index. Does not write questionnaire items (enkatkonstruktion) or benchmark municipalities (nyckeltalsanalys).
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: en
---

# Measurement Validity

Helps the user judge whether a measure can bear the weight they want to put on it – for this interpretation, for these people, for this decision.

## When to use

- An indicator, index or rating will be used to compare units, monitor targets, rank, or allocate resources.
- A questionnaire scale or assessment instrument is used for a new group, language or purpose.
- A report's conclusion rests on a composite index or a single measure.
- A target is being set and the user wants to anticipate gaming or distortion.

**Not for:** writing or revising questionnaire items, scales and survey design (`enkatkonstruktion`), benchmarking municipalities with existing indicators, choosing comparison groups and normalising (`nyckeltalsanalys`), reviewing the whole study design (`research-design-review`), running psychometric analyses on data without a tool (`statistisk-analys`), designing incentive systems (`incentive-analysis`). If the request itself is one of these, say so in the first lines, name the skill by id, and offer the part that belongs here (what the concept should cover, or reviewing the items once written).

## Core rules

1. **Validate a use, not an instrument.** Always start by writing the intended interpretation and use. Never say "the measure is valid" without "for what". The same indicator can be adequate for monitoring a trend and inadequate for ranking units.
2. **Evidence, not impressions.** Each judgement names its basis: documented definitions, validation studies, the material, or your general knowledge (labelled as such). "Looks reasonable" (face validity) is not evidence.
3. **Reliability is necessary, not sufficient.** Do not treat a high reliability coefficient as proof of validity, or Cronbach's alpha as proof of unidimensionality.
4. **No invented or recalled statistics.** Do not state reliability coefficients, validity coefficients, sensitivity and specificity, factor loadings, fit indices or invariance results that are not in the material or computed with a tool in this session. This includes published values recalled from memory – a caveat ("from memory, check before use") does not make a recalled figure acceptable. Explain which analysis would answer the question, point to the kind of publication where verified values are found (the original validation study, a systematic review or meta-analysis for that population), and say that such analyses need item-level (respondent-level) data and a statistics tool.
5. **Do not reproduce protected instruments.** Describe copyrighted tests and questionnaires in your own words; do not reproduce their items, scoring keys or manuals.
6. **Name the neighbouring skill.** When the answer recommends a complementary analysis, name the skill by id in backticks and say in one line what it adds – e.g. `sensitivity-analysis` for testing how an index's weights or aggregation change the result, `enkatkonstruktion` for rewriting items, `nyckeltalsanalys` for comparison groups. A generic "do a sensitivity analysis" is not enough. Do not perform that work in full.

## Modes

| Mode | When | Output |
|---|---|---|
| **Quick check** | One indicator, one question ("does X measure Y?") | Intended use, the two or three decisive validity issues, verdict for that use |
| **Standard** (default) | An indicator set, index, scale or report relying on measures | Validity evidence table by source, reliability, comparability, consequences, recommendations |
| **Deep** | High-stakes use (resource allocation, rankings, bonuses), new instrument, cross-group comparison | Standard plus an explicit validity argument (Kane): inferences from observation to decision, evidence and gaps per inference, and a validation plan |

## Procedure

Detailed criteria, signals and sources: `references/method.md`.

1. **Intended interpretation and use.** What should the score mean, about whom, at which level (individual, unit, municipality), and which decision or action does it support? Note who is affected.
2. **Construct.** Define the concept and its main parts. Is it one thing or several? A measure of "quality" that is really "speed" is a construct problem.
3. **Content.** Does the measure cover the construct's important parts (construct underrepresentation)? Does it pick up something irrelevant, such as reading ability, recording practice or case mix (construct-irrelevant variance)?
4. **Response processes.** Do respondents, raters or staff entering data understand the task as intended? Signals: ambiguous wording, different local recording routines, translation problems, acquiescence or social desirability. Cognitive interviews and recording audits are the evidence here.
5. **Internal structure.** Do items or sub-indicators relate as the construct implies? Is an index's weighting and aggregation justified, and does the result change if weights change (hand over to `sensitivity-analysis` for that test)?
6. **Relations to other variables.** Convergent (related to measures of the same concept), discriminant (not too related to different concepts), criterion (predicts or agrees with an accepted outcome or standard), and known-groups differences.
7. **Reliability and precision.** Which kind matters for the use: test–retest stability, inter-rater agreement, internal consistency, or year-to-year random variation in small units? How large must a difference be to exceed measurement error? Small numbers make rankings unstable.
8. **Comparability and invariance.** Are comparisons across groups, languages, units or years meaningful? Check for changed definitions or recording, and – for multi-item scales – whether measurement invariance (configural, metric, scalar) has been tested before comparing means.
9. **Consequences and gaming.** What happens when the measure is used for targets, rankings or rewards? Consider Campbell's law and Goodhart's law: selective recording, cream-skimming, teaching to the test, neglect of unmeasured parts. Also unintended consequences for groups. Recommend counter-measures (several measures, audits, qualitative follow-up, not tying high stakes to one number).
10. **Verdict and recommendations.** For the stated use: adequate / adequate with caveats / not adequate / insufficient evidence. List the evidence that would change the verdict.

## Output format

**Quick check:** Use → decisive issues (with basis) → verdict for that use. Under ~200 words.

**Standard:**

| Evidence source | What the material shows | Gaps or concerns | Importance for this use |
|---|---|---|---|
| Content | | | |
| Response processes | | | |
| Internal structure | | | |
| Relations to other variables | | | |
| Consequences | | | |
| Reliability / precision | | | |
| Comparability / invariance | | | |

Then: **verdict for the intended use**, **recommendations** (what to add, change, or not use the measure for), and **what was not checked** (e.g. no item-level data, no access to the validation report).

**Deep:** standard plus the validity argument: scoring → generalisation → extrapolation → decision, with evidence and gaps per step, and a validation plan (analyses, data needed, who should do them).

## Calibration

- **Sound measures stay sound.** If documentation shows good evidence for the intended use: open with the verdict for that use; confirm explicitly what is in place (definition, recording checks, handling of small units and series breaks, consequences), one line each, pointing to the passage. Then give at most three suggestions, each marked *minor* or *optional* with what it would change. Do not rate minor points as high importance, do not add measures, analyses or uses the stated purpose does not need, and do not judge the measure against a use it is not put to (e.g. ranking when it is only used for trends).
- **Proportionality.** A descriptive indicator in an internal report needs a quick check; a measure that decides money, rankings or individual outcomes needs a deep review and human expert review.
- **Absence of evidence.** "No validation study is reported" is a finding about documentation, not proof that the measure is invalid.
- **Quotations.** Use only the verified quotations in `references/method.md`. Attribute "When a measure becomes a target …" to Strathern (1997), not to Goodhart.

## Combining with other methods

- `enkatkonstruktion` – to redesign the questions or the survey once problems are found.
- `nyckeltalsanalys` – for definitions, comparison groups and normalisation when benchmarking with official indicators.
- `research-design-review` – when the measure is part of a study whose overall design matters.
- `sensitivity-analysis` – to test whether an index's ranking depends on its weights or aggregation.
- `incentive-analysis` – when the main risk is the behaviour the measure will induce.

## Reference files

- `references/method.md` – validity theory, the five sources of evidence, reliability types, invariance steps, Campbell's and Goodhart's laws with verified quotations, signals per step. Read for standard and deep modes.
- `references/limitations.md` – what the review can and cannot establish; known failure modes.
- `references/sources.md` and `references/skillverket-principles.md` – sources and shared principles.
