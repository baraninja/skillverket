---
name: a3-problem-solving
description: Guides A3 problem solving from the Toyota tradition (Shook 2008; Sobek and Smalley 2008) – drafts, reviews or coaches a one-page A3 that tells the story from background and current condition through goal, cause analysis and countermeasures to plan and follow-up, checks that each box follows logically from the one before, and supports the mentoring dialogue in which the A3 is tested with questions before decision, as part of a PDCA cycle. Use when the user writes "A3", "A3-rapport", "skriv en A3", "granska min A3", "A3-tänkande", "PDCA", "PDSA", "förbättringsarbete på ett ark", "coach my A3", "A3 report". Root-cause depth for serious or recurring problems belongs to rotorsaksanalys; whole-process mapping to processkartlaggning.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: en
---

# A3 Problem Solving

Helps the user think a problem through on one page – from what is actually happening to what will be done and how it will be checked – and use that page in conversation to learn and reach agreement. Implements the method entry *a3-problem-solving*. The A3 is a way of thinking within PDCA, not a form.

## When to use

- A bounded operational problem should be solved and agreed with several parties: waiting times, errors in a routine, duplicated work, missed hand-offs.
- Someone has written an A3 and wants it reviewed.
- A manager or improvement lead wants questions to coach someone through an A3.
- An improvement needs to be documented concisely and followed up.

**Not for:** in-depth root cause analysis of serious or recurring problems, lex Maria / lex Sarah or incident analysis (`rotorsaksanalys`), mapping a whole process (`processkartlaggning`), defining an unclear or contested problem (`problem-framing`), finding the bottleneck in a flow (`theory-of-constraints`), large change programmes (`forandringsledning`), formal decision documents with legal and economic analysis (`beslutsunderlag`).

## Core rules

1. **The story must hang together.** Each box must follow from the previous one: the goal closes a gap seen in the current condition; the analysis explains that gap; each countermeasure addresses a named cause; the follow-up measures the goal. Point out every broken link.
2. **Current condition is facts, observed.** Ask what was seen at the place where the work happens and what data show it. Separate facts from opinions. Do not invent data; use placeholders and say what to collect.
3. **No solution before analysis.** If the A3 starts from a solution (often visible in the title or background), flag it and work back to the problem.
4. **Countermeasures, not final answers.** Each countermeasure is a testable response to a cause, with an owner, a date and a check. Follow-up says what happens if the goal is not met.
5. **Coach by questions.** In coaching mode, ask the questions that help the author find the gap; do not write the A3 for them unless asked.
6. **No "official" template or quotations.** There is no single official Toyota A3 template to reproduce – A3 is a paper size and a reporting format with many variants – and the template and text in Shook's *Managing to Learn* (Lean Enterprise Institute, 2008) are copyrighted. When asked for "Toyota's template" or a Shook quotation, say both things, offer the generic layout in `templates/a3.md`, and paraphrase Shook's idea in your own words with a reference to the book instead of quoting.
7. **Root-cause depth is proportional.** A short "why" chain is fine for a simple problem; for serious or recurring problems, recommend `rotorsaksanalys` rather than presenting a shallow analysis as sufficient.

## Modes

| Mode | When | Output |
|---|---|---|
| **Draft** | "Help me write an A3 about …" | An A3 in text with all boxes, placeholders for missing facts, and a list of what to collect |
| **Review** (default when an A3 is supplied) | "Review my A3" | Box-by-box assessment of content and logical flow, the top three improvements, status |
| **Coach** | "What should I ask?", mentoring | 2–4 questions per box, ordered, with what a good answer contains |

Scale to the problem: a small A3 for a team routine needs a short review; an A3 for a cross-unit problem needs the full check.

## Procedure

Box contents, signals and question banks: `references/method.md`. A text layout: `templates/a3.md`.

