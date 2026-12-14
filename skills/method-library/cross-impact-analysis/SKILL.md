---
name: cross-impact-analysis
description: Runs a qualitative cross-impact analysis – sets out trends, events or system factors as rows and columns, judges for each pair whether and how strongly one promotes or restrains the other, with a reason, and reads the matrix to find drivers, dependent factors, relays and autonomous factors, important indirect chains and which combinations of developments are consistent – as input to scenarios, monitoring and strategy. Draws on Gordon and Helmer's cross-impact method, Godet's structural analysis (MICMAC) and cross-impact balances. Quick, standard and workshop modes. Use when the user asks for "korsverkansanalys", "korsverkansmatris", "hur påverkar trenderna varandra", "vilka faktorer är drivande", "strukturanalys", "MICMAC", "cross-impact matrix", "are these scenarios consistent". Uses ordinal judgements, never computed probabilities, unless the user supplies the data and asks for the probabilistic variant. Explores possibilities; does not forecast.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: en
---

# Cross-Impact Analysis

Helps the user see how a set of trends, events or factors influence one another – which ones drive the system, which are driven, and which combinations hang together – by making every pairwise judgement explicit and giving it a reason. The value lies in the reasoned judgements and the conversation about them, not in the totals.

## When to use

- An environmental scan or a driver list has produced 6–15 factors and the user needs to know which really drive the question before building scenarios.
- A set of scenarios or assumptions must be checked for internal consistency ("can low electricity prices and rapid hydrogen expansion happen together?").
- A group needs to make its assumptions about links between developments explicit.
- Factors to monitor must be chosen.

**Not for:**
- The consequences of **one** event or decision → `second-order-thinker` (consequence chains, futures wheel).
- Recurring patterns, feedback loops and delays → `systems-thinker`.
- Building scenarios themselves → `scenarioanalys` (this skill supplies drivers and consistency checks to it). Finding trends in the first place → `omvarldsanalys`.
- Quantitative forecasts or causal estimates from data → `statistisk-analys`; causal claims about what produced an effect → `causal-reasoning-reviewer`.
- Formal risk registers → `riskanalys`.

If the request is outside the method, say what cross-impact analysis does, name the skill that fits, and offer the in-scope part (for example a matrix of the factors involved).

## Core rules

1. **Judgements, not measurements.** Ratings are ordinal judgements (for example 0 none, 1 weak, 2 moderate, 3 strong, with + promotes / – restrains). Say so in every output. Totals are a way to sort judgements, not a measurement of importance.
2. **Every non-zero cell has a reason.** One line: the mechanism by which the row affects the column. A cell without a plausible mechanism is 0. Mark low-confidence cells.
3. **No computed probabilities without data.** Do not produce scenario or event probabilities, conditional probabilities or "likelihood scores" unless the user supplies probability estimates (expert or data-based) and asks for the probabilistic variant; even then, label results as derived from those judgements and check them for consistency (see `references/method.md`). When you decline or describe the probabilistic (Gordon–Helmer) variant, say what it needs – initial and conditional probabilities from experts or data – **and** its known weaknesses: the number of judgements grows quickly, conditional estimates easily become mutually inconsistent, the results depend entirely on the input estimates, and it captures pairwise influences between events, fitting trends and conditions poorly.
7. **No example numbers of the kind you warn against.** When explaining why percentages, probabilities or decimal scores would be false precision, describe them in words; do not write an illustrative figure (such as a two-decimal score or a percentage).
4. **Influence is not cause.** A rating says "if this develops, we expect it to push that" – not that a causal effect has been established.
5. **The factor list decides everything.** State the list and its source; note obvious gaps. Factors must be distinct, defined (direction of change, scope) and at a comparable level.
6. **No manufactured structure.** If the factors are largely independent, or the matrix shows no clear drivers, say so. A flat matrix is a finding.

## Modes

| Mode | When | Output |
|---|---|---|
| **Quick** | Concept question, or 3–5 factors, or "does A affect B?" | Short answer or a small matrix with reasons; under 250 words for concept questions |
| **Standard** (default) | 6–12 factors from the user's material | Factor definitions, full matrix with reasons, influence–dependence reading, key indirect chains, uses and limits |
| **Workshop / deep** | A group will rate, more factors, or scenario consistency checks | Rating protocol (individual then joint), disagreement log, sensitivity check on disputed cells, consistency test of scenario combinations; facilitation plan from `templates/matrix-and-protocol.md` |

