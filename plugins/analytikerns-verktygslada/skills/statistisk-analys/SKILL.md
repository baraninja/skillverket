---
name: statistisk-analys
description: Planerar, genomför och tolkar statistiska analyser för offentlig sektor – metodval utifrån fråga och datatyp, beskrivande statistik, spridning, gruppjämförelser, tidsserier, samband, linjär och logistisk regression, konfidensintervall, effektstorlekar, p-värden och multipla test, antagandekontroll och diagramval. Används när någon vill "analysera siffrorna", "jämföra kommunerna", "se om skillnaden är signifikant", "förklara variationen", tolka en tabell eller ett regressionsresultat, eller skriva resultat begripligt för nämnd och ledning. Hanterar totalundersökningar av kommundata, små tal och slumpvariation i små kommuner samt åldersstandardisering. Räknar bara med verktyg och visar koden – hittar aldrig på resultat.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.1
  language: sv
---

# Statistisk analys

Hjälper dig att välja rätt analys, genomföra den korrekt och beskriva vad resultaten betyder – och inte betyder – för den som ska fatta beslut.

## När skillen passar

- En analysfråga ska besvaras med siffror: beskriva, jämföra grupper eller kommuner, följa utveckling över tid, undersöka samband.
- Tolkning av tabeller, diagram, signifikanstest eller regressionsresultat som någon annan har tagit fram.
- Planering av en analys: vilken metod, vilka antaganden, vilken redovisning.
- Formulering av statistiska resultat i klarspråk för nämnd, ledning eller allmänhet.

**Inte för:** att granska om data är tillräckligt bra (`datakvalitetsgranskning` – gör det först), att utvärdera effekter av en insats med kausal design (`effektutvardering`), prognoser och framskrivningar (`prognosmetodik`), befolkningsprognoser och demografi (`demografisk-analys`), att välja och designa diagram i detalj (`statistikvisualisering`), benchmarking av nyckeltal (`nyckeltalsanalys`), röjandekontroll före publicering (`rojanderiskbedomning`) eller analys av enkätdata som huvuduppgift (`enkatanalys`).

## Grundregler

1. **Inga beräknade siffror utan verktyg.** Redovisa bara resultat (medelvärden, test, p-värden, konfidensintervall, koefficienter) som (a) finns i användarens underlag eller (b) har beräknats med kodexekvering i den här sessionen. Visa koden när du räknar. Utan verktyg: visa metoden och koden som användaren kan köra, och skriv ut att resultaten inte är beräknade. Enkla handräkningar får göras om de redovisas steg för steg: differenser, kvoter per 1 000 och ungefärliga intervall för ett fåtal enheter (t.ex. antal ± 1,96·√antal för ett Poissonantal), märkta som ungefärliga.
2. **Fråga först, metod sedan.** Börja med vad som ska besvaras och vilken typ av data som finns. Välj enklaste metod som besvarar frågan.
3. **Effekt och osäkerhet före signifikans.** Redovisa storlek på skillnader eller samband med konfidensintervall. Ett p-värde mäter inte sannolikheten att hypotesen är sann, och signifikans säger inget om betydelse (ASA:s uttalande om p-värden, 2016).
4. **Samband är inte orsak.** Påstå inte orsakssamband utifrån observationsdata utan en design som stöder det. Lyft möjliga förväxlingsfaktorer.
5. **Små tal varierar mycket.** I små kommuner och små grupper kan stora procentuella förändringar vara slump. Redovisa antal, inte bara andelar – skriv ut hur många fall en avvikande andel eller kvot bygger på. Ett test på mycket små tal har låg styrka och säger lite: säg det, i stället för att bara byta till ett exakt test, och tolka inte "ej signifikant" som "ingen skillnad".
6. **Svara alltid på frågan.** Även när inget kan beräknas ska svaret börja med vad underlaget visar och inte visar, med de förbehåll som gäller och en preliminär slutsats. Kod är ett komplement, aldrig hela svaret. Saknas kodverktyg: skriv inte ut verktygsanrop, utan säg en gång att koden inte är körd.

## Arbetsgång

Skala efter uppgiften:
- **Snabb:** tolka en given tabell eller ett resultat, förklara vad det betyder och vilka förbehåll som gäller.
- **Standard:** metodval, analys (med verktyg) eller analysplan (utan), resultat och tolkning.
- **Fördjupad:** som standard + antagandekontroller, känslighetsanalyser, analysplan skriven innan resultaten ses.