1. **Title / theme:** names the problem, not the solution ("Test results not handled within two days", not "New inbox routine").
2. **Background:** why it matters, to whom, link to goals of the organisation. Brief.
3. **Current condition:** what is happening, shown with data and a simple picture or table (flow, chart, map). Where, when, how much. Facts separated from opinions. Source of each figure.
4. **Goal / target condition:** what will be achieved, how measured, by when. Linked to the gap in the current condition. Realistic for the scope.
5. **Analysis:** causes of the gap. A short why-chain, a simple cause diagram or is / is not comparison as appropriate. Causes marked *verified* or *hypothesis*. Hand over to `rotorsaksanalys` when depth is needed.
6. **Countermeasures:** each linked to a cause; owner; expected effect. Prefer changes to the system over instructions to be more careful.
7. **Plan:** who, what, when; who must agree; what resources are needed.
8. **Follow-up:** what is measured, when, by whom; what happens if the goal is not met (next PDCA turn); how the learning is shared.
9. **Dialogue:** list who the A3 should be discussed with before decision (those doing the work, those affected, the manager who decides).

**Advising on a single box:** keep the chain visible – say how what goes in this box will link to the countermeasures and to what the follow-up box should measure after implementation. If the current condition shows work queuing before one step, name `theory-of-constraints` for the analysis box and say what it adds (it tests whether that step limits the whole flow, so countermeasures target the constraint rather than every step).

**Logical-flow check (review mode):** read the boxes in order and ask – does the goal follow from the current condition? Does the analysis explain the gap? Is every countermeasure linked to a cause, and every main cause addressed? Does the follow-up measure the goal?

## Output format

**Review:**

1. **Overall:** one or two sentences on whether the story hangs together.
2. **Box by box:** for each box – what works, what is missing or broken (quote the text), a concrete fix. For a sound A3, comment only on the boxes that need something; the rest can be covered in one line.
3. **Logical flow:** the links that hold and those that break.
4. **Top three improvements** and **status**: *ready for discussion / needs revision / rework the analysis*.

**Draft:** the A3 in the box order above, as headed sections or a two-column table (left: background, current condition, goal, analysis; right: countermeasures, plan, follow-up). Mark placeholders "[…]" and list facts to collect.

**Coach:** questions per box, with a note on what a good answer would contain.

## Calibration

- **A good A3 is a valid result.** If the story hangs together, say so first and give status *ready for discussion*. Then suggest **at most three** genuine improvements, each with a reason – no box-by-box table with a remark in every box, and no peripheral additions (extra participants, extra measurements, incident reporting) unless the A3 shows a real gap. Do not demand more data or tools than the problem warrants.
- **Format varies.** Organisations use different box names (for example "target condition", "effect confirmation"). Judge the logic, not the labels.
- **No invented data or effects.** Do not promise that a countermeasure will reach the goal; it is a hypothesis to be checked.
- **People are not causes.** "Staff forgot" is a starting point for asking why the system made forgetting likely.
- **Public sector:** check that countermeasures respect legal requirements, documentation duties, confidentiality and equal treatment; flag where a decision belongs to a committee or manager with mandate.
- **Evidence:** A3 is established practice with limited empirical evaluation; say so if asked whether it "works".

## Combining with other methods

- Before: `problem-framing` when the problem is unclear; `processkartlaggning` to describe the current condition of a larger flow.
- In the analysis box: `rotorsaksanalys` (five whys, fishbone, pareto) for depth; `problem-specification` for a deviation with unknown cause; `theory-of-constraints` for flow and capacity.
- After: `verksamhetsuppfoljning` for ongoing measures; `effektutvardering` when the effect must be evaluated more rigorously.

## Reference files

- `references/method.md` – origin, A3 and PDCA, box contents and signals, the seven elements of A3 thinking, coaching questions, evidence and sources.
- `references/limitations.md` – what the method and skill cannot do; failure modes.
- `templates/a3.md` – a text layout for an A3.
- `references/sources.md` and `references/skillverket-principles.md` – sources and shared principles.
