---
name: tillganglighetskartor
description: Gör tillgänglighets- och restidskartor för kommuner och regioner – avstånd eller restid till närmaste vårdcentral, skola, förskola, bibliotek, hållplats eller annan service, avståndszoner (buffertar och isokroner) och befolkningsviktad täckning ("hur stor andel av invånarna når en förskola inom en kilometer"). Räknar fågelvägen eller kortaste väg i ett vägnät som användaren tillhandahåller, viktar med befolkning per km-ruta eller per DeSO, redovisar metodens begränsningar och kanteffekter och anger licenser för datakällor som Trafiklab, Lantmäteriet och OpenStreetMap. Används när någon säger "tillgänglighetsanalys", "restid", "avstånd till närmaste", "isokron", "täckningsgrad", "hur långt har invånarna till", "serviceutbud på landsbygden" eller "lokalisering av ny skola". Hittar aldrig på lägen, vägnät eller befolkningstal.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.1
  language: sv
---

# Tillgänglighets- och restidskartor

Produktionsskill för kartor och tabeller som visar hur långt invånarna har till service: zoner kring servicepunkter, befolkningsviktad täckning och en metodnot som säger vad siffrorna betyder och inte betyder.

## När skillen passar – och inte

Passar för planering och uppföljning: lokalisering av skolor, förskolor och vårdcentraler, bibliotek och fritidsgårdar, service på landsbygden, avstånd till hållplats, konsekvenser av att stänga eller öppna en enhet.

Passar inte, eller bara som komplement:
- Restid med kollektivtrafik enligt tidtabell (byten, väntetid, turtäthet) – kräver ruttplaneringsverktyg som r5 eller OpenTripPlanner med GTFS-data. Skillen kan visa avstånd till hållplatser och beskriva arbetsgången.
- Utryckningstider för räddningstjänst och ambulans – kräver myndighetens egna modeller och data; skillen kan bara rita resultat som användaren redan har.
- Koropletkartor över statistik per område – `deso-regso-kartor` eller `kartvisualisering`.
- Beslut om var verksamhet ska ligga – kartan är underlag; avvägningar görs i `beslutsunderlag`.

## Grundregler

1. **Hitta aldrig på lägen eller nät.** Servicepunkter, vägnät och befolkning kommer från användaren eller en namngiven öppen källa. Fiktiva exempel märks som fiktiva i rubriken.
2. **Säg vilken metod som använts.** Fågelvägen underskattar alltid verkliga avstånd; vatten, järnvägar och stora vägar är barriärer. En omvägsfaktor är ett antagande som användaren ska motivera, inte en konstant. Restid kräver vägnät och hastighet.
3. **Vikta med befolkning.** "90 procent av barnen 0–4 år har högst 2,6 km" säger mer än en zonkarta. Redovisa hur befolkningen placerats (km-rutornas mittpunkt eller jämnt fördelad inom DeSO) – valet påverkar resultatet kraftigt.
4. **Kanteffekter.** Invånare nära kommungränsen kan ha närmare till service i grannkommunen. Ta med grannkommunernas punkter eller redovisa begränsningen.
5. **Licenser följer med data.** OpenStreetMap kräver erkännande och share-alike (ODbL); Lantmäteriets öppna data, SCB:s öppna geodata och Trafiklabs GTFS Sverige 2 är CC0. Bunta aldrig data med oklara villkor och ange källa och licens i kartan.
6. **Inga personuppgifter.** Arbeta med aggregerad befolkning (rutor, DeSO), inte med adresser till enskilda brukare eller elever.

## Arbetsgång

Skala efter uppgiften. **Snabb:** fågelvägen och km-rutor. **Standard:** alla steg. **Fördjupad:** nätverksanalys, jämförelse av scenarier (före/efter en nedläggning), känslighetsanalys av befolkningsplacering och hastigheter.

