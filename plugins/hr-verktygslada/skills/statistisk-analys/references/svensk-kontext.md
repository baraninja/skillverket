# Svensk kontext för statistisk analys

## 1. Totalundersökningar: när är inferens meningsfull?

Mycket kommunal och regional statistik är **totalundersökningar**: alla 290 kommuner, alla elever i årskurs 9, alla brukare med beslut. Då finns inget urvalsfel.

| Fråga | Perspektiv | Behövs KI/p-värden? |
|---|---|---|
| "Hur stor var skillnaden mellan kommunerna 2025?" | Beskrivande: data är hela populationen | Nej. Skillnaden är den faktiska. Däremot kan mätfel och definitionsskillnader finnas. |
| "Är kommunens underliggande risk högre än rikets?" | Modellbaserat: utfallet ses som resultat av en process med slumpvariation | Ja. KI och test beskriver om skillnaden är större än vad slumpen brukar ge. |
| "Kommer skillnaden att bestå nästa år?" | Prognos/superpopulation | Ja, med uttalade antaganden. |
| "Har förändringen över tid en trend eller är den brus?" | Modellbaserat | Ja. |

Säg alltid vilket perspektiv som används. Undvik att räkna p-värden på totalundersökningar utan att förklara vad de betyder.

## 2. Små tal och slumpvariation

- Sveriges kommuner varierar från några tusen till nästan en miljon invånare. Ett nyckeltal som bygger på 20 händelser i en liten kommun kan svänga kraftigt mellan år av ren slump.
- **Redovisa antal** (täljare och nämnare) tillsammans med andelar och kvoter.
- **Flerårsmedel** (t.ex. treårsmedel) minskar slumpvariationen. Kolada redovisar vissa nyckeltal som flerårsmedel – läs definitionen.
- **Konfidensintervall för kvoter** (Poisson) visar osäkerheten: 32 händelser ger ett 95-procentigt intervall från ungefär 30 procent under till 40 procent över det observerade värdet.
- **Trattdiagram (funnel plot):** värdet plottas mot befolkningsstorleken med kontrollgränser (t.ex. 95 och 99,8 procent) kring genomsnittet. Kommuner utanför gränserna avviker mer än slumpen förklarar. Bättre än rangordningslistor.
- **Rangordningar** av kommuner är mycket osäkra för små kommuner. Visa gärna osäkerhetsintervall för rangen eller undvik rangordning.
- **Regression mot medelvärdet:** kommuner med extremt värde ett år tenderar att ligga närmare genomsnittet nästa år – utan att något har ändrats.
- Vid röjandeskydd (t.ex. SCB:s Cell Key Method) tillkommer en liten avsiktlig osäkerhet i små tal.

## 3. Kvoter och åldersstandardisering

**Kvoter:** antal händelser per 1 000 eller 100 000 invånare i relevant population (t.ex. invånare 80+ för fallolyckor bland äldre). Välj nämnare som motsvarar risken.

**Åldersstandardisering** behövs när kommuner har olika åldersstruktur och utfallet beror starkt på ålder (dödlighet, vårdkonsumtion, omsorgsbehov).

| Metod | Hur | När |
|---|---|---|
| Direkt standardisering | Kommunens åldersspecifika kvoter vägs med en standardbefolknings åldersfördelning | När åldersspecifika kvoter är stabila (tillräckligt många händelser per åldersgrupp) |
| Indirekt standardisering (SMR) | Förväntat antal = riksets (eller referensens) åldersspecifika kvoter × kommunens befolkning; kvot observerat/förväntat | Små kommuner, få händelser per åldersgrupp |

- Standardiserade tal är **jämförelsetal**, inte faktiska nivåer, och beror på vald standardbefolkning. Ange vilken (t.ex. Eurostats europeiska standardbefolkning 2013, Sveriges befolkning ett visst år, eller summan av de jämförda kommunerna).
- Redovisa gärna både råa och standardiserade tal. Om de pekar åt olika håll beror skillnaden på åldersstruktur.
- Standardisering kan även göras för kön eller andra faktorer.

## 4. Svenska datakällor och deras egenheter

| Källa | Att tänka på i analysen |
|---|---|
| Kolada (RKA) | Nyckeltal för kommuner och regioner; vissa är flerårsmedel eller standardiserade; saknade värden kan vara sekretess; jämför bara inom samma definition |
| SCB:s statistikdatabas | Officiell statistik med kvalitetsdeklarationer; urvalsundersökningar har KI; viss registerstatistik har CKM-störning |
| Socialstyrelsen | Register och Öppna jämförelser; ofta åldersstandardiserade indikatorer |
| Skolverket | Betygs- och resultatstatistik; små skolor och sekretessmarkerade värden |
| Vården i siffror (SKR) | Indikatorer för hälso- och sjukvård med angiven önskvärd riktning |
| Egna verksamhetssystem | Registreringspraxis; kontrollera med `datakvalitetsgranskning` |

## 5. Kön och jämställdhet

Individbaserad officiell statistik ska som huvudregel redovisas efter kön (14 § förordningen (2001:100) om den officiella statistiken). Analysera även egna data efter kön när det är relevant och inte röjer enskilda.

## 6. Språk i redovisningen

- Skriv procentenheter för skillnader mellan andelar ("från 20 till 25 procent = 5 procentenheter, 25 procents ökning").
- Använd decimalkomma och mellanslag som tusentalsavgränsare.
- Klarspråk: förklara KI som "felmarginal" första gången och ange nivå (95 %).
