# Geodata, koder och jämförbarhet

Innehåll
1. Paketets geodata
2. Kodregler: SCB, PxWebApi och Kolada
3. Kodmatchningen steg för steg
4. Indelningsändringar och jämförelser över tid
5. Skyddade och saknade värden
6. Hämta data från Kolada och SCB
7. DeSO och RegSO (ingår inte i paketet)
8. Geografisk datakvalitet

## 1. Paketets geodata

| Fil | Innehåll |
|---|---|
| `assets/geodata/kommuner.json` | 290 kommuner (fält `kod`, `namn`, `lan`), MultiPolygon |
| `assets/geodata/lan.json` | 21 län (`kod`, `namn`) |
| `assets/geodata/omradeskoder.csv` | Kod, namn, nivå, länskod, Kolada-id och Kolada-namn, LA-region, SKR:s kommungrupp, DEGURBA, etikettpunkt `x`, `y` |
| `assets/geodata/kodandringar.csv` | Kod- och indelningsändringar 1992–2011 enligt SCB |

- **Källa:** SCB, Digitala gränser (shape_svenska_260225.zip), CC0. Källangivelse krävs inte men rekommenderas: "Gränser: SCB, Digitala gränser".
- **Format:** GeoJSON-struktur i `.json`-filer (filändelsen `.geojson` tillåts inte i alla Copilot-ytor). Koordinaterna är förprojicerade i SWEREF 99 TM (EPSG:3006), heltal i meter avrundade till 50 m.
- **Förenklade gränser.** SCB anger att de är anpassade för tematisering, inte för analys. Använd dem aldrig för areaberäkningar, avstånd eller för att avgöra vilken kommun en adress ligger i. Exakta och historiska gränser finns hos Lantmäteriet ("Kommun, län och rike", kräver konto i Geotorget).
- **Etikettpunkterna** ligger garanterat inne i respektive polygon. De är inte kommunens centralort.
- **Kommun- och länsfilerna** är framtagna vid olika tillfällen och generaliserade var för sig. Vid stark inzoomning kan länsgränsen avvika något från kommungränsen. Det syns inte i riksskala.
- Stora sjöar (Vänern, Vättern, Mälaren, Storsjön m.fl.) är inte en del av polygonerna och blir vita.

## 2. Kodregler: SCB, PxWebApi och Kolada

| Nivå | SCB kodlista | SCB PxWebApi (`Region`) | Kolada v3 (`id`) |
|---|---|---|---|
| Riket | – | `00` | `0000` (typ L) |
| Län/region | `01`–`25` (21 koder) | `01`–`25` | `0001`–`0025` (typ L, regionens namn: "Region Stockholm", "Västra Götalandsregionen") |
| Kommun | `0114`–`2584` (290) | samma fyra tecken | samma fyra tecken (typ K) |

1. **Kommunkoder är identiska** i alla tre: fyra tecken med inledande nolla. Spara dem som text. Excel gör ofta `0114` till `114`.
2. **Län:** Kolada-id = "00" + länskod. Kolada redovisar regionen (organisationen), SCB länet (området) – på kartan samma yta.
3. **Riket** ritas inte men är ett bra referensvärde (`referens`).
4. **Gotland:** kommunen `0980` och länet/regionen `09` (Kolada `0009`). Kommunkartan använder 0980, länskartan 09. Säg vilken nivå ett värde gäller.
5. **Nivå ur kodlängd:** i PxWebApi är två tecken län eller riket och fyra tecken kommun. I Kolada har alla id fyra tecken – använd typ (K/L) eller prefixet 00. Regeln om 00-prefix är härledd ur Koladas data, inte dokumenterad i API-beskrivningen.
6. **Kommungrupper och andra aggregat** (Kolada `G…`, SKR:s kommungrupper) är inga områden på kartan. Färglägg kommunerna efter grupptillhörighet med kategorifärger om det behövs – ange då gruppindelningens år.

## 3. Kodmatchningen steg för steg

