# Källor för Rapportdesign i Power BI

Genererad från Skillverkets källregister. Källorna är grupperade efter normativ status så att du kan skilja rättsliga krav från rekommendationer och praxis.
Kontrollera alltid aktuell version hos utgivaren innan du hänvisar till en källa i ett beslutsunderlag.

## Rättsliga krav

- **EN 301 549 – Accessibility requirements for ICT products and services**, V4.1.1 (publicerad hösten 2026; ersätter V3.2.1 från 2021). ETSI/CEN/CENELEC (2026-09) – https://www.etsi.org/deliver/etsi_en/301500_301599/301549/
  - Stöder: EN 301 549 är den harmoniserade standarden för tillgänglighet i IKT och grunden för DOS-lagens krav
  - Stöder: Version 4.1.1 flyttar webbaslinjen från WCAG 2.1 till WCAG 2.2
  - Begränsning: Presumtion om överensstämmelse kräver hänvisning i EUT; när V4.1.1 citeras var inte bekräftat 2026-12-08 (sekundärkällor angav ca 30 nov 2026). Uppgifter från sekundärkällor.
  - Verifieringsstatus: partially-verified – kontrollera uppgiften.
- **Lag (2018:1937) om tillgänglighet till digital offentlig service**, SFS 2018:1937. Riksdagen (SFS 2018:1937) (2019-01-01) – https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/lag-20181937-om-tillganglighet-till-digital_sfs-2018-1937/
  - Stöder: Offentliga aktörers webbplatser och appar ska uppfylla tillgänglighetskrav (genomför webbtillgänglighetsdirektivet (EU) 2016/2102)
  - Stöder: Offentliga aktörer ska publicera en tillgänglighetsredogörelse
  - Begränsning: Tillsynsmyndighet är Digg, som slås ihop med PTS till Digitaliseringsmyndigheten 2027-01-01.

## Officiella rekommendationer och vägledningar

- **Data visualisation: building and managing dashboards**, Publicerad 2026-02-06. UK Government Analysis Function (GSS Presentation Champions) (2026-02-06) – https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-building-and-managing-dashboards/
  - Stöder: Bygg en dashboard bara när det finns ett identifierat användarbehov, data som uppdateras ofta och resurser för förvaltning; pröva enklare alternativ först
  - Stöder: Dashboards saknar löpande kommentar och kan leda till felslut – redovisa metadata, vilken period data avser och ändringsnoteringar vid uppdatering
  - Stöder: Publicera inte en dashboard utan att data också finns i annan form (tabell eller nedladdning)
  - Begränsning: Brittisk kontext; ger inga råd om antal nyckeltal eller layout.
- **Handbok i statistisk röjandekontroll**, 2015. SCB – Statistiska centralbyrån (arbetsgrupp under Rådet för den officiella statistiken) (2015) – https://www.scb.se/contentassets/0cd92207266d40eb8829244d51d90b94/handbok-i-statistisk-rojandekontroll.pdf
  - Stöder: Statistik som redovisas i tabeller kan röja uppgifter om enskilda, särskilt vid små celler, dominanta uppgiftslämnare och länkade tabeller.
  - Stöder: Skyddsmetoder omfattar bland annat undertryckning av celler, sammanslagning av kategorier och störningsmetoder.
  - Stöder: SCB använder Cell Key Method (CKM) för viss registerbaserad statistik, vilket innebär att små slumpmässiga avvikelser läggs till och att summor inte alltid stämmer med delarna (scb.se/FAQ-CKM, kontrollerad 2026-12-08).
  - Begränsning: Handboken är från 2015; SCB:s arbete med CKM är senare och beskrivs på scb.se. Ger inga fasta gränsvärden som gäller alla statistikområden.

## Etablerad praxis

- **Use report themes in Power BI / Create custom report themes in Power BI Desktop**, ms.date 2026-08-31 (båda sidorna), kontrollerade 2026-12-08. Microsoft (2026-08-31) – https://learn.microsoft.com/en-us/power-bi/create-reports/report-themes-create-custom
  - Stöder: En temafil i JSON kräver bara egenskapen name; övriga egenskaper ärvs från bastemat
  - Stöder: Temat har fyra huvuddelar – temafärger (dataColors, good/neutral/bad, maximum/center/minimum/null), strukturfärger (t.ex. firstLevelElements, background, tableAccent), textklasser (callout, title, header, label m.fl.) och visualStyles
  - Stöder: Power BI validerar temat mot ett JSON-schema vid import och avvisar fält som inte känns igen
  - Begränsning: Beskriver inte alla visualStyles-egenskaper – de finns i JSON-schemat (källan microsoft-powerbi-temaschema). Sidan om att använda teman ligger på https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-report-themes.
