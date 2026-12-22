# Skillverket: Outside View Analyst

Test a budget, timeline or forecast against what actually happened in comparable projects – choose and compare reference classes, use real outcomes and show how much the answer depends on the comparison chosen.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `outside-view-analyst` – Applies reference class forecasting - the outside view (Kahneman and Tversky 1979; Lovallo and Kahneman 2003; Flyvbjerg 2006, 2008) - to estimates of cost, time…

## Installation

Claude Code:

```
/plugin install outside-view-analyst --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add outside-view-analyst@skillverket
```

Antigravity CLI:

```
agy plugin install https://github.com/baraninja/skillverket/tree/main/skill-plugins/outside-view-analyst
```

Gemini CLI (företagslicens eller betald API-nyckel):

```
gemini skills install https://github.com/baraninja/skillverket.git --path skill-plugins/outside-view-analyst/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
