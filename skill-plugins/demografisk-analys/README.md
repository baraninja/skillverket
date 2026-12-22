# Skillverket: Demografisk analys

Befolkningsstruktur och förändring för kommuner och regioner – komponentuppdelning, försörjningskvot, åldersgrupper, behovsberäkning för förskola, skola och äldreomsorg och en enkel, genomskinlig kohortkomponentframskrivning med scenarier och jämförelse med SCB:s framskrivningar.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `demografisk-analys` – Demografisk analys för kommuner och regioner – befolkningsstruktur och förändring (födda, döda, flyttningar, invandring), komponentuppdelning av folkökningen, d…

## Installation

Claude Code:

```
/plugin install demografisk-analys --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add demografisk-analys@skillverket
```

Antigravity CLI:

```
agy plugin install https://github.com/baraninja/skillverket/tree/main/skill-plugins/demografisk-analys
```

Gemini CLI (företagslicens eller betald API-nyckel):

```
gemini skills install https://github.com/baraninja/skillverket.git --path skill-plugins/demografisk-analys/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
