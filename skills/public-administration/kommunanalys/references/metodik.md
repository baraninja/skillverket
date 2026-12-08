# Metodik för kommunanalys

Fördjupning till SKILL.md. Läs det avsnitt som behövs.

## Innehåll

1. Analysfrågan
2. Jämförelsegrupper
3. Val av nyckeltal
4. Kostnader, strukturjustering och utjämning
5. Rankningar, osäkerhet och små tal
6. Tolkningsordning – från skillnad till förklaring
7. Utveckling över tid
8. Presentation

## 1. Analysfrågan

Formulera frågan så att den går att besvara med data: *vilken verksamhet, vilket mått, jämfört med vad, för vilken period, i vilket syfte.* Skilj mellan:
- **Beskrivande** frågor (hur ser det ut?) – kan besvaras med nyckeltal.
- **Förklarande** frågor (varför?) – kräver kontextualisering och ofta lokal kunskap.
- **Värderande** frågor (är det bra?) – kräver uttalade normer: mål, lagkrav eller riktning för nyckeltalet.

## 2. Jämförelsegrupper

### SKR:s kommungruppsindelning 2023
Nio grupper i tre huvudgrupper, baserade bland annat på befolkningsstorlek, pendlingsmönster och närhet till större orter. Kolada redovisar grupperna (kontrollerat 2026-12-08):

| Huvudgrupp | Kommungrupp | Antal kommuner i Kolada |
|---|---|---|
| A. Storstäder och storstadsnära kommuner | A1 Storstäder | 3 |
| | A2 Pendlingskommun nära storstad | 43 |
| B. Större städer och kommuner nära större stad | B3 Större stad | 23 |
| | B4 Pendlingskommun nära större stad | 63 |
| | B5 Lågpendlingskommun nära större stad | 24 |
| C. Mindre städer/tätorter och landsbygdskommuner | C6 Mindre stad/tätort | 27 |
| | C7 Pendlingskommun nära mindre stad/tätort | 51 |
| | C8 Landsbygdskommun | 35 |
| | C9 Landsbygdskommun med besöksnäring | 21 |

Benämningarna kan skilja något mellan SKR:s och Koladas versioner. Grupperna är grova: en kommun med 12 000 och en med 45 000 invånare kan hamna i samma grupp. Använd dem för strukturella jämförelser, inte för detaljerade verksamhetsjämförelser.

### Koladas liknande kommuner
Kolada publicerar för varje kommun jämförelsegrupper med sju liknande kommuner per område: övergripande, socioekonomi, förskola, fritidshem, grundskola, gymnasieskola, IFO, LSS, äldreomsorg, arbetsmarknad och räddningstjänst (samt liknande regioner för hälso- och sjukvård och socioekonomi). Grupperna är årsversionerade. De tas fram av RKA utifrån faktorer som bedöms påverka verksamhetens förutsättningar; läs gruppens beskrivning i Kolada innan du använder den. Fördelar: verksamhetsanpassade, färdiga, jämförbara mellan analytiker. Nackdelar: sju kommuner ger litet underlag; en enskild avvikande kommun påverkar medelvärdet.

### Andra jämförelser
- **Egna nätverk** (t.ex. kommuner i samma län eller nätverk för jämförelser): transparenta men ofta inte strukturellt lika.
- **Riket:** vägt medel (alla invånare) och ovägt medel (alla kommuner lika) kan skilja mycket – ange vilket.
- **Statistiska grannar:** egen beräkning av kommuner med liknande värden på några strukturvariabler. Redovisa variabler och metod.

### Råd
- Välj jämförelsegrupp **innan** du tittar på resultaten, så att gruppen inte väljs för att ge ett visst svar.
- Redovisa gruppens medlemmar.
- Vid tveksamhet: visa två jämförelser och se om slutsatsen håller i båda.

## 3. Val av nyckeltal

### Balanserad uppsättning
| Perspektiv | Exempel |
|---|---|
| Förutsättningar | Andel invånare 80+, andel barn med utländsk bakgrund, utbildningsnivå, tätortsgrad, skattekraft |
| Resurser | Nettokostnad per invånare i målgruppen, personaltäthet, nettokostnadsavvikelse |
| Volym/täckning | Andel 80+ med hemtjänst, andel barn inskrivna i förskola |
| Kvalitet/process | Brukarbedömning, väntetid, kontinuitet (antal personal), behörighet |
| Resultat | Meritvärde, andel som fullföljer gymnasiet, återaktualisering |

### Kontroll per nyckeltal
- Definition, täljare och nämnare – mäts samma sak i alla kommuner?
- Källa och insamlingsmetod (register, räkenskapssammandrag, enkät, självrapportering).
- År och publiceringsdatum; preliminära eller slutliga värden.
- Riktning: högt bättre, lågt bättre eller ingen given riktning.
- Könsuppdelning (T/K/M) och om den bör användas.
- Tidsseriebrott, ändrade definitioner, antal svar eller observationer.

### Vanliga fallgropar
- Kostnad per invånare i stället för per invånare i målgruppen.
- Redovisningsskillnader (vad ingår i verksamheten, köpt verksamhet, interna fördelningar).
- Självrapporterade enkätindikatorer (t.ex. vissa indikatorer i Öppna jämförelser) som tolkas som utfallsmått.
- Nyckeltal där högt värde kan vara bra eller dåligt beroende på sammanhang (t.ex. andel med insats).

## 4. Kostnader, strukturjustering och utjämning