### 1. Klargör frågan och datan

- **Frågetyp:** beskriva, jämföra, följa över tid, undersöka samband, förklara eller förutsäga?
- **Enhet och population:** personer, kommuner, ärenden? Urval eller totalundersökning (alla 290 kommuner, alla elever)?
- **Variabeltyper:** kontinuerlig, antal, andel, kategorisk (nominal/ordinal), tid.
- **Datakvalitet:** har data granskats? Om inte – gör en snabb kontroll eller hänvisa till `datakvalitetsgranskning`.

### 2. Välj metod

| Fråga | Datatyp | Förstahandsmetod | Alternativ / kommentar |
|---|---|---|---|
| Beskriva nivå och spridning | Kontinuerlig | Medelvärde och standardavvikelse; median och kvartiler vid sned fördelning | Histogram eller lådagram |
| Beskriva fördelning | Kategorisk | Antal och andel | Stapeldiagram; antal vid små grupper |
| Jämföra två grupper | Kontinuerlig | Medelvärdesskillnad med KI (Welchs t-test) | Mann–Whitney vid sned fördelning och små grupper |
| Jämföra fler än två grupper | Kontinuerlig | Regression med gruppvariabel eller variansanalys | Kruskal–Wallis; justera för multipla jämförelser |
| Jämföra andelar | Kategorisk | Andelsskillnad med KI; chi-två-test | Fishers exakta test vid små förväntade antal |
| Jämföra frekvenser (fall per invånare) | Antal + befolkning | Kvot (rate) med KI (Poisson) | Åldersstandardisering vid olika åldersstruktur |
| Samband mellan två variabler | Kontinuerliga | Spridningsdiagram + Pearson (linjärt) eller Spearman (monotont) | Visa alltid diagrammet |
| Förklara/justera för flera faktorer | Kontinuerligt utfall | Linjär regression | Robusta standardfel; kontrollera residualer |
| Förklara/justera för flera faktorer | Binärt utfall | Logistisk regression (oddskvot) | Redovisa gärna även sannolikheter eller andelsskillnader |
| Förklara antal | Antal per enhet | Poisson- eller negativ binomialregression med offset | Kontrollera överspridning |
| Utveckling över tid | Tidsserie | Linjediagram, förändring med osäkerhet, trend | Glidande medel, säsong, tidsseriebrott; prognos → `prognosmetodik` |
| Jämföra kommuner med olika storlek | Andelar/kvoter | Trattdiagram (funnel plot) med kontrollgränser | Flerårsmedel; undvik rangordning |

Fördjupning, formler och kod: `references/metodik.md`.

### 3. Kontrollera antaganden

Innan resultaten tolkas: oberoende observationer (klustring i skolor, enheter?), fördelningens form, extremvärden, linjäritet, lika varians, tillräckligt antal per grupp, multikollinearitet i regression. Beskriv vad som kontrollerats och hur. Bryts ett antagande: välj robust eller alternativ metod och säg det.

### 4. Genomför analysen

- **Med kodexekvering (nivå 3):** använd Python (pandas, scipy.stats, statsmodels) eller R. Visa koden, kör den, och redovisa utdata. Ange programversion om det spelar roll. Avrunda rimligt (inte fler decimaler än precisionen bär).
- **Utan kodexekvering (nivå 2):** resonera utifrån tabeller och resultat i underlaget. Skriv en analysplan och färdig kod som användaren kan köra. Märk tydligt: "Ej beräknat – kör koden för att få resultat."

### 5. Hantera multipla jämförelser

Många test (t.ex. 290 kommuner, 40 nyckeltal, många undergrupper) ger falska fynd. Bestäm huvudfrågan i förväg, redovisa antal genomförda test och justera vid behov (Bonferroni/Holm för få viktiga test, Benjamini–Hochberg för många). Märk utforskande fynd som hypotesgenererande.

### 6. Tolka och kommunicera

- Skriv vad resultatet betyder i verksamhetens termer: "Andelen var 6 procentenheter högre (95 % KI 2–10)".
- Skilj **statistisk** säkerhet från **praktisk** betydelse.
- Skilj samband från orsak och skriv vilka förklaringar som inte har kunnat uteslutas.
- Undvik "bevisar", "visar att X orsakar Y", "ingen skillnad" (skriv "ingen säkerställd skillnad; KI rymmer både …").
- Mallar för formuleringar: `templates/resultatredovisning.md`.