`scripts/kodmatchning.py` läser CSV (sniffar `;` `,` tabb, UTF-8 eller Windows-1252) och Excel (openpyxl, annars pandas). Den:
1. hittar kolumnen med områden (kodlikhet och kolumnnamn), eller använder `--omrade`;
2. tolkar koder: återställer inledande nollor, Kolada-id → län, riket → referens, gamla koder enligt kodändringslistan (Heby 1917 → 0331);
3. tolkar namn: tar bort "kommun", "stad", "Region", "län", genitiv-s, versaler, bindestreck och diakritiska tecken (Goteborg, Malmo, "UPPLANDS-BRO", "Region Sörmland");
4. avgör nivån ur koderna eller ur de entydiga namnen, och matchar sedan om tvetydiga namn på rätt nivå;
5. **gissar aldrig**: tvetydiga namn och närliggande stavningar flaggas med förslag ("Södertelje – menar du Södertälje (0181)?") men matchas inte;
6. redovisar dubbletter (utesluts ur utfilen tills de lösts), omatchade rader, kommuner/län som saknas och skyddade och saknade värden;
7. kontrollerar kod mot namn när båda finns (`--namnkolumn`) och varnar vid avvikelse.

Skriv ut rapporten för användaren och be om beslut för varje omatchad rad innan kartan ritas.

## 4. Indelningsändringar och jämförelser över tid

Ändringar efter 1990 enligt SCB (`assets/geodata/kodandringar.csv`):

| Datum | Ändring |
|---|---|
| 1992 | Gnesta (0461) och Trosa (0488) bildas ur Nyköping (0480) |
| 1995 | Bollebygd (1535) ur Borås (1583), Lekeberg (1814) ur Örebro (1880) |
| 1997/1998 | Skåne län (12) och Västra Götalands län (14) bildas; kommunkoder i länen ändras |
| 1999 | Nykvarn (0140) ur Södertälje (0181) |
| 2003 | Knivsta (0330) ur Uppsala (0380) – nu 290 kommuner |
| 2007 | Heby flyttas till Uppsala län, kod 1917 → 0331 |
| 2011 | Lidingö utvidgas med Storholmen från Vaxholm (ingen kodändring) |

Konsekvenser:
- **2003–i dag:** dagens kommungränser fungerar i praktiken för alla år (Storholmen syns inte i tematisk skala). Heby redovisas under 0331 i SCB:s tabeller även bakåt i tiden (tabellnot), men länstillhörigheten före 2007 var Västmanland – länskartor före 2007 kräver äldre länsgränser som inte ingår.
- **Före 2003:** kommuner som delats saknar egna värden; moderkommunens värde gäller ett större område. Rita inte dagens gränser med äldre värden utan att slå ihop eller markera berörda kommuner.
- **Före 1998:** länskoder i Skåne och Västra Götaland skiljer sig; använd inte paketets länsfil.
- **Definitionsändringar** i nyckeltal (Kolada-anmärkningar) och tidsseriebrott (t.ex. ny datakälla för pendling 2019) påverkar jämförbarheten mer än gränserna – läs noter och metadata (`datakvalitetsgranskning`).

## 5. Skyddade och saknade värden

| Markering i källan | Betydelse | På kartan |
|---|---|---|
| `..` i SCB-tabeller, Kolada status `Privacy` | Uppgiften är skyddad (sekretess, röjanderisk) | "Skyddat värde (..)" – vit med grå skraffering |
| Tom cell, `-`, Kolada `Missing`, kommunen saknas i uttaget | Uppgift saknas, inte insamlad eller inte tillämplig | "Uppgift saknas" – grå |
| `0` | Värdet är noll | Vanlig klass |

