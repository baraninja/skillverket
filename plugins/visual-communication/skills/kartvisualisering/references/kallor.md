# Källor för Kartvisualisering

Genererad från Skillverkets källregister. Källorna är grupperade efter normativ status så att du kan skilja rättsliga krav från rekommendationer och praxis.
Kontrollera alltid aktuell version hos utgivaren innan du hänvisar till en källa i ett beslutsunderlag.

## Officiella rekommendationer och vägledningar

- **Digitala gränser – län, kommuner och LA-regioner (koordinatfiler i SWEREF 99 TM)**, shape_svenska_260225.zip (Kommun_Sweref99TM: shapefil 2023-05-16, 290 kommuner; Lan_Sweref99TM_region: 2013-11-28, 21 län; LAomraden_2024). SCB – Statistiska centralbyrån (2026-02-25) – https://www.scb.se/hitta-statistik/regional-statistik-och-kartor/regionala-indelningar/digitala-granser/
  - Stöder: SCB tillhandahåller kommun- och länsgränser i SWEREF 99 TM som ArcView-shape och MapInfo TAB utan kostnad under CC0
  - Stöder: Gränserna är förenklade och anpassade för tematisering av statistik; SCB anger att de inte är lämpliga för analyser och hänvisar till Lantmäteriet för exakta gränser
  - Stöder: Kommunfilen har 290 polygoner med fälten KnKod (4 tecken) och KnNamn; länsfilen har 21 polygoner med fälten LnKod (2 tecken) och LnNamn
  - Begränsning: Förenklade gränser, bara aktuell indelning (inga årgångar). Länsfilen är från 2013 och kommunfilen från 2023; kontrollera mot SCB:s kodlista vid varje indelningsändring. dbf saknar .cpg – teckenkodning är Windows-1252/Latin-1. Kommunfilens .prj saknar EPSG-kod (GRS 80, TM 15°E, k=0,9996, FE 500000 = SWEREF 99 TM/EPSG:3006 till parametrarna); länsfilens .prj anger EPSG 3006. LnNamn är genitivform utan "län" (t.ex. "Stockholms"). Nedladdnings-URL:en innehåller ett datum och byts när SCB uppdaterar.
- **Län och kommuner – koder, namn och indelningsändringar**, Län och kommuner 2026 (kommunlankod-2026.xlsx); Kommuner med kopplingar till andra indelningar 2026-01-01 (knkopplingar_2026.xlsx); Ändringar i kommunindelningen efter 1974 (kommunandringar_20230829.pdf). SCB – Statistiska centralbyrån (2026-01-01) – https://www.scb.se/hitta-statistik/regional-statistik-och-kartor/regionala-indelningar/lan-och-kommuner/
  - Stöder: SCB förtecknar regionala indelningar och fastställer koder för län och kommuner; Sverige har 21 län och 290 kommuner (2026)
  - Stöder: Kommunkoden har fyra siffror där de två första är länskoden
  - Stöder: Knivsta (0330) utbröts ur Uppsala kommun 2003-01-01
  - Begränsning: Kodlistan gäller indelningen 1 januari respektive år. SCB:s "Kommunändringar 1974-idag (xlsx)" är en äldre .xls (senast sparad 2014) – använd PDF:en från 2023-08-29 för senare ändringar. REGINA (SCB:s uttagssystem) har indelningar från 1952 men har inte kontrollerats här.
- **Demografiska statistikområden (DeSO) och Regionala statistikområden (RegSO) – öppna geodata**, DeSO 2025 och RegSO 2025 (version 2025_v2, referensdatum 20250101); äldre DeSO 2018 och RegSO 2020 finns kvar. SCB – Statistiska centralbyrån (2025) – https://www.scb.se/vara-tjanster/oppna-data/oppna-geodata/demografiska-statistikomraden-deso/
  - Stöder: SCB införde 2025 nya versioner av DeSO och RegSO; statistik från och med 2025 redovisas enligt DeSO 2025/RegSO 2025 och äldre årgångar räknas inte om
  - Stöder: DeSO och RegSO följer läns- och kommungränserna
  - Stöder: DeSO 2025 har 6 160 områden och RegSO 2025 3 363 områden enligt SCB:s WFS 2026-12-08
  - Begränsning: Stora filer (DeSO 2025 ca 42 MB, RegSO 2025 ca 34 MB som GeoPackage). Fysiskt detaljerade gränser, inte förenklade för tematiska kartor. DeSO 2018 och DeSO 2025 är inte jämförbara utan kopplingstabell (SCB publicerar historiska förändringar och kopplingstabeller som xlsx).
