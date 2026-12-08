# AI-verkstaden: Informationsförvaltarens verktygslåda

Dataskydd, informationsklassning, offentlighet och sekretess samt intern kontroll.

Genererad av AI-verkstadens byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `konsekvensbedomning-dataskydd` – Stöd för konsekvensbedömning avseende dataskydd (DPIA) enligt artikel 35 i dataskyddsförordningen – bedömer om en konsekvensbedömning krävs (IMY:s förteckning o…
- `informationsklassning` – Stöd för informationsklassning i kommuner, regioner och myndigheter – inventering av informationsmängder och informationsägare, bedömning av konsekvenser vid br…
- `offentlighet-sekretess` – Ger en strukturerad, preliminär analys inför prövning av en begäran om att ta del av allmän handling – är det en handling, är den allmän (förvarad, inkommen ell…
- `intern-kontroll` – Stöd för intern styrning och kontroll i kommuner, regioner och statliga myndigheter – riskanalys av verksamhetens processer, intern kontrollplan, kontrollaktivi…
- `riskanalys` – Genomför och granskar riskanalyser i offentlig verksamhet – riskidentifiering, orsaker och konsekvenser (fluga/bow-tie), sannolikhet och konsekvens på definiera…

## Installation

Claude Code:

```
/plugin install informationsforvaltarens-verktygslada --marketplace baraninja/ai-verkstaden
```

Codex:

```
codex plugin marketplace add baraninja/ai-verkstaden
codex plugin add informationsforvaltarens-verktygslada@ai-verkstaden
```

Gemini CLI:

```
gemini skills install https://github.com/baraninja/ai-verkstaden.git --path plugins/informationsforvaltarens-verktygslada/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
