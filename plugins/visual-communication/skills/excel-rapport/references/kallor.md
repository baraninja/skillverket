# Källor för Avancerade Excel-rapporter och Excel-dashboards

Genererad från Skillverkets källregister. Källorna är grupperade efter normativ status så att du kan skilja rättsliga krav från rekommendationer och praxis.
Kontrollera alltid aktuell version hos utgivaren innan du hänvisar till en källa i ett beslutsunderlag.

## Officiella rekommendationer och vägledningar

- **Data visualisation: building and managing dashboards**, Publicerad 2026-02-06. UK Government Analysis Function (GSS Presentation Champions) (2026-02-06) – https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-building-and-managing-dashboards/
  - Stöder: Bygg en dashboard bara när det finns ett identifierat användarbehov, data som uppdateras ofta och resurser för förvaltning; pröva enklare alternativ först
  - Stöder: Dashboards saknar löpande kommentar och kan leda till felslut – redovisa metadata, vilken period data avser och ändringsnoteringar vid uppdatering
  - Stöder: Publicera inte en dashboard utan att data också finns i annan form (tabell eller nedladdning)
  - Begränsning: Brittisk kontext; ger inga råd om antal nyckeltal eller layout.
- **Data visualisation: colours**, Uppdaterad 2026-02-12. UK Government Analysis Function (2021-11-23) – https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-colours-in-charts/
  - Stöder: Intilliggande grafiska element bör ha kontrast minst 3:1 och text minst 4,5:1
  - Stöder: Färg får inte vara det enda sättet att förmedla information (WCAG 1.4.1); märk linjer och sektorer direkt
  - Stöder: Begränsa antalet färger och serier; kontrollera diagram i gråskala och använd samma färg för samma variabel i en serie diagram
  - Begränsning: Brittisk kontext; paletten är UK-myndigheternas egen.

## Etablerad praxis

- **openpyxl – A Python library to read/write Excel 2010 xlsx/xlsm files**, Dokumentationen visar 3.1.3; skripten testade med 3.1.5. Eric Gazoni och Charlie Clark (öppen källkod, MIT-licens) (2024-05-29) – https://openpyxl.readthedocs.io/en/stable/
  - Stöder: openpyxl kan skapa diagram av typerna yta, stapel, bubbla, linje, punkt, cirkel, ring, radar, aktie och yta (surface)
  - Stöder: openpyxl har bara lässtöd för pivottabeller så att de bevaras i befintliga filer; det är inte avsett att klientkod ska kunna skapa pivottabeller
  - Begränsning: openpyxl räknar inte ut formler; värden beräknas när filen öppnas i Excel. Utsnitt (slicers) och kartdiagram stöds inte.
- **Get started with Copilot in Excel**, Kontrollerad 2026-12-08 (sidan saknar datum). Microsoft – https://support.microsoft.com/en-us/office/agent-mode-in-excel-a2fd6fe4-97ac-416b-b89a-22f4d1357c7a
  - Stöder: Copilot i Excel kan skapa och redigera diagram, pivottabeller och former med länk till källdata, villkorsstyrd formatering, formler över flera blad och dashboards från grunden
  - Stöder: Utsnitt (slicers) nämns inte som en dokumenterad Copilot-förmåga
  - Begränsning: Förmågor och plattformsstöd ändras ofta; redigeringsläget rullas fortfarande ut på iPad och iPhone. Se docs/research/office-copilot.md.
- **Use skills with Copilot in Excel to complete repeatable tasks**, Kontrollerad 2026-12-08 (sidan saknar datum). Microsoft – https://support.microsoft.com/excel/copilot/copilot-in-excel-skills
  - Stöder: En skill anropas i Copilot i Excel genom att skriva @ följt av skillens namn
  - Stöder: Egna skills sparas i en särskild mapp i användarens OneDrive som Copilot skapar
  - Stöder: En skill kan utöver SKILL.md innehålla mapparna scripts, references och assets; mappnamnet måste vara lika med name i SKILL.md
  - Begränsning: Skill-builder rullas ut och finns inte hos alla kunder. Utvecklarskills med Office.js-skript är förhandsversion (docs/research/office-copilot.md).
- **ECMA-376 Office Open XML file formats**, Del 1 femte utgåvan december 2016; del 2 femte utgåvan december 2021. Ecma International (även ISO/IEC 29500) (2016-12) – https://ecma-international.org/publications-and-standards/standards/ecma-376/
  - Stöder: Office Open XML är filformatet för .docx, .xlsx och .pptx, standardiserat som ECMA-376 och ISO/IEC 29500
  - Begränsning: Detaljregler om elementordning, teman, fält och formatmallar har kontrollerats i skripten men inte återgetts från standarden.
- **Kolada API v3 – öppet API för nyckeltal om kommuner, regioner och enheter**, v3 (OpenAPI 3.1, kontrollerat 2026-12-08); v2 svarar 410 Gone. RKA – Rådet för främjande av kommunala analyser (2025-04-04) – https://api.kolada.se/v3/docs
  - Stöder: Kolada API version 3 släpptes 2025-04-04 med bas-URL https://api.kolada.se/v3; version 2 är avvecklad
  - Stöder: API:t har ändpunkter för nyckeltal (kpi), kommuner och regioner (municipality), kommungrupper (municipality_groups), enheter (ou) och värden (data, oudata)
  - Stöder: Kolada publicerar jämförelsegrupper 'Liknande kommuner' per verksamhetsområde (t.ex. äldreomsorg, grundskola, IFO, LSS, socioekonomi) och SKR:s kommungrupper som municipality_groups
  - Begränsning: Kontrollerat genom anrop mot openapi.json, kpi och municipality_groups 2026-12-08. Metodbeskrivningen för hur 'Liknande kommuner' tas fram har inte hittats i öppen dokumentation – kontrollera gruppens beskrivning i Kolada.
- **Kolada – databas med nyckeltal för kommuner och regioner**, Löpande (öppet API v2/v3). RKA – Rådet för främjande av kommunala analyser (2026) – https://www.kolada.se/
  - Stöder: Kolada innehåller jämförbara nyckeltal för Sveriges kommuner och regioner
  - Stöder: Saknade värden i Kolada betyder inte noll – de kan bero på sekretess eller bortfall
  - Begränsning: Nyckeltalsdefinitioner ändras mellan år; kontrollera metadata per nyckeltal.
- **Web Content Accessibility Guidelines (WCAG) 2.2**, W3C Recommendation (uppdaterad 2024-12). W3C (Web Accessibility Initiative) (2023-10-05) – https://www.w3.org/TR/WCAG22/
  - Stöder: WCAG 2.2 lägger till nio nya framgångskriterier jämfört med WCAG 2.1 (sex på nivå A/AA)
  - Stöder: WCAG bygger på fyra principer: möjlig att uppfatta, hanterbar, begriplig och robust
  - Begränsning: Rättsligt krav uppstår via EN 301 549; WCAG 2.2 blir baslinje i EN 301 549 V4.1.1.

Gäller version 0.1.0 (2026-12-08).
