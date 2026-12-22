# Skillverket: Analytikerns verktygslåda

Datakvalitet, statistik, visualisering, effektutvärdering, kommunjämförelser och prognoser.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `datakvalitetsgranskning` – Granskar kvaliteten i data och statistik innan de används i en analys – fullständighet, korrekthet, giltighet, aktualitet, konsistens, dubbletter, saknade värde…
- `statistisk-analys` – Planerar, genomför och tolkar statistiska analyser för offentlig sektor – metodval utifrån fråga och datatyp, beskrivande statistik, spridning, gruppjämförelser…
- `statistikvisualisering` – Hjälper till att välja och utforma diagram och tabeller för statistik i offentlig sektor – diagramtyp efter budskap (jämförelse, utveckling över tid, fördelning…
- `effektutvardering` – Planerar, granskar och tolkar utvärderingar av insatser, projekt, reformer och verksamheter i offentlig sektor – från förändringsteori och programlogik, utvärde…
- `kommunanalys` – Gör jämförande analyser av kommuner och regioner – val av jämförelsegrupper (SKR:s kommungruppsindelning, Koladas liknande kommuner, strukturjusterade jämförels…
- `nyckeltalsanalys` – Stöd för nyckeltalsanalys och benchmarking i kommuner, regioner och myndigheter – granskning av nyckeltalets definition (täljare, nämnare, period), val av jämfö…
- `svenska-datakallor` – Vägvisare till svenska offentliga datakällor – SCB:s Statistikdatabas och API, Kolada, Socialstyrelsen, Skolverket, Försäkringskassan, Arbetsförmedlingen, Vårde…
- `prognosmetodik` – Metodstöd för prognoser och framskrivningar i offentlig sektor – syfte och tidshorisont, enkla referensprognoser, trendframskrivning, exponentiell utjämning, AR…
- `rojanderiskbedomning` – Stöd för röjandekontroll av statistik (statistical disclosure control) innan tabeller, diagram, kartor eller mikrodata lämnas ut eller publiceras – små celler o…
- `demografisk-analys` – Demografisk analys för kommuner och regioner – befolkningsstruktur och förändring (födda, döda, flyttningar, invandring), komponentuppdelning av folkökningen, d…

## Installation

Claude Code:

```
/plugin install analytikerns-verktygslada --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add analytikerns-verktygslada@skillverket
```

Antigravity CLI:

```
agy plugin install https://github.com/baraninja/skillverket/tree/main/plugins/analytikerns-verktygslada
```

Gemini CLI (företagslicens eller betald API-nyckel):

```
gemini skills install https://github.com/baraninja/skillverket.git --path plugins/analytikerns-verktygslada/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
