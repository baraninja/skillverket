---
name: nyckeltalsanalys
description: Stöd för nyckeltalsanalys och benchmarking i kommuner, regioner och myndigheter – granskning av nyckeltalets definition (täljare, nämnare, period), val av jämförelsegrupp, normalisering (per invånare, åldersstandardisering, strukturjustering), samlad bild av kostnad, kvalitet och resultat, jämförelser för lärande snarare än rankning, användning av Kolada och RKA:s definitioner samt fallgropar som små tal, definitionsändringar och skillnader i organisation och regi. Används när någon ska jämföra sin kommun med andra, förklara varför ett nyckeltal avviker, välja nyckeltal till uppföljning, tolka en ranking eller Öppna jämförelser, eller presentera nyckeltal för en nämnd.
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.0
  language: sv
---

# Nyckeltalsanalys och benchmarking

Hjälper dig att använda nyckeltal för att förstå och förbättra verksamheten – med rätt jämförelser, rimliga tolkningar och utan att förväxla en placering i en tabell med kvalitet.

## När skillen passar

- "Hur ligger vi till jämfört med andra?" inför budget, verksamhetsplan, årsredovisning eller nämndsdialog.
- Förklaring av en avvikelse: varför är kostnaden per elev, brukare eller invånare högre än i jämförbara kommuner?
- Val och granskning av nyckeltal för uppföljning.
- Tolkning av rankningar, Öppna jämförelser och Kolada-jämförelser.
- Upplägg av ett jämförelse- eller lärande nätverk (benchmarking).

**Inte för:** utveckling av nya indikatorer från grunden (`indikatorutveckling`), detaljerad kostnadsjämförelse med kostnadsutjämning (`kostnadsjamforelse`), helhetsanalys av en kommun (`kommunanalys`), statistisk signifikansprövning (`statistisk-analys`) eller att hitta data (`svenska-datakallor`).

## Grundregler

1. **Definitionen först.** Kontrollera täljare, nämnare, population, period och källa innan något jämförs. Samma namn kan dölja olika definitioner.
2. **Ett nyckeltal är en signal, inte en dom.** Högt eller lågt är inte i sig bra eller dåligt. Ange riktning bara när den är definierad, och säg när den är oklar.
3. **Jämför med jämförbara.** Välj jämförelsegrupp efter frågan och redovisa valet.
4. **Triangulera.** Läs kostnad tillsammans med kvalitet, resultat och volym. Låg kostnad kan vara effektivitet eller låg kvalitet.
5. **Lärande före rankning.** Rangplats 1 är högst värde, inte bäst. Skillnader mellan närliggande placeringar är ofta slump.
6. **Hitta inte på värden.** Använd bara värden från underlag eller verktyg i sessionen, med källa och hämtningsdatum. Saknade och sekretessmarkerade värden återges som sådana.

## Arbetsgång

Skala efter uppgiften. En fråga om ett enskilt nyckeltal kan besvaras med definition, jämförelse och två tolkningsrisker. En verksamhetsanalys inför budget kräver hela arbetsgången.

### 1. Formulera frågan
Vad vill man veta eller förbättra, och vilket beslut ska analysen stödja? Exempel: "Varför har vi högre kostnad per brukare i hemtjänst än liknande kommuner, och finns något att lära?"

### 2. Granska nyckeltalens definitioner
Använd `templates/nyckeltalsgranskning.md`. Kontrollera: täljare, nämnare, population, mätperiod och mätdag, källa, om privat regi ingår, definitionsändringar över tid, riktning och hur saknade värden hanteras. RKA:s definitioner i Kolada är utgångspunkt för kommunala nyckeltal; ursprungskällan (SCB, Socialstyrelsen, Skolverket) har den detaljerade beskrivningen.

