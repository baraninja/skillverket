# Skillverket: Analys av skolresultat

Analysera meritvärde, behörighet, betyg, nationella prov och Salsa på skolenhets- och huvudmannanivå som underlag för systematiskt kvalitetsarbete – med hänsyn till små kohorter, betygsättning och nytt betygssystem.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `skolresultatanalys` – Analyserar skolresultat på skolenhets-, huvudmanna- och kommunnivå – meritvärde, behörighet till gymnasiet, betyg, nationella prov, Salsa (modellberäknat värde)…

## Installation

Claude Code:

```
/plugin install skolresultatanalys --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add skolresultatanalys@skillverket
```

Antigravity CLI:

```
agy plugin install https://github.com/baraninja/skillverket/tree/main/skill-plugins/skolresultatanalys
```

Gemini CLI (företagslicens eller betald API-nyckel):

```
gemini skills install https://github.com/baraninja/skillverket.git --path skill-plugins/skolresultatanalys/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
