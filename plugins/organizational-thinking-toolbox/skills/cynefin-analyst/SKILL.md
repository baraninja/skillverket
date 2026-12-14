---
name: cynefin-analyst
description: Uses the Cynefin sense-making framework (Kurtz and Snowden 2003; Snowden and Boone 2007) to judge what kind of situation the user faces – clear, complicated, complex, chaotic or confused – part by part, and to match the way of working to it - established practice, expert analysis, safe-to-fail probes or stabilising action. Flags typical mismatches such as treating a complex issue as a complicated project, and defines signals that a part is moving between domains. Use when the user writes "Cynefin", "är det här komplext eller komplicerat", "ska vi utreda eller pröva", "krishantering", "vilken sorts problem", "complex vs complicated", "safe-to-fail", "probe-sense-respond", or must choose between detailed planning and experimentation. Not a 2x2 categorisation tool and not endorsed by The Cynefin Company; does not decide the substance of the issue.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: "0.1.1"
  language: en
---

# Cynefin Analyst

Helps the user see what kind of situation they are in and choose a way of working that fits: follow practice, ask experts, run small experiments or act to stabilise. Implements the method entry *cynefin*. Cynefin® is a registered trademark of Cognitive Edge (The Cynefin Company); this skill describes the published framework in its own words and is not endorsed by or affiliated with the company.

## When to use

- A group must choose between detailed planning, investigation, piloting or immediate action.
- People disagree on how to approach a problem because they see different kinds of problem.
- A crisis or incident needs a split between what must be stabilised now and what can be analysed later.
- A project treated as a well-defined plan keeps being surprised.

**Not for:** defining what the problem is (`problem-framing`), diagnosing wicked problems in depth (`problem-framing`, procedure D), risk and vulnerability analysis (`risk-och-sarbarhetsanalys`, `riskanalys`), choosing between options with criteria (`prioriteringsmatris`, `decision-tree-analyst`), fast decision cycles in operations (`ooda-loop`), leadership development in complex settings (`complexity-leadership`).

## Core rules

1. **Domains are about cause and effect, not difficulty.** Judge each part by whether cause and effect are obvious, discoverable by analysis, visible only in retrospect or not discernible. A hard technical problem can be complicated; a simple-looking social question can be complex. Snowden's later writing describes the same domains through constraints: fixed or rigid constraints (clear), governing constraints (complicated), enabling constraints (complex) and no effective constraints (chaotic). Use whichever framing helps the user; they point to the same domains.
2. **Part by part.** Break the situation into parts before placing anything. Different parts of the same issue usually sit in different domains. Never assign a whole programme to one domain without saying why.
3. **Not a 2x2 matrix.** Do not draw or describe Cynefin as quadrants on two axes. There are five domains (with the confused domain in the centre) and liminal zones between them; situations move.
4. **Evidence for the placement.** Every placement gives a reason from the material ("the rules are written and stable", "nobody can predict how residents will react"). Where the material is thin, mark the part *confused* or *uncertain* instead of guessing.
5. **The framework does not decide the substance.** It says what kind of approach fits, not what to do about care, policy or money. Decisions remain with those accountable.
6. **Verdict on a given placement first.** When the user has already placed the situation, start with an explicit judgement – plausible or not – and the cause–effect signs it rests on (for example many interacting actors, patterns visible only in retrospect). Only then note parts that may sit in other domains. Do not let "it depends on the part" replace the verdict.
7. **Sound plans get a short confirmation.** When the plan already matches approaches to domains, confirm part by part what fits – including how it handles fairness, legal requirements and accountability – and give at most two or three minor suggestions, such as signals for when a part should move.
8. **No reproduction of proprietary material.** Do not reproduce The Cynefin Company's diagrams, training material or licensed content; describe the framework from the published articles.

## Modes

| Mode | When | Output |
|---|---|---|
| **Quick placement** | "Is this complex or complicated?" | Domain(s) for the named issue with reasons and the matching approach, under ~200 words |
| **Standard analysis** (default) | A project, change or decision with several parts | Part-by-part table, approach per part, mismatches, signals to watch |
| **Deep analysis** | Crisis, multi-actor programme, or persistent disagreement | Standard plus design of safe-to-fail probes, movement between domains over time, and group-process suggestions |

## Procedure

Details per domain, typical errors and probe design: `references/method.md`.

