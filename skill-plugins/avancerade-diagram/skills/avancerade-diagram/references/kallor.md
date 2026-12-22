# Källor för Avancerad datavisualisering

Genererad från Skillverkets källregister. Källorna är grupperade efter normativ status så att du kan skilja rättsliga krav från rekommendationer och praxis.
Kontrollera alltid aktuell version hos utgivaren innan du hänvisar till en källa i ett beslutsunderlag.

## Rättsliga krav

- **Lag (2018:1937) om tillgänglighet till digital offentlig service**, SFS 2018:1937. Riksdagen (SFS 2018:1937) (2019-01-01) – https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/lag-20181937-om-tillganglighet-till-digital_sfs-2018-1937/
  - Stöder: Offentliga aktörers webbplatser och appar ska uppfylla tillgänglighetskrav (genomför webbtillgänglighetsdirektivet (EU) 2016/2102)
  - Stöder: Offentliga aktörer ska publicera en tillgänglighetsredogörelse
  - Begränsning: Tillsynsmyndighet är Digg, som slås ihop med PTS till Digitaliseringsmyndigheten 2027-01-01.

## Officiella rekommendationer och vägledningar

- **Data visualisation: charts**, Publicerad 2022-05-19. UK Government Analysis Function (Analysis Function Central Team, ONS) (2022-05-19) – https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-charts/
  - Stöder: Småmultiplar är ett alternativ när många serier gör ett linjediagram svårläst
  - Stöder: Annoteringar ska vara korta och placeras nära det de förklarar
  - Begränsning: Täcker inte interaktiva visualiseringar.
- **Data visualisation: colours**, Uppdaterad 2026-02-12. UK Government Analysis Function (2021-11-23) – https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-colours-in-charts/
  - Stöder: Intilliggande grafiska element bör ha kontrast minst 3:1 och text minst 4,5:1
  - Stöder: Färg får inte vara det enda sättet att förmedla information (WCAG 1.4.1); märk linjer och sektorer direkt
  - Stöder: Begränsa antalet färger och serier; kontrollera diagram i gråskala och använd samma färg för samma variabel i en serie diagram
  - Begränsning: Brittisk kontext; paletten är UK-myndigheternas egen.
- **Communicating quality, uncertainty and change**, Under översyn enligt sidan (kontrollerad 2026-12-08). UK Government Analysis Function (Data Quality Hub, ONS) (2018-12-17) – https://analysisfunction.civilservice.gov.uk/policy-store/communicating-quality-uncertainty-and-change/
  - Stöder: Osäkerhet bör synas i rubriken och visas med intervall (övre och nedre gräns) kring skattningar
  - Stöder: Solfjäderdiagram kan visa intervall för möjliga framskrivningar; textur och färg kan skilja osäkra värden från säkra
  - Stöder: Märk osäkerhet och volatilitet där den uppstår och använd ordet skattning när det är en skattning
  - Begränsning: Brittisk kontext; sidan anger att den inte är uppdaterad för tillgänglighetslagstiftning.
- **Analysis Function – Policy store (vägledning om diagram, osäkerhet, statistikpublicering)**, Löpande. UK Government Analysis Function (2025) – https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-charts/
  - Stöder: Diagram ska väljas efter budskapet och vara tillgängliga, med tydliga axlar och undvikande av vilseledande skalor
  - Stöder: Osäkerhet i statistik bör kommuniceras tydligt till icke-specialister
  - Begränsning: Brittisk kontext.
- **Myndigheternas skrivregler**, 8:e upplagan (senaste per 2026-12-08). Språkrådet, Institutet för språk och folkminnen (Isof) (2014) – https://www.isof.se/utforska/publikationer/publikationer/2014-01-01-myndigheternas-skrivregler
  - Stöder: Myndigheternas skrivregler är den offentliga förvaltningens gemensamma skrivregler, förvaltade av Språkrådet
  - Stöder: Senaste upplagan är den åttonde från 2014
  - Begränsning: Ingen nionde upplaga har hittats; kontrollera Isof inför varje revision.
- **Sveriges framtida befolkning 2026–2070**, 2026 års befolkningsframskrivning. SCB – Statistiska centralbyrån (2026-04-16) – https://www.scb.se/publikation/60112
  - Stöder: SCB gör en befolkningsframskrivning för riket varje år; en fördjupad analys med alternativa scenarier görs vart tredje år (nästa planerad 2027)
  - Stöder: Framskrivningen bygger på antaganden om fruktsamhet, dödlighet och migration, bland annat att nuvarande migrationsregler gäller
  - Begränsning: Riksnivå. Kommunala prognoser görs av kommunerna själva eller av konsulter (ofta med SCB:s eller andras modeller) och har andra antaganden.
