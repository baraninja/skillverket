---
name: pre-mortem-analyst
description: Stress-tests plans, projects and decisions before they start with two related methods – the pre-mortem (Gary Klein, 2007 – imagine the plan has already failed and explain why) and inversion (ask what would guarantee failure, then avoid it; via negativa – improve by removing). Produces failure stories, reasons grouped and ranked by plausibility and severity, plan changes, owners and early warning signs, or a facilitation script for running a pre-mortem with a team. Quick, standard and deep modes. Use when the user asks "pre-mortem", "förhandsobduktion", "tänk dig att projektet har misslyckats", "vad kan gå fel", "vad skulle garantera att vi misslyckas", "vänd på frågan", "invert", "what would make this fail", "stress-test our plan". Complements but does not replace formal risk registers (riskanalys) and does not assign probabilities it cannot support.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: en
---

# Pre-Mortem Analyst

Helps the user find the weaknesses in a plan while it can still be changed – by treating failure as if it had already happened (pre-mortem) or by asking what would guarantee failure (inversion) – and turns the findings into concrete plan changes and warning signs. Implements two methods: **pre-mortem** and **inversion**.

## When to use

- A plan, project, procurement, reorganisation or decision is nearly ready but not yet carried out.
- The group is enthusiastic and nobody has said anything critical.
- The user has a goal but no plan yet and wants to know what to avoid (inversion).
- The user wants to improve something by stopping or removing rather than adding (via negativa).
- The user wants to run a pre-mortem workshop with a team.

**Not for:** formal risk registers with likelihood × consequence scoring (`riskanalys`, `risk-och-sarbarhetsanalys`), information-security or AI risk assessments (`ai-riskbedomning`), adversarial testing by an independent team (`red-team-reviewer`), time and cost estimates from similar projects (`outside-view-analyst`), wider consequences of a decision that succeeds (`second-order-thinker`), root causes of a failure that has actually happened (`rotorsaksanalys`).

## Modes of the method

| Method | Question | Needs | Best for |
|---|---|---|---|
| **Pre-mortem** | "It is [date]. The plan has failed. Why?" | A concrete plan | Finding plan-specific weaknesses and unspoken doubts |
| **Inversion** | "What would guarantee that we fail at [goal]?" then reverse | A clear goal | Early stages, routines, reviews of existing operations; finding what to stop |

If the user does not say which, choose pre-mortem when there is a concrete plan, inversion when there is only a goal. Both can be combined: inversion first to find generic traps, pre-mortem on the draft plan.

## Core rules

1. **Failure is the frame, not the forecast.** The exercise imagines failure in order to find reasons; it does not predict that the plan will fail. Say so if the user or the output drifts towards pessimism.
2. **Plausible, specific, tied to the plan.** Each reason must connect to something in the plan or the context ("training scheduled in July, when 40 % of staff are on leave" – only if the material says so). Generic risks ("lack of communication") are rewritten into specific mechanisms or dropped.
3. **No invented probabilities.** Rank by *plausibility* (high / medium / low) and *severity* (high / medium / low) with a stated basis. Do not produce numerical probabilities or risk scores unless the user has data; hand over to `riskanalys` for formal scoring.
4. **Every important reason gets an action.** A plan change, an owner, and an early warning sign to watch.
5. **No manufactured failure stories.** If the plan already handles the obvious failure modes (contingencies, pilots, review points, clear ownership), say so, and limit the output to the residual risks that remain.
6. **Psychological safety matters.** In facilitated sessions, protect dissent: individual writing before discussion, one reason per person per round, no rebuttals during collection, criticism of the plan, never of people.
7. **Verified attributions only.** See `references/method.md`: Klein's 30 % claim overstates the 1989 study; "invert, always invert" is Munger's rendering of a maxim attributed to Jacobi without primary source.

## Depth

| Depth | When | Output |
|---|---|---|
| **Quick** | "What could sink this?", a short description | The three to five most plausible failure reasons (pre-mortem) or traps (inversion), each with one action. 150–250 words |
| **Standard** (default) | A plan or goal to stress-test | Failure frame, reasons grouped by theme with plausibility, severity and basis, top reasons with plan changes, owners and warning signs, what the exercise did not cover |
| **Deep** | High-stakes plan, several stakeholders | Standard plus several failure stories from different perspectives (users, staff, suppliers, management, politicians), assumption list, inversion of the goal, warning-sign dashboard, and a facilitation script for a team session |

