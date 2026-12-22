# Skillverket: Kart- och visualiseringslådan

Kommunkartor, avancerade diagram, dashboards och Excel-rapporter byggda på verifierade data – med kodmatchning, röjandekontroll och granskning.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `kartvisualisering` – Gör tematiska kartor över Sveriges kommuner och län för offentlig sektor – koropletkartor, små multiplar över år, proportionella symboler, flödeskartor (pendlin…
- `avancerade-diagram` – Gör avancerade, publiceringsklara diagram för offentlig sektor från en JSON-specifikation – sankey, treemap, värmekarta och kalenderheatmap, befolkningspyramid…
- `dashboarddesign` – Utformar och bygger dashboards för verksamhetsuppföljning i kommuner, regioner och myndigheter – från syfte, målgrupp och urval av nyckeltal till layout (översi…
- `excel-rapport` – Bygger avancerade Excel-rapporter och Excel-dashboards för uppföljning i offentlig sektor – data som Excel-tabell, rapportblad med formler (inte inskrivna tal),…
- `statistikvisualisering` – Hjälper till att välja och utforma diagram och tabeller för statistik i offentlig sektor – diagramtyp efter budskap (jämförelse, utveckling över tid, fördelning…
- `svenska-datakallor` – Vägvisare till svenska offentliga datakällor – SCB:s Statistikdatabas och API, Kolada, Socialstyrelsen, Skolverket, Försäkringskassan, Arbetsförmedlingen, Vårde…
- `rojanderiskbedomning` – Stöd för röjandekontroll av statistik (statistical disclosure control) innan tabeller, diagram, kartor eller mikrodata lämnas ut eller publiceras – små celler o…
- `visuell-granskning` – Visuell kvalitetsgranskning av presentationer, diagram, kartor, dokument, dashboards och infografik innan de lämnas ut. Kontrollerar layout och grid, typografi,…
- `deso-regso-kartor` – Gör kartor och analyser inom en kommun på SCB:s statistikområden DeSO (demografiska statistikområden) och RegSO (regionala statistikområden), 2025 års indelning…
- `tillganglighetskartor` – Gör tillgänglighets- och restidskartor för kommuner och regioner – avstånd eller restid till närmaste vårdcentral, skola, förskola, bibliotek, hållplats eller a…
- `powerbi-rapportdesign` – Utformar Power BI-rapporter för kommuner, regioner och myndigheter – sidlayout och informationshierarki, val av visuella element, färgtema, tillgänglighet (alt-…
- `demografisk-analys` – Demografisk analys för kommuner och regioner – befolkningsstruktur och förändring (födda, döda, flyttningar, invandring), komponentuppdelning av folkökningen, d…

## Installation

Claude Code:

```
/plugin install kart-och-visualiseringslada --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add kart-och-visualiseringslada@skillverket
```

Antigravity CLI:

```
agy plugin install https://github.com/baraninja/skillverket/tree/main/plugins/kart-och-visualiseringslada
```

Gemini CLI (företagslicens eller betald API-nyckel):

```
gemini skills install https://github.com/baraninja/skillverket.git --path plugins/kart-och-visualiseringslada/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
