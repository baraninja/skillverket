# Källor för Demografisk analys

Genererad från Skillverkets källregister. Källorna är grupperade efter normativ status så att du kan skilja rättsliga krav från rekommendationer och praxis.
Kontrollera alltid aktuell version hos utgivaren innan du hänvisar till en källa i ett beslutsunderlag.

## Officiella rekommendationer och vägledningar

- **Befolkningsstatistik (BE0101)**, Löpande; tabeller för referensår 2025 publicerade 2026-02-24 (enligt PxWebApi-metadata). SCB – Statistiska centralbyrån – https://www.scb.se/BE0101
  - Stöder: Befolkningsstatistiken är officiell statistik och redovisar folkmängd och befolkningsförändringar (födda, döda, in- och utflyttningar) efter bland annat län, kommun, kön och ålder, med folkbokföringen hos Skatteverket som källa
  - Stöder: I Statistikdatabasen finns folkmängd per ålder och kön (TAB638, TAB5557), döda efter ålder uppnådd under året (TAB960, TAB6757), födda efter moderns ålder (TAB1264, TAB6401), flyttningar efter ålder och kön (TAB1212, TAB6640) och befolkningsförändringar per helår med justeringspost (TAB5169, TAB6481)
  - Stöder: Enligt tabellnoten för TAB5557 tillförs från referensåret 2025 en liten kontrollerad slumpmässig osäkerhet (Cell Key Method), så att redovisade totaler inte alltid är lika med summan av delarna
  - Begränsning: Tabell-id och tabellnoter kontrollerade i PxWebApi 2 den 2026-12-08. Produktsidan beskriver innehållet men inte referensdatum per tabell.
- **Sveriges framtida befolkning 2026–2070**, 2026 års befolkningsframskrivning. SCB – Statistiska centralbyrån (2026-04-16) – https://www.scb.se/publikation/60112
  - Stöder: SCB gör en befolkningsframskrivning för riket varje år; en fördjupad analys med alternativa scenarier görs vart tredje år (nästa planerad 2027)
  - Stöder: Framskrivningen bygger på antaganden om fruktsamhet, dödlighet och migration, bland annat att nuvarande migrationsregler gäller
  - Begränsning: Riksnivå. Kommunala prognoser görs av kommunerna själva eller av konsulter (ofta med SCB:s eller andras modeller) och har andra antaganden.
- **Demografisk försörjningskvot efter region. År 2000–2025 (TAB4642)**, Uppdaterad 2026-03-24 enligt PxWebApi-metadata. SCB – Statistiska centralbyrån (2026-03-24) – https://www.statistikdatabasen.scb.se/goto/sv/ssd/FkvotHVD
  - Stöder: SCB definierar den demografiska försörjningskvoten som summan av personer 0–19 år och 65 år och äldre dividerat med antalet personer 20–64 år, gånger 100; arbetsför befolkning avser här 20–64 år
  - Stöder: Tabellen redovisar även försörjningskvot från yngre (0–19) och från äldre (65+) per 100 personer 20–64 år
  - Begränsning: Definitionen gäller denna tabell; andra källor använder andra åldersgränser.
- **Skyddsmetoder för röjandekontroll**. SCB – Statistiska centralbyrån – https://www.scb.se/dokumentation/statistiska-metoder/skyddsmetoder-for-rojandekontroll/
  - Stöder: SCB använder bland annat aggregering, Cell Key Method (CKM) och avrundning för att skydda uppgifter om enskilda i statistiken
  - Stöder: Med CKM justeras statistikvärden större än noll slumpmässigt med ett heltal mellan −3 och 3, vilket gör att redovisade totaler inte alltid är lika med summan av delarna och att andelar baserade på låga frekvenser ska tolkas med försiktighet
  - Stöder: Enligt SCB:s tabellnot till befolkningstabellerna (t.ex. TAB628) tillförs från och med referensåret 2025 en liten kontrollerad slumpmässig osäkerhet med CKM
  - Begränsning: Sidan anger inget publiceringsdatum. Tabellnoten om CKM från 2025 lästes i PxWebApi-metadata för TAB628 den 2026-12-08.
- **The AQuA Book: guidance on producing quality analysis for government**, 2025 års reviderade utgåva (ersätter 2015). HM Treasury / Government Analysis Function (2025) – https://www.gov.uk/guidance/the-aqua-book
  - Stöder: Kvalitetssäkring av analys ska vara proportionerlig mot analysens betydelse och risk
  - Stöder: Analysprocessen följer faserna avgränsning, design, genomförande samt leverans, kommunikation och godkännande
  - Stöder: Beställare, analytiker och granskare har olika ansvar i kvalitetssäkringen
  - Begränsning: Brittisk statsförvaltning; principerna är överförbara men rollerna motsvarar inte svenska.

## Forskningsbaserad metodik

