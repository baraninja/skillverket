# Kontrollrutin per källtyp

| Typ | Kontrollera | Var |
|---|---|---|
| Lag, förordning (`lag`, `forordning`) | Gällande lydelse, senaste ändrings-SFS, upphävande, ny ersättare, ikraftträdande- och övergångsbestämmelser | riksdagen.se (SFS och konsoliderad text), regeringen.se, Lagrummet |
| Föreskrift (`foreskrift`) | Gällande, ändrad, upphävd; utfärdande myndighets namn | Myndighetens författningssamling |
| EU-rättsakt | Konsoliderad version, ändringsakter (t.ex. AI-förordningen och (EU) 2026/1744), tillämpningsdatum | EUR-Lex |
| Officiell vägledning | Ny version, flyttad URL, ny utgivare efter ombildning | Myndighetens webbplats |
| Forskning, metodhandbok | Ny upplaga, rättelser, indragning (retraction) | Förlag, Crossref, Retraction Watch |
| Verktyg | Ny huvudversion, licensändring, ägarbyte | Projektets webbplats/repo |
| Statistik | Ny publicering, ändrad klassificering, tidsseriebrott | SCB, myndigheten |

## Förändringstyper och åtgärd
| Förändring | Åtgärd i registret | Berörda skills |
|---|---|---|
| Länk flyttad, innehåll samma | Ny `url`, `last_checked` | Ingen statusändring |
| Ny version av vägledning, små ändringar | `version`, `last_checked`, ev. `supports_claims` | Informera ansvarig |
| Författning ändrad i sak | `version`/`limitations` med ändrings-SFS | Föreslå `behover-uppdateras` om skillen bygger på den ändrade delen |
| Författning upphävd och ersatt | Ny källfil för ersättaren; gammal märks upphävd | Föreslå `behover-uppdateras` |
| Myndighet ombildad eller omdöpt | `author_org`, `url`, `limitations` ("f.d. …") | Föreslå `behover-uppdateras` om skillen hänvisar användare dit |
| Källa försvunnen utan ersättare | `verification_status: unverified`, notering | Bedöm om påståendet kan bäras av annan källa |

## Kända förändringar 2026–2027 (exempel, kontrollera i `docs/research/metodkallor.md`)
ESV i Statskontoret (2026-01-01), MSB → MCF (2026-01-01), MSBFS 2015:4–5 upphävda (2026-06-15), förordning 2007:1244 → 2024:183, AI-omnibus (EU) 2026/1744, Digg + PTS → Digitaliseringsmyndigheten (2027-01-01; Digg-länkar kontrolleras senast 2027-02-08).