- **Report Theme JSON Schema (reportThemeSchema-2.160.json)**, 2.160 (senaste filen i mappen 2026-12-08). Microsoft (github.com/microsoft/powerbi-desktop-samples) – https://github.com/microsoft/powerbi-desktop-samples/tree/main/Report%20Theme%20JSON%20Schema
  - Stöder: Schemat 2.160 tillåter inga andra toppnivåfält än de listade (additionalProperties false) och kräver bara name
  - Stöder: Textklasserna är title, label, callout, header, largeTitle, dataTitle, boldLabel, largeLabel, largeLightLabel, lightLabel, semiboldLabel, smallLabel, smallLightLabel och smallDataLabel med egenskaperna fontFace, fontSize (8–60), fontWeight och color
  - Stöder: Färger anges som
  - Begränsning: Schemat uppdateras med Power BI-versionerna; fältlistan i pbi_tema.py ska stämmas av mot nyaste schemat vid varje översyn.
- **Design Power BI reports for accessibility**, ms.date 2026-08-31, kontrollerad 2026-12-08. Microsoft (2026-08-31) – https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-accessibility-creating-reports
  - Stöder: Alt-text anges under Format > Allmänt och har en gräns på 250 tecken; den kan göras dynamisk med DAX-mått och villkorsstyrd formatering
  - Stöder: Tabbordningen ställs in i fönstret Markering (Visa > Markering > Tabbordning); dekorativa former och bilder ska döljas i tabbordningen
  - Stöder: Power BI Desktop följer Windows högkontrastläge automatiskt; i tjänsten kan högkontrastfärger väljas under Visa > Högkontrastfärger i redigeringsläget
  - Begränsning: Hänvisar till WCAG 2.1 för kontrast; Skillverket använder WCAG 2.2 (samma kontrastkrav).
- **Power BI Desktop projects (PBIP) och Power BI Desktop project report folder (PBIR)**, ms.date 2026-09-23 (projects-report, projects-overview, projects-external-editing), kontrollerade 2026-12-08. Microsoft (2026-09-23) – https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-report
  - Stöder: PBIP och PBIR är allmänt tillgängliga och PBIR är standardformatet för rapporter
  - Stöder: PBIR är ett publikt dokumenterat format som stöder ändringar från andra program; varje fil har ett publikt JSON-schema
  - Stöder: En PBIR-rapport består av definition.pbir (med datasetReference byPath eller byConnection), definition/version.json, definition/report.json, pages/pages.json, page.json per sida och visual.json per visuellt element
  - Begränsning: Beskriver inte innehållet i enskilda visuella elements objects (t.ex. textrutors stycken); sådant måste provas i Power BI Desktop. Översiktssidan finns på https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-overview.
- **Copilot for Power BI overview**, ms.date 2026-08-24, kontrollerad 2026-12-08. Microsoft (2026-08-24) – https://learn.microsoft.com/en-us/power-bi/create-reports/copilot-introduction
  - Stöder: Copilot i Power BI kräver betald Fabric-kapacitet (F2 eller högre) eller Power BI Premium (P1 eller högre); Pro eller PPU räcker inte, och testkapacitet stöds inte
  - Stöder: Administratörsinställningen för Copilot och Azure OpenAI måste vara på, och kapaciteten måste ligga i en region som stöds
  - Stöder: Copilot-fönstret i rapporter är allmänt tillgängligt; den fristående Copilot-upplevelsen och Copilot i appar avvecklas
  - Begränsning: Förmågorna ändras snabbt; kontrollera sidan före användning. Flerspråkigt stöd anges inte som officiellt för fristående Copilot.
- **Understand star schema and the importance for Power BI**, ms.date 2024-12-30, kontrollerad 2026-12-08. Microsoft (2024-12-30) – https://learn.microsoft.com/en-us/power-bi/guidance/star-schema
  - Stöder: Modelltabeller bör vara antingen dimensionstabeller (filtrering och gruppering) eller faktatabeller (summering) med konsekvent granularitet
  - Stöder: Explicita mått i DAX ger kontroll över hur kolumner summeras
  - Stöder: Rollspelande dimensioner (t.ex. flera datum) löses med inaktiva relationer och USERELATIONSHIP eller med en dimensionstabell per roll
  - Begränsning: Inte en fullständig genomgång av dimensionsmodellering.
- **Row-level security (RLS) with Power BI**, ms.date 2026-05-13, kontrollerad 2026-12-08. Microsoft (2026-05-13) – https://learn.microsoft.com/en-us/fabric/security/service-admin-row-level-security
  - Stöder: Radnivåsäkerhet begränsar bara användare med rollen Visningsprogram (Viewer), inte Administratör, Medlem eller Deltagare i arbetsytan
  - Stöder: Roller och DAX-filter definieras i Power BI Desktop; medlemmar läggs till i Power BI-tjänsten; rollen provas med Testa som roll
  - Stöder: Dynamisk radnivåsäkerhet använder USERPRINCIPALNAME() och en mappningstabell
  - Begränsning: Gäller semantiska modeller i Power BI/Fabric; analystjänstmodeller med live-anslutning hanteras i källmodellen.
