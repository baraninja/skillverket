# Skillverket Method Library: Learning & Knowledge Development

Learn and teach with methods supported by cognitive and educational research – retrieval practice, spacing, cognitive load, reflection and transfer.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `bloom-learning-designer` – Designs and reviews learning objectives, activities and assessment using the revised Bloom's taxonomy (Anderson & Krathwohl 2001) – cognitive process by knowled…
- `cognitive-load-reviewer` – Reviews learning materials, instructions, presentations, e-learning and how-to guides for cognitive overload using cognitive load theory (Sweller; Sweller, van…
- `concept-mapping` – Builds, coaches and reviews concept maps in Novak's sense – concepts as nodes joined by labelled links so that every link reads as a testable proposition, organ…
- `deliberate-practice` – Designs practice plans for improving a skill using deliberate practice (Ericsson, Krampe & Tesch-Römer 1993) – define what good performance looks like, break th…
- `feynman-tutor` – Coaches a learner through the Feynman Technique – the learner explains a concept in their own words, the skill locates the gaps (unexplained terms, skipped step…
- `reflective-practice` – Guides structured reflection on professional experience – reflection-on-action and reflection-in-action (Schön), the experiential learning cycle (Kolb) and a si…
- `retrieval-practice` – Turns learning material into retrieval practice and spaced review – low-stakes questions that require recalling, explaining and applying (not just recognising),…
- `teach-back` – Helps staff check that citizens, patients, pupils' parents or colleagues have understood important information, using the teach-back method from health literacy…
- `transfer-of-learning` – Plans and diagnoses whether training and teaching carry over into real use – at work, in other subjects or in real cases – using transfer research (Thorndike &…

## Installation

Claude Code:

```
/plugin install learning-knowledge-toolbox --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add learning-knowledge-toolbox@skillverket
```

Antigravity CLI:

```
agy plugin install https://github.com/baraninja/skillverket/tree/main/plugins/learning-knowledge-toolbox
```

Gemini CLI (företagslicens eller betald API-nyckel):

```
gemini skills install https://github.com/baraninja/skillverket.git --path plugins/learning-knowledge-toolbox/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