- **Öppna jämförelser – Vad tycker de äldre om äldreomsorgen?**, Årlig undersökning; senaste resultat 2026. Socialstyrelsen (2026-10-16) – https://socialstyrelsen.se/statistik-och-data/oppna-jamforelser/socialtjanst/aldreomsorg/vad-tycker-de-aldre-om-aldreomsorgen/
  - Stöder: Socialstyrelsen genomför årligen en nationell enkätundersökning om hur äldre med hemtjänst eller i särskilt boende upplever äldreomsorgen
  - Stöder: Resultaten redovisas på nationell nivå, länsnivå, kommunnivå och utförarnivå
  - Begränsning: Metodbilagan (bortfall, tillförlitlighet, hjälp att besvara enkäten) har inte lästs i detalj; svarsfrekvens och osäkerhet ska kontrolleras per år och enhet.

## Forskningsbaserad metodik

- **Squarified Treemaps**, I: Data Visualization 2000 (Eurographics), Springer Vienna, s. 33–42. Mark Bruls, Kees Huizing och Jarke J. van Wijk (Eindhoven University of Technology) (2000) – https://doi.org/10.1007/978-3-7091-6783-0_4
  - Stöder: Squarified-algoritmen delar in en rektangel i delrektanglar med area proportionell mot värdet och strävar efter sidförhållanden nära 1, vilket gör ytorna lättare att jämföra än i klassisk slice-and-dice
  - Begränsning: Metadata kontrollerade via Crossref (DOI); själva artikeltexten lästes inte i sin helhet. Areajämförelser är svårare än längdjämförelser – treemaps passar för många delar av en helhet, inte för exakta jämförelser.
  - Verifieringsstatus: partially-verified – kontrollera uppgiften.

## Etablerad praxis

- **Color Universal Design (CUD) – How to make figures and presentations that are friendly to Colorblind people**, Ändrad 2008-02-15 och 2008-09-24. Masataka Okabe (Jikei Medical School) och Kei Ito (University of Tokyo) (2002-11-20) – https://jfly.uni-koeln.de/color/
  - Stöder: En palett med blått, himmelsblått, blågrönt, gult, orange, vermiljon och rödlila går att särskilja för personer med de vanligaste formerna av nedsatt färgseende
  - Stöder: Färg bör kompletteras med form, mönster eller direktetiketter
  - Begränsning: Paletten visas som bild på sidan; hexvärdena i skillverket_design.py (OKABE_ITO) är de allmänt använda värdena och har inte stämts av mot bilden pixel för pixel.
- **The Inflation Report projections: understanding the fan chart**, Bank of England Quarterly Bulletin 1998 Q1. Erik Britton, Paul Fisher och John Whitley, Bank of England (1998-03-01) – https://www.bankofengland.co.uk/quarterly-bulletin/1998/q1/the-inflation-report-projections-understanding-the-fan-chart
  - Stöder: Bank of England införde solfjäderdiagrammet (fan chart) för att visa en prognos som en sannolikhetsfördelning med band kring en central bana i stället för en enda linje
  - Begränsning: Kontrollerat via sidans sammanfattning; detaljer om bandens sannolikheter har inte lästs i fulltext. Ett band av scenarier (t.ex. SCB:s alternativa antaganden) är inte ett sannolikhetsintervall och ska märkas så.
  - Verifieringsstatus: partially-verified – kontrollera uppgiften.
- **Web Content Accessibility Guidelines (WCAG) 2.2**, W3C Recommendation (uppdaterad 2024-12). W3C (Web Accessibility Initiative) (2023-10-05) – https://www.w3.org/TR/WCAG22/
  - Stöder: WCAG 2.2 lägger till nio nya framgångskriterier jämfört med WCAG 2.1 (sex på nivå A/AA)
  - Stöder: WCAG bygger på fyra principer: möjlig att uppfatta, hanterbar, begriplig och robust
  - Begränsning: Rättsligt krav uppstår via EN 301 549; WCAG 2.2 blir baslinje i EN 301 549 V4.1.1.
