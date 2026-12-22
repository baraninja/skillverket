# Skillverket: Data och statistik

Statistik, datakvalitet, visualisering, prognoser, effektutvärdering och officiella datakällor.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `datakvalitetsgranskning` – Granskar kvaliteten i data och statistik innan de används i en analys – fullständighet, korrekthet, giltighet, aktualitet, konsistens, dubbletter, saknade värde…
- `demografisk-analys` – Demografisk analys för kommuner och regioner – befolkningsstruktur och förändring (födda, döda, flyttningar, invandring), komponentuppdelning av folkökningen, d…
- `effektutvardering` – Planerar, granskar och tolkar utvärderingar av insatser, projekt, reformer och verksamheter i offentlig sektor – från förändringsteori och programlogik, utvärde…
- `nyckeltalsanalys` – Stöd för nyckeltalsanalys och benchmarking i kommuner, regioner och myndigheter – granskning av nyckeltalets definition (täljare, nämnare, period), val av jämfö…
- `prognosmetodik` – Metodstöd för prognoser och framskrivningar i offentlig sektor – syfte och tidshorisont, enkla referensprognoser, trendframskrivning, exponentiell utjämning, AR…
- `rojanderiskbedomning` – Stöd för röjandekontroll av statistik (statistical disclosure control) innan tabeller, diagram, kartor eller mikrodata lämnas ut eller publiceras – små celler o…
- `statistikvisualisering` – Hjälper till att välja och utforma diagram och tabeller för statistik i offentlig sektor – diagramtyp efter budskap (jämförelse, utveckling över tid, fördelning…
- `statistisk-analys` – Planerar, genomför och tolkar statistiska analyser för offentlig sektor – metodval utifrån fråga och datatyp, beskrivande statistik, spridning, gruppjämförelser…
- `svenska-datakallor` – Vägvisare till svenska offentliga datakällor – SCB:s Statistikdatabas och API, Kolada, Socialstyrelsen, Skolverket, Försäkringskassan, Arbetsförmedlingen, Vårde…

## Installation

Claude Code:

```
/plugin install data-statistics --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add data-statistics@skillverket
```

Antigravity CLI:

```
agy plugin install https://github.com/baraninja/skillverket/tree/main/plugins/data-statistics
```

Gemini CLI (företagslicens eller betald API-nyckel):

```
gemini skills install https://github.com/baraninja/skillverket.git --path plugins/data-statistics/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
