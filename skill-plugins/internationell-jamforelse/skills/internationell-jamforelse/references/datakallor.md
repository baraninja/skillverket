# Datakällor för internationella jämförelser

## Internationella och nordiska källor
| Källa | Innehåll | Att tänka på |
|---|---|---|
| **OECD Data Explorer** (data-explorer.oecd.org) | Ekonomi, välfärd, hälsa, utbildning, arbetsmarknad för OECD-länderna | Ersatte OECD.Stat 2024; gamla stats.oecd.org-länkar fungerar inte. Läs metadata för nationella avvikelser. OECD-publikationer som *Health at a Glance* och *Education at a Glance* har fotnoter om jämförbarhet. |
| **Eurostat** | Harmoniserad EU-statistik (t.ex. arbetskraftsundersökningen, EU-SILC) | Harmonisering via EU-förordningar ger god jämförbarhet för kärnindikatorer, men nationella genomförandeskillnader finns. Norge och Island ingår i många tabeller. |
| **Nordic Statistics database** (nordicstatistics.org) | Nordisk jämförande statistik om befolkning, arbetsmarknad, ekonomi, utbildning, miljö | Drivs av Nordregio för Nordiska ministerrådet. Läs villkoren för hur källan ska anges vid egen bearbetning. |
| **NOSOSCO / NOMESCO** (nhwstat.org) | Nordisk social- och hälsostatistik | Nordiska socialstatistikkommittén och hälsostatistikkommittén. Fokus på jämförbarhet men nationella system skiljer sig. |
| **WHO, UNESCO UIS, ILO, Världsbanken** | Hälsa, utbildning, arbete, global utveckling | Bredare landurval, ofta lägre detaljgrad. |
| **Nationella statistikbyråer** | SSB (Norge), Danmarks Statistik, Statistikcentralen (Finland), Hagstofa (Island) | Detaljerade data men nationella definitioner. SSB:s statistikbank kan nås via API/MCP i vissa miljöer. |

## Svenska aktörer med internationella jämförelser
- **SCB** levererar svensk statistik till Eurostat och OECD och kan förklara definitioner.
- **Myndighetsanalyser:** t.ex. Myndigheten för vård- och omsorgsanalys, Skolverket (PISA, TIMSS, PIRLS), Socialstyrelsen, Försäkringskassan och IFAU publicerar jämförelser med metodbeskrivningar.
- **Nordiska ministerrådet och Nordregio** publicerar nordiska jämförelser.

## Fallgropar
- **Revisioner:** internationella databaser uppdateras; ange hämtningsdatum.
- **Fördröjning:** internationella data släpar ofta ett till tre år efter nationella.
- **Saknade värden:** ett tomt fält betyder att uppgift saknas, inte noll.
- **Aggregat:** EU-genomsnitt och OECD-genomsnitt kan vara vägda eller ovägda – kontrollera.
- **Licenser:** ange källa enligt respektive organisations villkor.
