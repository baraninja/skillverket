# Metodik för rotorsaksanalys

Innehåll: 1. Problemformulering · 2. 5 varför · 3. Fiskbensdiagram · 4. Orsaksträd och felträd · 5. Åtgärdshierarki · 6. Data för att pröva hypoteser och paretoanalys · 7. Systemtänkande

## 1. Problemformulering

En bra problemformulering svarar på: Vad? Var? När? Hur ofta/hur mycket? Vilken konsekvens? Vad borde ha hänt? Den innehåller varken orsak eller lösning.

| Svag | Bättre |
|---|---|
| "Handläggarna slarvar med kontrollerna." | "Under jan–sep betalades försörjningsstöd ut med för högt belopp i 23 av cirka 2 100 ärenden (enligt avvikelserapporter). Normalt ska inkomstuppgifter stämmas av före utbetalning." |
| "Vi behöver ett nytt journalsystem." | "Läkemedelsändringar nådde inte hemtjänsten vid 6 av 40 granskade utskrivningar under våren." |

## 2. 5 varför

Fråga "varför?" upprepade gånger tills du når en orsak som går att påverka på systemnivå. Siffran fem är en tumregel, inte ett krav. Metoden beskrevs av Taiichi Ohno i Toyotas produktionssystem (Ohno 1978, engelska 1988); den tillskrivs ofta Sakichi Toyoda, men det finns ingen förstahandskälla för det.

**Begränsningar** (Card 2017 och erfarenhet från vården):
- Ger en enda linjär kedja; verkliga händelser har nästan alltid flera samverkande orsaker.
- Resultatet beror på vem som frågar och vad de redan tror – olika team når olika "rotorsaker".
- Kedjan stannar lätt vid en individ ("för att sjuksköterskan glömde").
- Inget stöd för att pröva om svaren stämmer.

**Använd därför så här:** följ flera grenar (förgrena när det finns mer än ett svar), skriv belägg vid varje svar, stanna inte vid mänskligt felhandlande utan fråga vad som gjorde felet möjligt, och kombinera med fiskben eller orsaksträd vid allt utom enkla problem.

## 3. Fiskbensdiagram (Ishikawa)

Orsak–verkan-diagrammet beskrevs av Kaoru Ishikawa (Guide to Quality Control, engelska 1976) som ett av grundverktygen i kvalitetsarbete. Problemet står vid "huvudet"; huvudben är orsakskategorier; mindre ben är konkreta faktorer. Kategorierna ska passa verksamheten. Förslag för offentlig verksamhet:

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

**Felträd (grunder):** felträdsanalys är deduktiv – den börjar uppifrån med en exakt definierad oönskad *topphändelse* (till exempel "utbetalning sker utan att inkomsten kontrollerats") och frågar vad som måste hända för att den ska inträffa. Används framför allt för tekniska och säkerhetskritiska system; standardverket är NRC:s Fault Tree Handbook (NUREG-0492, Vesely m.fl. 1981).
- **ELLER-grind:** var och en av händelserna under grinden räcker för att händelsen ovanför ska ske. En ELLER-grind direkt under topphändelsen betyder att ett enda fel räcker – en svag punkt.
- **OCH-grind:** alla händelser under grinden måste inträffa samtidigt. OCH-grindar visar var flera barriärer måste fallera – och därmed var ytterligare en barriär ger mest skydd.
- Nedbrytningen fortsätter till *grundhändelser* som inte behöver brytas ned mer.
- **Minimala snittmängder:** de minsta kombinationerna av grundhändelser som räcker för att topphändelsen ska ske. En snittmängd med en enda händelse är en enskild felpunkt; snittmängder med två eller fler visar vilka fel som måste sammanfalla. I en kvalitativ analys räcker det att resonera fram dem ur trädet.
- Två kontroller ger inte dubbelt skydd om de har en gemensam orsak (samma person, samma system, samma information).

Kvantitativa sannolikheter kräver tillförlitliga felfrekvenser för grundhändelserna; utan sådana – använd felträdet kvalitativt och redovisa inga beräknade sannolikheter.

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

## 6. Data för att pröva hypoteser och paretoanalys

| Hypotes gäller | Möjliga data |
|---|---|
| Arbetsbelastning | Ärenden per handläggare över tid, övertid, vakanser – jämfört med när felen inträffade |
| IT-stöd | Systemloggar, ändringslogg, incidentärenden, observation av arbetsmomentet |
| Rutin | Stickprov: följs rutinen? Är den känd, begriplig, möjlig att följa? |
| Kompetens | Andel nyanställda bland ärenden med fel, introduktionsplaner |
| Mönster | Stratifiering per enhet, veckodag, tid på dygnet, ärendetyp; paretodiagram; run chart |

**Paretoanalys – så här:**
1. Bestäm vad som ska mätas – antal händelser, kostnad, tidsåtgång eller allvarlighet – och för vilken period.
2. Definiera kategorierna så att de är ömsesidigt uteslutande och används lika av alla som registrerar.
3. Räkna per kategori och sortera i fallande ordning.
4. Beräkna varje kategoris andel och den kumulativa andelen; rita gärna staplar med kumulativ kurva.
5. Kontrollera om bilden ändras med en annan indelning, ett annat mått eller en annan period.
6. Väg in allvarlighet – vikta vid behov så att sällsynta men allvarliga händelser inte försvinner bland de vanliga.
7. Välj de största kategorierna för fördjupad orsaksanalys – paretodiagrammet visar *var* problemet är koncentrerat, inte *varför*.

"80/20" är en tendens och en tumregel, inte en lag; proportionerna varierar från fall till fall. Juran, som gav principen namnet, medgav senare att Pareto aldrig formulerat någon sådan allmän princip (Juran 1975), och föredrog "de få viktiga och de många användbara" så att övriga orsaker inte avfärdas.

Tänk på små tal: några händelser räcker sällan för slutsatser om mönster. Korrelation i tid är inte bevis på orsak. Sök aktivt efter data som skulle motbevisa hypotesen.

## 7. Systemtänkande och rättvis kultur

- Mänskligt felhandlande är oftast en följd av förutsättningar, inte en förklaring. Fråga varför handlingen verkade rimlig i stunden (lokal rationalitet).
- Efterhandsklokskap: utredaren vet utfallet; de inblandade gjorde det inte. Beskriv vad som var känt vid varje tidpunkt.
- Rättvis kultur (just culture) skiljer mellan misstag, riskbeteende och medveten vårdslöshet. De sista hanteras i andra processer – inte i rotorsaksanalysen.
- Analysen ska göra det tryggt att rapportera. Skuldbeläggande minskar rapporteringen och därmed lärandet.