- **Kommun, län och rike Nedladdning (administrativ indelning, GeoPackage)**, Årsvisa filer 1971, 1980, 1990, 2000, 2010, 2020, 2025, 2026 samt "aktuell" (uppdateras veckovis; senast 2026-12-04). Lantmäteriet (2025-02-03) – https://api.lantmateriet.se/stac-vektor/v1/collections/kommun-lan-rike
  - Stöder: Lantmäteriet tillhandahåller exakta kommun-, läns- och riksgränser som GeoPackage i SWEREF 99 TM (EPSG:3006), både aktuella och som årgångar tillbaka till 1971
  - Stöder: Nedladdning kräver behörighet via Geotorget (Basic-autentisering mot dl1.lantmateriet.se)
  - Begränsning: Inte nedladdad 2026-12-08 eftersom inloggning krävs; attributfält och antal objekt är därför inte kontrollerade. Licensen är läst ur STAC-metadata, inte ur ett produktblad. Kontrollera Lantmäteriets villkor på https://lantmateriet.se/en/geodata/our-products/open-data innan paketering.
  - Verifieringsstatus: partially-verified – kontrollera uppgiften.
- **SWEREF 99, projektioner**. Lantmäteriet – https://www.lantmateriet.se/sv/geodata/gps-geodesi-och-swepos/referenssystem/tvadimensionella-system/sweref-99-projektioner/
  - Stöder: SWEREF 99 TM är en transversal Mercatorprojektion (Gauss konforma projektion) med medelmeridian 15° Ö, skalfaktor 0,9996 och 500 000 m tillägg österut
  - Stöder: SWEREF 99 TM är avsedd för tillämpningar på nationell nivå där hela landet ska kunna avbildas skarvlöst i en projektion
  - Begränsning: Sidan anger inget publiceringsdatum. EPSG-koden 3006 anges inte på sidan utan kommer från EPSG-registret och SCB:s länsfil.
- **Skyddsmetoder för röjandekontroll**. SCB – Statistiska centralbyrån – https://www.scb.se/dokumentation/statistiska-metoder/skyddsmetoder-for-rojandekontroll/
  - Stöder: SCB använder bland annat aggregering, Cell Key Method (CKM) och avrundning för att skydda uppgifter om enskilda i statistiken
  - Stöder: Med CKM justeras statistikvärden större än noll slumpmässigt med ett heltal mellan −3 och 3, vilket gör att redovisade totaler inte alltid är lika med summan av delarna och att andelar baserade på låga frekvenser ska tolkas med försiktighet
  - Stöder: Enligt SCB:s tabellnot till befolkningstabellerna (t.ex. TAB628) tillförs från och med referensåret 2025 en liten kontrollerad slumpmässig osäkerhet med CKM
  - Begränsning: Sidan anger inget publiceringsdatum. Tabellnoten om CKM från 2025 lästes i PxWebApi-metadata för TAB628 den 2026-12-08.
- **Handbok i statistisk röjandekontroll**, 2015. SCB – Statistiska centralbyrån (arbetsgrupp under Rådet för den officiella statistiken) (2015) – https://www.scb.se/contentassets/0cd92207266d40eb8829244d51d90b94/handbok-i-statistisk-rojandekontroll.pdf
  - Stöder: Statistik som redovisas i tabeller kan röja uppgifter om enskilda, särskilt vid små celler, dominanta uppgiftslämnare och länkade tabeller.
  - Stöder: Skyddsmetoder omfattar bland annat undertryckning av celler, sammanslagning av kategorier och störningsmetoder.
  - Stöder: SCB använder Cell Key Method (CKM) för viss registerbaserad statistik, vilket innebär att små slumpmässiga avvikelser läggs till och att summor inte alltid stämmer med delarna (scb.se/FAQ-CKM, kontrollerad 2026-12-08).
  - Begränsning: Handboken är från 2015; SCB:s arbete med CKM är senare och beskrivs på scb.se. Ger inga fasta gränsvärden som gäller alla statistikområden.

## Forskningsbaserad metodik

- **ColorBrewer.org: An Online Tool for Selecting Colour Schemes for Maps**. Harrower M, Brewer CA; The Cartographic Journal 2003;40(1):27–37 (2003) – https://doi.org/10.1179/000870403235002042
  - Stöder: Färgskalor för tematiska kartor väljs efter datatyp – sekventiella för värden med en riktning, divergerande för avvikelser från ett meningsfullt mittvärde och kvalitativa för kategorier
  - Stöder: Antalet urskiljbara klasser i en koroplet är begränsat, och skalor bör väljas med hänsyn till nedsatt färgseende och återgivning i tryck och på skärm
  - Begränsning: Bibliografiska uppgifter kontrollerade mot Crossref 2026-12-08; förlagets sida blockerar automatisk hämtning, så artikeltexten har inte lästs i denna session. Påståendena är allmänt vedertagen kartografisk praxis som artikeln och verktyget ColorBrewer representerar.
  - Verifieringsstatus: partially-verified – kontrollera uppgiften.