- **A Practitioner's Guide to State and Local Population Projections**, The Springer Series on Demographic Methods and Population Analysis. Stanley K. Smith, Jeff Tayman och David A. Swanson (Springer) (2013) – https://doi.org/10.1007/978-94-007-7551-0
  - Stöder: Handbok för befolkningsprojektioner på regional och lokal nivå med kapitel om dödlighet, fruktsamhet, migration, implementering av kohortkomponentmetoden, utvärdering av projektioner och projektioner för små områden
  - Begränsning: Titel, författare, förlag, år och kapitelrubriker kontrollerade via Crossref (DOI 10.1007/978-94-007-7551-0) och bibliotekskatalog 2026-12-08. Bokens text har inte lästs; skillens metodbeskrivning är egen.
  - Verifieringsstatus: partially-verified – kontrollera uppgiften.
- **Forecasting: Principles and Practice (3rd ed)**, 3:e upplagan (onlineversion, senast ändrad 2026-12-05). Rob J Hyndman och George Athanasopoulos (Monash University) (2021) – https://otexts.com/fpp3/
  - Stöder: Enkla referensmetoder (naiv, säsongsnaiv, medelvärde, drift) ska användas som jämförelse för mer avancerade prognosmetoder
  - Stöder: Prognoser bör redovisas med prognosintervall, och träffsäkerhet bör bedömas på data som inte använts för att skatta modellen (t.ex. rullande ursprung)
  - Stöder: MAPE är odefinierat eller missvisande när utfallet är noll eller nära noll; skalade mått som MASE är alternativ
  - Begränsning: Utgivningsåret för tredje upplagan anges inte på startsidan (2021 enligt allmän kunskap). Exemplen är i R.

## Etablerad praxis

- **Den framtida befolkningen i Sveriges län och kommuner 2024–2040**, Regional befolkningsframskrivning 2024 (tabeller TAB698 och TAB694, 2024–2070). SCB – Statistiska centralbyrån (2024-06-11) – https://www.scb.se/BE0401
  - Stöder: SCB tar fram regionala befolkningsframskrivningar för län och kommuner vart tredje år, utöver den officiella statistiken; den senaste publicerades 2024-06-11
  - Stöder: Enligt tabellnoten bygger beräkningarna på vad som observerats under de senaste nio åren och ett antagande om att utvecklingen fortsätter, utan hänsyn till planerat bostadsbyggande, företagsetableringar eller andra mål i kommunerna
  - Stöder: De regionala framskrivningarna överensstämmer med riksframskrivningen, och osäkerheten ökar med åren
  - Begränsning: Produktsidan och PxWebApi-metadata (TAB698) lästa 2026-12-08. Själva rapporten har inte lästs.
- **PxWebApi 2 – SCB:s API för Statistikdatabasen**, PxWebApi 2 (apiVersion 2.3.2 enligt /config 2026-12-08). SCB – Statistiska centralbyrån (2025-10) – https://www.scb.se/vara-tjanster/oppna-data/pxwebapi/
  - Stöder: SCB släppte PxWebApi 2 i oktober 2025; version 1 fungerar till årsskiftet 2026/2027
  - Stöder: PxWebApi 2 har en gräns på 150 000 dataceller per anrop och 30 anrop per 10 sekunder per IP-adress
  - Stöder: API:t svarar på https://statistikdatabasen.scb.se/api/v2/ (även https://api.scb.se/OV0104/v2beta/api/v2/ svarade vid kontroll)
  - Begränsning: Vilken bas-URL som är SCB:s långsiktigt officiella har inte bekräftats i skriftlig dokumentation; båda svarade 2026-12-08. v1 avvecklas runt årsskiftet 2026/2027 – skript mot v1 slutar fungera.
  - Verifieringsstatus: partially-verified – kontrollera uppgiften.
- **Kolada API v3 – öppet API för nyckeltal om kommuner, regioner och enheter**, v3 (OpenAPI 3.1, kontrollerat 2026-12-08); v2 svarar 410 Gone. RKA – Rådet för främjande av kommunala analyser (2025-04-04) – https://api.kolada.se/v3/docs
  - Stöder: Kolada API version 3 släpptes 2025-04-04 med bas-URL https://api.kolada.se/v3; version 2 är avvecklad
  - Stöder: API:t har ändpunkter för nyckeltal (kpi), kommuner och regioner (municipality), kommungrupper (municipality_groups), enheter (ou) och värden (data, oudata)
  - Stöder: Kolada publicerar jämförelsegrupper 'Liknande kommuner' per verksamhetsområde (t.ex. äldreomsorg, grundskola, IFO, LSS, socioekonomi) och SKR:s kommungrupper som municipality_groups
  - Begränsning: Kontrollerat genom anrop mot openapi.json, kpi och municipality_groups 2026-12-08. Metodbeskrivningen för hur 'Liknande kommuner' tas fram har inte hittats i öppen dokumentation – kontrollera gruppens beskrivning i Kolada.

Gäller version 0.2.0 (2026-12-11).
