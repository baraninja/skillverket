# Metodik för effektutvärdering

Fördjupning till SKILL.md. Huvudsaklig metodkälla är HM Treasurys *Magenta Book* (2020), den brittiska statsförvaltningens vägledning för utvärdering, kompletterad med nyare ekonometrisk metodlitteratur. Läs det avsnitt som behövs.

## Innehåll

1. Förändringsteori och programlogik
2. Utvärderingsfrågor och OECD/DAC-kriterier
3. Designer för effektutvärdering
4. Antaganden och hur de prövas
5. Data, styrka och analysplan
6. Tekniska verktyg (valfria)
7. Proportionalitet

## 1. Förändringsteori och programlogik

En **förändringsteori** (theory of change) beskriver hur och *varför* insatsen förväntas leda till önskade effekter: de orsaksantaganden och mekanismer som ska verka, de förutsättningar som måste finnas och det sammanhang där insatsen förväntas fungera (Weiss 1995). En **programlogik** (logic model) är ett sätt att återge den, som en förenklad kedja:

```text
Resurser → Aktiviteter → Prestationer → Kortsiktiga resultat → Långsiktiga effekter
(budget,    (coachning,   (antal         (motivation,          (egen försörjning,
 personal)   kurser)       deltagare)     kompetens)            minskat bistånd)
```

För varje pil: vilka **antaganden** måste hålla (deltagarna kommer, coachningen håller kvalitet, det finns jobb att söka) och vilka **yttre faktorer** påverkar (konjunktur, regeländringar, andra insatser)? Förändringsteorin används för att:
- välja utfallsmått på rätt nivå och tidpunkt (långsiktiga effekter syns ofta inte inom projekttiden);
- planera processutvärdering av de svaga länkarna;
- formulera alternativa förklaringar som designen måste hantera;
- tolka resultat: uteblev effekten för att teorin var fel (teorifel) eller för att insatsen inte genomfördes som tänkt (implementeringsfel)?

**Programlogik är inte förändringsteori.** Kedjan visar *vad* som ska hända i vilken ordning; förändringsteorin säger *varför* varje led ska leda till nästa, för vem och under vilka villkor. Funnell och Rogers (2011) skiljer mellan teorin om förändring (hur förändringen uppstår, till exempel att deltagarna får tilltro till sin förmåga) och teorin om handling (hur insatsens aktiviteter ska sätta igång den). En linjär kedja kan dölja att flera faktorer måste samverka, att effekten bara uppstår i vissa sammanhang eller att det finns återkopplingar. Välj en framställning som passar insatsen – en enkel kedja räcker för enkla insatser, men vid komplicerade eller komplexa insatser behöver mekanismer, villkor och samverkande orsaker beskrivas uttryckligen. Förändringsteorin är en hypotes som ska prövas, inte ett belägg för att insatsen fungerar.

Ta fram förändringsteorin tillsammans med verksamheten. Den Magenta Book rekommenderar att den görs tidigt och används genom hela utvärderingen.

### Teoribaserade ansatser
När ingen jämförelsegrupp går att få fram kan teoribaserade ansatser (t.ex. contribution analysis, process tracing, realistisk utvärdering) pröva om det är rimligt att insatsen bidrog, genom att systematiskt samla belägg för varje länk i kedjan och pröva alternativa förklaringar. De ger inte en effektstorlek och ska redovisas som bidragsbedömningar, inte som skattade effekter. Metodskillen `contribution-analysis` stöder bidragsanalys, och `realist-evaluation` passar när frågan är vad som fungerar för vem, under vilka omständigheter och genom vilka mekanismer. Båda bygger vidare på förändringsteorin och kan komplettera en effektutvärdering.

## 2. Utvärderingsfrågor och OECD/DAC-kriterier

Bra utvärderingsfrågor är få, besvarbara och kopplade till beslut. OECD/DAC:s reviderade utvärderingskriterier (2019) kan användas som checklista:

| Kriterium | Fråga |
|---|---|
| Relevans | Gör insatsen rätt saker för målgruppens behov och prioriteringar? |
| Samstämmighet (coherence) | Passar insatsen ihop med andra insatser och regelverk? |
| Ändamålsenlighet (effectiveness) | Uppnås målen, och för vilka grupper? |
| Effektivitet (efficiency) | Används resurserna väl och i tid? |
| Effekt (impact) | Vilka mer långsiktiga, avsedda och oavsedda, effekter uppstår? |
| Hållbarhet | Består nyttan efter att insatsen eller finansieringen upphört? |

