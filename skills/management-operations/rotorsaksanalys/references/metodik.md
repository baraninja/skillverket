# Metodik för rotorsaksanalys

Innehåll: 1. Problemformulering · 2. 5 varför · 3. Fiskbensdiagram · 4. Orsaksträd och felträd · 5. Åtgärdshierarki · 6. Data för att pröva hypoteser · 7. Systemtänkande

## 1. Problemformulering

En bra problemformulering svarar på: Vad? Var? När? Hur ofta/hur mycket? Vilken konsekvens? Vad borde ha hänt? Den innehåller varken orsak eller lösning.

| Svag | Bättre |
|---|---|
| "Handläggarna slarvar med kontrollerna." | "Under jan–sep betalades försörjningsstöd ut med för högt belopp i 23 av cirka 2 100 ärenden (enligt avvikelserapporter). Normalt ska inkomstuppgifter stämmas av före utbetalning." |
| "Vi behöver ett nytt journalsystem." | "Läkemedelsändringar nådde inte hemtjänsten vid 6 av 40 granskade utskrivningar under våren." |

## 2. 5 varför

Fråga "varför?" upprepade gånger tills du når en orsak som går att påverka på systemnivå. Siffran fem är en tumregel, inte ett krav.

**Begränsningar** (Card 2017 och erfarenhet från vården):
- Ger en enda linjär kedja; verkliga händelser har nästan alltid flera samverkande orsaker.
- Resultatet beror på vem som frågar och vad de redan tror – olika team når olika "rotorsaker".
- Kedjan stannar lätt vid en individ ("för att sjuksköterskan glömde").
- Inget stöd för att pröva om svaren stämmer.

**Använd därför så här:** följ flera grenar (förgrena när det finns mer än ett svar), skriv belägg vid varje svar, stanna inte vid mänskligt felhandlande utan fråga vad som gjorde felet möjligt, och kombinera med fiskben eller orsaksträd vid allt utom enkla problem.

## 3. Fiskbensdiagram (Ishikawa)

Problemet står vid "huvudet"; huvudben är orsakskategorier; mindre ben är konkreta faktorer. Kategorierna ska passa verksamheten. Förslag för offentlig verksamhet:

- Rutiner och regelverk
- Kompetens och introduktion
- Bemanning, arbetsbelastning och schema
- IT-stöd, teknik och utrustning
- Kommunikation, information och överlämningar
- Organisation, ansvar och styrning
- Miljö och lokaler
- Den enskilde (brukare, patient, sökande) och omvärld

I text kan diagrammet återges som en indragen lista eller tabell (kategori → faktor → belägg). Fiskbenet är ett verktyg för att *generera* hypoteser; det visar inte vilka som stämmer.

## 4. Orsaksträd och felträd

**Orsaksträd (händelseanalys):** utgå från händelsen och bygg nedåt: direkta orsaker → bakomliggande orsaker → grundorsaker. Skilj mellan orsaker som tillsammans var nödvändiga ("och") och alternativa vägar ("eller"). Stanna när orsaken ligger utanför verksamhetens påverkan eller när en åtgärd kan formuleras.

**Felträd (grunder):** en topphändelse bryts ned med logiska grindar (OCH/ELLER) till grundhändelser. Används framför allt för tekniska och säkerhetskritiska system. OCH-grindar visar var flera barriärer måste fallera samtidigt – och därmed var ytterligare en barriär ger mest skydd. Kvantitativa sannolikheter kräver tillförlitliga felfrekvenser; utan sådana – använd felträdet kvalitativt.

**Barriäranalys:** vilka skydd fanns (kontroller, larm, dubbelsignering), vilka fungerade, vilka saknades eller kringgicks och varför?

## 5. Åtgärdshierarki

Bygger på åtgärdshierarkin i RCA² (NPSF 2015, efter VA National Center for Patient Safety), beskriven med egna ord och anpassad:

| Styrka | Kännetecken | Exempel i offentlig verksamhet |
|---|---|---|
| Stark | Ändrar systemet så att felet blir svårt eller omöjligt; beror inte på att människor minns | Spärr i verksamhetssystemet som stoppar utbetalning utan avstämning; standardiserad utrustning; förenklat flöde som tar bort ett manuellt steg; ändrad bemanning eller ansvarsfördelning |
| Medelstark | Minskar beroendet av minne och uppmärksamhet | Checklista vid överlämning; automatisk påminnelse i systemet; minskad arbetsbelastning; strukturerad dubbelkontroll; simuleringsövning |
| Svag | Förlitar sig på att människor gör rätt | Utbildning; ny rutin; informationsutskick; varningstext; "öka uppmärksamheten" |

Svaga åtgärder kan behövas som tillfälliga åtgärder eller som komplement, men bör inte stå ensamma för en huvudorsak. Bedöm också genomförbarhet, kostnad och nya risker åtgärden kan skapa.

**Mått per åtgärd:** processmått (genomförd? används?) och utfallsmått (färre händelser, kortare tid). Bestäm när uppföljningen görs och av vem.

## 6. Data för att pröva hypoteser

| Hypotes gäller | Möjliga data |
|---|---|
| Arbetsbelastning | Ärenden per handläggare över tid, övertid, vakanser – jämfört med när felen inträffade |
| IT-stöd | Systemloggar, ändringslogg, incidentärenden, observation av arbetsmomentet |
| Rutin | Stickprov: följs rutinen? Är den känd, begriplig, möjlig att följa? |
| Kompetens | Andel nyanställda bland ärenden med fel, introduktionsplaner |
| Mönster | Stratifiering per enhet, veckodag, tid på dygnet, ärendetyp; paretodiagram; run chart |

Tänk på små tal: några händelser räcker sällan för slutsatser om mönster. Korrelation i tid är inte bevis på orsak. Sök aktivt efter data som skulle motbevisa hypotesen.

## 7. Systemtänkande och rättvis kultur

- Mänskligt felhandlande är oftast en följd av förutsättningar, inte en förklaring. Fråga varför handlingen verkade rimlig i stunden (lokal rationalitet).
- Efterhandsklokskap: utredaren vet utfallet; de inblandade gjorde det inte. Beskriv vad som var känt vid varje tidpunkt.
- Rättvis kultur (just culture) skiljer mellan misstag, riskbeteende och medveten vårdslöshet. De sista hanteras i andra processer – inte i rotorsaksanalysen.
- Analysen ska göra det tryggt att rapportera. Skuldbeläggande minskar rapporteringen och därmed lärandet.
