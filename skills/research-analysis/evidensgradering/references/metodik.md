# Metodik för evidensgradering

## Innehåll
1. GRADE – grundlogik
2. GRADE – domänerna i detalj
3. Summary of Findings och Evidence to Decision
4. GRADE-CERQual
5. Alternativa system: OCEBM, Maryland SMS, What Works
6. Standardformuleringar
7. Vanliga fel

## 1. GRADE – grundlogik

GRADE (Grading of Recommendations, Assessment, Development and Evaluation) bedömer **tillförlitligheten** (certainty) i en samlad evidens för ett utfall i fyra nivåer:

| Nivå | Innebörd |
|---|---|
| Hög | Mycket säkert att den verkliga effekten ligger nära skattningen. |
| Måttlig | Den verkliga effekten ligger troligen nära skattningen men kan vara väsentligt annorlunda. |
| Låg | Den verkliga effekten kan vara väsentligt annorlunda än skattningen. |
| Mycket låg | Den verkliga effekten är sannolikt väsentligt annorlunda än skattningen. |

Utgångspunkt: randomiserade studier startar på hög, observationsstudier på låg. Används ROBINS-I för risk för bias i icke-randomiserade studier kan de starta högt och nedgraderas för bias genom bedömningen. GRADE-handboken ersätts successivt av GRADE Book (book.gradepro.org); kontrollera aktuell vägledning.

## 2. GRADE – domänerna i detalj

**Nedgradering (ett eller två steg per domän):**

| Domän | Fråga | Typiska skäl |
|---|---|---|
| Risk för bias | Har studierna brister som kan snedvrida resultatet? | Bristande randomisering eller blindning, stort eller skevt bortfall, selektiv rapportering. Bedöms med RoB 2, ROBINS-I m.fl. |
| Inkonsistens | Går resultaten isär mer än slumpen förklarar? | Effekter åt olika håll, hög heterogenitet som inte kan förklaras. |
| Indirekthet | Svarar evidensen på just vår fråga? | Annan population, insats, jämförelse, kortsiktiga surrogatutfall i stället för det viktiga utfallet. |
| Brist på precision | Är skattningen tillräckligt säker? | Brett konfidensintervall som rymmer både nytta och ingen nytta (eller skada); få händelser eller deltagare. |
| Publiceringsbias | Kan opublicerade studier saknas? | Få små studier med positiva resultat, industrifinansiering, asymmetrisk trattgraf. |

**Uppgradering (främst observationsstudier, sällan om evidensen redan nedgraderats):**
- Stor effekt (t.ex. relativ risk långt från 1, konsekvent mellan studier).
- Dos–respons-samband.
- All trolig kvarvarande confounding skulle ha minskat den observerade effekten (eller skapat en effekt där ingen syns).

Nedgraderingar summeras men görs som en helhetsbedömning – undvik att räkna mekaniskt och undvik dubbelbestraffning av samma brist i två domäner.

## 3. Summary of Findings och Evidence to Decision

**Summary of Findings (SoF)-tabell**: en rad per viktigt utfall (högst sju), med antal studier och deltagare, relativ effekt, absolut effekt (t.ex. per 1 000 i jämförelsegruppen och med insatsen), tillförlitlighet och fotnoter som förklarar varje nedgradering. GRADEpro GDT är verktyget som ofta används för att ta fram tabellerna. Mall: `templates/summary-of-findings.md`.

**Evidence to Decision (EtD)**: när en rekommendation eller ett beslut ska tas vägs, utöver tillförlitligheten: problemets betydelse, önskade och oönskade effekter och balansen mellan dem, värderingar hos de berörda, resursåtgång och kostnadseffektivitet, jämlikhet, acceptans och genomförbarhet. GRADE skiljer **starka** och **svaga (villkorade)** rekommendationer. En stark rekommendation vid låg tillförlitlighet är ovanlig och kräver särskilda skäl.

## 4. GRADE-CERQual

För fynd i kvalitativa evidenssynteser (t.ex. "Personalen upplever att …"). Utgångspunkten är att varje fynd är en rimlig återgivning av fenomenet; tilltron sänks utifrån fyra komponenter:

