# Källor för Statistikvisualisering och diagramval

Genererad från Skillverkets källregister. Källorna är grupperade efter normativ status så att du kan skilja rättsliga krav från rekommendationer och praxis.
Kontrollera alltid aktuell version hos utgivaren innan du hänvisar till en källa i ett beslutsunderlag.

## Rättsliga krav

- **Lag (2018:1937) om tillgänglighet till digital offentlig service**, SFS 2018:1937. Riksdagen (SFS 2018:1937) (2019-01-01) – https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/lag-20181937-om-tillganglighet-till-digital_sfs-2018-1937/
  - Stöder: Offentliga aktörers webbplatser och appar ska uppfylla tillgänglighetskrav (genomför webbtillgänglighetsdirektivet (EU) 2016/2102)
  - Stöder: Offentliga aktörer ska publicera en tillgänglighetsredogörelse
  - Begränsning: Tillsynsmyndighet är Digg, som slås ihop med PTS till Digitaliseringsmyndigheten 2027-01-01.
- **Språklag (2009:600)**, SFS 2009:600. Riksdagen (SFS 2009:600) (2009) – https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/spraklag-2009600_sfs-2009-600/
  - Stöder: Språket i offentlig verksamhet ska vara vårdat, enkelt och begripligt (11 §)
  - Stöder: Svenska är huvudspråk i Sverige (4 §)

## Officiella rekommendationer och vägledningar

- **Analysis Function – Policy store (vägledning om diagram, osäkerhet, statistikpublicering)**, Löpande. UK Government Analysis Function (2025) – https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-charts/
  - Stöder: Diagram ska väljas efter budskapet och vara tillgängliga, med tydliga axlar och undvikande av vilseledande skalor
  - Stöder: Osäkerhet i statistik bör kommuniceras tydligt till icke-specialister
  - Begränsning: Brittisk kontext.
- **Data visualisation: colours**, Uppdaterad 2026-02-12. UK Government Analysis Function (2021-11-23) – https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-colours-in-charts/
  - Stöder: Intilliggande grafiska element bör ha kontrast minst 3:1 och text minst 4,5:1
  - Stöder: Färg får inte vara det enda sättet att förmedla information (WCAG 1.4.1); märk linjer och sektorer direkt
  - Stöder: Begränsa antalet färger och serier; kontrollera diagram i gråskala och använd samma färg för samma variabel i en serie diagram
  - Begränsning: Brittisk kontext; paletten är UK-myndigheternas egen.
- **Myndigheternas skrivregler**, 8:e upplagan (senaste per 2026-12-08). Språkrådet, Institutet för språk och folkminnen (Isof) (2014) – https://www.isof.se/utforska/publikationer/publikationer/2014-01-01-myndigheternas-skrivregler
  - Stöder: Myndigheternas skrivregler är den offentliga förvaltningens gemensamma skrivregler, förvaltade av Språkrådet
  - Stöder: Senaste upplagan är den åttonde från 2014
  - Begränsning: Ingen nionde upplaga har hittats; kontrollera Isof inför varje revision.

## Etablerad praxis

- **Web Content Accessibility Guidelines (WCAG) 2.2**, W3C Recommendation (uppdaterad 2024-12). W3C (Web Accessibility Initiative) (2023-10-05) – https://www.w3.org/TR/WCAG22/
  - Stöder: WCAG 2.2 lägger till nio nya framgångskriterier jämfört med WCAG 2.1 (sex på nivå A/AA)
  - Stöder: WCAG bygger på fyra principer: möjlig att uppfatta, hanterbar, begriplig och robust
  - Begränsning: Rättsligt krav uppstår via EN 301 549; WCAG 2.2 blir baslinje i EN 301 549 V4.1.1.
- **Kolada API v3 – öppet API för nyckeltal om kommuner, regioner och enheter**, v3 (OpenAPI 3.1, kontrollerat 2026-12-08); v2 svarar 410 Gone. RKA – Rådet för främjande av kommunala analyser (2025-04-04) – https://api.kolada.se/v3/docs
  - Stöder: Kolada API version 3 släpptes 2025-04-04 med bas-URL https://api.kolada.se/v3; version 2 är avvecklad
  - Stöder: API:t har ändpunkter för nyckeltal (kpi), kommuner och regioner (municipality), kommungrupper (municipality_groups), enheter (ou) och värden (data, oudata)
  - Stöder: Kolada publicerar jämförelsegrupper 'Liknande kommuner' per verksamhetsområde (t.ex. äldreomsorg, grundskola, IFO, LSS, socioekonomi) och SKR:s kommungrupper som municipality_groups
  - Begränsning: Kontrollerat genom anrop mot openapi.json, kpi och municipality_groups 2026-12-08. Metodbeskrivningen för hur 'Liknande kommuner' tas fram har inte hittats i öppen dokumentation – kontrollera gruppens beskrivning i Kolada.

Gäller version 0.1.1 (2026-12-08).
