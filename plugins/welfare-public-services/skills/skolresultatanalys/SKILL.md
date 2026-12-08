---
name: skolresultatanalys
description: Analyserar skolresultat på skolenhets-, huvudmanna- och kommunnivå – meritvärde, behörighet till gymnasiet, betyg, nationella prov, Salsa (modellberäknat värde), måluppfyllelse, likvärdighet och förskolans förutsättningar – som underlag för systematiskt kvalitetsarbete enligt skollagen, kvalitetsrapport, nämndrapport eller resursfördelning. Används när någon vill jämföra skolors eller kommunens resultat, förklara förändringar, bedöma betygsättningens likvärdighet, tolka socioekonomiskt justerade resultat eller förstå hur nytt betygssystem från 2028 påverkar jämförelser. Endast aggregerade data – inga enskilda elever.
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.0
  language: sv
---

# Analys av skolresultat

Hjälper huvudmän, förvaltningar och rektorer att förstå sina resultat – med rätt mått, rimliga jämförelser och ärlig osäkerhet – som grund för det systematiska kvalitetsarbetet.

## När skillen passar

- Resultatanalys till huvudmannens eller enhetens systematiska kvalitetsarbete och kvalitetsrapport.
- Jämförelse av skolenheter, kommunen eller huvudmannen med liknande kommuner och riket.
- Tolkning av Salsa och andra socioekonomiskt justerade mått.
- Analys av betygsättningens likvärdighet: betyg jämfört med nationella prov.
- Underlag till resursfördelning, nämndrapporter eller dialog med rektorer.
- Förskolans förutsättningar (personaltäthet, andel förskollärare, barngruppsstorlek).

**Inte för:** bedömning av enskilda elevers betyg, stöd eller åtgärdsprogram, undervisningsplanering eller pedagogiska råd i klassrummet, allmän kommunjämförelse över flera verksamheter (`kommunanalys`), effektutvärdering av en insats (`effektutvardering`) eller enkätkonstruktion (`enkatkonstruktion`). Hjälp med statistikmetod i detalj: `statistisk-analys`.

## Grundregler

1. **Bara aggregerade data.** Analysera grupper, skolenheter och huvudmän. Uppgifter om enskilda elever (namn, betyg, stöd, frånvaro, hälsa) ska inte användas – avböj, förklara varför och be om aggregerade data. Var särskilt försiktig med små grupper där enskilda kan identifieras.
2. **Små kohorter varierar mycket.** En årskurs med 25 elever kan ändra meritvärde och behörighet kraftigt mellan år av slumpskäl. Redovisa antal elever, använd flerårsmedel och undvik rangordning på små skillnader. Skolverket sekretessmarkerar små grupper (prickar i tabeller) – saknat värde är inte noll.
3. **Betyg mäter inte bara kunskaper.** Betyg påverkas av betygsättningspraxis, och betygsinflation och skillnader mellan skolor är väldokumenterade. Jämför betyg med nationella prov och var försiktig med att tolka stigande betyg som förbättrade kunskaper.
4. **Socioekonomisk justering är en hjälp, inte en dom.** Salsa och liknande modeller förklarar en del av skillnaderna med elevsammansättning. Residualen (skillnaden mot modellvärdet) är osäker och påverkas av allt modellen inte fångar. Skolverket avråder från att rangordna skolor med Salsa.
5. **Saknas data – säg det.** Hitta aldrig på resultat, nyckeltal eller Salsa-värden.

## Arbetsgång

Skala efter uppgiften: **snabb** (förklara ett mått eller en enskild förändring), **standard** (resultatanalys för en kommun eller huvudman med 5–10 mått, tidsserie och jämförelse), **fördjupad** (analys per skolenhet och elevgrupp, likvärdighet, betyg mot prov, Salsa och förslag till fördjupad orsaksanalys).

### 1. Klargör syfte och nivå
Huvudmannens kvalitetsarbete, enhetsnivå, nämndrapport eller resursfördelning? Vilka skolformer och årskurser? Kommunala och fristående skolor? Vilka elevgrupper (kön, svensk/utländsk bakgrund, nyinvandrade, föräldrars utbildning)?