1. **Klargör frågan.** Vilken service, vilken målgrupp (alla invånare, barn 0–5, 80+), vilket färdsätt (gång, cykel, bil), vilka gränser (meter eller minuter) och varför just de – gärna från en politisk målsättning eller riktlinje som användaren anger.
2. **Samla data.** Servicepunkter (egen förteckning, SCB:s förskolor, GTFS-hållplatser), befolkning (SCB:s befolkning per km-ruta eller DeSO-tabell), vid behov vägnät och kommunens område (extrakt från `deso-regso-kartor`). Se `references/datakallor-och-licenser.md`.
3. **Välj metod.** Se tabellen nedan och `references/metodik.md`.
4. **Skriv specifikationen och kör.** Fälten finns i `references/specifikation.md`.
5. **Granska.** Läs skriptets granskning (kanteffekt, osammanhängande nät, punkter utanför nätet, fiktiva data utan märkning) och bilden mot `references/kvalitetskriterier.md`.
6. **Leverera** karta, täckningstabell (andel och antal inom varje gräns, median och 90:e percentil), tabell per område och metodnot.

::: plattform cli
### Skripten i CLI-miljöer

```bash
python scripts/tillganglighetskarta.py spec.json --out karta.svg --tabell per-omrade.csv
python scripts/tillganglighetskarta.py spec.json --out karta.html --rapport tackning.json
python scripts/tillganglighetskarta.py spec.json --out karta.png --dpi 200
python scripts/avstand.py --service punkter.csv --befolkning rutor.csv --band 500,1000,2000
python scripts/avstand.py --service stops.txt --befolkning rutor.csv --natverk vagar.geojson --hastighet 5 --band-min 5,10,20
```

Skripten gör inga nätverksanrop. Vägnät hämtas av användaren (t.ex. export ur QGIS eller OSM-verktyg) och sparas som GeoJSON med linjer som möts i gemensamma hörn. Rendera resultatet till PNG (Chrome `--headless --screenshot`) och titta på zoner, symboler och diagram innan du lämnar över.
:::

::: plattform m365
### I Microsoft 365 Copilot

- **Copilot Chat, agenter och Cowork:** skripten använder bara standardbiblioteket (PNG via matplotlib). Ladda upp specifikation, områdesextrakt, servicepunkter (CSV med lat/lon eller SWEREF-koordinater) och befolkning. Vägnät som GeoJSON fungerar för små nät; stora nät bör räknas i GIS.
- **Excel, PowerPoint och Word:** se `references/office-tillganglighet.md`.
:::

## Utan verktyg

Detta gäller också när användaren har kodkörning men du själv inte kan köra något i sessionen. Rita ingen karta och räkna inte fram avstånd mellan platser du inte har koordinater för. Ge kommandona till skillens skript (`scripts/avstand.py`, `scripts/tillganglighetskarta.py`) i stället för att skriva ett eget ersättningsskript – egen kod som inte har körts kan ha fel som ingen upptäcker. Leverera i stället, direkt i svaret och inte som ett erbjudande: frågeställning och mått, förslag på gränser med motivering, datakällor med licens, metodval med begränsningar, en mall för täckningstabellen, formler (avstånd fågelvägen mellan SWEREF-koordinater är √(ΔE² + ΔN²) meter), en färdig kartspecifikation (fälten i `references/specifikation.md`) och vad användaren ska kontrollera i den renderade bilden. Har användaren gett koordinater och befolkning för ett fåtal punkter kan du räkna fågelvägen för hand och visa räkningen. Säg tydligt att ingen karta har ritats.

## Metodval