- **DIVIDE function vs divide operator (/) in DAX**, Uppdaterad 2026-01-13 enligt sidans metadata, kontrollerad 2026-12-08. Microsoft – https://learn.microsoft.com/en-us/dax/best-practices/dax-divide-function-operator
  - Stöder: DIVIDE returnerar BLANK när nämnaren är noll eller tom och rekommenderas när nämnaren kan vara noll eller tom
  - Stöder: För mått är BLANK oftast bättre än ett alternativt värde, eftersom visuella element då döljer tomma grupper
- **DAX query view in Power BI**, Uppdaterad 2026-10-23 enligt sidans metadata, kontrollerad 2026-12-08. Microsoft – https://learn.microsoft.com/en-us/power-bi/transform-model/dax-query-view
  - Stöder: En DAX-fråga kräver EVALUATE; DEFINE MEASURE skapar frågeomfattade mått som kan läggas in i modellen med Update model with changes eller CodeLens
  - Stöder: Beskrivningar av mått kan skrivas som ///-kommentarer ovanför MEASURE och sparas med måttet
  - Stöder: DAX-funktionen FORMAT har ett valfritt tredje argument för språkinställning (locale_name) och returnerar text
  - Begränsning: FORMAT-uppgiften kommer från funktionsreferensen https://learn.microsoft.com/en-us/dax/format-function-dax (kontrollerad samma dag).
- **Optimization guide for Power BI**, ms.date 2024-12-30, kontrollerad 2026-12-08. Microsoft (2024-12-30) – https://learn.microsoft.com/en-us/power-bi/guidance/power-bi-optimization
  - Stöder: Begränsa antalet visuella element per rapportsida och använd detaljgenomgång eller knappbeskrivningssidor för detaljer
  - Stöder: Använd så snäva filter som möjligt, till exempel Top N i stora tabeller
  - Stöder: Beskrivande namn, beskrivningar, dolda kolumner och explicita mått gör modellen lättare att använda
  - Begränsning: Anger ingen siffra för högsta antal visuella element.
- **Web Content Accessibility Guidelines (WCAG) 2.2**, W3C Recommendation (uppdaterad 2024-12). W3C (Web Accessibility Initiative) (2023-10-05) – https://www.w3.org/TR/WCAG22/
  - Stöder: WCAG 2.2 lägger till nio nya framgångskriterier jämfört med WCAG 2.1 (sex på nivå A/AA)
  - Stöder: WCAG bygger på fyra principer: möjlig att uppfatta, hanterbar, begriplig och robust
  - Begränsning: Rättsligt krav uppstår via EN 301 549; WCAG 2.2 blir baslinje i EN 301 549 V4.1.1.
- **Color Universal Design (CUD) – How to make figures and presentations that are friendly to Colorblind people**, Ändrad 2008-02-15 och 2008-09-24. Masataka Okabe (Jikei Medical School) och Kei Ito (University of Tokyo) (2002-11-20) – https://jfly.uni-koeln.de/color/
  - Stöder: En palett med blått, himmelsblått, blågrönt, gult, orange, vermiljon och rödlila går att särskilja för personer med de vanligaste formerna av nedsatt färgseende
  - Stöder: Färg bör kompletteras med form, mönster eller direktetiketter
  - Begränsning: Paletten visas som bild på sidan; hexvärdena i skillverket_design.py (OKABE_ITO) är de allmänt använda värdena och har inte stämts av mot bilden pixel för pixel.
- **Kolada API v3 – öppet API för nyckeltal om kommuner, regioner och enheter**, v3 (OpenAPI 3.1, kontrollerat 2026-12-08); v2 svarar 410 Gone. RKA – Rådet för främjande av kommunala analyser (2025-04-04) – https://api.kolada.se/v3/docs
  - Stöder: Kolada API version 3 släpptes 2025-04-04 med bas-URL https://api.kolada.se/v3; version 2 är avvecklad
  - Stöder: API:t har ändpunkter för nyckeltal (kpi), kommuner och regioner (municipality), kommungrupper (municipality_groups), enheter (ou) och värden (data, oudata)
  - Stöder: Kolada publicerar jämförelsegrupper 'Liknande kommuner' per verksamhetsområde (t.ex. äldreomsorg, grundskola, IFO, LSS, socioekonomi) och SKR:s kommungrupper som municipality_groups
  - Begränsning: Kontrollerat genom anrop mot openapi.json, kpi och municipality_groups 2026-12-08. Metodbeskrivningen för hur 'Liknande kommuner' tas fram har inte hittats i öppen dokumentation – kontrollera gruppens beskrivning i Kolada.

Gäller version 0.1.0 (2026-12-08).
