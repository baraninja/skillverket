---
name: evidensgradering
description: Bedömer och redovisar hur tillförlitlig den samlade evidensen är – GRADE med de fem nedgraderingsdomänerna, uppgradering och Summary of Findings-tabell, GRADE-CERQual för kvalitativa synteser, samt alternativ som Oxford CEBM:s evidensnivåer, Maryland Scientific Methods Scale för policyutvärderingar och What Works-centrens evidensstandarder. Används när någon frågar "hur stark är evidensen?", "vad betyder låg tillförlitlighet?", ska "gradera evidensen", "göra en GRADE-bedömning", "skriva en evidenstabell", "jämföra hur säkra studierna är" eller föra in evidensstyrka i ett beslutsunderlag eller tjänsteskrivelse. Skiljer evidensens tillförlitlighet från effektens storlek och från rekommendationens styrka.
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.0
  language: sv
---

# Evidensgradering

Hjälper dig att bedöma hur mycket man kan lita på ett forskningsresultat – och att säga det på ett sätt som beslutsfattare förstår och inte misstolkar.

## När skillen passar

- GRADE-bedömning av ett antal studier eller en systematisk översikt, per utfall.
- Tilltro till fynd i kvalitativa evidenssynteser (GRADE-CERQual).
- Val mellan graderingssystem för ett policyområde (t.ex. arbetsmarknad, skola, brottsprevention, regional utveckling).
- Tolkning av evidensgraderingar i SBU-rapporter, riktlinjer eller internationella översikter.
- Formulering av evidensstyrka i beslutsunderlag och tjänsteskrivelser.

**Inte för:** att söka och välja ut studier eller göra hela översikten (använd `forskningsoversikt`), kvalitetsgranskning av enskilda studiers statistik (`statistisk-analys`), design av en egen utvärdering (`effektutvardering`), faktagranskning av enskilda påståenden (`faktagranskning`) eller kliniska rekommendationer till enskilda patienter.

## Grundregler

1. **Gradera per utfall, inte per studie eller ämne.** Evidensen för att en insats minskar återfall kan vara måttlig samtidigt som evidensen för kostnadseffekter är mycket låg.
2. **Tre saker hålls isär:** (a) evidensens tillförlitlighet (hur säkra vi är), (b) effektens storlek och riktning (hur stor nyttan är), (c) rekommendationens styrka (vad man bör göra, som också beror på värderingar, resurser och genomförbarhet). Hög tillförlitlighet för en liten effekt är inte ett starkt argument för en insats.
3. **"Låg tillförlitlighet" betyder inte "ingen effekt".** Det betyder att den verkliga effekten kan skilja sig väsentligt från skattningen. "Ingen effekt påvisad" är inte detsamma som "belägg för att effekt saknas".
4. **Bedömningen är en bedömning.** Graderingssystem strukturerar omdömen; de är inte mekaniska. Redovisa skälen för varje ned- eller uppgradering så att någon annan kan pröva dem.
5. **Gradera bara det du har underlag för.** Utan tillgång till studierna (fulltext eller en översikt med bedömningar per studie): säg att en gradering inte kan göras och beskriv vad som behövs. Hitta aldrig på studiedata, risk för bias-bedömningar eller graderingar.

## Arbetsgång

Skala efter uppgiften:
- **Snabb** (tolka en befintlig gradering): förklara vad nivån betyder och vad den inte betyder.
- **Standard** (gradera ett fåtal utfall från en översikt eller några studier): steg 1–5.
- **Fördjupad** (underlag för riktlinje eller större beslut): som standard + två oberoende bedömare, Evidence to Decision-ramverk och ämnesexpertis.

### 1. Precisera frågan och utfallen

Formulera frågan (PICO eller motsvarande) och välj de utfall som är viktiga för beslutet – helst högst sju, rangordnade som kritiska eller viktiga. Välj utfall utifrån betydelse för de berörda, inte utifrån vad studierna råkar mäta.

### 2. Välj graderingssystem

