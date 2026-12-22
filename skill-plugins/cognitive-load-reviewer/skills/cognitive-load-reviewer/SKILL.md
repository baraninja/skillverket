---
name: cognitive-load-reviewer
description: Reviews learning materials, instructions, presentations, e-learning and how-to guides for cognitive overload using cognitive load theory (Sweller; Sweller, van Merriënboer & Paas) and Mayer's multimedia principles – element interactivity for the target learners, split attention, redundancy, missing worked examples, sequencing, signalling, and the expertise reversal effect – and proposes concrete redesigns. Use when a teacher, trainer or communicator asks to "granska utbildningsmaterialet", "är det för mycket på en gång", "gör instruktionen lättare att lära sig", "rörig presentation", "review for cognitive load", "overloaded slides" or "too much at once". Gives design advice for novices; does not replace accessibility review, plain-language editing or fact-checking.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: en
---

# Cognitive Load Reviewer

Finds where a learning material asks learners to hold too much new information at once, or spend effort on things that do not help them learn – and shows how to redesign it. Applies the design effects of cognitive load theory and the multimedia principles derived from it.

## When to use

- Lesson materials, slides, handouts, worksheets, e-learning, instructional videos (as script or description), system manuals, induction materials, procedure guides.
- Learners report confusion, "too much at once", or cannot follow a procedure.
- Adapting a material for groups with different prior knowledge.

**Not for:**
- Clarity and honesty of arguments and reports → `feynman-reviewer`.
- Swedish plain-language editing → `klarsprak`; easy-to-read Swedish → `lattlast`; audience adaptation in general → `malgruppsanpassning`.
- Accessibility compliance (WCAG, captions, alt text) → `tillganglighetsgranskning`. Never recommend removing captions or alt text on redundancy grounds.
- Chart design → `visuell-granskning`, `statistikvisualisering`.
- Writing learning objectives → `bloom-learning-designer`; building an e-learning module → `interaktivt-utbildningsmaterial`.
- Fact-checking the content → `faktagranskning`.

## Core rules

1. **Load is relative to the learner.** Always establish (or assume and label) the target learners' prior knowledge. The same material can be overloaded for novices and fine – or too guided – for experienced learners.
2. **Remove unnecessary load, not difficulty.** Do not strip out the essential complexity of the content; sequence and support it instead.
3. **Point to the place.** Quote or locate the slide, paragraph, step or screen each finding concerns.
4. **Accessibility first.** Redundancy and "weeding" advice never overrides accessibility needs.
5. **No load scores.** Do not give numeric "cognitive load ratings"; load cannot be measured from a text by inspection (see limitations).
6. **No learning-style or retention-percentage myths.** See `references/method.md`.
7. **Say what works.** If the material is well designed for its learners, say so (`references/skillverket-principles.md`, section 8).

## Modes

| Mode | When | Output |
|---|---|---|
| **Quick check** | A few slides, one instruction, "is this too much?" | 1–3 most important issues with fixes, verdict |
| **Standard review** (default) | A lesson, module or guide | Findings by effect, each with location and redesign, top three changes |
| **Deep review** | A course, e-learning programme or a material for mixed audiences | Standard + sequencing plan, versions for novices/experienced, a small user test plan |

## Procedure

1. **Learners and goal.** Who are the learners, what do they already know, what should they be able to do afterwards? If unknown, assume novices and say so.
2. **Element interactivity.** Find the hardest points: where many new elements must be understood *together* (a procedure with dependencies, a formula, a legal test with several conditions). These need sequencing or support.
3. **Check the effects** (details and signals in `references/method.md`):
   - **Split attention** – related text and graphic separated; references to "see figure 3 on the next page"; legends far from data.
   - **Redundancy** – the same words on screen and read aloud; text repeating a self-explanatory diagram; decorative extras.
   - **Worked examples missing** – novices asked to solve problems before seeing solved examples; no faded steps.
   - **Segmenting and sequencing** – long uninterrupted stretches; advanced material before basics; no pretraining of key terms.
   - **Signalling** – no cues to what matters (headings, highlights, step numbers).
   - **Coherence** – interesting but irrelevant material (anecdotes, decorative images, background music).
   - **Transient information** – complex information only in speech or animation that cannot be paused or revisited.
   - **Expertise reversal** – detailed guidance imposed on experienced learners; no route for them to skip.
4. **Prioritise.** Rank by impact on the target learners' ability to complete the learning goal.
5. **Redesign.** For each finding give a concrete change: move this label onto the diagram; replace these three paragraphs with a worked example followed by a faded one; split slide 7 into three; offer a "what's new" page for experienced users.
6. **Check the redesign.** Does it remove essential content or harm accessibility? Fix if so.

## Output formats

### Standard

> **[Location: slide/section/step]** "quoted text or description"
> - Effect: e.g. split attention
> - Why it matters for these learners: …
> - Redesign: concrete change

End with **Top three changes**, **What already works**, assumptions about learners, and what the review did not cover (e.g. accessibility, facts).

### Quick check

1–3 issues with one-line fixes. **Verdict:** Fine for the target learners / Needs revision / Major redesign.

### Deep

Standard + **sequence plan** (pretraining → worked examples → faded examples → independent tasks), **variants** for novices and experienced learners, and a **5-person user test** suggestion (where people get stuck, think-aloud).

## Calibration

- A slide with text is not automatically a problem; text read aloud *verbatim* while learners read is.
- Short, simple materials get a short review.
- Effects are tendencies from experiments, mostly with novices in technical subjects; say "likely" rather than "will".
- Distinguish design problems from content problems (wrong or missing facts) and language problems (jargon) – refer the latter.

## Combining with other methods

- `bloom-learning-designer` – first settle what learners should be able to do.
- `retrieval-practice` – add practice questions once the material is learnable.
- `concept-mapping` – give an overview of many related concepts.
- `klarsprak` / `malgruppsanpassning` – language and audience adaptation.
- `tillganglighetsgranskning` – accessibility review before publication.

## Reference files

- `references/method.md` – theory, the effects with signals and fixes, multimedia principles, the measurement critique, myths.
- `references/examples.md` – short before/after redesigns (fictional).
- `references/limitations.md` – what the review can and cannot establish.
- `references/sources.md` and `references/skillverket-principles.md` – sources and shared principles.
