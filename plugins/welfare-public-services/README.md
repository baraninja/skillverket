# AI-verkstaden: Välfärd och samhällsservice

Verksamhetsnära metodstöd för vård, omsorg, skola, socialtjänst, arbetsmarknad, samhällsplanering och krisberedskap.

Genererad av AI-verkstadens byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `aldreomsorgsanalys` – Analyserar äldreomsorgens kvalitet, kostnader och resultat på verksamhets- och kommunnivå – hemtjänst, särskilt boende och kommunal hälso- och sjukvård – med Ko…
- `risk-och-sarbarhetsanalys` – Stöder arbetet med risk- och sårbarhetsanalys (RSA) i kommuner, regioner och statliga myndigheter – planering, identifiering av samhällsviktig verksamhet och kr…
- `skolresultatanalys` – Analyserar skolresultat på skolenhets-, huvudmanna- och kommunnivå – meritvärde, behörighet till gymnasiet, betyg, nationella prov, Salsa (modellberäknat värde)…

## Installation

Claude Code:

```
/plugin install welfare-public-services --marketplace baraninja/ai-verkstaden
```

Codex:

```
codex plugin marketplace add baraninja/ai-verkstaden
codex plugin add welfare-public-services@ai-verkstaden
```

Gemini CLI:

```
gemini skills install https://github.com/baraninja/ai-verkstaden.git --path plugins/welfare-public-services/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
