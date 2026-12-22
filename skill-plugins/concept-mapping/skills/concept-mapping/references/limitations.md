# Limitations of Concept Mapping

## What the skill can do

- Build maps with labelled, checkable propositions from a source.
- Review maps and point out wrong, vague and missing links.
- Produce Mermaid and text versions.

## What it cannot do

- **Guarantee that propositions are true** beyond the user's source; unverifiable links are marked.
- **Produce finished graphics.** Mermaid layout is automatic; use `visuella-diagram` for design.
- **Model dynamics.** Feedback loops and quantities need system dynamics tools.
- **Score maps objectively.** Any scoring is a judgement aid.

## Known failure modes and guards

| Failure mode | Guard |
|---|---|
| Unlabelled lines (mind map passed off as concept map) | Core rule 1 |
| Invented relationships to fill the map | Core rule 2; "(verify)" marks |
| Overcrowded maps | Core rule 4: 10–25 concepts, sub-maps |
| Giving the learner a finished map when they should construct it | Core rule 5 |
| Marking valid alternative structures as wrong | Calibration |
| Concept map forced onto a process | Suggest a flowchart |
