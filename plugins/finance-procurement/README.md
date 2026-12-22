# Skillverket: Ekonomi och upphandling

Ekonomistyrning, budget, uppföljning, kostnadsanalys, investeringsbedömning och offentlig upphandling.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `budgetanalys` – Stödjer budgetanalys och ekonomisk uppföljning i kommun, region och statlig myndighet – budget mot utfall, avvikelseanalys, helårsprognos, volym- och priseffekt…
- `investeringsbedomning` – Stöder investeringsbedömning och investeringskalkyler i kommuner, regioner och statliga myndigheter – behovsprövning, alternativ, investeringsutgift, driftkonse…
- `kostnadsanalys` – Gör kostnadsanalyser för kommun, region och statlig myndighet – kostnadsbegrepp (direkta och indirekta, fasta och rörliga, marginalkostnad, alternativkostnad),…
- `kostnadsnyttoanalys` – Planerar och genomför samhällsekonomiska kostnadsnyttoanalyser (CBA), kostnadseffektivitetsanalyser och multikriterieanalyser för offentlig sektor – problemform…
- `kravspecifikation` – Skriver och granskar kravspecifikationer i offentlig upphandling – funktionskrav och tekniska krav, ska-krav och bör-krav/tilldelningskriterier, proportionalite…
- `upphandlingsforberedelse` – Stöd för att förbereda en offentlig upphandling – behovsanalys, marknadsanalys och marknadsdialog (RFI), uppskattat värde och tröskelvärden, val av förfarande e…

## Installation

Claude Code:

```
/plugin install finance-procurement --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add finance-procurement@skillverket
```

Antigravity CLI:

```
agy plugin install https://github.com/baraninja/skillverket/tree/main/plugins/finance-procurement
```

Gemini CLI (företagslicens eller betald API-nyckel):

```
gemini skills install https://github.com/baraninja/skillverket.git --path plugins/finance-procurement/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