### Nettokostnadsavvikelse
I Kolada beskrivs nettokostnadsavvikelse som avvikelsen i procent mellan kommunens nettokostnad och en **referenskostnad** för verksamheten. Referenskostnaden bygger på nettokostnader och strukturvariabler för året. Positivt värde = högre kostnadsläge än statistiskt förväntat, negativt = lägre. Enligt Koladas definition beräknas måttet på ett nytt sätt från 2019 på grund av förändringar i kostnadsutjämningen, vilket påverkar jämförbarheten med tidigare år (källa: Kolada (RKA), N00097, nyckeltalsbeskrivning kontrollerad 2026-12-08).

Tolka så här:
- En positiv avvikelse betyder inte ineffektivitet. Den kan bero på högre ambitionsnivå, högre kvalitet, strukturella faktorer som modellen inte fångar eller redovisningsskillnader.
- Jämför avvikelsen med kvalitet och volym inom samma verksamhet.
- Jämför utveckling över tid inom perioder utan metodbrott.

### Kostnadsutjämning och standardkostnad
- Det kommunalekonomiska utjämningssystemet (lag (2004:773)) består av inkomstutjämning, kostnadsutjämning, strukturbidrag, införandebidrag och regleringsbidrag/regleringsavgift. SCB beräknar utfallet.
- Kostnadsutjämningen beräknar en **standardkostnad** per verksamhet utifrån strukturella faktorer som kommunen inte kan påverka. Kommuner med högre strukturell kostnad än genomsnittet får bidrag, övriga betalar avgift.
- Standardkostnaden är inte en norm för vad verksamheten "borde" kosta, utan en beräknad strukturell kostnad.
- Systemet ändras med jämna mellanrum – kontrollera vilka år och vilken modell som gäller innan du jämför.

### Prisnivå
Ange löpande eller fasta priser. Vid tidsserier över flera år bör kostnader räknas om till fast prisnivå (t.ex. med SKR:s prisindex för kommunal verksamhet eller KPI – ange vilket).

## 5. Rankningar, osäkerhet och små tal

### Varför rankningar vilseleder
- **Rang 1 = högsta värdet**, inte bästa. Kolada rangordnar efter värde.
- **Små skillnader ger stora rangskillnader.** I mitten av en fördelning kan några tiondels procentenheter flytta en kommun tiotals placeringar.
- **Slumpvariation.** Rangplatser har stor osäkerhet; metodlitteraturen (t.ex. Goldstein och Spiegelhalter 1996) visar att konfidensintervall för rang ofta täcker en stor del av listan. Skillnader mellan närliggande placeringar är sällan meningsfulla.
- **Olika förutsättningar.** Rankning utan justering för struktur (case mix) jämför olika saker.
- **Riktning.** Rangordning av kostnader har ingen given "bättre"-riktning.

### Små tal och små kommuner
- Andelar baserade på få observationer (t.ex. 3 av 12) svänger kraftigt mellan år.
- Använd tre- eller femårsmedel, redovisa antal (n) bredvid andelen, och redovisa osäkerhetsintervall när det går att beräkna.
- Värden kan vara sekretessmarkerade eller undertryckta vid få observationer – det är inte noll.
- Enkätindikatorer med låg svarsfrekvens eller få svar ska redovisas med antal svar.

### Rekommenderat sätt att redovisa
1. Värde, enhet, år, n där det är relevant.
2. Jämförelsegruppens median och spridning (min–max eller kvartiler).
3. Utveckling över tid.
4. Eventuell placering endast som komplement, med riktning och reservation: "Norrby har det sjätte högsta värdet av 290 kommuner (rang 1 = högst värde; högt värde är önskvärt). Skillnaden mot placeringarna 3–15 är liten."

### Formuleringar att undvika
- "Norrby är Sveriges sämsta kommun på …"
- "Vi har klättrat 40 placeringar och är nu bäst i länet" (utan att visa värden och osäkerhet).
- "Kostnaden är för hög" (utan norm eller förklaring).

## 6. Tolkningsordning – från skillnad till förklaring

Pröva förklaringar i den här ordningen innan en skillnad tolkas som bättre eller sämre verksamhet:
1. **Data och definitioner:** samma definition, år, redovisningspraxis, fel i inrapportering?
2. **Struktur och behov:** demografi, socioekonomi, geografi, sjuklighet.
3. **Volym och täckningsgrad:** fler som får insats kan ge högre kostnad men också högre tillgänglighet.
4. **Ambitionsnivå och kvalitet:** politiska prioriteringar, servicenivå.
5. **Organisation och arbetssätt:** egen regi eller köpt, storskalighet, samverkan.
6. **Effektivitet:** först när ovanstående är prövat.

Redovisa vilka förklaringar som prövats med data, vilka som är rimliga men inte prövade, och vilka som kräver lokal kunskap.

## 7. Utveckling över tid

- Visa helst 5 år eller mer.
- Markera tidsseriebrott (definitioner, kostnadsutjämning 2019, kommunsammanläggningar, nya enkätmetoder, pandemiåren 2020–2021).
- Jämför egen utveckling med jämförelsegruppens utveckling: har skillnaden ökat eller minskat?
- Undvik att dra slutsatser av förändringar mellan två enskilda år.

## 8. Presentation

- Tabeller med värde, jämförelsevärde, spridning, utveckling och källa.
- Diagram: stapel- eller punktdiagram med jämförelsegruppen, linjediagram för tidsserier; markera egen kommun; använd `statistikvisualisering` för diagramval.
- Sammanfattningen ska innehålla reservationerna, inte bara iakttagelserna.