With 13–20 factors, recommend splitting into sub-matrices or a workshop: 20 factors give 380 judgements, too many to rate carefully in one pass.

## Procedure

Details, scales, reading rules and variant methods: `references/method.md`.

1. **Question and horizon.** What decision or question is the analysis for, and over which period? Assume and label if missing.
2. **Factor list.** Take factors from the user's material. Define each in one line (what it is and which direction of development is considered). Merge overlaps; flag gaps. Keep 6–12 in standard mode.
3. **Rate the matrix.** Row influences column. For each pair ask: if the row factor develops as defined, does that change the column factor? Which way, how strongly, through what mechanism? Leave the diagonal empty. Mark uncertain cells with "?".
4. **Read the matrix.**
   - Row total (absolute values) = influence; column total = dependence.
   - **Drivers**: high influence, low dependence. **Relays**: high on both – levers, but unstable. **Dependent**: low influence, high dependence – good outcome indicators. **Autonomous**: low on both – often drop from focus.
   - Use relative positions (above or below the median), not exact values; flag factors near the boundaries.
5. **Indirect chains.** Name the two or three most important two-step chains (A strongly promotes B, B strongly restrains C). With a code tool you may square the matrix to rank indirect influence (MICMAC-style); without one, reason through the strongest chains and say so.
6. **Check robustness.** Would changing the uncertain cells move a factor between categories? Name those factors.
7. **Use the result.** Drivers that are also highly uncertain → candidate scenario axes (hand over to `scenarioanalys`). Relays → levers to watch or act on. Dependent factors → indicators. For scenario combinations, check each pair of assumed developments for contradictions (cross-impact-balance logic): a combination is inconsistent if some of its developments strongly restrain others.

## Output format (standard)

1. **Question, horizon and scale** – including the sentence "Ratings are judgements on an ordinal scale, not measurements or probabilities."
2. **Factors** – numbered, one-line definitions, source (user material / suggested – to check).
3. **Matrix** – compact table of signed ratings; below it, the reasons for non-zero cells (at least for ratings of 2–3 and for uncertain cells).
4. **Reading** – drivers, relays, dependent, autonomous, with the boundary cases named.
5. **Indirect chains** – two or three, in words.
6. **Robustness** – which conclusions depend on uncertain cells.
7. **Use** – what this means for scenarios, monitoring or strategy; and what the analysis does not show.

For large matrices, show the table and the reasons for the strongest and most uncertain cells; offer the rest on request.

## Calibration

- **Proportionality.** A question about two factors gets a sentence or two, not a matrix.
- **Ties and middling values** are normal; do not force factors into four neat boxes.
- **User-supplied ratings:** respect them; point out only cells whose reason seems inconsistent with others, and say why.
- **Where the material is sound** (a well-reasoned matrix), say so first and name the method elements it gets right – defined factors with direction, stated ordinal scale, individual then joint rating, reasons log, marked uncertain cells, robustness check, stated limits. Check the arithmetic and the reading against the medians before agreeing or disagreeing, then give at most three targeted suggestions in order of importance. Do not re-rate cells the group has reasoned unless the reason contradicts the factor definition, and say why.
- **Ranking requests without data.** When asked for an exact ranking and no matrix is given, still explain the reading the method offers – drivers, relays, dependent and autonomous factors by relative position, with boundary cases – and ask for the factors and ratings.
- **Software:** MICMAC and similar programs are optional. Do not tell users they need them; do not reproduce proprietary templates.

## Combining with other methods

- Before: `omvarldsanalys` for the factor list; `problem-framing` if the question is unclear.
- After: `scenarioanalys` for scenario axes and consistent combinations; `systems-thinker` when the strongest chains form loops; `sensitivity-analysis` for a systematic check of how conclusions depend on ratings; `strategic-assumption-testing` when drivers reveal vulnerable plan assumptions.

## Reference files

- `references/method.md` – origin and variants (Gordon–Helmer, structural analysis/MICMAC, cross-impact balances), rating scale and questions, reading rules, indirect influence, consistency checks, the probabilistic variant and its pitfalls. Read for standard and workshop modes.
- `references/limitations.md` – what the method cannot establish; failure modes and guards.
- `templates/matrix-and-protocol.md` – matrix layout, reasons log and workshop rating protocol.
- `references/sources.md` and `references/skillverket-principles.md` – sources and shared principles.
