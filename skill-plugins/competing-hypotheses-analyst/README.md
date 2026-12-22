# Skillverket: Competing Hypotheses Analyst

Compare several explanations in a matrix, judge which evidence really distinguishes them and try to reject hypotheses – with base rates, weighting and an honest account of the method's limits.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `competing-hypotheses-analyst` – Runs an analysis of competing hypotheses (ACH, after Richards Heuer) – generating mutually exclusive explanations, listing evidence and assumptions, building a…

## Installation

Claude Code:

```
/plugin install competing-hypotheses-analyst --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add competing-hypotheses-analyst@skillverket
```

Gemini CLI:

```
gemini skills install https://github.com/baraninja/skillverket.git --path skill-plugins/competing-hypotheses-analyst/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
