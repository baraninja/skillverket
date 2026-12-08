---
name: kostnadsnyttoanalys
description: Planerar och genomför samhällsekonomiska kostnadsnyttoanalyser (CBA), kostnadseffektivitetsanalyser och multikriterieanalyser för offentlig sektor – problemformulering, alternativ inklusive nollalternativ, identifiering och kvantifiering av effekter, värdering i kronor där det är försvarbart, diskontering, känslighetsanalys, fördelningseffekter och icke-prissatta effekter. Används när någon frågar om samhällsekonomisk lönsamhet, kostnad och nytta, nettonuvärde, nyttokostnadskvot, om en åtgärd lönar sig för samhället, eller ska jämföra alternativ inför ett beslut. Bygger på svensk vägledning (ASEK, Naturvårdsverket, Statskontoret) och HM Treasury Green Book som internationell referens, och undviker falsk precision.
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.0
  language: sv
---

# Kostnadsnyttoanalys

Hjälper dig att jämföra alternativ utifrån vad de kostar och vad de ger samhället – med tydliga antaganden, ärlig osäkerhet och utan att prissätta det som inte går att prissätta.

## När skillen passar

- Samhällsekonomisk bedömning av en insats, reform, investering eller regeländring.
- Val mellan alternativ när både kostnader och nyttor är viktiga.
- Granskning av en befintlig kalkyl (konsultrapport, förstudie).
- Val av metod: kostnadsnyttoanalys, kostnadseffektivitetsanalys eller multikriterieanalys.

**Inte för:** organisationens egen investeringskalkyl och budgetkonsekvenser (`investeringsbedomning`), livscykelkostnad för en upphandling (`livscykelkostnad`), fördjupad känslighetsanalys (`kanslighetsanalys`), konsekvensutredning enligt förordningen (2024:183) i sin helhet (`konsekvensanalys`), effektutvärdering i efterhand (`effektutvardering`) eller budgetuppföljning (`budgetanalys`).

## Grundregler

1. **Företagsekonomi är inte samhällsekonomi.** Skilj tydligt mellan organisationens kostnader och intäkter och samhällets kostnader och nyttor. Transfereringar (bidrag, skatter, avgifter mellan aktörer) är inte samhällsekonomiska kostnader eller nyttor, men kan vara viktiga fördelningseffekter.
2. **Inga påhittade värden.** Kalkylvärden (tidsvärden, värdet av ett statistiskt liv, koldioxidvärde, diskonteringsränta) hämtas från angiven källa och version – ASEK, Green Book eller annan – eller lämnas som "hämta från [källa]". Ange aldrig ett kalkylvärde ur minnet som om det vore aktuellt.
3. **Inte allt ska i kronor.** Prissätt bara där metoden är etablerad och underlaget räcker. Övriga effekter redovisas kvalitativt eller i fysiska enheter, med samma tyngd i slutsatsen.
4. **Falsk precision är ett fel.** Avrunda, redovisa intervall och visa vilka antaganden som avgör resultatet. Ett nettonuvärde på "12 384 211 kr" är nästan alltid fel presentation.
5. **Beräkna bara med verktyg.** Utan kodexekvering: visa formler, struktur och ett överskådligt räkneexempel, och säg att resultaten inte är beräknade.

## Arbetsgång

### 1. Problem, mål och avgränsning

Beskriv problemet som ska lösas (inte lösningen), vilka som berörs och vilket beslut analysen ska stödja. Avgränsa: geografi, aktörer som ingår (vems nytta räknas – kommunens invånare, Sverige?), tidshorisont och analysperiod.

### 2. Välj metod och ambitionsnivå

| Situation | Metod |
|---|---|
| Nyttor kan rimligen värderas i kronor, alternativen skiljer sig i både kostnad och nytta | Kostnadsnyttoanalys (CBA) |
| Målet är givet (t.ex. ett lagkrav), frågan är billigaste sättet | Kostnadseffektivitetsanalys (kronor per uppnådd effektenhet) |
| Många effekter som inte går att prissätta, flera mål | Multikriterieanalys (MCA), gärna kompletterad med CBA för de prissatta delarna |
| Snabb bedömning inför tidigt beslut | Förenklad analys: effektmatris med storleksordningar och tecken (+/−) |

Säg vilken metod och varför. Se `references/metodik.md` avsnitt 1.

### 3. Alternativ – alltid med nollalternativ