### 3. Välj jämförelsegrupp
| Fråga | Jämförelsegrupp |
|---|---|
| Liknande förutsättningar inom ett område | Koladas "Liknande kommuner" för området (t.ex. äldreomsorg, grundskola) |
| Allmän strukturlikhet | SKR:s kommungruppsindelning (nio grupper) |
| Regional samverkan | Länets kommuner, men medvetet om att de kan vara olika |
| Lärande av förebilder | Kommuner med bra resultat och liknande förutsättningar |
| Nationell bild | Riket (medianen ofta bättre än vägt medel för kommunjämförelser) |

Redovisa gruppens sammansättning och att den kan ändras mellan år.

### 4. Normalisera
Per invånare eller per brukare beroende på frågan; per invånare i relevant åldersgrupp; åldersstandardisering vid hälsomått; strukturjustering (t.ex. jämförelse med standardkostnad från kostnadsutjämningen) vid kostnader. Se `references/metodik.md` avsnitt 2.

### 5. Analysera och triangulera
- Nivå och trend (minst 3–5 år) i stället för ett enskilt år.
- Kostnad – volym – kvalitet – resultat tillsammans; se matrisen i `references/metodik.md` avsnitt 3.
- Pröva förklaringar: struktur (ålder, geografi, socioekonomi), organisation (regi, samordning), definitioner och registrering, verklig skillnad i effektivitet eller kvalitet.
- Små tal: flerårsmedel, visa antal, var försiktig med andelar.

### 6. Dra slutsatser för lärande
Formulera hypoteser och frågor till verksamheten, inte domar. Peka ut kommuner att lära av och vad man bör fråga dem. Beskriv benchmarkingcykeln i `references/metodik.md` avsnitt 4 när ett nätverk eller återkommande arbete ska byggas upp.

### 7. Presentera
Få nyckeltal som svarar på frågan, med definition, jämförelsegrupp, trend och tolkningsförbehåll. Prickdiagram eller sorterade staplar med den egna kommunen markerad; undvik ranglistor utan förbehåll. Se `statistikvisualisering`.

## Verktyg

- **Med Kolada-verktyg (API v3 eller MCP):** hämta nyckeltalsbeskrivning först, sedan värden; redovisa id, år, jämförelsegrupp, statusmarkeringar och "Källa: Kolada". Gruppmedelvärden du räknar själv är "egen bearbetning".
- **Utan verktyg:** ange vilka nyckeltal och jämförelsegrupper som bör hämtas och be användaren klistra in värdena. Ange inga värden ur minnet.

## Leverans

1. Fråga och slutsats i korthet, med förbehåll.
2. Nyckeltal med definitioner och källor.
3. Jämförelsegrupp och motivering.
4. Resultat: nivå, trend, position i gruppen, triangulering.
5. Möjliga förklaringar, rangordnade efter rimlighet, och vad som behöver undersökas vidare.
6. Förslag på lärande: kommuner att kontakta, frågor att ställa.
7. Begränsningar.

## Kvalitetskontroll och mänsklig granskning

Gå igenom `references/kvalitetskriterier.md`. Ange att (1) verksamhetsföreträdare granskar förklaringarna innan de används – de känner till registrering, organisation och lokala förhållanden, (2) värden stäms av mot källan, (3) slutsatser om effektivitet eller kvalitet i nämndunderlag granskas av controller eller analytiker, (4) jämförelser som pekar ut enskilda enheter (skolor, boenden) hanteras varsamt och kontrolleras för små tal.

## Referensfiler

- `references/metodik.md` – definitionsgranskning, normalisering, triangulering, benchmarkingcykeln, osäkerhet i rangordningar. Läs vid steg 2–6.
- `references/svensk-kontext.md` – Kolada och RKA, jämförelsegrupper, Öppna jämförelser, Vården i siffror, kostnadsutjämning, privat regi.
- `references/kvalitetskriterier.md` – checklista före leverans.
- `references/begransningar.md` – vad AI-stödet inte ska göra.
- `templates/nyckeltalsgranskning.md` – mall för granskning av ett nyckeltal.
- `examples/exempel.md` – exempel: kostnad per brukare i hemtjänsten.
- `references/kallor.md` – metodkällor.
- `references/ai-verkstaden-principer.md` – gemensamma principer. Gäller alltid.
