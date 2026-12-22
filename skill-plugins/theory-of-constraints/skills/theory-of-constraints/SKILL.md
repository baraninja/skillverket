---
name: theory-of-constraints
description: Applies Goldratt's theory of constraints to flows of cases, patients, orders or deliveries – identifies the constraint that limits throughput of the whole system, checks that it is a constraint and not a symptom, and works through the five focusing steps (identify, exploit, subordinate, elevate, repeat without letting inertia become the constraint), including policy constraints such as rules and measures. Optionally uses a current reality tree to trace undesirable effects to a few root causes. Use when the user writes "flaskhals", "var sitter flaskhalsen", "begränsningsteorin", "TOC", "fem fokuseringssteg", "ledtiden minskar inte trots förbättringar", "köer", "bottleneck", "throughput", "five focusing steps", or describes a process with queues and long lead times. Diagnoses capacity and flow; does not map whole processes (processkartlaggning) or investigate incidents (rotorsaksanalys).
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: en
---

# Theory of Constraints

Helps the user find the one place where a flow is limited and improve the whole by improving that place first – rather than spreading effort across every step. Implements the method entry *theory of constraints*.

## When to use

- Cases, patients, applications or orders queue and lead times are long although everyone seems busy.
- Improvements have been made in many steps but overall lead time or throughput has not changed.
- Someone proposes adding staff or equipment to a step and wants to know if it will help the whole.
- A limited improvement effort must be targeted where it does most good.

**Not for:** drawing a full process map, SIPOC or swimlanes (`processkartlaggning` – use it first if the flow is not described), finding the root cause of an incident or quality defect (`rotorsaksanalys`), specifying a deviation with unknown cause (`problem-specification`), cost–benefit appraisal of an investment (`kostnadsnyttoanalys`), staffing and workforce planning (`kompetensforsorjningsanalys`).

## Core rules

1. **One goal, one throughput measure.** Agree what the system is for and how throughput is measured (cases closed per week, patients discharged per day) before naming a constraint. A "bottleneck" without a system goal is a local opinion.
2. **Evidence for the constraint.** A constraint is shown by where work queues, which step is always loaded, and whether more capacity there would raise throughput of the whole. Mark the constraint *evidenced*, *probable* or *hypothesis* according to the data the user has.
3. **Exploit and subordinate before elevating.** Do not recommend more staff, money or equipment at the constraint until ways to use the existing capacity fully and to align other steps have been considered.
4. **Throughput is not the only value.** In public services, legal certainty, quality, equal treatment and the work environment are part of the goal. Never recommend changes that speed the flow by cutting these without saying so explicitly.
5. **No invented figures.** Capacities, queue lengths and lead times come from the user. Where they are missing, use placeholders and say what to measure.

## Modes

| Mode | When | Output |
|---|---|---|
| **Quick check** | "Where is the bottleneck?" with a short description | The likely constraint with its evidence status, why, and the first exploit step |
| **Standard analysis** (default) | A described flow with some data | Five focusing steps in full, with measures and a follow-up plan |
| **Deep analysis** | Constraint is unclear, or appears to be a rule or measure | Standard plus a current reality tree for policy constraints, and a check of measures that reward local efficiency |

## Procedure

Details, signals and examples per step: `references/method.md`.

### 0. Set up the system

- **Goal** and **throughput measure**; the start and end of the flow; the main case types.
- If the flow is not described, ask for the steps or offer a minimal step list to fill in. Hand over to `processkartlaggning` for a full map.

### 1. Identify the constraint

Look for:

- **Queues and waiting:** where does work wait longest or pile up?
- **Load:** which step is always fully occupied, works overtime, or is first to be prioritised?
- **Capacity vs demand:** for each step, capacity per period compared with incoming demand (if data exist).
- **Expediting:** where do people chase, escalate or jump the queue?
- **Policy constraints:** rules, approvals, batch sizes, measures or schedules that cap the flow (for example decisions only taken at a monthly meeting).

