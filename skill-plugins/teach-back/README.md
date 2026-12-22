# Skillverket: Teach-back

Helps staff check that citizens, patients and others have understood important information – by asking for a restatement in their own words and re-explaining when needed.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `teach-back` – Helps staff check that citizens, patients, pupils' parents or colleagues have understood important information, using the teach-back method from health literacy…

## Installation

Claude Code:

```
/plugin install teach-back --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add teach-back@skillverket
```

Antigravity CLI:

```
agy plugin install https://github.com/baraninja/skillverket/tree/main/skill-plugins/teach-back
```

Gemini CLI (företagslicens eller betald API-nyckel):

```
gemini skills install https://github.com/baraninja/skillverket.git --path skill-plugins/teach-back/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