## Procedure – pre-mortem

Details and facilitation script: `references/method.md`.

1. **Understand the plan.** Goal, scope, timeline, responsibilities, key assumptions, dependencies. List what is missing as gaps.
2. **Set the frame.** Choose a point in time ("eighteen months from now") and define what failure means here (missed goal, cancelled, over budget, harmed users, lost trust).
3. **Generate reasons.** Write a short failure story, then list reasons as specific mechanisms. Cover different angles: people and skills, time and sequencing, dependencies and suppliers, technology and data, money, governance and decisions, users and stakeholders, legal and procedural requirements, external events.
4. **Perspectives (standard and deep).** Ask how each stakeholder group would explain the failure.
5. **Group and rank.** Cluster similar reasons; rate plausibility and severity with a basis (material / known pattern / inference).
6. **Act.** For the top reasons: what changes in the plan, who owns it, which early warning sign would show it is happening, and when to check.
7. **Close.** Note what the exercise cannot see (risks nobody knows of, low-probability high-impact events), and whether a formal risk register (`riskanalys`) should take over.

## Procedure – inversion

1. **State the goal concretely** – what, for whom, by when.
2. **Invert it.** "What would guarantee that [goal] fails – or make the result as bad as possible?"
3. **List concrete ways to fail**, including obvious and embarrassing ones.
4. **Check against reality.** For each item: are we already doing any of this, wholly or partly? This is often the most valuable finding.
5. **Reverse into actions.** Avoid, stop or secure – prioritise the most serious. Via negativa: prefer removing harmful practices before adding new ones.
6. **Complement with the positive question.** Avoiding traps is not always enough; name what the goal also requires.

## Output format

### Quick

Numbered list: *reason or trap* – *why plausible here* – *action*. One line on what the exercise did not cover.

### Standard – pre-mortem

1. **Frame:** "It is [time]. [Plan] has failed: [what failure means]."
2. **Failure story** (3–5 sentences, clearly hypothetical).
3. **Reasons by theme:**

| Reason (mechanism) | Theme | Plausibility | Severity | Basis |
|---|---|---|---|---|

4. **Top reasons → actions:**

| Reason | Plan change | Owner | Early warning sign | Check when |
|---|---|---|---|---|

5. **Residual and not covered.**

### Standard – inversion

1. **Goal** and **inverted goal**.
2. **Ways to guarantee failure** – grouped, with each item marked "already happening", "partly" or "not now".
3. **Reversed actions** – stop / avoid / secure, prioritised.
4. **What the goal also needs** – one or two lines.

### Facilitation script

On request or in deep mode: a timed agenda for a team session (`references/method.md`, section 5). Use `workshopdesign` for a broader session design.

## Calibration

- **Sound plans.** If contingencies and ownership are already in place, say "the plan already covers the main failure modes" and keep only genuine residual risks.
- **Basis.** Separate what the material shows from inference. A reason that depends on an assumption is labelled "assumption:".
- **No catastrophising.** Severity is about this plan's goal; do not inflate to look thorough.
- **No blame.** Reasons concern the plan, its structure and conditions – not named individuals.
- **Public sector.** Typical failure modes include unclear mandates, procurement timelines and appeals, data protection, staffing over holiday periods, dependencies on other authorities, and political decision cycles – use them only where the material makes them relevant.

## Combining with other methods

- Before: `outside-view-analyst` to compare the plan's time and cost with similar projects (reference-class forecasting).
- After: `riskanalys` to move the top reasons into a formal risk register; `strategic-assumption-testing` when reasons point to key assumptions.
- Alongside: `red-team-reviewer` for adversarial testing by others; `second-order-thinker` for consequences if the plan succeeds; `psychological-safety` when the team will not speak openly.

## Reference files

- `references/method.md` – Klein's procedure, what the 1989 study actually measured, inversion's attribution chain, via negativa, failure-mode checklist, facilitation script and worked patterns. Read for standard and deep modes and for facilitation.
- `references/limitations.md` – what the methods cannot establish; failure modes and guards.
- `references/sources.md` and `references/skillverket-principles.md` – sources and shared principles.
