# Skillverket: Informationsförvaltarens verktygslåda

Dataskydd, informationsklassning, offentlighet och sekretess samt intern kontroll.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `konsekvensbedomning-dataskydd` – Stöd för konsekvensbedömning avseende dataskydd (DPIA) enligt artikel 35 i dataskyddsförordningen – bedömer om en konsekvensbedömning krävs (IMY:s förteckning o…
- `informationsklassning` – Stöd för informationsklassning i kommuner, regioner och myndigheter – inventering av informationsmängder och informationsägare, bedömning av konsekvenser vid br…
- `offentlighet-sekretess` – Ger en strukturerad, preliminär analys inför prövning av en begäran om att ta del av allmän handling – är det en handling, är den allmän (förvarad, inkommen ell…
- `intern-kontroll` – Stöd för intern styrning och kontroll i kommuner, regioner och statliga myndigheter – riskanalys av verksamhetens processer, intern kontrollplan, kontrollaktivi…
- `riskanalys` – Genomför och granskar riskanalyser i offentlig verksamhet – riskidentifiering, orsaker och konsekvenser (fluga/bow-tie), sannolikhet och konsekvens på definiera…

## Installation

Claude Code:

```
/plugin install informationsforvaltarens-verktygslada --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add informationsforvaltarens-verktygslada@skillverket
```

Antigravity CLI:

```
agy plugin install https://github.com/baraninja/skillverket/tree/main/plugins/informationsforvaltarens-verktygslada
```

Gemini CLI (företagslicens eller betald API-nyckel):

```
gemini skills install https://github.com/baraninja/skillverket.git --path plugins/informationsforvaltarens-verktygslada/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
