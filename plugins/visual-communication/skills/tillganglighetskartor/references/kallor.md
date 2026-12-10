# Källor för Tillgänglighets- och restidskartor

Genererad från Skillverkets källregister. Källorna är grupperade efter normativ status så att du kan skilja rättsliga krav från rekommendationer och praxis.
Kontrollera alltid aktuell version hos utgivaren innan du hänvisar till en källa i ett beslutsunderlag.

## Rättsliga krav

- **OpenStreetMap – upphovsrätt och licens (ODbL)**, Open Database License (ODbL) 1.0. OpenStreetMap Foundation – https://www.openstreetmap.org/copyright
  - Stöder: OpenStreetMap-data är licensierade under ODbL och kräver erkännande av OpenStreetMap och dess bidragsgivare
  - Stöder: Den som ändrar eller bygger vidare på datan får sprida resultatet bara under samma licens (share-alike)
  - Begränsning: Sammanfattning av licenssidan; den fullständiga licenstexten hos Open Data Commons gäller. Vad som räknas som bearbetad databas respektive "produced work" (t.ex. en karta) avgörs enligt licenstexten.

## Officiella rekommendationer och vägledningar

- **Statistik på rutor – befolkning per kilometerruta (öppna geodata)**, Årgångar 2015–2025; WFS-lager stat:befolkning_1km_<år> och stat:Rutnat_1x1km_sweref99tm (kontrollerat 2026-12-08). SCB – Statistiska centralbyrån – https://www.scb.se/hitta-statistik/regional-statistik-och-kartor/geodata/oppna-geodata/statistik-pa-rutor/
  - Stöder: SCB publicerar folkbokförd befolkning per kilometerruta som öppna geodata, både Inspire-harmoniserat (ETRS89) och i SWEREF 99 TM
  - Stöder: Variabler är befolkning totalt, efter kön och efter ålder i femårsklasser; källan är Registret över totalbefolkningen och koordinater från Lantmäteriets adress- och fastighetsdatabas
  - Stöder: En statistisk skyddsmetod gör att redovisade totaler inte alltid är lika med summan av delarna
  - Begränsning: Upplösningen 1 km är grov i tätorter; rutor med få invånare har osäkra värden på grund av röjandeskyddet. Sidan anger inget publiceringsdatum.
- **Demografiska statistikområden (DeSO) och Regionala statistikområden (RegSO) – öppna geodata**, DeSO 2025 och RegSO 2025 (version 2025_v2, referensdatum 20250101); äldre DeSO 2018 och RegSO 2020 finns kvar. SCB – Statistiska centralbyrån (2025) – https://www.scb.se/vara-tjanster/oppna-data/oppna-geodata/demografiska-statistikomraden-deso/
  - Stöder: SCB införde 2025 nya versioner av DeSO och RegSO; statistik från och med 2025 redovisas enligt DeSO 2025/RegSO 2025 och äldre årgångar räknas inte om
  - Stöder: DeSO och RegSO följer läns- och kommungränserna
  - Stöder: DeSO 2025 har 6 160 områden och RegSO 2025 3 363 områden enligt SCB:s WFS 2026-12-08
  - Begränsning: Stora filer (DeSO 2025 ca 42 MB, RegSO 2025 ca 34 MB som GeoPackage). Fysiskt detaljerade gränser, inte förenklade för tematiska kartor. DeSO 2018 och DeSO 2025 är inte jämförbara utan kopplingstabell (SCB publicerar historiska förändringar och kopplingstabeller som xlsx).
- **Digitala gränser – län, kommuner och LA-regioner (koordinatfiler i SWEREF 99 TM)**, shape_svenska_260225.zip (Kommun_Sweref99TM: shapefil 2023-05-16, 290 kommuner; Lan_Sweref99TM_region: 2013-11-28, 21 län; LAomraden_2024). SCB – Statistiska centralbyrån (2026-02-25) – https://www.scb.se/hitta-statistik/regional-statistik-och-kartor/regionala-indelningar/digitala-granser/
  - Stöder: SCB tillhandahåller kommun- och länsgränser i SWEREF 99 TM som ArcView-shape och MapInfo TAB utan kostnad under CC0
  - Stöder: Gränserna är förenklade och anpassade för tematisering av statistik; SCB anger att de inte är lämpliga för analyser och hänvisar till Lantmäteriet för exakta gränser
  - Stöder: Kommunfilen har 290 polygoner med fälten KnKod (4 tecken) och KnNamn; länsfilen har 21 polygoner med fälten LnKod (2 tecken) och LnNamn
  - Begränsning: Förenklade gränser, bara aktuell indelning (inga årgångar). Länsfilen är från 2013 och kommunfilen från 2023; kontrollera mot SCB:s kodlista vid varje indelningsändring. dbf saknar .cpg – teckenkodning är Windows-1252/Latin-1. Kommunfilens .prj saknar EPSG-kod (GRS 80, TM 15°E, k=0,9996, FE 500000 = SWEREF 99 TM/EPSG:3006 till parametrarna); länsfilens .prj anger EPSG 3006. LnNamn är genitivform utan "län" (t.ex. "Stockholms"). Nedladdnings-URL:en innehåller ett datum och byts när SCB uppdaterar.
