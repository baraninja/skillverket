# Källor för Nyckeltalsanalys och benchmarking

Genererad från Skillverkets källregister. Källorna är grupperade efter normativ status så att du kan skilja rättsliga krav från rekommendationer och praxis.
Kontrollera alltid aktuell version hos utgivaren innan du hänvisar till en källa i ett beslutsunderlag.

## Rättsliga krav

- **Lag (2004:773) om kommunalekonomisk utjämning**, SFS 2004:773 i senaste lydelse (beräkningsregler i förordning 2004:881). Riksdagen (SFS 2004:773) (2004) – https://www.riksdagen.se/sv/dokument-lagar/dokument/_sfs-2004-773
  - Stöder: Det kommunalekonomiska utjämningssystemet regleras i lag (2004:773) och förordning (2004:881)
  - Begränsning: Ändras ofta; kontrollera senaste lydelse.
- **Kommunallag (2017:725)**, SFS 2017:725, ändrad t.o.m. SFS 2026:1991. Riksdagen (SFS 2017:725) (2017) – https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/kommunallag-2017725_sfs-2017-725/
  - Stöder: Ärenden som ska avgöras av fullmäktige ska beredas av en nämnd eller fullmäktigeberedning (5 kap. 26 §)
  - Stöder: Nämnderna ska se till att verksamheten bedrivs enligt mål och riktlinjer och att den interna kontrollen är tillräcklig (6 kap. 6 §)
  - Stöder: Delegering av beslutanderätt regleras i 6 kap. 37–40 §§
  - Begränsning: 6 kap. 6 § kontrollerad mot lagtext 2026-12-08; övriga paragrafhänvisningar bör kontrolleras mot aktuell lydelse.

## Officiella rekommendationer och vägledningar

- **Kommunalekonomisk utjämning och utjämning av LSS-kostnader (statistik och beskrivning)**, Utjämningsåret 2027 (preliminär beskrivning juni 2026). SCB – Statistiska centralbyrån (2026-06-17) – https://www.scb.se/OE0115
  - Stöder: Utjämningssystemet för kommuner består av inkomstutjämning, kostnadsutjämning, strukturbidrag, införandebidrag och regleringsbidrag/-avgift
  - Stöder: Kostnadsutjämningen kompenserar för strukturella kostnadsskillnader som kommunen inte kan påverka
  - Begränsning: Regeringen remitterade i november 2025 ändringar i kostnadsutjämningen (bl.a. administration för små kommuner); beslut ej bekräftat.
- **Öppna jämförelser – socialtjänst och hälso- och sjukvård**, Löpande årliga publiceringar. Socialstyrelsen (2026) – https://www.socialstyrelsen.se/statistik-och-data/oppna-jamforelser/
  - Stöder: Öppna jämförelser redovisar indikatorer för kvalitet och resultat i kommuners och regioners verksamheter
  - Begränsning: Indikatorer bygger delvis på enkäter med självrapportering – tolka med försiktighet.

## Forskningsbaserad metodik

- **League Tables and Their Limitations: Statistical Issues in Comparisons of Institutional Performance**. Harvey Goldstein och David J. Spiegelhalter, Journal of the Royal Statistical Society, Series A, 159(3), s. 385 ff. (1996) – https://doi.org/10.2307/2983325
  - Stöder: Rangordningar av organisationer är osäkra; rangplatser bör redovisas med osäkerhetsintervall och skillnader mellan närliggande placeringar är ofta inte meningsfulla
  - Stöder: Jämförelser av resultat mellan organisationer kräver justering för skillnader i förutsättningar (case mix) och hänsyn till slumpvariation, särskilt vid små populationer
  - Begränsning: Metadata (titel, tidskrift, volym, år, författare) kontrollerad via Crossref 2026-12-08; fulltexten är inte läst i sessionen. Klassisk metodartikel – senare litteratur har utvecklat metoderna.
  - Verifieringsstatus: partially-verified – kontrollera uppgiften.

## Etablerad praxis

- **Kolada – databas med nyckeltal för kommuner och regioner**, Löpande (öppet API v2/v3). RKA – Rådet för främjande av kommunala analyser (2026) – https://www.kolada.se/
  - Stöder: Kolada innehåller jämförbara nyckeltal för Sveriges kommuner och regioner
  - Stöder: Saknade värden i Kolada betyder inte noll – de kan bero på sekretess eller bortfall
  - Begränsning: Nyckeltalsdefinitioner ändras mellan år; kontrollera metadata per nyckeltal.
- **Kolada API v3 – öppet API för nyckeltal om kommuner, regioner och enheter**, v3 (OpenAPI 3.1, kontrollerat 2026-12-08); v2 svarar 410 Gone. RKA – Rådet för främjande av kommunala analyser (2025-04-04) – https://api.kolada.se/v3/docs
  - Stöder: Kolada API version 3 släpptes 2025-04-04 med bas-URL https://api.kolada.se/v3; version 2 är avvecklad
  - Stöder: API:t har ändpunkter för nyckeltal (kpi), kommuner och regioner (municipality), kommungrupper (municipality_groups), enheter (ou) och värden (data, oudata)
  - Stöder: Kolada publicerar jämförelsegrupper 'Liknande kommuner' per verksamhetsområde (t.ex. äldreomsorg, grundskola, IFO, LSS, socioekonomi) och SKR:s kommungrupper som municipality_groups
  - Begränsning: Kontrollerat genom anrop mot openapi.json, kpi och municipality_groups 2026-12-08. Metodbeskrivningen för hur 'Liknande kommuner' tas fram har inte hittats i öppen dokumentation – kontrollera gruppens beskrivning i Kolada.
- **RKA – Rådet för främjande av kommunala analyser**, Löpande. RKA (ideell förening, staten och SKR) (2026) – https://www.rka.nu/
  - Stöder: RKA är huvudman för Kolada och främjar jämförelser mellan kommuner
  - Begränsning: Ingen myndighet – normativ status endast praxis.
- **Kommungruppsindelning 2023**, 2023 (samma nio grupper som 2017). SKR – Sveriges Kommuner och Regioner (publicerad även via SCB) (2023-01-01) – https://www.scb.se/hitta-statistik/regional-statistik-och-kartor/regionala-indelningar/funktionella-regioner-och-kommungrupper/
  - Stöder: SKR:s kommungruppsindelning 2023 delar in kommunerna i nio grupper inom tre huvudgrupper
  - Stöder: Jämförelser mellan liknande kommuner bör göras inom samma kommungrupp eller med andra strukturjusterade jämförelser
  - Begränsning: SKR:s egen djuplänk gav 404 vid kontroll; SCB:s sida och PDF (skl-kommungrupper-2023.pdf) fungerar.
- **Vården i siffror**, Löpande. SKR – Sveriges Kommuner och Regioner (2026) – https://vardenisiffror.se/
  - Stöder: Vården i siffror redovisar jämförbara indikatorer för hälso- och sjukvård per region och enhet
  - Begränsning: Indikatorer har olika önskvärd riktning; maskerade värden är inte noll.

Gäller version 0.1.0 (2026-12-11).
