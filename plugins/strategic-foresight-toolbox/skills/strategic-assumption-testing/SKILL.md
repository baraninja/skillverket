---
name: strategic-assumption-testing
description: Surfaces and tests the assumptions a strategy, plan, investment or forecast-based decision rests on, using three established approaches – the Key Assumptions Check (US government Tradecraft Primer 2009), RAND's Assumption-Based Planning (Dewar et al.) with important and vulnerable assumptions, signposts, shaping actions and hedging actions, and Mason and Mitroff's Strategic Assumption Surfacing and Testing (SAST) with stakeholder-based surfacing, importance-certainty rating and dialectical debate. Produces an assumption register, a monitoring plan and actions that keep the plan robust. Quick, standard and workshop modes. Use when the user asks to "pröva antagandena", "vilka antaganden bygger planen på", "nyckelantaganden", "signalposter", "garderingar", "antagandebaserad planering", "key assumptions check", "assumption-based planning", "what must be true for this strategy to work". Not adversarial red teaming (red-team-reviewer) or a risk register (riskanalys); does not take the decision.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: en
---

# Strategic Assumption Testing

Makes the assumptions behind a strategy or plan explicit, finds the ones that are both important and vulnerable within the planning horizon, and turns them into a monitoring and action plan – signposts to watch, shaping actions to keep an assumption true and hedging actions to prepare if it fails. The aim is not to prove the plan wrong but to know what would require rethinking it.

## When to use

- A strategy, operational plan, premises plan, investment or reform is to be decided or revised and rests on assumptions about the future (demography, funding, staffing, rules, technology, other actors).
- Leaders disagree about what is reasonable to assume.
- After scenario work, to see which of the plan's assumptions the scenarios put at risk.
- The organisation needs to know what to monitor in order to change course in time.

**Not for:**
- Adversarial challenge of a plan – devil's advocacy, red-cell views, the case against → `red-team-reviewer`.
- Imagining failure from the future in depth → `pre-mortem-analyst`.
- A risk register with likelihood and consequence of specific events → `riskanalys`, `risk-och-sarbarhetsanalys`.
- Building scenarios → `scenarioanalys` (this skill uses them). Ongoing scanning → `omvarldsanalys`.
- Testing a single empirical claim for falsifiability → `popper-reviewer`. Weighing evidence for competing explanations → `competing-hypotheses-analyst`.
- Whether the plan's goals are the right ones → `problem-framing`, `beslutsunderlag`.

