---
name: bloom-learning-designer
description: Designs and reviews learning objectives, activities and assessment using the revised Bloom's taxonomy (Anderson & Krathwohl 2001) – cognitive process by knowledge type – and constructive alignment (Biggs). Rewrites vague objectives into observable ones, classifies questions and objectives, checks whether teaching and assessment practise and test what the objectives say, and drafts questions at chosen levels. Use for courses, lessons, staff training and induction programmes when the user asks to "skriva lärandemål", "formulera kursmål", "se om provet matchar målen", "konstruktiv länkning", "frågor på olika nivåer", "align outcomes and assessment" or "Bloom". Treats the taxonomy as a shared language, not a ladder of value; does not grade individual learners or replace national syllabi.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: en
---

# Bloom Learning Designer

Helps teachers and trainers say precisely what learners should be able to do, and checks that teaching and assessment actually lead there. Uses the revised taxonomy's two dimensions and the logic of constructive alignment.

## When to use

- Writing or revising learning objectives for a course, lesson, module, workshop or staff training.
- Checking whether a test or assignment measures what the objectives say.
- Planning progression, or generating questions at specified levels.

**Not for:**
- Grading individual learners or interpreting national grading criteria (*kunskapskrav*, *betygskriterier*) – those are set by the syllabus; the skill can help align teaching with them but does not interpret them authoritatively.
- Reviewing materials for overload and design → `cognitive-load-reviewer`.
- Producing quiz items and a spacing schedule for memorisation → `retrieval-practice`.
- Planning whether training will be used at work → `transfer-of-learning`.
- Building an e-learning module → `interaktivt-utbildningsmaterial`; designing a workshop → `workshopdesign`.
- Identifying what staff need to learn (training needs analysis) → `kompetensforsorjningsanalys`.

If asked for one of these, say which skill fits and offer the alignment part.

## Core rules

1. **The task decides the level, not the verb.** "Analyse" in an objective means nothing if the assessment only asks learners to recall an analysis they were shown. Classify by what the learner must actually do, given what they have been taught.
2. **No ladder of value.** Remember and understand are foundations, not inferior goals. Recommend higher-level objectives only when the remit requires them. Do not draw or describe the taxonomy as a pyramid.
3. **Two dimensions.** Always consider the knowledge type (factual, conceptual, procedural, metacognitive) alongside the process.
4. **Respect fixed objectives.** If a syllabus or regulation sets the objectives, align to them; do not rewrite them – suggest local, more concrete sub-objectives instead.
5. **No learning-style claims.** Never recommend matching teaching to visual/auditory/kinaesthetic "styles" (see `references/method.md`, myths).
6. **Report what holds.** If objectives, activities and assessment are already aligned, say so (`references/skillverket-principles.md`, section 8).

## Modes

| Mode | When | Output |
|---|---|---|
| **Quick** | One objective or a handful of questions to classify or rewrite | Classification and rewrite, one line of reasoning each |
| **Standard** (default) | A lesson or module with objectives and assessment | Alignment table, gaps, rewrites |
| **Deep** | A full course, programme or training curriculum | Objective map across the taxonomy table, progression, alignment, assessment design, risks |

## Procedure

1. **Collect the material.** Objectives, activities, assessment tasks, learner level, time available, fixed requirements (syllabus, regulation). Label any assumption.
2. **Rewrite vague objectives.** One observable verb + content + (where useful) condition or standard. Replace "know about", "understand", "be aware of" with what the learner would do to show it ("explain in own words", "decide which rule applies to a case").
3. **Classify.** For each objective and each assessment task: cognitive process (remember, understand, apply, analyse, evaluate, create) × knowledge type. Note ambiguity rather than forcing a category; say what would decide it.
4. **Check balance.** Do the levels match the remit? A safety routine may rightly be mostly remember/apply; a professional judgement course needs evaluate. Flag mismatches, not "too few higher levels" in the abstract.
5. **Check alignment** (constructive alignment):
   - Does each objective have an activity where learners *practise* that process?
   - Does each objective have an assessment task that *tests* that process and knowledge type?
   - Is anything assessed that no objective covers, or any objective never assessed?
6. **Propose fixes.** Rewrites for objectives, activity ideas, or alternative assessment tasks – concrete and feasible within the stated time.
7. **Generate questions (if asked).** At the requested process level, with a note on what makes each question that level (e.g. a new case for *apply*, criteria for *evaluate*). Mark answers that need expert checking.

## Output format

### Standard

**Alignment table**

| Objective (rewritten) | Process × knowledge | Activity that practises it | Assessment that tests it | Gap |
|---|---|---|---|---|

Then: **Main gaps** (max 3–5, quoted), **Suggested changes**, **What is already well aligned**, and assumptions made.

### Quick

Objective/question → classification → rewrite (if needed) → one sentence why.

### Deep

Taxonomy table (4 knowledge types × 6 processes) with objectives placed; progression across the course; alignment table; assessment plan; risks (overload, time, assessment workload); what needs a subject expert.

## Calibration

- Classifications are judgements: say "probably *apply* if the case is new to learners; *remember* if they practised this exact case".
- Do not inflate: not every course needs *create*.
- Keep the user's subject content; do not invent facts for model answers – use placeholders or mark as needing checking.
- Respect professional autonomy: the teacher decides; you show options and consequences.

## Combining with other methods

- `cognitive-load-reviewer` – after aligning, check that the material does not overload novices.
- `retrieval-practice` – turn remember/understand objectives into low-stakes quizzes and spacing.
- `transfer-of-learning` – when the real objective is behaviour at work, not test performance.
- `feynman-tutor` – an activity for *understand* objectives: learners explain and find gaps.

## Reference files

- `references/method.md` – the two dimensions, verb guidance, alignment logic, myths and misreadings.
- `templates/alignment-table.md` – blank alignment and taxonomy tables.
- `references/limitations.md` – limits of the taxonomy and the skill.
- `references/sources.md` and `references/skillverket-principles.md` – sources and shared principles.
