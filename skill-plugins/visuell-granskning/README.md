# Skillverket: Visuell kvalitetsgranskning

Granskar presentationer, diagram, kartor, dokument, dashboards och infografik – layout, typografi, kontrast, tillgänglighet, konsekvens, grafisk profil, statistisk korrekthet och siffror mot källan – med skript, rendering och prioriterade åtgärder.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `visuell-granskning` – Visuell kvalitetsgranskning av presentationer, diagram, kartor, dokument, dashboards och infografik innan de lämnas ut. Kontrollerar layout och grid, typografi,…

## Installation

Claude Code:

```
/plugin install visuell-granskning --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add visuell-granskning@skillverket
```

Antigravity CLI:

```
agy plugin install https://github.com/baraninja/skillverket/tree/main/skill-plugins/visuell-granskning
```

Gemini CLI (företagslicens eller betald API-nyckel):

```
gemini skills install https://github.com/baraninja/skillverket.git --path skill-plugins/visuell-granskning/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
