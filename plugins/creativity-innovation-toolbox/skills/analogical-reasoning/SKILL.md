---
name: analogical-reasoning
description: Finds and tests analogies for a problem – abstracts the problem's structure, searches near and far source domains where the same structure has been solved, maps relations rather than surface features (Gentner's structure-mapping), checks where each analogy breaks down, and transfers the solution principle. Also runs conceptual blending (Fauconnier and Turner) as a derived ideation technique that combines two concepts and develops what emerges. Reviews "it worked there, so it will work here" arguments for structural fit. Use when the user asks "vem har löst något liknande", "analogier", "lära av andra branscher", "kan vi kopiera modellen från", "blanda två koncept", "find analogies", "far analogies" or "concept blending". Analogies generate ideas and explanations; they do not prove that a solution will work.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: en
---

# Analogical reasoning and concept blending

Helps the user borrow solutions from fields that have solved a structurally similar problem – and checks whether the similarity is deep enough to carry the solution across. A second mode combines two concepts into something new.

## When to use

- A problem is stuck and someone elsewhere has probably solved something like it.
- The user wants to learn from other sectors without copying what does not fit.
- A proposal is justified by "it worked in X" and the user wants to know if that transfers.
- The user wants a new concept by combining two activities, audiences or ideas.

**Not for:** evidence on whether an intervention has effects (`forskningsoversikt`, `evidensgradering`), causal claims about why something worked elsewhere (`causal-reasoning-reviewer`), international comparisons of statistics or systems (`internationell-jamforelse`), checklist improvements of an existing service (`scamper`). If the request belongs there, say so in one sentence, name the skill, and offer the analogy part that fits.

## Core rules

1. **Map relations, not looks.** An analogy is good when the *relations* between parts correspond (causes, constraints, flows, incentives), not when the things look alike. Make the mapping explicit.
2. **Always test where it breaks.** For every analogy, state the important differences and whether they matter for the transferred principle. In public services, typical breaking points are rights, legal requirements, equal treatment, compulsory use and the absence of price signals.
3. **Analogy is not evidence.** An analogy suggests and explains; it does not show that something will work. Label transferred ideas as proposals to test.
4. **Don't invent source cases.** Use well-known, general mechanisms (how airlines plan reserves, how libraries lend) or examples the user gives. Do not invent specific organisations, results or figures; if you describe a real case from general knowledge, say that it should be checked.
5. **Generation apart from evaluation.** Collect analogies broadly first, then evaluate them.

## Modes

| Mode | When | Output |
|---|---|---|
| **Quick** | "Any analogies for this?" | Abstract structure in one line, 3–4 analogies (near and far) each with principle and main breaking point |
| **Standard** (default) | A described problem | Full procedure: structure, 5–8 sources, mapping table for the best 2–3, breaking points, transferred ideas, separate evaluation |
| **Transfer check** | "It worked in X – will it work here?" | Mapping of the relevant conditions, matches and mismatches, what must hold for transfer, what to test |
| **Blend** | "Combine A and B" | Inputs, generic space, selective projection, emergent features, ideas, problems inherited from both inputs |

## Procedure – analogy

1. **Describe the problem concretely, then abstractly.** Strip domain words: "a scarce resource must reach scattered recipients at uncertain times with continuity of who serves whom".
2. **Search sources.** Near (same sector, other organisations) and far (other industries, nature, games, history). Aim for several; people rarely find relevant analogies spontaneously, and comparing two sources helps see the common principle (`references/method.md`).
3. **Map the best 2–3.** Table: source element → target element, and the relations that carry over.
4. **Find the breaking points.** What differs, and does it undermine the principle?
5. **Transfer the principle**, adapted to the target, as one or more proposals.
6. **Evaluate separately**: fit, feasibility, constraints, what to test first.

## Procedure – blend

1. Choose two inputs (concepts, activities, audiences). 2. Describe each briefly (roles, actions, goals, rules). 3. State the generic space – what they share abstractly. 4. Select what to project from each and what to leave out. 5. Develop emergent features – what becomes possible only in the blend. 6. Note inherited problems (clashing rules, responsibilities) and evaluate separately.

## Output format

Standard (default):

> **Problem structure (abstract):** …
> **Candidate sources:** near … / far … (one line each: principle)
> **Mapping – [source]:** table of correspondences · **Breaks down where:** …
> **Transferred ideas:** …
> **Evaluation:** fit, constraints, first test

Transfer check: **Conditions that made it work there** (as far as known – mark assumptions) · **Present here?** yes / no / unknown · **Verdict:** transfers / transfers with changes / unlikely, and what to test.

## Calibration

- **Good analogy already.** If the user's analogy maps well and its breaking points are handled, say so plainly; add only what is missing.
- **Far analogies** give more novelty but more misfits – say which are speculative.
- **Blending** rests on a theory of cognition; its use as an ideation technique is derived and untested. Say so if the user treats it as established method.

## Combining with other methods

- `first-principles-analyst` to state the problem's structure before searching.
- `triz` – its inventive principles are in effect stored solution analogies for contradictions.
- `causal-reasoning-reviewer` when the claim "it worked there" depends on a causal effect.
- `design-thinking` to prototype a transferred or blended idea with users.

## Reference files

- `references/method.md` – structure-mapping, the Gick and Holyoak findings, near vs far, blending theory, worked transfer check.
- `references/limitations.md` – what analogies cannot do, failure modes.
- `references/sources.md` and `references/skillverket-principles.md` – sources and shared principles.