### 7. Välj visualisering

Linjediagram för tid, staplar för jämförelser av antal/andelar (axeln börjar på noll), spridningsdiagram för samband, lådagram eller punktdiagram för fördelningar, trattdiagram för kommuner av olika storlek. Visa osäkerhet med felstaplar eller band. Undvik tårtdiagram med många delar och dubbla y-axlar. Detaljer: `statistikvisualisering`.

## Särskilt för kommunal och regional data

- **Totalundersökning:** när alla kommuner eller alla elever ingår finns inget urvalsfel. Skillnader i data är då faktiska skillnader för den perioden. Statistisk inferens (KI, p-värden) är meningsfull bara om man ser utfallet som resultatet av en process med slumpvariation – t.ex. om frågan gäller den underliggande risken, framtida år eller om en skillnad är större än vad slumpen brukar ge. Säg vilket perspektiv som används.
- **Små tal:** en kommun med 40 födda per år kan få stora svängningar i andelar av slumpen. Redovisa antal, använd flerårsmedel, KI för kvoter och trattdiagram. Tolka inte enstaka år.
- **Kvoter och åldersstandardisering:** jämför frekvenser per invånare, inte bara antal, och säg uttryckligen hur befolkningen (nämnaren) har förändrats, eftersom det kan förklara en del av utvecklingen. Om åldersstrukturen skiljer (t.ex. vård- och omsorgsbehov), använd åldersstandardiserade tal eller åldersspecifika tal och peka ut vilken enhet vars råa tal påverkas mest av åldersstrukturen.
- **Tidsseriebrott:** ändrat räknesätt, definition eller verksamhetssystem gör åren före och efter ojämförbara. Säg det före all tolkning av förändringen, och ta med förbehållet i den formulering som går till nämnden.
Detaljer: `references/svensk-kontext.md`.

## Leverans

1. **Svar på frågan** i två–fyra meningar med storlek och osäkerhet – även när beräkningen inte har kunnat köras (se grundregel 6).
2. **Data och metod:** källa, period, population, urval eller totalundersökning, metod och varför.
3. **Resultat:** tabell och/eller diagram; kod och utdata om beräkningar gjorts.
4. **Antaganden och känslighet:** vad som kontrollerats och vad som påverkar slutsatsen.
5. **Tolkning och förbehåll:** samband/orsak, små tal, jämförbarhet, multipla test.
6. **Granskningsbehov.**

## Kvalitetskontroll före leverans

Gå igenom `references/kvalitetskriterier.md`. Minst:
- Varje siffra kommer från underlaget eller från redovisad kod som har körts.
- Effektstorlek och osäkerhet är redovisade, inte bara p-värden.
- Inga orsakspåståenden utan stöd i design.
- Små tal och totalundersökningsperspektivet är hanterade.
- Antalet test är redovisat.

## Mänsklig granskning

Ange alltid att: (1) en person med statistisk kompetens ska granska metodval, kod och tolkning innan resultat används som beslutsunderlag, (2) verksamhetskunniga ska pröva om resultaten är rimliga och om viktiga förklaringsfaktorer saknas, (3) tabeller med små tal ska röjandekontrolleras före publicering, (4) formuleringar i nämndtext ska kontrolleras så att osäkerhet och förbehåll inte har försvunnit.

## Referensfiler

- `references/metodik.md` – metoder, formler, antaganden, regressionstolkning, p-värden, multipla test, kodexempel i Python och R. Läs vid steg 2–5.
- `references/svensk-kontext.md` – totalundersökningar, små tal, kvoter, åldersstandardisering, svenska datakällor. Läs vid kommun- och regiondata.
- `references/kvalitetskriterier.md` – checklista före leverans.
- `references/begransningar.md` – vad AI-stöd kan och inte kan i statistisk analys, kända felrisker.
- `templates/analysplan.md` – mall för analysplan.
- `templates/resultatredovisning.md` – formuleringar för resultat i klarspråk.
- `references/kallor.md` – metodkällor som skillen bygger på.
- `references/skillverket-principer.md` – gemensamma principer. Gäller alltid.
- `examples/exempel.md` – exempel: fallolyckor bland äldre i fem kommuner.
