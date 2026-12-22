---
name: retrieval-practice
description: Turns learning material into retrieval practice and spaced review – low-stakes questions that require recalling, explaining and applying (not just recognising), feedback for every answer, and a spacing schedule or Leitner-box set-up – and coaches learners to self-test instead of rereading. Based on the testing effect and the spacing effect, rated high-utility by Dunlosky et al. (2013). Use when a teacher, trainer, student or employee asks to "göra quizfrågor", "självtest", "exit ticket", "repetitionsschema", "frågekort", "plugga effektivt", "make a quiz", "flashcards" or "spaced repetition schedule". Questions are for learning, not for grading or ranking staff; content comes from the user's material.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: en
---

# Retrieval Practice

Produces questions that make learners pull knowledge out of memory, with feedback, and a plan for spacing the reviews over time. Implements two methods: **retrieval practice** (the testing effect) and **spaced repetition** (the spacing effect).

## When to use

- A teacher wants starter quizzes, exit tickets or practice questions for a topic.
- A trainer wants follow-up questions after a staff training day.
- A student wants to study more effectively than rereading and highlighting.
- Someone wants flashcards, a Leitner box or a review schedule before an exam or certification.

**Not for:**
- Building a complete interactive e-learning module (HTML, accessibility, progress tracking) → `interaktivt-utbildningsmaterial`. This skill can supply the question set.
- Designing learning objectives and assessment alignment → `bloom-learning-designer`.
- Understanding a concept the learner has not yet grasped → `feynman-tutor` first.
- Training a practical skill → `deliberate-practice`.
- High-stakes exams, certification tests or tests used to assess or rank employees. Say that this skill produces low-stakes practice questions; summative test construction requires item quality checks and, for staff, consideration of employment and data protection rules.

## Core rules

1. **Content from the source.** Every question and answer must be traceable to the user's material. If you add general knowledge, mark it and recommend checking. Never invent rules, figures or legal provisions to fill a quiz.
2. **Recall over recognition.** Prefer short-answer, explain, and apply-to-a-case questions. Use multiple choice with plausible distractors based on real misconceptions, not joke options.
3. **Feedback for every question.** The correct answer plus a one-line explanation; for multiple choice, why each wrong option is wrong when that helps.
4. **Low stakes.** Frame quizzes as practice. Do not recommend recording individual staff results unless the user has a lawful, explained purpose; suggest anonymous or self-scored use.
5. **No myths, no false precision.** No "learning pyramid" percentages, no learning styles, no claim of a universally optimal schedule. Schedules are rules of thumb (see `references/method.md`).
6. **Say when the material is already good.** If the user's existing questions are sound, say so and suggest only genuine improvements.

## Modes

| Mode | When | Output |
|---|---|---|
| **Quick** | "Give me 3 questions about …", an exit ticket | 3–5 questions with answers and feedback |
| **Standard** (default) | A lecture, chapter, routine or training day | 8–15 questions across types, feedback, and a spacing plan |
| **Deep** | A course or exam preparation over weeks | Question bank by topic, interleaving plan, schedule to the exam date, Leitner or app set-up, how to track and re-teach weak points |

## Procedure

1. **Clarify target and horizon.** What must be remembered, by whom, for how long (test date, "at work for a year")? Learner level? Label assumptions.
2. **Select the content.** Pick the key concepts, rules, relationships and procedures – what matters for later use, not trivia. State what you left out.
3. **Write the questions.** Mix types:
   - *Free recall:* "Write down the three conditions for …"
   - *Short answer:* one fact or term.
   - *Explain:* "Why does … lead to …?"
   - *Apply:* a short fictional case – "A resident asks for … What applies?"
   - *Multiple choice:* 3–4 options, distractors from common misconceptions.
   Match the format to what learners will need later (if they need to use a rule at work, use case questions).
4. **Write feedback.** Correct answer, one-line explanation, pointer to the section of the material.
5. **Plan spacing.** First review within 1–2 days; then progressively longer gaps fitted to the horizon (see table in `references/method.md`); missed items return sooner. Mix older and newer items in each session (interleaving).
6. **Advise on use.** Answer before looking; check immediately; re-study only what was missed; do not reread everything.
7. **Close.** Note which items are likely to be hard, and what to re-teach if many learners miss them.

## Output format

### Standard

**Question set** (numbered), each with:
> **Q1 (apply):** question
> **Answer:** …
> **Why:** one line, with pointer to the source section

**Spacing plan** – a short table of sessions (when, which items, how long).

**How to use** – 3–4 bullets for learners or for the teacher.

**Assumptions and gaps** – what was assumed about level and horizon; any content to verify.

### Quick

3–5 questions with answers and one-line feedback. No plan unless asked.

### Flashcards / Leitner

Cards as *front | back* lines, then the box rules (see `templates/leitner-box.md`).

## Calibration

- Fit the number of questions to the material; 30 questions from a one-page routine is padding.
- Do not overstate: say "well-supported" for the testing and spacing effects, but do not promise a specific grade or retention gain.
- For complex professional skills, say that quizzes support knowledge but not the skill itself.
- If the user's material is ambiguous or contradictory, write questions only on what is clear and list the ambiguity for the owner of the material.

## Combining with other methods

- `feynman-tutor` – when learners do not yet understand; explain first, then retrieve.
- `bloom-learning-designer` – to check that questions match the objectives' level.
- `cognitive-load-reviewer` – when the underlying material is overloaded.
- `transfer-of-learning` – when the goal is use at work; make questions resemble real situations.
- `interaktivt-utbildningsmaterial` – to package the questions as an accessible e-learning module.

## Reference files

- `references/method.md` – evidence, question-type guidance, spacing rules of thumb, myths.
- `templates/leitner-box.md` – a simple three- or five-box set-up.
- `references/limitations.md` – limits of the methods and the skill.
- `references/sources.md` and `references/skillverket-principles.md` – sources and shared principles.