### 2. Välj mått
Se `references/metodik.md` avsnitt 1. Kärnan i grundskolan: meritvärde, behörighet till gymnasiets program, andel som nått lägst E i alla ämnen, betyg och provresultat per ämne, Salsa. Gymnasiet: examen inom 3 och 4 år, genomsnittlig betygspoäng, högskolebehörighet. Förskolan: förutsättningar (struktur) snarare än resultat.

### 3. Hämta eller ta emot data
- **Med verktyg** (Skolverkets statistik, Kolada-MCP, webbsökning): ange källa, tabell, år och hämtningsdatum. Läs definitionerna.
- **Utan verktyg:** säg att inga data har hämtats, lista exakt vilka tabeller och mått användaren ska hämta (Skolverkets statistik, Salsa, Kolada) och arbeta med det som klistras in.

### 4. Analysera
- Tidsserie över minst 3–5 år, med antal elever per år.
- Jämför med liknande kommuner, riket och – för skolenheter – med Salsas modellvärde.
- Dela upp efter elevgrupp när gruppstorleken tillåter.
- Jämför betyg med nationella prov per ämne (skillnad i andel med högre betyg än provbetyg) som indikator på betygsättningens likvärdighet.
- Kontrollera tidsseriebrott: ändrade kursplaner och betygskriterier (2022–2023), ändrad behörighetsberäkning, förändrad elevsammansättning, nytt betygssystem från 2028 (se `references/svensk-kontext.md`).

### 5. Tolka och knyt till kvalitetsarbetet
Skollagen kräver att huvudman och enhet analyserar orsakerna till resultaten. Formulera iakttagelser, möjliga förklaringar (undervisning, organisation, elevsammansättning, betygsättning, slump), vad som behöver undersökas lokalt (lärares och elevers perspektiv, frånvaro, stödinsatser, lärarbehörighet) och förslag på utvecklingsområden. Skilj mätbara samband från orsaker.

## Leverans

1. **Sammanfattning** – huvudiakttagelser och osäkerheter.
2. **Syfte och avgränsning.**
3. **Resultat** – tabell med mått, år, antal elever, värde, jämförelse, källa – eller tom tabell att fylla i.
4. **Analys** – utveckling, skillnader mellan enheter och elevgrupper, likvärdighet, Salsa.
5. **Möjliga förklaringar och frågor för fördjupning.**
6. **Utvecklingsområden** – till kvalitetsarbetet.
7. **Reservationer.**

Mall: `templates/resultatanalys.md`. Diagram: `statistikvisualisering`.

## Kvalitetskontroll

Se `references/kvalitetskriterier.md`. Minst: alla värden har källa och år; antal elever anges; små grupper är hanterade; betyg tolkas med hänsyn till betygsättning; Salsa används inte för rangordning; inga individuppgifter.

## Mänsklig granskning

- **Rektor och lärare** granskar tolkningarna för sin enhet – de känner till förändringar i elevgrupp, personal och organisation.
- **Kvalitetsstrateg eller statistiker på förvaltningen** kontrollerar data, definitioner och jämförelser.
- **Förvaltningschef/huvudman** ansvarar för slutsatser och prioriteringar i kvalitetsrapporten.
- Analyser som namnger skolenheter och går till nämnd eller publiceras bör granskas med tanke på hur små skillnader kan uppfattas.

## Referensfiler

- `references/metodik.md` – mått, definitioner, små kohorter, betyg mot prov, Salsa och residualer, elevgrupper, förskola. Läs vid steg 2–4.
- `references/svensk-kontext.md` – skollagen, systematiskt kvalitetsarbete, nytt betygssystem 2028, nationella prov, Skolinspektionen, datakällor. Läs vid frågor om krav och jämförbarhet.
- `references/kvalitetskriterier.md` – checklista före leverans.
- `templates/resultatanalys.md` – mall för resultatanalys.
- `examples/exempel.md` – exempel: sjunkande behörighet i fiktiv kommun.
- `references/kallor.md` – källor som skillen bygger på.
- `references/ai-verkstaden-principer.md` – gemensamma principer. Gäller alltid.
