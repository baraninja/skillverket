# Skillverket: Beslutsunderlag

Ta fram sakliga beslutsunderlag – tjänsteskrivelser, beslutspromemorior och ledningssammanfattningar – med problem, mål, alternativ inklusive nollalternativ, bedömning, konsekvenser, risker och förslag till beslut.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `beslutsunderlag` – Tar fram beslutsunderlag för kommun, region och statlig myndighet – problemformulering, bakgrund och nuläge, mål, alternativ inklusive nollalternativ, bedömning…

## Installation

Claude Code:

```
/plugin install beslutsunderlag --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add beslutsunderlag@skillverket
```

Antigravity CLI:

```
agy plugin install https://github.com/baraninja/skillverket/tree/main/skill-plugins/beslutsunderlag
```

Gemini CLI (företagslicens eller betald API-nyckel):

```
gemini skills install https://github.com/baraninja/skillverket.git --path skill-plugins/beslutsunderlag/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
