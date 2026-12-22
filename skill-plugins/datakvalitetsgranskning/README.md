# Skillverket: Datakvalitetsgranskning

Granska om data och statistik duger för en analysfråga – fullständighet, korrekthet, jämförbarhet, bortfall, klassificeringsbyten och röjanderisk – med kvalitetslogg och uttrycklig lämplighetsbedömning.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `datakvalitetsgranskning` – Granskar kvaliteten i data och statistik innan de används i en analys – fullständighet, korrekthet, giltighet, aktualitet, konsistens, dubbletter, saknade värde…

## Installation

Claude Code:

```
/plugin install datakvalitetsgranskning --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add datakvalitetsgranskning@skillverket
```

Gemini CLI:

```
gemini skills install https://github.com/baraninja/skillverket.git --path skill-plugins/datakvalitetsgranskning/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
