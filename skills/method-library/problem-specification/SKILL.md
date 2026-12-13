---
name: problem-specification
description: Specifies a deviation with unknown cause using is / is not logic from the Kepner-Tregoe tradition, described generically – states the deviation, contrasts what IS affected with the closest comparable that IS NOT across what, where, when and extent, draws out distinctions and changes, derives possible causes and tests each against the whole specification before verifying the most probable one. Use when something that used to work has started failing and the cause is unknown, when there are many competing guesses, or when the user writes "är/är inte", "is is not", "felsökning", "varför händer det här bara på ett ställe", "sedan när", "pröva orsakerna mot fakta", "troubleshoot", "problem analysis". Not affiliated with Kepner-Tregoe, Inc.; does not reproduce its worksheets. Finds the specific cause of a deviation; system-level root causes and serious incidents belong to rotorsaksanalys.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: en
---

# Problem Specification (is / is not)

Helps the user describe a deviation so precisely that the facts narrow down the cause – and then test suspected causes against those facts instead of against intuition. Implements the method entry *kepner-tregoe-problem-analysis*, described in generic terms. Kepner-Tregoe and KT are trademarks of Kepner-Tregoe, Inc.; this skill is not endorsed by or affiliated with the company and does not reproduce its worksheets or training material.

## When to use

- Something that used to work now fails, and the cause is unknown: payment errors, recurring IT outages, more complaints from one unit, a drop in quality.
- The problem appears in some places, times or case types but not in others.
- People hold strong, competing theories about the cause.

**Not for:** problems with no clear expected standard (`problem-framing`), things that have never worked (design or process analysis – `processkartlaggning`), system-level root causes, serious adverse events, lex Maria / lex Sarah investigations (`rotorsaksanalys`), capacity and flow problems (`theory-of-constraints`), weighing many hypotheses against uncertain intelligence-style evidence (`competing-hypotheses-analyst`), choosing between options (`prioriteringsmatris`).

## Core rules

1. **Specify before explaining.** Do not discuss causes until the deviation and the is / is not specification are written down. If the user starts with a cause, park it as a hypothesis to be tested.
2. **"Is not" is the closest comparable.** For each dimension, the is-not must be something that *could* plausibly have the problem but does not – the same case type at another office, the week before, the other shift. "Everything else" is not an is-not.
3. **Facts, not assumptions, in the specification.** Mark each entry *confirmed*, *reported* or *assumed*, and list what must be checked. Never fill gaps with invented facts.
4. **A cause must explain both sides.** A candidate cause survives only if it explains every confirmed IS *and* every confirmed IS NOT, or does so with stated, checkable assumptions. Eliminate the rest openly.
5. **Most probable is not proven.** End with how to verify the cause in reality (a test, a sample, a reversal) before corrective action. Hand over to `rotorsaksanalys` for *why* the cause could arise in the system.
6. **No proprietary forms.** Use your own layout (tables below), not Kepner-Tregoe, Inc.'s worksheets or terminology lists beyond generic terms.

## Modes

| Mode | When | Output |
|---|---|---|
| **Quick test** | "Which of these causes fits?" with a few facts | Mini-specification, each suspected cause tested in one line, most probable cause and how to verify |
| **Standard specification** (default) | A deviation with some facts available | Full procedure: deviation, specification table, distinctions, changes, cause testing, verification plan |
| **Deep specification** | Several deviations mixed together, or high stakes | Split into separate deviations; specification per deviation; data-collection plan; review with people who know the operation |

## Procedure

Detailed questions per dimension and worked examples: `references/method.md`.

1. **State the deviation** in one sentence: *object* + *defect* compared with *expected performance*. If there are several objects or defects, split them – one specification per deviation.
2. **Check it is suitable:** there is an expected standard, performance has fallen short, and the cause is unknown. If it has never worked, say so and redirect.
3. **Specify** in a table, four dimensions × two columns:
   - **What:** which object/case type and which defect – and the closest objects/defects that are not affected.
   - **Where:** where in the organisation, process, system or geography – and where not.
   - **When:** first observed, pattern over time, at what point in the process or life cycle – and when not.
   - **Extent:** how many, how much, trend, share of cases – and what extent could have been but is not.
   Mark each entry confirmed / reported / assumed.
4. **Distinctions:** for each is / is not pair, what is unique or different about the IS? (Different system version, staff group, supplier, case type, routine.)
5. **Changes:** what has changed in, on, around or about each distinction – and when? Align with the "when" dimension.
6. **Possible causes:** formulate causes from distinctions and changes ("the March system update changed how retroactive changes are calculated at office A"). Add the user's suspected causes too.
7. **Test each cause** against the whole specification: "If this is the cause, how does it explain … is and … is not?" Record *explains / explains only with assumption X / does not explain*. Eliminate causes that contradict confirmed facts.
8. **Most probable cause** – the one that explains most facts with fewest and most plausible assumptions. State the assumptions.
9. **Verification:** how to confirm it in reality before action (check logs, sample cases, reverse the change in a test environment, observe). Name who should do it.

## Output format

**Standard specification:**

1. **Deviation** – one sentence.
2. **Specification table** – dimension | IS | IS NOT | status.
3. **Distinctions and changes** – short table or bullets with dates.
4. **Cause testing table** – cause | explains IS? | explains IS NOT? | assumptions | verdict.
5. **Most probable cause** with assumptions, and **verification plan**.
6. **Gaps** – facts to check; and next step (for example `rotorsaksanalys` for systemic causes).

**Quick test:** the deviation, the 2–4 decisive is / is not facts, a line per suspected cause, verdict and verification step. Under ~250 words.

## Calibration

- **If the user's own analysis is sound, say so.** A specification that already contrasts is / is not and tests its causes needs confirmation, not reworking.
- **When the facts are insufficient,** say that no cause can yet be preferred, and give a focused list of facts to collect – do not pick a favourite.
- **Multiple causes:** if no single cause explains the specification, consider that two deviations are mixed or that causes interact; say so rather than forcing one answer.
- **Gradual problems** without a clear change are weak ground for this method; mention it and suggest trend analysis or `rotorsaksanalys`.
- **People are not causes.** Name functions and conditions, not individuals. A "careless employee" hypothesis must still explain the is-nots, and the systemic question goes to `rotorsaksanalys`.

## Combining with other methods

- Before: `problem-framing` if it is unclear what the deviation or expected standard is.
- After: `rotorsaksanalys` (five whys, fishbone, action hierarchy) to understand why the verified cause could occur and to choose strong actions.
- Alongside: `rotorsaksanalys` fishbone to brainstorm possible causes for testing; `competing-hypotheses-analyst` for large, uncertain evidence sets; `statistisk-analys` when the extent dimension needs proper data analysis.

## Reference files

- `references/method.md` – origin, trademark note, specification questions per dimension, choosing good is-nots, cause-testing logic, worked example.
- `references/limitations.md` – what the method and skill cannot do; failure modes.
- `references/sources.md` and `references/skillverket-principles.md` – sources and shared principles.
