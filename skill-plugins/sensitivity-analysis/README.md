# Skillverket: Sensitivity Analysis

Test how robust an appraisal, ranking or forecast is – tornado diagrams, switching values, scenarios and global sensitivity analysis.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `sensitivity-analysis` – Tests how robust an appraisal, ranking or forecast is to its uncertain assumptions – one-at-a-time analysis with tornado diagrams, break-even points and switchi…

## Installation

Claude Code:

```
/plugin install sensitivity-analysis --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add sensitivity-analysis@skillverket
```

Antigravity CLI:

```
agy plugin install https://github.com/baraninja/skillverket/tree/main/skill-plugins/sensitivity-analysis
```

Gemini CLI (företagslicens eller betald API-nyckel):

```
gemini skills install https://github.com/baraninja/skillverket.git --path skill-plugins/sensitivity-analysis/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
