# Metodik för kartor på DeSO och RegSO

Innehåll
1. Indelningarna
2. Koder och versioner
3. Hämta geodata
4. Hämta statistik
5. DeSO eller RegSO
6. Mått, normalisering och klassindelning
7. Segregationsmått
8. Tolkningsrisker

## 1. Indelningarna

- **DeSO** (demografiska statistikområden) delar hela Sverige i 6 160 områden (2025 års version) som följer läns- och kommungränser. De flesta har mellan 700 och 3 000 invånare (SCB). Gränserna följer i möjligaste mån gator, vattendrag och järnvägar.
- **RegSO** (regionala statistikområden) är sammanslagningar av DeSO, 3 363 områden 2025, med namn (t.ex. "Gamla Uppsala"). Används när DeSO blir för små eller när mottagaren behöver namngivna områden.
- **Version 2025** infördes 2025: stora områden delades, gruvpåverkade områden justerades, täckningen utökades till territorialgränsen (även vatten), gränser justerades mot vägar och vatten och mot kommungränserna från 1 januari 2025, och kommuner med flera centralorter fick i regel en. Äldre årgångar räknas inte om.

## 2. Koder och versioner

| Kod | Exempel | Innehåll |
|---|---|---|
| DeSO | `0380C1010` | kommunkod (4) + kategori (A/B/C) + löpnummer (4) |
| RegSO | `0380R055` | kommunkod (4) + R + löpnummer (3) |
| I statistikdatabasen 2025 | `0380C1010_DeSO2025`, `0380R055_RegSO2025` | suffix anger version |

Kategori: **A** utanför större befolkningskoncentrationer och tätorter, **B** inom befolkningskoncentration eller tätort men utanför centralorten, **C** främst i kommunens centralort. Skriptet använder C-områdena för att föreslå inzoomning.

**Versionsfällan.** I tabeller som täcker många år (t.ex. TAB6574) finns båda versionerna: `0380A0010` (DeSO 2018) och `0380A0010_DeSO2025`. Samma kodsträng kan avse olika geografi. `scripts/deso_koder.py` varnar för koder utan suffix och stoppar koder med fel suffix. Jämförelser 2018–2025 kräver SCB:s kopplingstabeller (xlsx på SCB:s DeSO-sida).

Excel tappar ofta inledande nolla (`380C1010`); skriptet återställer den och redovisar tolkningen.

## 3. Hämta geodata

GeoPackage i SWEREF 99 TM (EPSG:3006), CC0, utan inloggning:

```
https://geodata.scb.se/geoserver/stat/wfs?service=WFS&REQUEST=GetFeature&version=1.1.0&TYPENAMES=stat:DeSO_2025&outputFormat=geopackage
https://geodata.scb.se/geoserver/stat/wfs?service=WFS&REQUEST=GetFeature&version=1.1.0&TYPENAMES=stat:RegSO_2025&outputFormat=geopackage
```

Filerna är ca 42 respektive 34 MB med detaljerade gränser. `scripts/deso_extrakt.py` läser dem med sqlite3 (inga GIS-paket), väljer kommun eller län och förenklar:

- **Topologibevarande:** delade gränser delas i kedjor mellan knutpunkter och förenklas en gång (Douglas–Peucker), så att grannar fortsätter att dela exakt samma linje. Därför kan RegSO- och kommungränser ritas ur DeSO-extraktet.
- **Tolerans:** 12 m för en kommun, 40 m för ett län. Självkorsningar upptäcks och kedjorna förenklas om med lägre tolerans; vid behov görs avrundningen om med 0,1 m.
- **Resultat:** JSON i GeoJSON-struktur med koordinater i meter, metadata om källa, version, referensdatum och förenkling.

Extraktet är för tematiska kartor, inte för mätning eller ytberäkning med juridisk betydelse.

## 4. Hämta statistik

SCB:s PxWebApi 2 (`https://statistikdatabasen.scb.se/api/v2/`), CC0. Sök tabeller med `tables?query=DeSO`. Exempel som fanns 2026-12-08:

| Tabell | Innehåll |
|---|---|
| TAB6574 | Folkmängd per region efter ålder och kön, 2010–2025 |
| TAB6534 | Befolkning 25–65 år efter utbildningsnivå, 2024–2025 |
| TAB6685 | Låg respektive hög ekonomisk standard, 2011–2024 |
| TAB6680 | Arbetsmarknadsstatus, 2020–2025 |
| TAB6571 | Folkmängd efter utländsk/svensk bakgrund |
| TAB6253 | Personer efter upplåtelseform |

Välj regionkoder med suffix för rätt version. Spara tabell-id, uttag och hämtdatum i specifikationens `metadata`. Gränsen är 150 000 celler per anrop.

## 5. DeSO eller RegSO

| Situation | Nivå |
|---|---|
| Detaljerade mönster i centralorten, mått på hela befolkningen | DeSO |
| Mått på delpopulation (t.ex. barn, 80+, en årskull) med små tal | RegSO, eller DeSO med flera år sammanslagna |
| Mottagaren känner områdena till namn | RegSO, eller DeSO med RegSO-namn som etiketter |
| Kommunens egna verksamhetsdata | RegSO som utgångspunkt; DeSO bara om röjanderegeln klaras |

## 6. Mått, normalisering och klassindelning

- Använd andelar med tydlig nämnare (t.ex. "andel av befolkningen 25–65 år"). Visa täljare och nämnare i specifikationen.
- Från referensår 2025 har SCB:s befolkningsstatistik slumpmässigt brus (CKM): summan av delar är inte alltid lika med totalen. Räkna andelar på summan av delarna eller på tabellens total och säg vilken.
- **Kvantiler** ger lika många områden per klass – bra för "var i kommunen är andelen högst". **Jenks** följer naturliga grupperingar. **Manuella gränser** krävs för jämförelser över tid eller mot mål. **Divergerande** runt kommunens värde visar över/under.
- 4–6 klasser. Visa antal områden per klass.

## 7. Segregationsmått

Kartan visar var skillnaderna finns; ett sammanfattande mått visar hur stora de är. Vanliga mått (beräkna i analysen, inte i kartskriptet):

- **Olikhetsindex (dissimilarity index):** D = ½ Σ |aᵢ/A − bᵢ/B| över områden, där a och b är antal i två grupper. 0 = lika fördelade, 1 = helt åtskilda. Tolkas som andelen av en grupp som skulle behöva flytta för lika fördelning.
- **Andel av befolkningen i områden över/under en viss nivå**, t.ex. i områden med låg ekonomisk standard över dubbla kommunens nivå.

Måtten beror på områdesindelningen (MAUP): mindre områden ger högre värden. Jämför bara mått beräknade på samma indelning.

## 8. Tolkningsrisker

- **Ekologisk felslutning:** ett områdesvärde säger inget om enskilda invånare.
- **Små områden, stora svängningar:** ett DeSO med 800 invånare kan ändras kraftigt mellan år av slumpen och av CKM.
- **Studenter och institutioner:** studentbostäder, äldreboenden och anstalter ger extrema värden (t.ex. låg inkomst i studentområden). Nämn det i noten.
- **Yta dominerar intrycket:** stora glesa A-områden tar mest plats på kartan. Inzoomning på centralorten och datatabell motverkar det.
- **Vatten:** DeSO 2025 omfattar även sjöar och hav till territorialgränsen; stora vattenytor syns som område.
- **Ej placerade personer:** personer som inte kan placeras under kommunnivå fördelas av SCB på DeSO/RegSO i centralorten.
