# Metodik för tillgänglighetsanalys

Innehåll
1. Mått
2. Fågelvägen
3. Nätverksavstånd och restid
4. Zoner och isokroner
5. Befolkningsviktning
6. Kanteffekter
7. Scenarier
8. Tolkningsrisker

## 1. Mått

| Mått | Fråga | Redovisning |
|---|---|---|
| Avstånd/restid till närmaste | Hur långt har invånarna till närmaste enhet? | Median, 90:e percentil, andel inom gränser |
| Täckning | Hur stor andel når service inom X? | Andel och antal inom varje gräns |
| Antal inom räckhåll | Hur många enheter når man inom X? | Kräver räkning per befolkningspunkt (inte i skriptet) |
| Kapacitetsviktad tillgänglighet | Räcker platserna där folk bor? | Tvåstegsmetoder (2SFCA) i GIS, utanför skriptet |

Skriptet beräknar avstånd/restid till närmaste punkt och befolkningsviktad täckning. Gränserna (meter eller minuter) ska komma från frågan, en politisk målsättning eller en riktlinje som användaren anger.

## 2. Fågelvägen

Avståndet mellan två punkter i SWEREF 99 TM är √(ΔE² + ΔN²) meter. Skriptet räknar om WGS 84-koordinater (lat/lon, t.ex. GTFS) till SWEREF 99 TM med Lantmäteriets formler för Gauss–Krügerprojektion.

- Fågelvägen är en undre gräns: verkliga avstånd är längre, mest där vägnätet är glest eller barriärer finns.
- En **omvägsfaktor** (`omvagsfaktor`) multiplicerar fågelvägen. Den varierar med vägnät och terräng; ange källa eller egen kalibrering (t.ex. jämför fågelvägen med nätverksavstånd för ett stickprov). Skriptet varnar om faktorn saknar motivering.

## 3. Nätverksavstånd och restid

- Vägnätet läses som GeoJSON med LineString/MultiLineString. Linjerna måste mötas i gemensamma hörn för att vara förbundna; korsande linjer utan gemensamt hörn räknas som planskilda. Skriptet redovisar antal sammanhängande delar.
- Långa segment delas (standard 50 m) så att anslutningen från en punkt till närmaste nod blir rimlig.
- Kortaste väg beräknas med Dijkstra från alla servicepunkter samtidigt (närmaste enhet för varje nod).
- **Restid** = längd / hastighet per länk (egenskap, t.ex. `hastighet`) eller en standardhastighet. Anslutningen mellan punkt och nät räknas fågelvägen med anslutningshastigheten (t.ex. gång 5 km/h).
- Ingår inte: enkelriktning, svängförbud, korsningsfördröjning, trängsel, lutning, väntetid. För bilrestid i större skala eller kollektivtrafik med tidtabell: använd GIS eller ruttverktyg och rita resultatet här.

## 4. Zoner och isokroner

- Fågelvägen: cirklar kring varje punkt (buffertar), klippta mot kommunens yta.
- Nätverk: avståndet beräknas för ett rutnät (`upplosning_m`, t.ex. 50–200 m) och färgas efter zon – en rasteriserad isokron. Punkter långt från nätet (`max_anslutning_m`) räknas som ej nåbara.
- 3–5 zoner; närmast mörkast. "Längre än" visas som neutral grå.

## 5. Befolkningsviktning

| Underlag | Placering | Styrka | Svaghet |
|---|---|---|---|
| SCB:s befolkning per km-ruta | Rutans mittpunkt | Visar var folk bor, även på landsbygden | 1 km är grovt i tätort; skyddsmetoden gör små rutor osäkra |
| DeSO-tabell, `metod: yta` | Jämnt punktnät inom området | Finns för alla åldrar och mått | Sprider befolkningen över skog och vatten; överskattar avstånd i stora A-områden |
| DeSO-tabell, `metod: punkt` | En inre punkt | Enkel | Hela området får samma avstånd |
| Kommunens egna rutor eller adresspunkter (aggregerade) | Rutor 100–250 m | Bäst precision | Kräver röjandeprövning |

Demonstrationerna visar skillnaden: för förskolor i Östersund var andelen barn 0–4 år inom 500 m fågelvägen 61 procent med km-rutor men 35 procent med DeSO jämnt fördelade. Redovisa alltid vilket underlag som använts, och gör gärna en känslighetsanalys.

## 6. Kanteffekter

Service i grannkommunen kan vara närmast för invånare nära gränsen. Ta med grannkommunernas punkter (skriptet räknar på alla punkter i specifikationen) eller skriv begränsningen i noten. Skriptet varnar när alla punkter ligger inom kommunen.

## 7. Scenarier

Jämför alternativ med samma befolkning, gränser och metod: en karta per scenario och en tabell med skillnaden i andel inom varje gräns och i median. Redovisa vilka grupper (t.ex. barn på landsbygden) som påverkas mest.

## 8. Tolkningsrisker

- **Punktens läge:** registrerade adresser kan vara huvudkontor; kontrollera mot verksamhetens förteckning.
- **Närmaste är inte valt:** familjer väljer förskola och skola av andra skäl; avstånd till närmaste är ett mått på utbud, inte på resor.
- **Kapacitet ingår inte:** en förskola nära kan vara full.
- **Medelvärden döljer spridning:** redovisa percentiler och andelar.
- **Kartan överbetonar ytor:** stora glesa områden dominerar bilden; täckningsdiagrammet visar hur många människor det gäller.