- **SWEREF 99, projektioner**. Lantmäteriet – https://www.lantmateriet.se/sv/geodata/gps-geodesi-och-swepos/referenssystem/tvadimensionella-system/sweref-99-projektioner/
  - Stöder: SWEREF 99 TM är en transversal Mercatorprojektion (Gauss konforma projektion) med medelmeridian 15° Ö, skalfaktor 0,9996 och 500 000 m tillägg österut
  - Stöder: SWEREF 99 TM är avsedd för tillämpningar på nationell nivå där hela landet ska kunna avbildas skarvlöst i en projektion
  - Begränsning: Sidan anger inget publiceringsdatum. EPSG-koden 3006 anges inte på sidan utan kommer från EPSG-registret och SCB:s länsfil.

## Etablerad praxis

- **Förskolor – geokodade arbetsställen (öppna geodata)**, forskolor_2025_sweref.zip (GeoPackage, SWEREF 99 TM), hämtad 2026-12-08. SCB – Statistiska centralbyrån (2025-12) – https://www.scb.se/hitta-statistik/regional-statistik-och-kartor/geodata/oppna-geodata/forskolor/
  - Stöder: Förskolor visas som en koordinatsatt punkt per arbetsställe utifrån belägenhetsadressen i SCB:s företagsregister (SNI 85100)
  - Stöder: En del verksamheter anger huvudkontorets adress, och alla adresser kan inte koordinatsättas, vilket ger bortfall
  - Stöder: Geokodningen uppdateras en gång per år
  - Begränsning: Punkterna visar registrerad adress, inte nödvändigtvis förskolans faktiska läge; bortfall förekommer. Kommunens egen förteckning över förskoleenheter är bättre för beslut.
- **GTFS Sverige 2 – nationella tidtabelldata för kollektivtrafik**. Trafiklab (Samtrafiken) – https://www.trafiklab.se/api/gtfs-datasets/gtfs-sverige-2/
  - Stöder: Data från GTFS Sverige 2 är tillgängliga under CC0 1.0
  - Stöder: Datamängden följer GTFS-formatet med bl.a. hållplatser (stops.txt med stop_lat och stop_lon)
  - Begränsning: Hållplatslägen ger inte turtäthet eller restid; restid med kollektivtrafik kräver tidtabellsberäkning (t.ex. r5, OpenTripPlanner) utanför skillens skript. Nedladdning kräver registrering.
  - Verifieringsstatus: partially-verified – kontrollera uppgiften.
- **Lantmäteriets öppna geodata**. Lantmäteriet – https://www.lantmateriet.se/sv/geodata/vara-produkter/oppna-data/
  - Stöder: Lantmäteriet tillhandahåller ett antal kartprodukter och annan geografisk information som öppna geodata under CC0
  - Begränsning: Vilka produkter som ingår (t.ex. topografiska vägar, hydrografi) ska kontrolleras på sidan vid användning; vissa produkter kräver inloggning i Geotorget.
  - Verifieringsstatus: partially-verified – kontrollera uppgiften.
- **Web Content Accessibility Guidelines (WCAG) 2.2**, W3C Recommendation (uppdaterad 2024-12). W3C (Web Accessibility Initiative) (2023-10-05) – https://www.w3.org/TR/WCAG22/
  - Stöder: WCAG 2.2 lägger till nio nya framgångskriterier jämfört med WCAG 2.1 (sex på nivå A/AA)
  - Stöder: WCAG bygger på fyra principer: möjlig att uppfatta, hanterbar, begriplig och robust
  - Begränsning: Rättsligt krav uppstår via EN 301 549; WCAG 2.2 blir baslinje i EN 301 549 V4.1.1.

Gäller version 0.1.0 (2026-12-08).