Kriterierna togs fram för utvecklingssamarbete men används brett. OECD betonar att de ska väljas efter behov, inte tillämpas mekaniskt.

## 3. Designer för effektutvärdering

### 3.1 Randomiserat försök (RCT)
Slumpen avgör vem som får insatsen. Grupperna blir i förväntan lika i både observerade och icke observerade egenskaper, så skillnaden i utfall kan tillskrivas insatsen.
- **När det går i offentlig sektor:** överefterfrågan (fler sökande än platser – lottning är då rättvis), stegvis införande där ordningen slumpas (stepped wedge), slumpning av enheter (skolor, enheter, handläggarlag) i stället för individer.
- **Hot:** bortfall som skiljer sig mellan grupperna, att kontrollgruppen får liknande insats på annat håll, att deltagare inte tar emot insatsen (analysera "intention to treat"), spridning mellan grupperna.
- **Rättsligt och etiskt:** likabehandling, rättslig grund för att fördela insatsen slumpmässigt och eventuell etikprövning ska bedömas. Myndighetsutövning mot enskild kan inte slumpas fritt.

### 3.2 Difference-in-differences (DiD)
Jämför förändringen över tid hos dem som fick insatsen med förändringen hos en jämförelsegrupp. Effekten = (efter − före)<sub>insats</sub> − (efter − före)<sub>jämförelse</sub>.
- **Nyckelantagande – parallella trender:** utan insatsen hade utfallen utvecklats parallellt. Det kan inte bevisas men göras rimligt: plotta trender för flera perioder före, gör händelsestudie (event study) med skattningar före införandet, välj jämförelsegrupp som liknar insatsgruppen.
- **Stegvis införande (staggered adoption):** när enheter börjar vid olika tidpunkter och effekterna varierar över tid kan den vanliga tvåvägs fixa effekter-regressionen ge missvisande, i värsta fall felvända, skattningar eftersom tidigt behandlade enheter används som kontroll för senare (Goodman-Bacon 2021). Använd metoder som skattar effekt per införandekohort och tidpunkt och aggregerar (t.ex. Callaway och Sant'Anna 2021) och redovisa vilka jämförelser som görs. Översikt: Roth m.fl. (2023).
- **Andra hot:** samtidiga händelser som bara träffar en grupp; förväntanseffekter (beteende ändras innan start); att gruppernas sammansättning ändras; få kluster (t.ex. få kommuner) ger osäker inferens.

### 3.3 Matchning och viktning (t.ex. propensity score)
Konstruerar en jämförelsegrupp som liknar deltagarna i observerade egenskaper. Propensity score är den skattade sannolikheten att delta givet bakgrundsvariabler; deltagare matchas eller viktas mot icke-deltagare med liknande värde.
- **Nyckelantagande:** inga viktiga oobserverade skillnader (betingad oberoende). Motivation, nätverk och handläggares bedömning är ofta oobserverade – därför är matchning ensam en svag design när deltagarna själva valt eller valts ut.
- **Krav:** överlapp (common support) – det måste finnas jämförbara icke-deltagare; balanskontroll efter matchning; variabler mätta **före** insatsen.
- **Stärks** av att kombineras med DiD (matcha på förperiodens nivå och trend).

### 3.4 Avbruten tidsserie (interrupted time series, ITS)
Många mätpunkter före och efter ett införande; effekten syns som ett brott i nivå eller lutning jämfört med den förlängda förtrenden.
- **Krav:** tillräckligt många mätpunkter (som tumregel minst åtta–tolv före och efter, gärna fler), hantering av säsong och autokorrelation, känd och skarp införandetidpunkt.
- **Hot:** andra händelser vid samma tidpunkt, ändrad mätning eller registrering, gradvis införande. En **jämförelseserie** som inte påverkades stärker designen kraftigt.

### 3.5 Regressionsdiskontinuitet (RD)
När insatsen tilldelas efter en gräns i en kontinuerlig variabel (poäng, ålder, inkomst, datum) jämförs de strax över med de strax under gränsen.
- **Antaganden:** ingen manipulation av tilldelningsvariabeln kring gränsen (kontrollera fördelningen); andra egenskaper är kontinuerliga över gränsen.
- **Begränsning:** effekten gäller dem nära gränsen. "Fuzzy" RD när gränsen bara påverkar sannolikheten att delta.

### 3.6 Syntetisk kontroll
När en eller få enheter (t.ex. en kommun eller region) fick insatsen konstrueras en "syntetisk" jämförelse som ett viktat genomsnitt av andra enheter som tillsammans följer insatsenheten väl före införandet (Abadie 2021). Kräver lång förperiod med god anpassning, att jämförelseenheterna inte påverkats och placebotest (samma analys för varje jämförelseenhet). Passar ofta kommunala och regionala reformer där bara en kommun är "behandlad".

### 3.7 Övriga
- **Instrumentvariabel:** utnyttjar en faktor som påverkar deltagande men inte utfallet direkt (t.ex. avstånd, handläggarslump). Starka och svårprövade antaganden.
- **Kohort- och registerstudier** med regressionsjusterering: beskrivande eller svaga orsaksdesigner om inte en av ovanstående strategier ingår.

## 4. Antaganden och hur de prövas

| Design | Antagande | Prövning |
|---|---|---|
| RCT | Slumpningen fungerade; balanserat bortfall | Balanstabell, bortfallsanalys per grupp |
| DiD | Parallella trender; inga samtidiga gruppspecifika chocker | Förtrendsplot, händelsestudie, placebotidpunkt, alternativa jämförelsegrupper, känslighetsanalys för avvikelser från parallella trender |
| Matchning | Inga oobserverade störfaktorer; överlapp | Balanskontroll, känslighetsanalys för oobserverad selektion, negativa kontrollutfall |
| ITS | Förtrenden hade fortsatt; inga samtidiga händelser | Jämförelseserie, placebotidpunkter, kontroll av registreringsändringar |
| RD | Ingen manipulation vid gränsen | Täthetstest, kontinuitet i bakgrundsvariabler, olika bandbredder |
| Syntetisk kontroll | God förperiodsanpassning; ingen påverkan på jämförelseenheter | Förperiodsfel, placebotest, utelämna en enhet i taget |

## 5. Data, styrka och analysplan

- **Utfallsmått:** välj få huvudutfall i förväg, kopplade till förändringsteorin. Undvik att leta bland många utfall efter det som "blev signifikant".
- **Uppföljningstid:** effekter kan komma sent (eller klinga av). Planera mätning när effekten rimligen kan uppstå.
- **Styrka:** beräkna vilken minsta effekt studien kan upptäcka givet antalet enheter. Små kommunala insatser (t.ex. 40 deltagare) kan sällan påvisa måttliga effekter – säg det i förväg så att "ingen påvisad effekt" inte tolkas som "ingen effekt".
- **Klustring:** när insatsen ges per enhet (skola, kontor, kommun) är enheterna – inte individerna – den effektiva urvalsstorleken.
- **Bortfall och saknade data:** beskriv, analysera mönster, gör känslighetsanalyser.
- **Heterogenitet:** planera i förväg vilka undergrupper som ska analyseras (t.ex. kön, ålder, utbildning), och redovisa att många undergruppsanalyser ökar risken för slumpfynd.
- **Förregistrering:** för större utvärderingar – dokumentera analysplanen innan utfallsdata analyseras.

## 6. Tekniska verktyg (valfria)

Används bara om kodexekvering finns. Inget krävs.

| Verktyg | Används för |
|---|---|
| statsmodels (Python) | Regression, tidsserier (ITS), klustrade standardfel |
| linearmodels (Python) | Paneldata och fixa effekter |
| DoWhy (Python) | Kausala grafer, identifiering och robusthetstest (refutation) |
| R: did, fixest, MatchIt, rdrobust, Synth | Stegvis DiD, fixa effekter, matchning, regressionsdiskontinuitet, syntetisk kontroll |

Kontrollera paketversioner och dokumentation innan användning. Redovisa kod och versioner så att analysen kan återskapas. Kör aldrig analys på personuppgifter i en miljö som inte är godkänd för det.

## 7. Proportionalitet

Magenta Book betonar att utvärderingens omfattning ska stå i proportion till insatsens storlek, risk, nyhetsvärde och beslutsbehov. En liten lokal insats kan behöva en enkel processutvärdering och resultatuppföljning – men då ska rapporten inte påstå effekter. En stor reform, eller en insats som ska spridas till många kommuner, motiverar en effektdesign, gärna planerad innan start.
