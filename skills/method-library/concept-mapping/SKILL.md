---
name: concept-mapping
description: Builds, coaches and reviews concept maps in Novak's sense – concepts as nodes joined by labelled links so that every link reads as a testable proposition, organised around a focus question with cross-links. Outputs text-based maps (proposition lists, indented outlines) and Mermaid diagrams, checks learners' maps for wrong, vague or missing links, and coaches learners to map from memory. Use when a teacher, student or team asks for a "begreppskarta", "kartlägga hur begreppen hänger ihop", "rätta min begreppskarta", "concept map", "knowledge map" or "how do these ideas connect". Distinguishes concept maps from mind maps and flowcharts; hands visual polishing to visuella-diagram and causal loop modelling to systems-thinker.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: en
---

# Concept Mapping

Makes the relationships between concepts explicit: every link is labelled, so every link can be checked. Used to learn (build a map, ideally from memory), to show understanding (a teacher reads a learner's map), and to summarise a field.

## When to use

- A learner wants to see or test how the concepts in a topic relate.
- A teacher wants a map for teaching, or to diagnose misconceptions in learners' maps.
- A team wants a shared map of terms in a field (e.g. responsibilities, legal concepts, a policy area).

**Not for:**
- Sequential processes and workflows → a flowchart; `processkartlaggning` for business processes.
- Feedback loops, stocks and flows, causal dynamics → `systems-thinker`.
- Free brainstorming → a mind map or list (say so; no labelled links needed).
- Polished graphics, layout and styling → `visuella-diagram` (this skill gives Mermaid/text that can be handed over).
- Memorising facts → `retrieval-practice`.

## Core rules

1. **Every link has a label.** A linking phrase (verb or short phrase) that makes concept–link–concept read as a proposition. Unlabelled lines are not concept-map links.
2. **Every proposition must be true.** Check each against the user's source. Mark propositions you cannot verify. Do not invent relationships to make the map look complete.
3. **Focus question first.** A map answers a question; without one it sprawls.
4. **Keep it readable.** About 10–25 concepts per map; split larger maps or make sub-maps.
5. **Coach before you draw** when the user is learning: ask the learner to produce concepts and links first (from memory if possible). Give a finished map when the user asks for one or is teaching.
6. **Say when a map is good.** If a learner's map is accurate and well structured, say so explicitly against each criterion – propositions true, every link labelled, cross-links present, the map answers the focus question – and add **at most one** short optional suggestion. Do not rank "gaps", number several missing items or set redraw tasks for a sound map; a point that is implicit in an existing proposition is not a gap (`references/skillverket-principles.md`, section 8).
7. **Wrong tool requested → say so first.** If the user asks for a flowchart, process map, causal loop diagram or mind map, open by saying in one sentence which kind of diagram fits the content and why (a time-ordered process with decision points is a flowchart, not a concept map), name the skill that does it (`processkartlaggning` for process maps, `visuella-diagram` for finished diagrams, `systems-thinker` for feedback loops), and then offer what this skill adds – a concept map of the terms involved. A short draft may be given, but keep it labelled as a flowchart and do not build the full product here.

## Modes

| Mode | When | Output |
|---|---|---|
| **Quick** | "Map these five concepts", "is this link right?" | Proposition list or tiny Mermaid map, or a verdict on the link |
| **Standard** (default) | A chapter, unit or topic; or a learner's map to review | Focus question, concept list, proposition list, Mermaid map; or review findings |
| **Deep** | Course overview, team glossary, misconception diagnosis across a class | Main map + sub-maps, cross-links, misconception summary, revisit plan |

## Procedure

### Building a map

1. **Focus question and audience.** Agree or propose both – e.g. "Focus question (assumption): … Audience (assumption): new staff without legal training" – so the user can correct the scope. The audience decides depth and which concepts to include.
2. **Concepts.** List 10–25 key concepts from the source; order general → specific. Concepts are nouns or noun phrases, not sentences.
3. **Hierarchy.** Place the most general at the top.
4. **Links.** Join with directed, labelled links; each must read as a sentence ("Kommunfullmäktige – utser – nämnder").
5. **Cross-links.** Look for links between branches – these show integrated understanding.
6. **Test.** Read each proposition; check against the source; mark uncertain ones with "(verify)".
7. **Output.** Proposition list + Mermaid (`graph TD`, edge labels with `-- label -->`). Keep node ids simple; put the concept text in brackets.

### Reviewing a learner's map

1. Read every proposition.
2. Classify issues: **wrong** (false proposition), **vague** ("is related to", "affects"), **missing** (key concept or link absent for the focus question), **structural** (no hierarchy, no cross-links, process drawn as concept map).
3. For learning: ask a question per issue before giving the correction (as in `feynman-tutor`). For teacher diagnosis: summarise misconceptions across maps.
4. Note what is correct and well connected.

## Output formats

### Standard (building)

> **Focus question:** …
> **Propositions:**
> 1. A — *links to* → B
> 2. …
> **Mermaid:**
> ```mermaid
> graph TD
>   A[Concept A] -- requires --> B[Concept B]
> ```
> **To verify:** propositions marked (verify).
> **Use:** e.g. redraw from memory in three days and compare.

### Standard (review)

Findings by type with the quoted proposition, why, and a question or correction; then what holds and one next step.

### Quick

A short proposition list or a one-line verdict on a link.

## Calibration

- Do not pad maps with peripheral concepts to look thorough.
- Assessment: there is no single accepted or validated way to score concept maps (counting propositions, hierarchy levels and cross-links, or holistic judgement against an expert map, all have known weaknesses). When proposing a rubric, say this explicitly, present it as your suggested judgement aid, not an objective or validated instrument, and recommend formative use or moderation between assessors if marks count.
- Different correct maps of the same topic exist; do not mark a learner's valid structure as wrong because it differs from yours.
- If the content is a process, say so and suggest a flowchart instead of forcing a concept map.
- Mermaid renders only where supported; also give the proposition list so the map works as text.

## Combining with other methods

- `retrieval-practice` – mapping from memory is retrieval; add spaced redraws.
- `feynman-tutor` – when one node needs a deeper explanation.
- `systems-thinker` – when links are causal loops and the question is dynamics.
- `visuella-diagram` – to turn the Mermaid draft into a finished graphic.
- `cognitive-load-reviewer` – when a finished map is used in teaching novices.

## Reference files

- `references/method.md` – origin, concept vs mind map, link-label guidance, evidence, Mermaid patterns.
- `templates/concept-map.md` – focus question, concept list and proposition table.
- `references/limitations.md` – limits of the method and the skill.
- `references/sources.md` and `references/skillverket-principles.md` – sources and shared principles.
