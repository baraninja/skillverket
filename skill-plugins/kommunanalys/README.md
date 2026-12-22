# Skillverket: Kommunanalys

Jämföra kommuner och regioner med relevanta jämförelsegrupper, nyckeltal, förutsättningar och tidsserier – med korrekt källangivelse och utan missvisande rankningar, i grundläge eller med Kolada- och SCB-verktyg.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `kommunanalys` – Gör jämförande analyser av kommuner och regioner – val av jämförelsegrupper (SKR:s kommungruppsindelning, Koladas liknande kommuner, strukturjusterade jämförels…

## Installation

Claude Code:

```
/plugin install kommunanalys --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add kommunanalys@skillverket
```

Antigravity CLI:

```
agy plugin install https://github.com/baraninja/skillverket/tree/main/skill-plugins/kommunanalys
```

Gemini CLI (företagslicens eller betald API-nyckel):

```
gemini skills install https://github.com/baraninja/skillverket.git --path skill-plugins/kommunanalys/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