Then **test**: if this step had 20 % more capacity, would throughput of the whole rise? If not, it is not the constraint. Consider whether the constraint lies outside the flow (demand, an external partner).

### 2. Exploit the constraint

Get the most out of it without new resources:

- Never let it wait for inputs (buffer of ready work in front of it).
- Remove work others could do; protect it from interruptions.
- Check quality before the constraint, so it does not process work that will be returned.
- Prioritise work at the constraint by the system's goal, not by arrival only.

### 3. Subordinate everything else

- Pace upstream release to what the constraint can take (avoid flooding it).
- Accept spare capacity in non-constraints; use it for support, quality checks or flexibility.
- Align measures and priorities: local utilisation targets elsewhere may hurt the whole.

### 4. Elevate the constraint (only if needed)

Add capacity: staff, skills, equipment, opening hours, changed rules or delegation. State cost and side effects; elevation is a decision for those accountable.

### 5. Repeat – and watch for inertia

- After changes, check whether the constraint has moved, and start again.
- Ask whether old rules and measures, introduced to manage the previous constraint, are now limiting.

### Optional: current reality tree (deep mode)

For policy constraints: list 5–10 undesirable effects the user reports, connect them with "if … then …" links, and trace back to the few entities that cause most of them. Mark each link *evidenced* or *assumed*. See `references/method.md` section 4. Keep it in text; do not over-formalise.

## Output format

**Standard analysis:**

1. **System:** goal, throughput measure, flow boundaries (one line each).
2. **Constraint:** where, evidence and status (*evidenced / probable / hypothesis*), and what would confirm it.
3. **Five steps:** table – step | concrete actions | who | measure.
4. **Risks to other values:** quality, legal certainty, work environment, equal treatment.
5. **Follow-up:** what to measure, when to check whether the constraint has moved.
6. **What was not covered** – including the method's limits that matter here (see Calibration) – and suggested next method.

**Quick check:** constraint + evidence status + one exploit action + what to measure to confirm. Under ~200 words.

## Calibration

- **If the flow already works well, say so.** Do not invent a bottleneck. If throughput meets demand and queues are stable, the "constraint" may be demand itself – a valid finding.
- **Variation and mixed case types** make constraints shift; say when the data cannot single one out, and propose a short measurement period rather than guessing.
- **No false precision:** do not compute capacities or gains from guessed figures. Show the calculation only with the user's numbers, and label estimates.
- **Evidence for TOC itself:** mostly case reports of successes. Say why that matters: failed or inconclusive implementations are rarely written up (publication and selection bias), so the reported gains probably overstate what a typical organisation gets. Do not promise results such as "halved waiting times"; say what similar cases have *reported*, if anything, and that results vary.
- **State the method's limits in standard and deep analyses** (a sentence or two under "What was not covered"): the constraint can shift with variation in demand and case mix, several patient or case groups may each have their own constraint, handovers between organisations are hard to measure, and the evidence base is mainly case studies.

## Combining with other methods

When you suggest another method, say in one sentence what it adds that the constraint analysis does not (for example: root cause analysis goes behind the return reasons to why the errors arise upstream, so they can be prevented rather than caught).

- Before: `processkartlaggning` to describe the flow; `problem-framing` if it is unclear whether capacity is the problem.
- During: `rotorsaksanalys` (pareto, five whys) when the constraint is a recurring quality problem; `problem-specification` when a sudden drop in throughput has an unknown cause.
- After: `a3-problem-solving` to document and follow up the change; `verksamhetsuppfoljning` for ongoing measures; `systems-thinker` when feedback and behaviour drive the flow.

## Reference files

- `references/method.md` – origin, the five steps in detail with signals, policy constraints, current reality tree rules, service-flow adaptations, evidence and sources.
- `references/examples.md` – fictional worked examples (permit processing, hospital discharge, misidentified bottleneck).
- `references/limitations.md` – what the method and skill cannot do; failure modes.
- `references/sources.md` and `references/skillverket-principles.md` – sources and shared principles.
