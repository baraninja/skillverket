# Skillverket: Remissammanställning och remissanalys

Sammanställa många remissvar med remissregister, kodning per förslag, tematisk analys av argument, ordagranna citat och full spårbarhet – utan att förväxla antal med vikt.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `remissammanstallning` – Sammanställer och analyserar inkomna remissvar – från remissregister och kodning av varje instans ställning per förslag (tillstyrker, delvis, avstyrker, ej yttr…

## Installation

Claude Code:

```
/plugin install remissammanstallning --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add remissammanstallning@skillverket
```

Antigravity CLI:

```
agy plugin install https://github.com/baraninja/skillverket/tree/main/skill-plugins/remissammanstallning
```

Gemini CLI (företagslicens eller betald API-nyckel):

```
gemini skills install https://github.com/baraninja/skillverket.git --path skill-plugins/remissammanstallning/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