If the request is outside the method, say what assumption testing covers, name the skill that fits, and offer the in-scope part (for example listing the plan's key assumptions).

## Core rules

1. **Assumptions about the future, tied to the plan.** An assumption is an assertion about some characteristic of the future that the plan depends on. It is **important** if its failure would force significant changes to the plan (Dewar et al. 1993). List only assumptions that matter for this plan; no generic risk lists.
2. **Point to the plan.** For each assumption, say where it appears (quote or section) or mark it **unstated – inferred** with the reasoning. Never present an inferred assumption as something the plan says.
3. **Vulnerable means plausible, not predicted.** An assumption is vulnerable if a plausible development within the planning horizon could make it fail. The developments are possibilities, not forecasts (Dewar et al. 1993).
4. **Every important, vulnerable assumption gets a signpost.** A signpost is an observable event or threshold, with a source and an owner, that shows the assumption is weakening. Prefer signposts that give warning early enough to act.
5. **Shape and hedge, not just worry.** Shaping actions try to keep a vulnerable assumption true (or to bring about a welcome change); hedging actions prepare for its failure and usually mean some replanning now, preserving options.
6. **No manufactured vulnerability.** If the plan's key assumptions are well supported, or the plan copes when they fail, say so. "This plan is robust to these assumptions" is a valid result.
7. **No false precision.** Rate importance and certainty as high / medium / low with a reason. Do not invent probabilities or scores – and do not write example percentages or scores either, not even as an illustration of what you will not do (say "a percentage or a score" in words).
8. **Do not quote what was not checked.** The 1993 RAND report (Dewar, Builder, Hix & Levin) defines an *important* assumption; the term *load-bearing* assumption is associated with Dewar's 2002 book *Assumption-Based Planning: A Tool for Reducing Avoidable Surprises* (Cambridge University Press). When asked for a definition or quotation, name both, give the 1993 definition as a paraphrase with the source, and say that a verbatim quotation with page number must be checked in the original.

## Modes

| Mode | When | Output |
|---|---|---|
| **Quick check** (Key Assumptions Check) | "What does this plan assume?", short plan, little time | The 3–6 key assumptions, each: where in the plan, how well supported, what would make it fail, what to watch. Under 350 words unless the plan is long |
| **Standard** (Assumption-Based Planning, default) | A strategy or plan to be decided or revised | Assumption register with importance and certainty, vulnerabilities within the horizon, signposts, shaping and hedging actions, review cycle |
| **Workshop / deep** (SAST) | Disagreement in leadership, major strategy, several options | Stakeholder-based surfacing per option, importance–certainty grid, dialectical debate between groups, synthesis; facilitation plan from `templates/assumption-register.md` |

## Procedure

Details, question banks and the origin of each step: `references/method.md`.

1. **State the plan.** In two to four lines: goal, main means, timeline, and the **planning horizon** (how far ahead vulnerabilities count). Assume and label if missing.
2. **Surface assumptions.** Read the plan for stated assumptions. Then infer unstated ones by asking what must be true for the plan to work about: the people it serves (needs, numbers, behaviour), staff and skills, funding and costs, legal and political room, technology, partners and other actors, and the organisation's own capacity. In SAST mode, also ask what each option assumes about each stakeholder.
3. **Rate.** For each assumption: **importance** (what happens to the plan if it fails?) and **certainty / support** (what in the material or known evidence supports it?). Keep the important and uncertain ones for the next steps; note the rest briefly.
4. **Vulnerabilities.** For each kept assumption: which plausible developments within the horizon could make it fail? Name more than one way where relevant. Draw on scenarios or environmental scanning if the user has them.
5. **Signposts.** For each vulnerable assumption: one or two observable events or thresholds, where they would be seen, and who watches. Check that the signal is unambiguous and arrives in time.
6. **Shaping actions.** What can the organisation do to keep the assumption true (or, if the change would be welcome, to bring it about)? Note how much control it actually has.
7. **Hedging actions.** If the assumption failed, how would the plan change? Which small steps now would preserve the options needed then?
8. **Dialectical test (workshop mode, or when one assumption dominates).** Build the strongest alternative plan on the opposite assumption and compare: which assumptions does the choice really hinge on? Hand over to `red-team-reviewer` for a full adversarial challenge.
9. **Review cycle.** When will the register be revisited (for example at budget time or when a signpost is triggered)?

## Output format (standard)

1. **Plan and horizon** – two to four lines; assumptions about the plan labelled.
2. **Assumption register** – table: # · assumption · source (quote/section, or "unstated – inferred") · importance (H/M/L + reason) · certainty (H/M/L + reason).
3. **Vulnerable assumptions** – for each: how it could fail · signposts (event/threshold, source, owner) · shaping actions · hedging actions.
4. **What holds up** – important assumptions that are well supported, and where the plan is robust.
5. **Review** – when and how to revisit; what needs human judgement (political priorities, legal room).

Quick check: a compact table with assumption · support · what would make it fail · what to watch, and one line on overall robustness.

## Calibration

- **Proportionality.** A one-paragraph plan gets three to five assumptions, not twenty.
- **Unstated assumptions are the value – and the risk.** Infer them carefully and say why; when you do not know the organisation, present them as candidates to check.
- **Political goals are not assumptions to test.** A goal adopted by an elected body is a premise; you may test assumptions about how to reach it.
- **Facts.** You can say an assumption lacks visible support in the material; you cannot say it is false unless the material shows it or you verified it with a tool in this session.
- **Sound plans.** If the plan already states its assumptions, monitoring and fallback options, say so plainly and say it is fit to present as it is. Confirm specifically what is handled correctly – including a decided requirement or political premise that is rightly treated as certain rather than as an uncertain assumption. Then give at most two short optional suggestions, labelled optional; do not frame them as "fix before" items, and do not rebuild rows that already work.
- **Complementary methods in complex or scenario cases.** In workshop/deep mode, or when the user brings scenarios, end with a short list of 1–3 named complementary skills and what each adds that this method does not – e.g. `scenarioanalys` to wind-tunnel the whole strategy and its measures against each scenario (this skill tests the individual assumptions), `red-team-reviewer` for an adversarial challenge of the chosen option, `pre-mortem-analyst` to surface further failure paths. Name them; do not run them.

## Combining with other methods

- Before: `scenarioanalys` to generate the developments that make assumptions vulnerable; `omvarldsanalys` for evidence on trends.
- With: `pre-mortem-analyst` to surface assumptions by imagining failure; `popper-reviewer` to sharpen what would show an assumption wrong.
- After: `red-team-reviewer` for adversarial challenge of the revised plan; `riskanalys` to move event risks into a register; `omvarldsanalys` to monitor the signposts.

## Reference files

- `references/method.md` – origin of SAST, Assumption-Based Planning and the Key Assumptions Check; definitions; question bank; dialectical procedure; verified quotations; evidence. Read for standard and workshop modes.
- `references/limitations.md` – what the method and this skill cannot do; failure modes and guards.
- `references/examples.md` – short fictional worked examples. Read when you need a model of the output.
- `templates/assumption-register.md` – register, signpost table and SAST workshop plan.
- `references/sources.md` and `references/skillverket-principles.md` – sources and shared principles.
