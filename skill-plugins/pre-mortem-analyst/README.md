# Skillverket: Pre-Mortem Analyst

Stress-test a plan before it starts – imagine it has already failed, or ask what would guarantee failure – and turn the answers into changes, owners and warning signs.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `pre-mortem-analyst` – Stress-tests plans, projects and decisions before they start with two related methods – the pre-mortem (Gary Klein, 2007 – imagine the plan has already failed a…

## Installation

Claude Code:

```
/plugin install pre-mortem-analyst --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add pre-mortem-analyst@skillverket
```

Gemini CLI:

```
gemini skills install https://github.com/baraninja/skillverket.git --path skill-plugins/pre-mortem-analyst/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