- **On Grouping for Maximum Homogeneity**. Fisher WD; Journal of the American Statistical Association 1958;53(284):789–798 (1958) – https://doi.org/10.1080/01621459.1958.10501479
  - Stöder: En endimensionell serie kan delas i k grupper så att kvadratsumman inom grupperna minimeras exakt med dynamisk programmering; metoden ligger till grund för 'naturliga brytpunkter' (Fisher-Jenks) i kartografin
  - Begränsning: Bibliografiska uppgifter kontrollerade mot Crossref 2026-12-08; förlagets sida blockerar automatisk hämtning. Kopplingen till Jenks naturliga brytpunkter är vedertagen i kartografisk litteratur men Jenks egen text (1967) har inte kontrollerats.
  - Verifieringsstatus: partially-verified – kontrollera uppgiften.
- **Implications of Web Mercator and Its Use in Online Mapping**. Battersby SE, Finn MP, Usery EL, Yamamoto KH; Cartographica 2014;49(2):85–101 (2014) – https://doi.org/10.3138/carto.49.2.2313
  - Stöder: Web Mercator är utformad för webbkartor med plattor och förvränger ytor kraftigt på höga breddgrader; den är olämplig när ytor ska jämföras, som i tematiska kartor
  - Begränsning: Bibliografiska uppgifter kontrollerade mot Crossref 2026-12-08; förlagets sida blockerar automatisk hämtning, så artikeltexten har inte lästs i denna session. Att Mercatorprojektionens areaskala ökar med 1/cos²(latitud) är matematiskt givet.
  - Verifieringsstatus: partially-verified – kontrollera uppgiften.

## Etablerad praxis

- **Kolada API v3 – öppet API för nyckeltal om kommuner, regioner och enheter**, v3 (OpenAPI 3.1, kontrollerat 2026-12-08); v2 svarar 410 Gone. RKA – Rådet för främjande av kommunala analyser (2025-04-04) – https://api.kolada.se/v3/docs
  - Stöder: Kolada API version 3 släpptes 2025-04-04 med bas-URL https://api.kolada.se/v3; version 2 är avvecklad
  - Stöder: API:t har ändpunkter för nyckeltal (kpi), kommuner och regioner (municipality), kommungrupper (municipality_groups), enheter (ou) och värden (data, oudata)
  - Stöder: Kolada publicerar jämförelsegrupper 'Liknande kommuner' per verksamhetsområde (t.ex. äldreomsorg, grundskola, IFO, LSS, socioekonomi) och SKR:s kommungrupper som municipality_groups
  - Begränsning: Kontrollerat genom anrop mot openapi.json, kpi och municipality_groups 2026-12-08. Metodbeskrivningen för hur 'Liknande kommuner' tas fram har inte hittats i öppen dokumentation – kontrollera gruppens beskrivning i Kolada.
- **Kolada – databas med nyckeltal för kommuner och regioner**, Löpande (öppet API v2/v3). RKA – Rådet för främjande av kommunala analyser (2026) – https://www.kolada.se/
  - Stöder: Kolada innehåller jämförbara nyckeltal för Sveriges kommuner och regioner
  - Stöder: Saknade värden i Kolada betyder inte noll – de kan bero på sekretess eller bortfall
  - Begränsning: Nyckeltalsdefinitioner ändras mellan år; kontrollera metadata per nyckeltal.
- **PxWebApi 2 – SCB:s API för Statistikdatabasen**, PxWebApi 2 (apiVersion 2.3.2 enligt /config 2026-12-08). SCB – Statistiska centralbyrån (2025-10) – https://www.scb.se/vara-tjanster/oppna-data/pxwebapi/
  - Stöder: SCB släppte PxWebApi 2 i oktober 2025; version 1 fungerar till årsskiftet 2026/2027
  - Stöder: PxWebApi 2 har en gräns på 150 000 dataceller per anrop och 30 anrop per 10 sekunder per IP-adress
  - Stöder: API:t svarar på https://statistikdatabasen.scb.se/api/v2/ (även https://api.scb.se/OV0104/v2beta/api/v2/ svarade vid kontroll)
  - Begränsning: Vilken bas-URL som är SCB:s långsiktigt officiella har inte bekräftats i skriftlig dokumentation; båda svarade 2026-12-08. v1 avvecklas runt årsskiftet 2026/2027 – skript mot v1 slutar fungera.
  - Verifieringsstatus: partially-verified – kontrollera uppgiften.
- **Web Content Accessibility Guidelines (WCAG) 2.2**, W3C Recommendation (uppdaterad 2024-12). W3C (Web Accessibility Initiative) (2023-10-05) – https://www.w3.org/TR/WCAG22/
  - Stöder: WCAG 2.2 lägger till nio nya framgångskriterier jämfört med WCAG 2.1 (sex på nivå A/AA)
  - Stöder: WCAG bygger på fyra principer: möjlig att uppfatta, hanterbar, begriplig och robust
  - Begränsning: Rättsligt krav uppstår via EN 301 549; WCAG 2.2 blir baslinje i EN 301 549 V4.1.1.

Gäller version 0.2.0 (2026-12-09).
