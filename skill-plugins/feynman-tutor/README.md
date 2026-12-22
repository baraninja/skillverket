# Skillverket: Feynman Tutor

Coaches learners to explain a concept in their own words, finds the gaps, asks questions and sends them back to the source – without explaining it for them.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `feynman-tutor` – Coaches a learner through the Feynman Technique – the learner explains a concept in their own words, the skill locates the gaps (unexplained terms, skipped step…

## Installation

Claude Code:

```
/plugin install feynman-tutor --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add feynman-tutor@skillverket
```

Antigravity CLI:

```
agy plugin install https://github.com/baraninja/skillverket/tree/main/skill-plugins/feynman-tutor
```

Gemini CLI (företagslicens eller betald API-nyckel):

```
gemini skills install https://github.com/baraninja/skillverket.git --path skill-plugins/feynman-tutor/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
