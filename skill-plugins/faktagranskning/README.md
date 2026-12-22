# Skillverket: Faktagranskning

Granska påståenden i rapporter, pressmeddelanden, tal och AI-text mot förstahandskällor med en fast utlåtandeskala och dokumentation per påstående.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `faktagranskning` – Faktagranskar påståenden i texter – rapporter, pressmeddelanden, tal, debattartiklar, nämndunderlag och AI-genererad text. Plockar ut kontrollerbara påståenden,…

## Installation

Claude Code:

```
/plugin install faktagranskning --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add faktagranskning@skillverket
```

Antigravity CLI:

```
agy plugin install https://github.com/baraninja/skillverket/tree/main/skill-plugins/faktagranskning
```

Gemini CLI (företagslicens eller betald API-nyckel):

```
gemini skills install https://github.com/baraninja/skillverket.git --path skill-plugins/faktagranskning/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