| Situation | Metod |
|---|---|
| Översikt, tidigt skede, gång till närservice | Fågelvägen med cirkelzoner; ange att verkliga avstånd är längre |
| Barriärer (vatten, järnväg, motorväg) eller glesbygd med få vägar | Nätverksavstånd i vägnät |
| Restid med bil eller cykel | Nätverk med hastighet per länk eller standardhastighet; ange antagandet |
| Kollektivtrafik | Avstånd till hållplats här; restid med tidtabell i ruttverktyg utanför skillen |
| Befolkning i tätort | SCB:s befolkning per km-ruta (eller finare rutor om kommunen har dem) |
| Bara DeSO-tabeller finns | DeSO med jämn fördelning inom området; redovisa förenklingen |
| Jämföra alternativ (ny skola här eller där) | Samma befolkning och gränser, en karta och täckningstabell per alternativ |

## Leverans

- Karta med rubrik som säger resultatet, zoner med teckenförklaring, servicepunkter, befolkning, skalstock, källor och licenser, och fiktiva data tydligt märkta.
- Täckningstabell: antal och andel inom varje gräns, median och 90:e percentil; tabell per område (CSV).
- Metodnot: metod, hastigheter och antaganden, befolkningsplacering, kanteffekter, datakvalitet (t.ex. att SCB:s förskolor kan vara registrerade på huvudkontorets adress).

## Kvalitetskontroll

Gå igenom `references/kvalitetskriterier.md`. Minst: metod och antaganden i bilden, befolkningens placering redovisad, kanteffekt hanterad, källor och licenser angivna, fiktiva data märkta, inga påhittade lägen.

## Mänsklig granskning

- Verksamheten bekräftar att servicepunkterna är rätt (öppna, rätt adress, rätt kategori).
- GIS-funktionen eller trafikplaneraren granskar vägnät, hastigheter och barriärer.
- Analytiker granskar befolkningsunderlag och tolkning innan kartan används i beslut om lokalisering eller nedläggning.

## Samverkan

När frågan kombinerar *var* en grupp bor med *hur långt* den har till service: dela upp arbetet. `deso-regso-kartor` gör koropleten över andelen i gruppen per område, den här skillen beräknar avstånden, och båda bygger på samma områdesextrakt så att måtten kan kopplas per område. Föreslå `statistikvisualisering` för täckningsdiagrammet och `rojanderiskbedomning` om egna data med små tal ingår.

- `deso-regso-kartor` levererar områdesextraktet och befolkningskartor per område.
- `kartvisualisering` för jämförelser mellan kommuner; `statistikvisualisering` för täckningsdiagram i rapporter.
- `beslutsunderlag` och `konsekvensanalys` för lokaliseringsbeslut; `barnkonsekvensanalys` när barns avstånd till skola eller förskola påverkas.
- `rojanderiskbedomning` om befolkningsunderlaget består av egna små tal.
- Människor: GIS-funktionen, trafikplanerare, verksamhetsplanerare och kollektivtrafikmyndigheten.

## Referensfiler

- `references/metodik.md` – mått, fågelvägen och omvägsfaktor, nätverksavstånd och restid, isokroner, befolkningsviktning, kanteffekter, scenarier och tolkningsrisker. Läs vid steg 1 och 3.
- `references/datakallor-och-licenser.md` – SCB:s rutor och förskolor, DeSO, GTFS Sverige 2, Lantmäteriet, OpenStreetMap och kommunens egna register, med licenser. Läs vid steg 2.
- `references/specifikation.md` – alla fält i specifikationen. Läs vid steg 4.
- `references/kvalitetskriterier.md` – checklista före leverans. Läs vid steg 5.
::: plattform m365
- `references/office-tillganglighet.md` – tabeller i Excel, bilder i PowerPoint och Word. Läs när användaren arbetar i en Office-app.
:::
- `scripts/tillganglighetskarta.py`, `scripts/avstand.py` – skillens skript; `scripts/skillverket_lokalkarta.py`, `scripts/skillverket_design.py` – delade moduler (kartmotor och design).
- `assets/geodata/kommuner.json` – omgivande kommuner (SCB, CC0).
- `references/kallor.md` – metodkällor. `references/skillverket-principer.md` – gemensamma principer, gäller alltid.
