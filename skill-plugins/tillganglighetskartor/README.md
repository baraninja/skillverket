# Skillverket: Tillgänglighets- och restidskartor

Avstånd och restid till närmaste service, avståndszoner och befolkningsviktad täckning för kommuner – fågelvägen eller kortaste väg i ett vägnät som användaren tillhandahåller, befolkning per km-ruta eller DeSO, med metodnot, kanteffekter och licenser för SCB, Trafiklab, Lantmäteriet och OpenStreetMap.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `tillganglighetskartor` – Gör tillgänglighets- och restidskartor för kommuner och regioner – avstånd eller restid till närmaste vårdcentral, skola, förskola, bibliotek, hållplats eller a…

## Installation

Claude Code:

```
/plugin install tillganglighetskartor --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add tillganglighetskartor@skillverket
```

Antigravity CLI:

```
agy plugin install https://github.com/baraninja/skillverket/tree/main/skill-plugins/tillganglighetskartor
```

Gemini CLI (företagslicens eller betald API-nyckel):

```
gemini skills install https://github.com/baraninja/skillverket.git --path skill-plugins/tillganglighetskartor/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
