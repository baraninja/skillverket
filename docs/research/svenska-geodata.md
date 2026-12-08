# Svenska geodata för tematiska kartor (kommuner och län)

Underlag för återanvändbara geografiska resurser som skills kan paketera för koropletkartor över kommuner och län/regioner. Kontrollerat 2026-12-08. Alla uppgifter nedan kommer från utgivarnas egna sidor, API:er eller filer som laddats ner och lästs. Det som inte gick att kontrollera står uttryckligen.

Grundregel: en karta får bara visa gränser som kommer från en verifierad källa. Gränser ritas aldrig för hand och genereras aldrig.

## Sammanfattning och rekommendation

- **Paketera SCB:s "Digitala gränser"** (kommuner och län, shapefil, SWEREF 99 TM). De är CC0, kan laddas ner utan inloggning, är förenklade just för tematisering av statistik och små (ca 0,2 MB zippat). Koder och namn stämmer exakt med SCB:s kodlista för 2026.
- **Lantmäteriets "Kommun, län och rike"** har exakta gränser och årgångar 1971–2026 under CC BY 4.0. Nedladdning kräver beställning och behörighet via Geotorget (anonym hämtning ger HTTP 401). Den är förstahandsvalet för historiska gränser, men går inte att hämta automatiskt utan konto.
- **Använd inte Eurostat GISCO (LAU/NUTS) för paketering.** Villkoren tillåter bara icke-kommersiell användning.
- Natural Earth är public domain men har bara län, inga kommuner, och är ingen svensk officiell källa. Använd den bara som reserv.

## Källtabell