- Fyll aldrig i skyddade eller saknade värden med medelvärde, grannkommun eller föregående år utan att det syns och motiveras.
- *Officiellt (SCB):* från referensåret 2025 tillför SCB en liten slumpmässig osäkerhet i befolkningsstatistiken med Cell Key Method (justering med −3 till +3). Totaler stämmer inte alltid med summan av delarna, och andelar på små tal ska tolkas försiktigt. Ange det i en not när kartan bygger på sådana tabeller.
- Egen statistik med små tal: kör `rojanderiskbedomning` innan kartan publiceras. Kartan kan röja mer än tabellen, eftersom grannar och geografi ger sammanhang.

## 6. Hämta data från Kolada och SCB

Skripten gör inga nätverksanrop. Data hämtas av användaren eller av en annan skill (`svenska-datakallor`) och läggs in i specifikationen eller som CSV.

- **Kolada API v3:** `https://api.kolada.se/v3/data/kpi/<nyckeltal>/year/<år>?region_type=municipality&per_page=5000` (kommuner) eller `region_type=region` (regioner). Ta värdet med `gender` = `T`; `status` `Privacy` → `".."`, `Missing` → `null`. Riket: `/data/kpi/<nyckeltal>/municipality/0000/year/<år>`. Källa: "Kolada (RKA)" plus nyckeltalets id.
- **SCB PxWebApi 2:** `https://statistikdatabasen.scb.se/api/v2/tables/<tabell>/data?lang=sv&valueCodes[Region]=*&…&outputFormat=json-stat2`. Kontrollera tabellens noter (`/metadata`) om indelning och röjandeskydd. Källa: "SCB" plus tabell-id.
- Spara uttaget med URL, tabell- eller nyckeltals-id och hämtdatum (fältet `metadata` i specifikationen), så att kartan kan återskapas.
- För analys av kommuner bortom kartan: `kommunanalys`, `nyckeltalsanalys`.

## 7. DeSO och RegSO (ingår inte i paketet)

SCB:s demografiska statistikområden (DeSO, 6 160 områden) och regionala statistikområden (RegSO, 3 363) finns som GeoPackage under CC0 – men filerna är för stora för skillpaketet (DeSO 2025 ca 42 MB, RegSO 2025 ca 34 MB) och kräver projektion eller förenkling.

I en CLI-miljö med nätverk och GIS-bibliotek:
1. Hämta via SCB:s WFS, t.ex. `https://geodata.scb.se/geoserver/stat/wfs?service=WFS&REQUEST=GetFeature&version=1.1.0&TYPENAMES=stat:DeSO_2025&outputFormat=geopackage` (byt till `RegSO_2025`).
2. Läs med geopandas eller fiona, behåll `desokod`/`regsokod`, `kommunkod`, `lanskod`; data är redan i EPSG:3006.
3. Förenkla geometrin (t.ex. tolerans 20–50 m) och filtrera till de kommuner som behövs.
4. Koppla värden på `desokod` eller `regsokod` – koderna börjar med kommunkoden. Kontrollera årgång: DeSO 2018 och DeSO 2025 skiljer sig (SCB har kopplingstabeller).
5. Var extra uppmärksam på röjanderisk: små områden, få individer.

`scripts/karta.py` ritar bara kommuner och län. För DeSO-kartor: använd samma metod (klassning, färg, teckenförklaring, saknade och skyddade värden) i ett eget GIS-flöde, och hitta aldrig på gränser om filerna inte finns.

## 8. Geografisk datakvalitet

Kontrollera före leverans:
- **Täckning:** alla 290/21 områden har värde, skyddat värde eller "uppgift saknas" – och användaren vet varför värden saknas.
- **Rätt nivå:** inga län i kommundata eller tvärtom; Gotland på rätt nivå.
- **Rätt år:** data och indelning från samma år eller jämförbara år; kodändringar hanterade.
- **Rätt population:** folkbokförda, hemkommun eller skolkommun? Skolstatistik finns ofta både för hemkommun och skolans kommun – säg vilken.
- **Rimlighet:** extrema värden i små kommuner – slump, definitionsskillnad eller fel?
- **Spårbarhet:** källa, tabell, hämtdatum och egna beräkningar dokumenterade.
