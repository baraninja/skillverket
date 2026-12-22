# Skillverket: Svenska offentliga datakällor

Vägvisare till svenska offentliga datakällor – vad de innehåller, nivå, uppdatering, definitioner, sekretess och hur data hämtas spårbart med eller utan API- och MCP-verktyg.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `svenska-datakallor` – Vägvisare till svenska offentliga datakällor – SCB:s Statistikdatabas och API, Kolada, Socialstyrelsen, Skolverket, Försäkringskassan, Arbetsförmedlingen, Vårde…

## Installation

Claude Code:

```
/plugin install svenska-datakallor --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add svenska-datakallor@skillverket
```

Antigravity CLI:

```
agy plugin install https://github.com/baraninja/skillverket/tree/main/skill-plugins/svenska-datakallor
```

Gemini CLI (företagslicens eller betald API-nyckel):

```
gemini skills install https://github.com/baraninja/skillverket.git --path skill-plugins/svenska-datakallor/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