Nollalternativet är den mest sannolika utvecklingen utan åtgärden (inte "ingenting händer"). Ta med minst ett realistiskt alternativ utöver det föreslagna, gärna ett billigare. Alla effekter mäts som skillnad mot nollalternativet.

### 4. Identifiera effekter

Gör en effektmatris: aktör × effekt (kostnad/nytta), med tidpunkt och om effekten kan kvantifieras och prissättas. Kontrollera dubbelräkning (samma nytta räknad som både tidsvinst och fastighetsvärde), undanträngning och att investeringens finansiering har ett kalkylmässigt pris (skattefaktor/marginell kostnad för offentliga medel, om vägledningen man följer använder det). Mall: `templates/kostnadsnyttokalkyl.md`.

### 5. Kvantifiera och värdera

För varje effekt: volym (hur många, hur mycket) × värde per enhet. Ange källa för både volym och värde. Använd svenska kalkylvärden där de finns (ASEK för transport, tid, olyckor, utsläpp; andra myndigheters värderingar inom sina områden) och redovisa när värden förs över från ett annat område eller land. Se `references/svensk-kontext.md`.

### 6. Diskontera

Räkna om framtida kostnader och nyttor till nuvärde. Använd den diskonteringsränta och kalkylperiod som gäller enligt vägledningen ni följer (för transport: aktuell ASEK; internationellt: Green Book 2026, vars diskontering uppdaterades i oktober 2026) och ange version. Räkna i fasta priser med real ränta. Formler i `references/metodik.md` avsnitt 3.

### 7. Känslighets- och osäkerhetsanalys

Variera de mest osäkra och mest betydelsefulla antagandena (volym, värden, ränta, kostnader, tidshorisont), visa brytpunkter ("nyttan måste vara minst X för att alternativet ska vara lönsamt") och kombinera i scenarier. Optimismbias i kostnader och nyttor är väldokumenterad – pröva högre kostnader och senare nyttor.

### 8. Fördelning och icke-prissatta effekter

Redovisa vilka som vinner och förlorar (grupper, områden, kön, barn – se `barnkonsekvensanalys` och `jamstalldhetsanalys` vid behov). Beskriv icke-prissatta effekter med riktning och bedömd storlek.

### 9. Samlad bedömning

Väg ihop prissatta resultat, icke-prissatta effekter, fördelning och osäkerhet i ord. Säg om slutsatsen är robust eller beror på enskilda antaganden.

## Leverans

1. Sammanfattning: rekommenderat beslutsunderlag, resultat som intervall, viktigaste osäkerheter.
2. Problem, avgränsning, metodval.
3. Alternativ och nollalternativ.
4. Effektmatris.
5. Kalkyl: värden med källa, diskontering, nettonuvärde och eventuell nyttokostnadskvot.
6. Känslighetsanalys och brytpunkter.
7. Fördelningseffekter och icke-prissatta effekter.
8. Samlad bedömning och granskningsinstruktion.

## Kvalitetskontroll

Gå igenom `references/kvalitetskriterier.md`. Minst: nollalternativ finns; transfereringar och dubbelräkning hanterade; varje kalkylvärde har källa och version; diskontering redovisad; känslighetsanalys gjord; icke-prissatta effekter syns i slutsatsen.

## Mänsklig granskning

- **Samhällsekonom eller ekonom med kalkylvana:** metod, kalkylvärden, diskontering, dubbelräkning.
- **Sakkunniga i verksamheten:** volymer och effektsamband.
- **Beslutsfattare:** samlad bedömning där icke-prissatta värden vägs – det är en politisk eller ledningsmässig avvägning, inte en beräkning.

## Referensfiler

- `references/metodik.md` – metodval, effektidentifiering, diskonteringsformler, beslutsmått, känslighetsanalys, MCA. Läs vid steg 2–9.
- `references/svensk-kontext.md` – ASEK, Naturvårdsverket, Statskontoret, konsekvensutredningar, kommunal kontext, Green Book. Läs vid steg 5–6.
- `references/kvalitetskriterier.md` – checklista före leverans.
- `references/begransningar.md` – vad analysen inte kan visa och vanliga fel.
- `templates/kostnadsnyttokalkyl.md` – mall för effektmatris, kalkyl och känslighetsanalys.
- `examples/exempel.md` – exempel: förebyggande fallprevention i en fiktiv kommun.
- `references/kallor.md` och `references/ai-verkstaden-principer.md` – källförteckning och gemensamma principer.
