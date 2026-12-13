# Concept mapping – working reference

## Contents

1. Origin and theory
2. Concept map vs mind map vs flowchart
3. Link labels
4. Evidence
5. Mermaid patterns
6. Reviewing maps

## 1. Origin and theory

Developed in the 1970s by Joseph D. Novak's group at Cornell to track changes in children's science understanding; described in Novak & Gowin, *Learning How to Learn* (1984). Grounded in Ausubel's assimilation theory of meaningful learning: new knowledge is learned meaningfully when linked to existing concepts. Novak & Cañas (2008, IHMC technical report) describe construction: focus question, "parking lot" of concepts, hierarchy from general to specific, labelled links, cross-links, revision.

## 2. Concept map vs mind map vs flowchart

| | Concept map | Mind map | Flowchart |
|---|---|---|---|
| Structure | Network, usually hierarchical, with cross-links | Radial tree from one centre | Sequence with decisions |
| Links | Labelled; each link a proposition | Unlabelled associations | Order of steps |
| Best for | Understanding relationships; diagnosing misconceptions | Brainstorming, notes | Procedures |

If a user asks for a "concept map" but describes a procedure, say so and offer a flowchart.

## 3. Link labels

- Good: *requires, consists of, is a type of, is decided by, leads to, is regulated in, is an example of*.
- Vague (flag): *is related to, affects, and, has to do with, →* without label.
- Direction matters: "A – is part of – B" ≠ "B – is part of – A".
- Causal links ("leads to", "increases") are claims about causation; mark them for checking, and use `systems-thinker` if feedback loops matter.

## 4. Evidence

| Finding | Source |
|---|---|
| Using concept maps associated with increased knowledge retention across 55 studies (5,818 participants, grade 4 to postsecondary); effects small to large depending on use and comparison; high heterogeneity | Nesbit & Adesope (2006) |
| Both studying and constructing maps associated with learning gains | Schroeder et al. (2018) |
| Retrieval practice beat concept mapping done with the text available on delayed tests | Karpicke & Blunt (2011) |

Practical reading: mapping is useful, especially for relationships; build maps from memory or check them by retrieval to get both benefits.

## 5. Mermaid patterns

```mermaid
graph TD
  FQ{{"Focus: Who decides what in a municipality?"}}
  KF[Municipal council] -- appoints --> N[Committees]
  KF -- decides --> B[Budget]
  N -- carry out --> V[Activities]
  B -- finances --> V
```

- Use `graph TD` (top-down) for hierarchy; `-- label -->` for labelled edges.
- Avoid special characters in node ids; put text in brackets or quotes.
- Always give the proposition list as well, for accessibility and for platforms that do not render Mermaid.

## 6. Reviewing maps

Issue types: wrong, vague, missing, structural. For learning, ask before correcting. For class diagnosis, aggregate recurring wrong propositions – those are the misconceptions to teach. There is no single accepted scoring rubric; if the teacher wants scoring, propose a simple, transparent one (e.g. count of valid propositions and valid cross-links) and say it is a judgement aid.
