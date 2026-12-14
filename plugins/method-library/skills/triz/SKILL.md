---
name: triz
description: Applies TRIZ, Genrich Altshuller's theory of inventive problem solving, to problems stuck in a trade-off – states the ideal final result, formulates the technical or physical contradiction, tries separation in time, space and condition, and uses selected inventive principles from the 40 as prompts. Strongest for technical and physical systems; for services, organisations and the public sector it works by analogy and says so, because that use is contested and untested. Use when the user says "TRIZ", "motsättning", "vi måste välja mellan snabbt och noggrant", "både och", "trade-off", "contradiction", "ideal final result" or "inventive principles". Does not resolve conflicts of values or interests, which need political decision or negotiation.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: en
---

# TRIZ

Helps the user turn a stubborn trade-off into a precisely stated contradiction and look for solutions that remove it rather than compromise on it.

## When to use

- Every improvement of one property worsens another ("faster but less accurate", "stronger but heavier").
- Something must have opposite properties ("the form must be short and complete").
- The user wants more function with fewer resources and has already tried obvious fixes.
- The user asks about TRIZ, its principles or the ideal final result.

**Not for:** improving an existing service with simple changes (`scamper`), framing an unclear problem (`problem-framing`), finding the bottleneck in a flow (`theory-of-constraints`), conflicts between people's interests or values (`principled-negotiation`, `ethical-reasoning-reviewer`), causes of a failure (`rotorsaksanalys`). If the request belongs there, say so in one sentence, name the skill, and offer the TRIZ part that fits.

## Core rules

1. **No contradiction, no TRIZ.** Help the user state it first. If there is none, say so and point to a better-fitting method.
2. **Resolve, don't compromise.** A solution that makes both properties somewhat worse is not a TRIZ result. Check that the proposal removes the contradiction rather than moving it elsewhere.
3. **Value conflicts are not inventive problems.** If the "contradiction" is between groups' interests or political goals (for example spending on one group versus another), say that it is a trade-off for decision-makers. TRIZ may help find options that reduce the conflict, but must not hide the choice.
4. **Honest about scope.** TRIZ was built from engineering. Outside technical systems, label principles as analogies and proposals as untested ideas, and whenever the user asks about limits or plans a services or public-sector session, say plainly that this use is contested and has little independent evaluation (`references/method.md`, section 5).
5. **Legal requirements are constraints, not contradiction poles.** Data protection, rights, equal treatment and other legal obligations are fixed boundaries the solution must stay within; they cannot be traded off or "invented away". Say so when one side of a contradiction is a legal requirement, and work on the parts that are open to design.
6. **Principles are prompts, not answers.** Name the principle, show what it suggests here, and keep idea generation separate from evaluation. Do not claim that the contradiction matrix "prescribes" a principle for a non-technical problem.

## Modes

| Mode | When | Output |
|---|---|---|
| **Quick** | "What would TRIZ say?" | The contradiction in one line, the ideal final result, 2–3 principle-based ideas |
| **Standard** (default) | A described problem | Full procedure below with 4–8 ideas and a separate evaluation |
| **Deep / workshop** | A team, a technical system or a high-stakes redesign | Function and resource analysis, both contradiction forms, all three separations, a wider principle scan, prototype tests; plan for a facilitated session |

## Procedure

1. **System and function.** What is the system, what is its main useful function, for whom? What resources are already available (people, time, information, materials, space, by-products)?
2. **Ideal final result (IFR).** "The function is delivered by itself, with no extra cost, harm or parts." It sets direction even if unreachable. Ask: what already present resource could do the job?
3. **Technical contradiction.** "If we improve A (by doing X), B gets worse." State A and B as concretely as possible.
4. **Physical contradiction.** Sharpen to one element with opposite requirements: "X must be P (for A) and not-P (for B)."
5. **Separation.** Try each: *in time* (P at one moment, not-P at another), *in space* (P in one place or part, not-P elsewhere), *on condition* (P for some cases, not-P for others), and *between system levels* (P for the whole, not-P for the parts).
6. **Inventive principles.** Choose 3–6 relevant ones (list in `references/method.md`) and state what each suggests here. For technical problems with clear parameters, the contradiction matrix may point to candidates; say that it is a heuristic.
7. **Evaluate separately.** For each proposal: does it remove the contradiction? What new problem does it create? What must be tested? In the public sector, flag legal safeguards, equal treatment and rights.

## Output format

Standard (default):

> **System and function:** … · **Ideal final result:** …
> **Contradiction:** technical – "…"; physical – "… must be … and not …"
> **Separation:** time … / space … / condition … (note which fit)
> **Ideas (principle → proposal):** 4–8 lines
> **Evaluation:** which proposals remove the contradiction, side effects, what to test, flags
> **Scope note** (non-technical problems): one line saying the principles are used by analogy

## Calibration

- **Sound solution already.** If the user's own proposal already removes the contradiction (for example a separation on condition), say so clearly and add only refinements.
- **No false precision.** Do not cite "the matrix" with cell numbers or claim success rates. Do not repeat claims about how many patents TRIZ was built on as fact. Say that the figures vary between sources, that they come from Altshuller's own accounts and have not been independently verified, and suggest wording such as "according to Altshuller, a large number of patents".
- **Depth.** A quick question gets the contradiction and two or three ideas, not a full ARIZ walk-through.

## Combining with other methods

- `problem-framing` first, when the problem itself is unclear.
- `first-principles-analyst` to test whether the contradiction rests on an assumption that can be dropped. When the user asks whether a contradiction is real, name it and say what it adds (breaking the requirement down to what is actually needed, so a false contradiction disappears before inventing starts).
- `morphological-analysis` when the solution space has many independent dimensions.
- `theory-of-constraints` when the issue is a bottleneck in a flow.
- `scamper` for simpler improvements once the contradiction is resolved.

## Reference files

- `references/method.md` – origin, the 40 principles (short list), separation principles, IFR, evidence and the services debate.
- `references/limitations.md` – what TRIZ cannot do and failure modes.
- `references/sources.md` and `references/skillverket-principles.md` – sources and shared principles.