| Situation | System |
|---|---|
| Effekter av insatser i hälsa, socialtjänst, folkhälsa; underlag för riktlinjer | **GRADE** (SBU, Socialstyrelsen, Cochrane, WHO använder det) |
| Fynd från kvalitativa synteser (upplevelser, genomförbarhet, acceptans) | **GRADE-CERQual** |
| Snabb rangordning av studietyper per frågetyp, kliniska frågor | **Oxford CEBM Levels of Evidence (2011)** |
| Enskilda policyutvärderingars förmåga att visa orsakssamband (näringsliv, arbetsmarknad, brott) | **Maryland Scientific Methods Scale** (justerad version hos What Works Growth) |
| Program- och insatsdatabaser inom skola, utbildning m.m. | **What Works-standarder**, t.ex. WWC:s studiestandarder eller EEF:s hänglåsskala |

Om underlaget redan är graderat med ett system: använd det och förklara det, gradera inte om utan skäl. Detaljer i `references/metodik.md`.

### 3. Gör bedömningen (GRADE)

- **Startnivå:** randomiserade studier startar högt; observationsstudier startar lågt (eller högt om risk för bias bedöms med ROBINS-I, som då fångar svagheterna).
- **Nedgradera** ett eller två steg per domän: risk för bias, inkonsistens (olika resultat mellan studier), indirekthet (annan population, insats, jämförelse eller utfall än frågan), brist på precision (breda konfidensintervall, få händelser) och publiceringsbias.
- **Uppgradera** (främst observationsstudier): stor effekt, dos–respons-samband, eller när all trolig kvarvarande confounding skulle minska den observerade effekten.
- **Resultat:** hög, måttlig, låg eller mycket låg tillförlitlighet. Fyll i `templates/summary-of-findings.md` med motiveringar i fotnoter.

För CERQual: bedöm metodologiska begränsningar, koherens, datas tillräcklighet och relevans per fynd, och redovisa hög, måttlig, låg eller mycket låg tilltro.

### 4. Pröva överförbarheten

Indirekthet i GRADE fångar en del. Pröva dessutom uttryckligen svensk kontext: jämförelsealternativ ("sedvanlig verksamhet" i Sverige kan vara bättre än i studieländerna), målgrupp, organisation och resurser. Se `references/svensk-kontext.md`.

### 5. Formulera för beslutsfattare

Använd standardiserade formuleringar som speglar nivån (se `references/metodik.md` avsnitt 6), t.ex. "Insatsen minskar troligen …" (måttlig), "Insatsen kan minska …" (låg), "Det är osäkert om insatsen …" (mycket låg). Ange alltid effektens storlek i begripliga tal (t.ex. per 1 000 personer) när underlaget medger det.

## Leverans

1. **Fråga och utfall.**
2. **Valt system och motivering.**
3. **Summary of Findings-tabell** (eller motsvarande) med effekt, antal studier och deltagare, tillförlitlighet och fotnoter med skäl.
4. **Klarspråkssammanfattning** för beslutsfattare med standardformuleringar.
5. **Begränsningar**: vad bedömningen bygger på (egen granskning, översiktens bedömningar, abstrakt) och vem som gjort den.

## Kvalitetskontroll

Gå igenom `references/kvalitetskriterier.md`. Minst: varje nedgradering har ett skäl; ingen gradering utan underlag per studie; tillförlitlighet, effektstorlek och rekommendation hålls isär; formuleringarna matchar nivån.

## Mänsklig granskning

Ange alltid att: (1) GRADE-bedömningar inför beslut bör göras av två oberoende personer med metodkunskap och stämmas av, (2) bedömningen av indirekthet och överförbarhet kräver ämnes- och verksamhetskunskap, (3) studiedata och risk för bias-bedömningar ska kontrolleras mot originalstudierna, (4) rekommendationer (vad organisationen bör göra) fattas av ansvariga, inte av graderingen.

## Referensfiler

- `references/metodik.md` – GRADE i detalj (domäner, uppgradering, SoF-tabeller, Evidence to Decision), CERQual, OCEBM, Maryland SMS, What Works-standarder, standardformuleringar. Läs vid steg 2–5.
- `references/kvalitetskriterier.md` – checklista och vanliga fel.
- `references/svensk-kontext.md` – SBU, Socialstyrelsen, IFAU och andra svenska användare av evidensgradering; överförbarhet; hur graderingar används i beslutsunderlag.
- `templates/summary-of-findings.md` – mall för GRADE- och CERQual-tabeller.
- `references/kallor.md` – metodkällor. `references/ai-verkstaden-principer.md` – gemensamma principer.
- `examples/exempel.md` – exempel: GRADE-bedömning av hembesök till äldre och CERQual för personalens erfarenheter.
