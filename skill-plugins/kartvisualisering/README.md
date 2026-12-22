# Skillverket: Kartvisualisering

Tematiska kartor över Sveriges kommuner och län – koropleter, små multiplar, proportionella symboler, flöden och interaktiva HTML-kartor – med kodmatchning, klassindelning, hantering av skyddade värden och integritetsgranskning, byggda på SCB:s gränser i SWEREF 99 TM.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `kartvisualisering` – Gör tematiska kartor över Sveriges kommuner och län för offentlig sektor – koropletkartor, små multiplar över år, proportionella symboler, flödeskartor (pendlin…

## Installation

Claude Code:

```
/plugin install kartvisualisering --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add kartvisualisering@skillverket
```

Antigravity CLI:

```
agy plugin install https://github.com/baraninja/skillverket/tree/main/skill-plugins/kartvisualisering
```

Gemini CLI (företagslicens eller betald API-nyckel):

```
gemini skills install https://github.com/baraninja/skillverket.git --path skill-plugins/kartvisualisering/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