| Källa | Utgivare | Innehåll | Licens (licenssida) | Nedladdning | Format | CRS | Årgång | Uppdatering | Inloggning |
|---|---|---|---|---|---|---|---|---|---|
| Digitala gränser | SCB | 290 kommuner, 21 län, 66 LA-regioner 2024 | CC0, källangivelse frivillig, rekommenderat "Källa: SCB" ([sidan](https://www.scb.se/hitta-statistik/regional-statistik-och-kartor/regionala-indelningar/digitala-granser/), [SCB öppna data](https://www.scb.se/vara-tjanster/oppna-data/)) | https://www.scb.se/contentassets/3443fea3fa6640f7a57ea15d9a372d33/shape_svenska_260225.zip (även `tab_svenska_260225.zip`, MapInfo) | ArcView-shape (zip med inre zip-filer) | SWEREF 99 TM (EPSG:3006) | Paket 2026-02-25. Kommunfil 2023-05-16, länsfil 2013-11-28 | Vid indelningsändring (inget fast intervall angivet) | Nej |
| Kommun, län och rike Nedladdning | Lantmäteriet | Kommun, län och rike, exakta gränser | CC BY 4.0 enligt STAC-metadata ([collection](https://api.lantmateriet.se/stac-vektor/v1/collections/kommun-lan-rike), [öppna data](https://lantmateriet.se/en/geodata/our-products/open-data)) | `https://dl1.lantmateriet.se/administrativ-indelning/kommun-lan-rike/kommun-lan-rike_{aktuell,2026,2025,2020,2010,2000,1990,1980,1971}.zip` | GeoPackage (zip, 6–11 MB) | EPSG:3006 | 1971, 1980, 1990, 2000, 2010, 2020, 2025, 2026 + aktuell | "aktuell" uppdateras veckovis (senast 2026-12-04) | **Ja**, Geotorget-behörighet (HTTP Basic, 401 utan) |
| DeSO 2025 / RegSO 2025 | SCB | 6 160 DeSO, 3 363 RegSO, med läns- och kommunkod | CC0 ([SCB öppna data](https://www.scb.se/vara-tjanster/oppna-data/)). WFS: Fees NONE, AccessConstraints NONE | `https://geodata.scb.se/geoserver/stat/wfs?service=WFS&REQUEST=GetFeature&version=1.1.0&TYPENAMES=stat:DeSO_2025&outputFormat=geopackage` (byt till `RegSO_2025`, `DeSO_2018`, `RegSO_2020`) | GeoPackage, WFS/WMS | EPSG:3006 | version `2025_v2`, referensdatum 2025-01-01 | Ny version 2025. Tidigare 2018/2020 | Nej |
| Län och kommuner (kodlista) | SCB | Koder och namn 2026, kopplingar, ändringar sedan 1974 | CC0 ([SCB öppna data](https://www.scb.se/vara-tjanster/oppna-data/)) | Se avsnittet om kodlistor | xlsx, xls, pdf | – | 2026-01-01 | Årligen (1 januari) | Nej |
| GISCO LAU / NUTS | Eurostat, © EuroGeographics | LAU (kommuner), NUTS 3 (län) | Bara icke-kommersiell användning, notis "© EuroGeographics for the administrative boundaries" ([villkor](https://ec.europa.eu/eurostat/web/gisco/geodata/statistical-units)) | https://ec.europa.eu/eurostat/web/gisco/geodata/statistical-units/local-administrative-units, API https://gisco-services.ec.europa.eu/distribution/v2 | GPKG, SHP, GeoJSON, TopoJSON, SVG, PBF | EPSG:3035, 4326, 3857 | LAU 2011–2024 | Årligen | Nej (villkor ska accepteras) |
| Natural Earth Admin 1 | Natural Earth | Län (admin-1), globalt | Public domain, attribution krävs inte ([terms](https://www.naturalearthdata.com/about/terms-of-use/)) | https://www.naturalearthdata.com/http//www.naturalearthdata.com/download/10m/cultural/ne_10m_admin_1_states_provinces.zip | Shapefil | WGS 84 (EPSG:4326) | v5.1.1 | Oregelbundet | Nej |

Naturvårdsverket undersöktes inte närmare, eftersom SCB och Lantmäteriet är de ansvariga utgivarna för administrativa gränser.

## Nedladdade filer

Filerna ligger i scratchpad (`/private/tmp/claude-501/s/870473572109/scratchpad/geodata/raw/`), en undermapp per nedladdning. De har bara lästs som data.

### SCB Digitala gränser (`scb-digitala-granser-shape/`)

`shape_svenska_260225.zip` (214 808 byte, sha256 `26a7030a…f51f4`) innehåller tre inre zip-filer som packats upp under `extracted/`.

| Fil | Objekt | Typ | Fält (namn, typ, bredd) | .shp-storlek | .prj |
|---|---|---|---|---|---|
| `Kommun_Sweref99TM/Kommun_Sweref99TM.shp` | 290 | Polygon | `KnKod` C4, `KnNamn` C15 | 172 404 B (.dbf 5 898 B) | `PROJCS["unnamed",GEOGCS["GCS_unnamed",DATUM["D_GRS_80",…]],PROJECTION["Transverse_Mercator"],False_Easting 500000, Central_Meridian 15, Scale_Factor 0.9996, …]`. Ingen EPSG-kod, men parametrarna är SWEREF 99 TM |
| `LanSweref99TM/Lan_Sweref99TM_region.shp` | 21 | Polygon | `LnKod` C2, `LnNamn` C20 | 62 980 B | `PROJCS["SWEREF99_TM",…,AUTHORITY["EPSG",3006]]` |
| `LAomraden_2024_Sweref99tm/LAomraden_2024.shp` | 66 | Polygon | `Lakod` C7 (t.ex. `LA2401`), `Namn` C24 | 86 916 B | som kommunfilen |

Bbox för alla tre: 277 248, 6 133 891 – 917 271, 7 669 870 (meter, SWEREF 99 TM).

Kontroller som gjordes:
- Alla 290 `KnKod` och `KnNamn` stämmer exakt med SCB:s `knkopplingar_2026.xlsx`. Inga namn är avkortade.
- De 21 `LnKod` är desamma som i kodlistan. `LnNamn` står i genitiv utan "län" (`Stockholms`, `Västra Götalands`), medan kodlistan skriver `Stockholm` och sidan `Stockholms län`.
- De två första siffrorna i varje `KnKod` finns som `LnKod`.
- Det finns ingen `.cpg`. dbf-filen är kodad i Windows-1252/Latin-1 (UTF-8-läsning misslyckas på "Upplands Väsby"). Namnen har efterföljande blanksteg som ska trimmas.

### Övrigt nedladdat

- `scb-deso-2025/DeSO_2025.gpkg` (41,8 MB): 6 160 rader. Fält: `fid, objectid, objektidentitet, objekttyp, desokod, regsokod, lanskod, kommunkod, version, ansvarig_organisation, referensdatum, sp_geometry`. 290 kommuner och 21 län ingår.
- `scb-regso-2025/RegSO_2025.gpkg` (33,8 MB): 3 363 rader. Fält som DeSO men med `regsonamn` och utan `desokod`.
- `scb-kodlistor/`: `kommunlankod-2026.xlsx`, `knkopplingar_2026.xlsx`, `knkodnyckel.xls`, `skanekod.xls`, `vgkodandring.xls`, `kommunandringar_20230829.pdf` och sidan `lan-och-kommuner-i-kodnummerordning.html`.
- `kolada-municipality/municipality.json`: Kolada v3 `/municipality`, 312 poster.
- `scb-pxweb-region/TAB638_metadata.json`: PxWebApi v2-metadata för TAB638 (Folkmängd).
- Lantmäteriet: **inte nedladdat**, eftersom anonym hämtning gav HTTP 401.

## Kodlistor

SCB fastställer koderna för län och kommuner ([Län och kommuner](https://www.scb.se/hitta-statistik/regional-statistik-och-kartor/regionala-indelningar/lan-och-kommuner/)).

- **Aktuell lista 2026:** https://www.scb.se/contentassets/7a89e48960f741e08918e489ea36354a/kommunlankod-2026.xlsx. Ett blad, "Län och kommuner 2026", med kolumnerna `Kod`/`Namn` (2-siffriga läns- och 4-siffriga kommunrader blandade, 21 + 290). Det finns också en pdf-version.
- **Med kopplingar:** https://www.scb.se/contentassets/6a74a52b28994e2bbe23dcdd6754987c/knkopplingar_2026.xlsx. Kolumner: `Länskod, Länsnamn, Kommunkod, Kommun, Lokal arbetsmarknad (LA-kod), Funktionell analysregion (Tillväxtanalys), Kommungrupp (SKR), Degree of urbanisation`. Rubriken lyder "… 2026-01-01".
- **Ändringar sedan 1974:** https://www.scb.se/contentassets/6a74a52b28994e2bbe23dcdd6754987c/kommunandringar_20230829.pdf (pdf daterad 2023-08-29). xls-versionen `knkodnyckel.xls` sparades senast 2014.
- **Länssammanslagningar:** `skanekod.xls` (Skåne län 1997) och `vgkodandring.xls` (Västra Götalands län 1998), i samma contentassets-mapp.
- **REGINA** (SCB:s uttagssystem) har indelningar på läns-, kommun- och församlingsnivå från 1952. Den kontrollerades inte här.

Ändringar efter 1990, enligt SCB:s pdf:

| Datum | Ändring |
|---|---|
| 1992-01-01 | 0461 Gnesta och 0488 Trosa utbryts ur 0480 Nyköping (286 kommuner) |
| 1995-01-01 | 1535 Bollebygd utbryts ur 1583 Borås, 1814 Lekeberg ur 1880 Örebro (288) |
| 1997-01-01 / 1998-01-01 | Kodändringar när Skåne län och Västra Götalands län bildas (kodnycklar i xls) |
| 1999-01-01 | 0140 Nykvarn utbryts ur 0181 Södertälje (289) |
| 2002-09-19 | Upplands-Väsby byter namn till Upplands Väsby |
| 2003-01-01 | 0330 Knivsta utbryts ur 0380 Uppsala (290) |
| 2007-01-01 | Heby flyttas från Västmanlands län till Uppsala län, kod 1917 → **0331** |
| 2008-01-01 | Malung byter namn till Malung-Sälen |
| 2011-01-01 | 0186 Lidingö utvidgas med Storholmen från 0187 Vaxholm (ingen kodändring) |

Inga nya kod- eller indelningsändringar för kommuner finns i pdf:en efter 2011. Kodlistan för 2026 har samma 290 koder som shapefilen.

## Kodmappning mellan SCB och Kolada

Kontrollerat mot Kolada API v3 (`https://api.kolada.se/v3/municipality`, 312 poster) och PxWebApi v2 (`https://statistikdatabasen.scb.se/api/v2/tables/TAB638/metadata`).

| Nivå | SCB-kodlista / shapefil | SCB PxWebApi (variabel `Region`) | Kolada v3 (`id`, `type`) |
|---|---|---|---|
| Riket | – | `00` "Riket" | `0000` "Riket", type `L` |
| Län/region | `01`–`25` (21 koder, `LnKod`) | `01`–`25` "Stockholms län" … (kodlistan `vs_RegionLän07`) | `0001`–`0025`, type `L`, titel = regionens namn ("Region Stockholm", "Västra Götalandsregionen", "Region Jämtland Härjedalen") |
| Kommun | `0114`–`2584` (290, `KnKod`) | samma 4-siffriga koder (kodlistan `vs_RegionKommun07`) | samma 4-siffriga koder, type `K` |

Regler:
1. **Kommunkoder är identiska** i alla tre (4 siffror, text med inledande nolla). Spara dem alltid som sträng, aldrig som tal: `0114` får inte bli `114`.
2. **Län:** Kolada-id = `"00" + länskod`. Omvänt: länskod = de två sista siffrorna i Kolada-id:t när id:t börjar med `00` och type är `L`. Alla 21 Kolada-regioner motsvarar exakt SCB:s 21 länskoder. Kolada redovisar regionen som organisation (regionen är huvudman), SCB redovisar länet som geografiskt område. På en karta täcker de samma yta.
3. **Riket:** Kolada `0000` motsvarar PxWebApi `00`. Riket ritas inte som polygon i en koroplet men används som jämförelsevärde.
4. **Gotland:** Kolada har både kommunen `0980` (type K) och `0009` "Region Gotland" (type L). I SCB finns `0980` Gotland (kommun) och `09` Gotlands län. Kommunkartan använder `0980` och länskartan `09`/`0009`. Var tydlig med vilken nivå ett värde gäller.
5. **Att skilja nivåerna åt:** I PxWebApi avgör längden (2 tecken = län eller riket, 4 = kommun). I Kolada är alla id 4 tecken, så använd `type` (`K`/`L`) eller prefixet `00`. Kolada API-dokumentationen (OpenAPI 3.1) säger bara "The four digit municipality code". `00`-regeln för regioner står inte i dokumentationen utan är härledd ur API:ts egna data 2026-12-08.
6. **Årgångar:** PxWebApi-tabeller redovisar enligt indelningen ett visst år. TAB638 har noter om Heby (1917 → 0331 från 2007) och om att 1968–1982 redovisas enligt 1983 års indelning. Tabellen markerar koder med obligatoriska noter (`0140, 0181, 0186, 0187, 0330, 0380, 0461, 0480, 0488, 1443, 1490, 1814, 1880`). Kontrollera dem vid tidsserier som går över 1992, 1995, 1999, 2003 och 2007.
7. **DeSO/RegSO:** `desokod` (t.ex. `1280C1070`) och `regsokod` (t.ex. `1280R055`) börjar med kommunkoden. `kommunkod` och `lanskod` finns också som egna fält.

## Historiska indelningar

- **Lantmäteriet "Kommun, län och rike":** årgångsfiler för 1971, 1980, 1990, 2000, 2010, 2020, 2025 och 2026 samt veckovis "aktuell". Det här är den enda officiella källa med historiska gränsgeometrier som hittades. Den kräver Geotorget-behörighet.
- **SCB:** Digitala gränser finns bara för aktuell indelning. Historiken finns som kodlistor och ändringsförteckningar (pdf/xls ovan) och i REGINA (från 1952). DeSO och RegSO finns i två versioner (2018/2020 och 2025), med xlsx-filer för historiska förändringar och kopplingstabeller:
  - https://www.scb.se/contentassets/923c3627a8a042a5b9215e8ff3bde0a3/deso-historiska-forandringar-2025-09-19.xlsx
  - https://www.scb.se/contentassets/923c3627a8a042a5b9215e8ff3bde0a3/koppling-deso2018-regso2020_2026-03-25.xlsx
  - https://www.scb.se/contentassets/923c3627a8a042a5b9215e8ff3bde0a3/koppling-deso2025-regso2025_2026-03-25.xlsx
  - https://www.scb.se/contentassets/e3b2f06da62046ba93ff58af1b845c7e/regso-historiska-forandringar-2026-03-25.xlsx
- För kartor över år 2003–2026 räcker dagens kommungränser i praktiken. Den enda gränsändringen mellan kommuner efter 2003 är Storholmen 2011, som inte syns i den skala som används för tematiska kartor. Heby 2007 ändrade bara länstillhörighet och kod, så länskartor före 2007 kräver äldre länsgränser.

## Rekommendation för paketering och källangivelse

1. **Paketera SCB:s kommun- och länsfiler.** Konvertera dem helst till GeoJSON eller TopoJSON i WGS 84 för webbkartor och behåll originalfilerna och sha256 i paketet. Gör fälten enhetliga (`kommunkod`, `kommunnamn`, `lanskod`, `lansnamn`), trimma blanksteg, läs dbf som cp1252 och behåll koderna som strängar.
2. **Källangivelse** (frivillig enligt CC0, men rekommenderad för spårbarhet): "Gränser: SCB, Digitala gränser (CC0), hämtade 2026-12-08". Lägg till SCB:s egen förbehållstext: förenklade gränser för tematisering, inte för analys.
3. **Verifiering i skill:** vid körning ska kartans kod-mängd jämföras med SCB:s kodlista för aktuellt år (290 kommuner och 21 län). Om ett dataset innehåller koder som saknas i geometrin, till exempel `1917` eller en Kolada-region, ska skillen visa det i stället för att tyst tappa raden.
4. **Lantmäteriet** bör användas om någon med Geotorget-konto kan hämta årgångsfiler (CC BY 4.0, ange "© Lantmäteriet"). Det behövs för historiska län före 2007 och för exakta gränser.
5. **GISCO** paketeras inte, eftersom villkoren bara tillåter icke-kommersiell användning. **Natural Earth** används bara som reserv för översiktskartor över län.

Utkast till källregister (enligt `schemas/source.schema.json`, validerade) ligger i `/private/tmp/claude-501/s/870473572109/scratchpad/geodata/sources/`: `scb-digitala-granser`, `scb-lan-och-kommuner`, `scb-deso-regso`, `lantmateriet-kommun-lan-rike`, `eurostat-gisco-lau`, `natural-earth-admin1`. Kolada och PxWebApi finns redan i `sources/` (`kolada-api-v3`, `scb-pxwebapi-2`).