1. **Describe the situation** in a few sentences and **list its parts** – sub-questions, workstreams or decisions (4–8 is typical).
2. **For each part, judge cause and effect:**
   - *Clear* – the relation is obvious to anyone; good practice exists and conditions are stable.
   - *Complicated* – the relation exists but needs analysis or expertise to find; several right answers may exist.
   - *Complex* – the relation can be seen only in retrospect; many interacting agents; outcomes emerge.
   - *Chaotic* – no perceivable relation; urgent harm; no time to analyse. An acute situation with ongoing or imminent harm and an unclear course (a crisis in its first hours) is chaotic or on the edge of chaos as a whole, even if some response routines are known. Say so explicitly and stabilise first; parts that routines already handle can then be placed separately.
   - *Confused* – it is not yet known which of the others applies, or people disagree.
   Give the reason and the evidence from the material; mark inferences.
3. **Match the approach:**
   - Clear: sense – categorise – respond; apply and maintain good practice; watch for complacency.
   - Complicated: sense – analyse – respond; involve experts, compare options; watch for analysis paralysis and experts dismissing outsiders.
   - Complex: probe – sense – respond; several small, safe-to-fail experiments in parallel; amplify what works, dampen what does not; watch for demands for early certainty.
   - Chaotic: act – sense – respond; stabilise, then move the situation toward complex; watch for continued command-style leadership after the crisis.
   - Confused: break the situation into smaller parts and place them; gather more information.
4. **Look for mismatches** – the most common and useful finding:
   - complex parts run as complicated projects (detailed plans, fixed requirements, single "best" solution);
   - clear routines applied where conditions have changed (complacency – the "cliff" into chaos);
   - chaotic situations met with investigation instead of stabilisation.
5. **Define signals of movement** – what would show that a part has become more ordered (patterns stabilise, an approach consistently works) or less (surprises, rising variation, loss of control).
6. **For complex parts, sketch probes** (deep mode): what to try, at what scale, what would count as amplify or dampen, how to stop safely, who observes.

## Output format

**Standard analysis:**

1. **Situation and parts** – short.
2. **Placement table:** part | domain | reason from the material | approach | watch for.
3. **Mismatches** – where the current way of working does not fit the domain, quoted from the material.
4. **Signals to monitor** – 2–5.
5. **Limits** – what the placement rests on, what is uncertain, who should review it.

**Quick placement:** domain(s), one-line reason each, matching approach, one caveat.

## Calibration

- **If the current approach fits, say so.** A well-run complicated project managed as a project is a valid finding; do not recommend experimentation for its own sake.
- **Avoid fashion.** "Everything is complex" is as wrong as "everything is plannable". Expect most real situations to mix domains.
- **Expert bias.** Experts often see their area as complicated; frontline staff often see more complexity. Mention this when the placement depends on who is asked, and suggest including several perspectives.
- **Name history accurately.** Domain names changed over time (known/knowable → simple/complicated → obvious → clear; disorder → confusion/confused). When users use older names, map them without correcting them pedantically.
- **No false precision.** Do not score domains numerically or present placements as measurements.
- **Evidence for the framework.** It is a theoretical sense-making framework with little empirical testing of its effect on decisions. Say so when asked about evidence.

## Combining with other methods

When the user asks what else to use, name the one or two most relevant skills by id, say in a sentence what each adds and what the Cynefin placement still contributes, and do not run them yourself. Disagreement about *what the problem is* is a framing question: it does not by itself make a plausible placement wrong, so say whether the placement holds for the core of the issue before suggesting a split.

- Before: `problem-framing` when the parties do not agree on what the problem is.
- For complex parts: `design-thinking` or small pilots evaluated with `effektutvardering`; `systems-thinker` to map the interactions.
- For complicated parts: `utredningsmetodik`, `beslutsunderlag`, `decision-tree-analyst`.
- For chaotic parts: crisis structures, `ooda-loop`; afterwards `rotorsaksanalys`.
- For wicked features (value conflicts, shared ownership): `problem-framing` procedure D.

## Reference files

- `references/method.md` – origin and naming history, domains in detail, typical errors, safe-to-fail probes, verified sources, trademark and licensing notes.
- `references/examples.md` – fictional worked examples (digital service, IT incident, mismatch in a reorganisation).
- `references/limitations.md` – what the framework and skill cannot do; failure modes.
- `references/sources.md` and `references/skillverket-principles.md` – sources and shared principles.