- **prefers-reduced-motion (CSS media feature)**, Kontrollerad 2026-12-08. MDN Web Docs (Mozilla) – https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion
  - Stöder: prefers-reduced-motion har värdena no-preference och reduce och låter sidan ta bort, minska eller ersätta rörelse för användare som slagit på inställningen
  - Stöder: Skalning och panorering av stora objekt kan utlösa besvär vid vestibulära störningar; tona hellre in än flytta
  - Stöder: Funktionen har fungerat i alla större webbläsare sedan januari 2020
  - Begränsning: Referensdokumentation, inte en norm; kravnivån för rörelse finns i WCAG 2.2 (2.2.2 och 2.3.3).
- **PxWebApi 2 – SCB:s API för Statistikdatabasen**, PxWebApi 2 (apiVersion 2.3.2 enligt /config 2026-12-08). SCB – Statistiska centralbyrån (2025-10) – https://www.scb.se/vara-tjanster/oppna-data/pxwebapi/
  - Stöder: SCB släppte PxWebApi 2 i oktober 2025; version 1 fungerar till årsskiftet 2026/2027
  - Stöder: PxWebApi 2 har en gräns på 150 000 dataceller per anrop och 30 anrop per 10 sekunder per IP-adress
  - Stöder: API:t svarar på https://statistikdatabasen.scb.se/api/v2/ (även https://api.scb.se/OV0104/v2beta/api/v2/ svarade vid kontroll)
  - Begränsning: Vilken bas-URL som är SCB:s långsiktigt officiella har inte bekräftats i skriftlig dokumentation; båda svarade 2026-12-08. v1 avvecklas runt årsskiftet 2026/2027 – skript mot v1 slutar fungera.
  - Verifieringsstatus: partially-verified – kontrollera uppgiften.
- **Räkenskapssammandrag för kommuner och regioner (OE0107)**, Senaste publicering 2026-03-03 (preliminära uppgifter 2025); nästa 2027-03-02. SCB – Statistiska centralbyrån (2026-03-03) – https://www.scb.se/hitta-statistik/statistik-efter-amne/offentlig-ekonomi/finanser-for-den-kommunala-sektorn/rakenskapssammandrag-for-kommuner-och-regioner/
  - Stöder: Räkenskapssammandraget (RS) är officiell statistik som bygger på kommunernas och regionernas bokslut och innehåller resultat- och balansräkning samt kostnader per verksamhetsområde
  - Stöder: RS-uppgifter ligger till grund för många kostnadsnyckeltal i Kolada
  - Begränsning: Verksamhetsindelning och kostnadsfördelning görs av varje kommun och region, vilket påverkar jämförbarheten. Kvalitetsdeklarationen (scb.se/oe0107) bör läsas före jämförelser.
- **Kolada API v3 – öppet API för nyckeltal om kommuner, regioner och enheter**, v3 (OpenAPI 3.1, kontrollerat 2026-12-08); v2 svarar 410 Gone. RKA – Rådet för främjande av kommunala analyser (2025-04-04) – https://api.kolada.se/v3/docs
  - Stöder: Kolada API version 3 släpptes 2025-04-04 med bas-URL https://api.kolada.se/v3; version 2 är avvecklad
  - Stöder: API:t har ändpunkter för nyckeltal (kpi), kommuner och regioner (municipality), kommungrupper (municipality_groups), enheter (ou) och värden (data, oudata)
  - Stöder: Kolada publicerar jämförelsegrupper 'Liknande kommuner' per verksamhetsområde (t.ex. äldreomsorg, grundskola, IFO, LSS, socioekonomi) och SKR:s kommungrupper som municipality_groups
  - Begränsning: Kontrollerat genom anrop mot openapi.json, kpi och municipality_groups 2026-12-08. Metodbeskrivningen för hur 'Liknande kommuner' tas fram har inte hittats i öppen dokumentation – kontrollera gruppens beskrivning i Kolada.
- **Kolada – databas med nyckeltal för kommuner och regioner**, Löpande (öppet API v2/v3). RKA – Rådet för främjande av kommunala analyser (2026) – https://www.kolada.se/
  - Stöder: Kolada innehåller jämförbara nyckeltal för Sveriges kommuner och regioner
  - Stöder: Saknade värden i Kolada betyder inte noll – de kan bero på sekretess eller bortfall
  - Begränsning: Nyckeltalsdefinitioner ändras mellan år; kontrollera metadata per nyckeltal.

Gäller version 0.1.1 (2026-12-11).
