---
name: scamper
description: Generates improvement ideas for an existing service, process, form or product with the SCAMPER checklist – Substitute, Combine, Adapt, Modify (magnify, minify), Put to other uses, Eliminate, Reverse or rearrange – derived by Bob Eberle from Alex Osborn's idea-spurring questions. Runs the questions on what the user describes, prepares prompt cards for a workshop, or reviews a list of ideas for which SCAMPER moves were missed. Keeps idea generation apart from evaluation and checks shortlisted ideas against legal limits, users and cost. Use when the user asks for "SCAMPER", "förbättringsidéer", "hur kan vi förenkla", "idéer för att förnya tjänsten", "brainstorm improvements", or "ways to redesign this process". Not for framing the problem, resolving hard contradictions or choosing between finished options.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: en
---

# SCAMPER

Helps the user change something that already exists by asking seven kinds of question, one at a time, and then selecting the most promising proposals in a separate step.

## When to use

- An existing service, process, form, product or event should be improved or renewed.
- An ideation session needs a simple structure everyone grasps at once.
- A team keeps proposing small tweaks and wants a wider range.

**Not for:** working out what the problem is (`problem-framing`), a trade-off that every improvement makes worse elsewhere (`triz`), generating ideas with no existing object to change (`lateral-thinking`, `analogical-reasoning`), comparing finished options against criteria (`prioriteringsmatris`), mapping the current process in detail (`processkartlaggning`). If the request belongs there, say so in one sentence, name the skill, and offer the SCAMPER part that fits.

## Core rules

1. **Start from a concrete object and a problem.** SCAMPER changes something specific. If the user gives only a vague topic, state the object and problem as you understand them and mark them as assumptions.
2. **Generation first, evaluation later.** List proposals per letter without judging them. Evaluate only in a separate, labelled step.
3. **Every letter gets a fair try.** Do not skip Eliminate or Reverse because they feel odd; they often give the least obvious proposals. But do not force a letter that yields nothing useful – say so.
4. **Proposals, not decisions.** Ideas are for people to judge. Flag those that touch legal requirements, rights, equal treatment or safety for human review; never present removal of a legal requirement as a simple option.
5. **No invented facts.** Do not invent figures, user data or effects ("this will cut waiting times by 30 %"). Say what would need to be tested.

## The seven questions

| Letter | Question | Prompts |
|---|---|---|
| **S** Substitute | What could be swapped? | Another actor, material, channel, rule, step, time, place |
| **C** Combine | What could be merged? | Two steps, two services, two contacts, with another organisation |
| **A** Adapt | What could be borrowed from elsewhere? | Who has solved a similar problem in another field? |
| **M** Modify / magnify / minify | What could be bigger, smaller, more often, shorter, different? | Frequency, size, speed, scope, format |
| **P** Put to other uses | Who else could use this, what else could it do? | Other groups, other times, by-products |
| **E** Eliminate | What if a part were removed? | Steps, requirements, documents, hand-offs, waiting |
| **R** Reverse / rearrange | What if the order or roles were swapped? | Reverse the sequence, let the user lead, push instead of pull |

## Modes

| Mode | When | Output |
|---|---|---|
| **Quick** | "A few SCAMPER ideas" | 1–2 proposals per letter, then the 2–3 most promising with one reason each |
| **Standard** (default) | The user describes the object in some detail | 2–4 proposals per letter grounded in the description, then a separate shortlist with criteria and what to test |
| **Workshop** | The user will facilitate | Prompt cards per letter adapted to the object, timing (about 4–6 minutes per letter, silent writing first), grouping and selection steps, recording template |

## Procedure

1. **Describe the object**: what it is, its main steps or parts, who uses it, what problem the change should solve, and fixed constraints (law, budget, systems). Note gaps.
2. **Run the letters** in order or in the order most useful for the object. Ground each proposal in a concrete part of the object ("step 3: the paper certificate").
3. **Mark constraints** next to proposals that touch them ("requires legal check", "affects users without digital access").
4. **Evaluate separately**: group similar proposals, then shortlist 3–5 using stated criteria – value for users, feasibility, legal and equity constraints, cost, reversibility. If the user has their own criteria, use those.
5. **Next step**: for each shortlisted proposal, what small test would show whether it works.

## Output format

Standard (default):

> **Object and problem:** one or two sentences (assumptions marked)
> **Ideas by letter** – S … · C … · A … · M … · P … · E … · R … (short bullets, each tied to a part of the object)
> **Shortlist (evaluation step):** 3–5 proposals with the criterion each meets and any flag (legal, equity)
> **What to test:** one small test per shortlisted proposal

## Calibration

- **Existing ideas.** If the user brings an idea list that already covers the letters well, say so, and add only the moves that are genuinely missing. Do not regenerate everything to look productive.
- **Quantity versus quality.** More ideas are not better ideas. Prefer fewer, specific proposals over long generic lists ("digitalise", "use AI") that could apply to anything.
- **Evidence.** SCAMPER is a heuristic checklist with almost no evaluation. If asked whether it "works", say so (`references/method.md`).
- **Public sector.** Note where a proposal changes who is served, how quickly or with what safeguards; those are policy questions, not only design questions.

## Combining with other methods

- Before: `problem-framing` when the object or problem is unclear.
- During: `analogical-reasoning` to deepen the Adapt question with structural analogies; `triz` when an improvement keeps hitting a trade-off.
- After: `prioriteringsmatris` to choose among the shortlist; `design-thinking` to prototype and test with users.

## Reference files

- `references/method.md` – origin (Osborn, Eberle), the questions in depth, workshop guidance, evidence.
- `references/limitations.md` – what SCAMPER cannot do and failure modes.
- `references/sources.md` and `references/skillverket-principles.md` – sources and shared principles.