| Komponent | Fråga |
|---|---|
| Metodologiska begränsningar | Har de studier som bidrar till fyndet brister i design eller genomförande (t.ex. bedömt med CASP)? |
| Koherens | Är fyndet väl grundat i data, och är mönstret tydligt mellan studierna – eller finns oförklarade motsägelser? |
| Datas tillräcklighet | Är data tillräckligt rika och tillräckligt många för fyndet? |
| Relevans | Hur väl motsvarar studiernas sammanhang (population, fenomen, miljö) frågan? |

Resultat: hög, måttlig, låg eller mycket låg tilltro (confidence), redovisat i en Summary of Qualitative Findings-tabell med förklaring. Spridnings- eller publiceringsbias har diskuterats som en möjlig femte komponent. Metoden är fortfarande under utveckling enligt upphovspersonerna.

## 5. Alternativa system

**Oxford CEBM Levels of Evidence (2011).** Rangordnar vilken typ av studie som ger bäst svar per frågetyp (t.ex. hur vanligt ett problem är, diagnostik, prognos, behandlingsnytta, vanliga och sällsynta skador, screening). Snabb heuristik för att hitta bästa tillgängliga evidens; nivån kan sänkas för kvalitetsbrister eller höjas för stora effekter. Ger ingen rekommendation och ersätter inte en samlad bedömning.

**Maryland Scientific Methods Scale (SMS).** Ursprungligen från brottspreventionsforskning, i dag använd av bland annat What Works Centre for Local Economic Growth. Femgradig skala för enskilda studiers förmåga att visa orsakssamband:
1. Samband vid en tidpunkt (tvärsnitt) utan jämförelse.
2. Före–efter eller jämförelse utan kontroll för skillnader mellan grupperna.
3. Jämförelse med kontrollgrupp före och efter, eller kontroll för observerbara skillnader (t.ex. difference-in-differences, matchning).
4. Kvasiexperiment som utnyttjar slumpmässig eller exogen variation (t.ex. regressionsdiskontinuitet, instrumentvariabler).
5. Randomiserad studie.
What Works Growth använder en justerad, striktare version och bedömer både metodval och genomförande. SMS säger inget om relevans, effektstorlek eller hur många studier som pekar åt samma håll.

**What Works-centrens standarder.** Exempel:
- *What Works Clearinghouse* (USA, utbildning): studier bedöms som "uppfyller standarden utan förbehåll", "med förbehåll" eller "uppfyller inte", främst utifrån design och bortfall.
- *Education Endowment Foundation* (England): hänglåsskala 0–5 för evidensens säkerhet bredvid effekt uttryckt i månaders extra framsteg.
- Andra centrum inom polis, socialtjänst för barn, äldre och hälsa har egna system. Kontrollera respektive centrums aktuella metod; kriterierna ändras.

Gemensamt för de flesta: de premierar intern validitet (orsakssamband) och säger mindre om genomförande, kontext och överförbarhet.

## 6. Standardformuleringar

| Tillförlitlighet | Formulering om effekt | Formulering om liten/ingen effekt |
|---|---|---|
| Hög | "X minskar Y" | "X leder till liten eller ingen skillnad i Y" |
| Måttlig | "X minskar troligen Y" | "X leder troligen till liten eller ingen skillnad i Y" |
| Låg | "X kan minska Y" | "X kan leda till liten eller ingen skillnad i Y" |
| Mycket låg | "Det är osäkert om X minskar Y" | "Det är osäkert om X påverkar Y" |

Kombinera med effektens storlek: "Hembesök minskar troligen sjukhusinläggningar något: från 200 till cirka 180 per 1 000 personer på ett år."

## 7. Vanliga fel

- Gradera studier i stället för utfall.
- Likställa "låg tillförlitlighet" med "fungerar inte".
- Glömma indirekthet när studierna kommer från andra länder och system.
- Räkna nedgraderingar mekaniskt eller dubbelbestraffa samma brist.
- Ta en enskild studies SMS-nivå som mått på hela evidensläget.
- Använda effektstorlek från en studie med hög risk för bias i beslutsunderlaget utan att nämna det.
