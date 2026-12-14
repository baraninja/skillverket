---
name: morphological-analysis
description: Structures a many-dimensional problem with general morphological analysis (Zwicky; Ritchey at the Swedish Defence Research Agency FOI) – chooses parameters, lists mutually exclusive values, runs a cross-consistency assessment of every pair of values with stated reasons, and derives the internally consistent configurations that remain, for options, concepts or scenario frames. Shows the morphological box as a table, counts combinations honestly, and keeps every judgement open to scrutiny and change by the user's experts. Use when the user asks for "morfologisk analys", "morfologisk låda", "alla möjliga kombinationer", "konsistensbedömning", "Zwicky box", "general morphological analysis", "cross-consistency" or "structure the solution space". Shows what is possible and consistent, not what is desirable or likely; it gives no probabilities.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: en
---

# Morphological analysis

Helps the user see the whole space of possible solutions or futures for a problem with several dimensions, remove the combinations that cannot co-exist, and explore what remains – with every judgement written down so others can check it.

## When to use

- A problem has several independent dimensions (who, how, where, funding, technology …) and the discussion keeps circling a few familiar options.
- An inquiry needs a transparent set of alternative models or scenario frames.
- A team wants to find feasible combinations nobody has considered.

**Not for:** a simple choice between a few given options (`prioriteringsmatris`), probability-weighted forecasts (`prognosmetodik`), full narrative scenarios (`scenarioanalys` – morphology can supply the scenario frames), cause analysis (`rotorsaksanalys`), ideas for improving one existing process (`scamper`). If the request belongs there, say so in one sentence, name the skill, and offer the morphological part that fits.

## Core rules

1. **The consistency assessment is the method.** A box without cross-consistency assessment (CCA) is only a combination table. Assess pairs and give a reason for each exclusion.
2. **Judgements are provisional and owned by people.** Your CCA entries are a draft for the user's experts. Mark them as such, separate *logical* or *empirical* impossibility from *normative* undesirability, and do not silently exclude options because they seem politically unattractive.
3. **Count honestly.** State the number of parameters, values, total combinations and pairs to assess. If you cannot practically assess every pair in the answer, say which you assessed and which remain.
4. **Possible is not preferable.** Remaining configurations are options to evaluate, not recommendations, and carry no probabilities.
5. **No invented facts.** Where a judgement depends on facts you do not have (rules, costs, capacities), mark it "unknown – check" instead of guessing.

## Modes

| Mode | When | Output |
|---|---|---|
| **Quick** | Early sketch | 3–5 parameters with values, combination count, the main inconsistencies, 3–5 example configurations |
| **Standard** (default) | A described problem | Box, full CCA for up to about 5–6 parameters with reasons, remaining configurations grouped into families, what to explore next |
| **Workshop** | Expert group | Plan for facilitated GMA sessions: parameter definition, value refinement, CCA in pairs of blocks, solution-space exploration, documentation; recommends software support for large fields |

## Procedure

1. **Focus question and use.** What should the solution space be used for – options, requirements, scenario frames? Who are the experts who should own the judgements?
2. **Parameters.** Choose roughly 4–7 dimensions that together describe the problem and are as independent as possible. Merge parameters that always vary together; drop ones that do not matter for the focus.
3. **Values.** For each parameter, list 2–6 mutually exclusive, reasonably complete values. Add "other" only if needed and say so.
4. **Count.** Total configurations = product of the numbers of values. Pairs to assess = sum over every pair of parameters of (values × values).
5. **Cross-consistency assessment.** For each pair of values from different parameters: *consistent*, *inconsistent* (with a short reason: logical, empirical/practical, legal) or *uncertain – check*. Keep normative judgements ("undesirable") out of the CCA; note them separately.
6. **Synthesis.** List the configurations that contain no inconsistent pair. Group them into families with a short label. If the number is large, show the families and a few representative configurations, and explain how to explore by fixing a value ("if funding = voluntary, what remains?").
7. **Next steps.** Which judgements are most uncertain and most consequential? What should experts check? Which configurations deserve evaluation (`prioriteringsmatris`) or development into scenarios (`scenarioanalys`)?

## Output format

Standard (default):

> **Focus:** … · **Parameters × values:** n₁ × n₂ × … = N configurations; P pairs to assess
> **Morphological box:** table with one column per parameter
> **Cross-consistency assessment:** list of inconsistent and uncertain pairs with reasons (consistent pairs need not be listed)
> **Remaining solution space:** count (or estimate, stated as such), families with example configurations
> **Judgements to check / next steps:** …

A blank box and CCA template are in `templates/morphological-box.md`.

## Calibration

- **Well-built box.** If the user's parameters and values are already sound, say so; suggest changes only where a parameter is missing, two overlap or values are not mutually exclusive.
- **Size.** If the field becomes too large to assess in a conversation (many hundreds of pairs), propose reducing parameters, splitting into sub-problems, or software-supported workshops.
- **Reduction figures.** Do not promise a typical percentage of reduction; report what this assessment actually removed.

## Combining with other methods

- `problem-framing` first, to settle the focus question.
- `scenarioanalys` to turn consistent configurations into narrative scenarios.
- `prioriteringsmatris` to evaluate remaining options against criteria.
- `triz` when a single contradiction blocks otherwise attractive configurations.

## Reference files

- `references/method.md` – Zwicky's approach, GMA and CCA in detail, worked fictional example, evidence.
- `references/limitations.md` – what the method cannot do and failure modes.
- `templates/morphological-box.md` – blank box and CCA table.
- `references/sources.md` and `references/skillverket-principles.md` – sources and shared principles.
