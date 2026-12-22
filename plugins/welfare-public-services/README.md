# Skillverket: Välfärd och samhällsservice

Verksamhetsnära metodstöd för vård, omsorg, skola, socialtjänst, arbetsmarknad, samhällsplanering och krisberedskap.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `aldreomsorgsanalys` – Analyserar äldreomsorgens kvalitet, kostnader och resultat på verksamhets- och kommunnivå – hemtjänst, särskilt boende och kommunal hälso- och sjukvård – med Ko…
- `risk-och-sarbarhetsanalys` – Stöder arbetet med risk- och sårbarhetsanalys (RSA) i kommuner, regioner och statliga myndigheter – planering, identifiering av samhällsviktig verksamhet och kr…
- `skolresultatanalys` – Analyserar skolresultat på skolenhets-, huvudmanna- och kommunnivå – meritvärde, behörighet till gymnasiet, betyg, nationella prov, Salsa (modellberäknat värde)…

## Installation

Claude Code:

```
/plugin install welfare-public-services --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add welfare-public-services@skillverket
```

Antigravity CLI:

```
agy plugin install https://github.com/baraninja/skillverket/tree/main/plugins/welfare-public-services
```

Gemini CLI (företagslicens eller betald API-nyckel):

```
gemini skills install https://github.com/baraninja/skillverket.git --path plugins/welfare-public-services/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
