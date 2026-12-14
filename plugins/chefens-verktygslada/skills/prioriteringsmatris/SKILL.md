---
name: prioriteringsmatris
description: Stödjer transparent prioritering i offentlig verksamhet – val av metod (nytta/insats-matris, MoSCoW, Eisenhower, kriteriebaserad poängsättning och multikriterieanalys), formulering av kriterier och skalor, viktning med känslighetsanalys och redovisning av osäkerhet. Används när någon ska prioritera mellan projekt, utvecklingsidéer, åtgärder, satsningar eller krav, bygga en prioriteringsmatris eller bedömningsmodell, rangordna förslag inför budget eller verksamhetsplan, eller granska en befintlig prioritering. Varnar för falsk precision och räkneoperationer på ordinalskalor, och skiljer administrativ beredning från politiska avvägningar.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.2.0
  language: sv
---

# Prioritering och prioriteringsmatriser

Hjälper dig att prioritera mellan alternativ på ett sätt som är begripligt, granskningsbart och ärligt om osäkerheten – och som lämnar värderingarna till dem som ska göra dem.

## När skillen passar

- Prioritera mellan projekt, idéer, åtgärder, krav eller satsningar inför budget, verksamhetsplan eller portföljbeslut.
- Ta fram kriterier, skalor och vikter för en bedömningsmodell.
- Välja mellan enkla metoder (matris, MoSCoW) och mer formell multikriterieanalys (MCDA).
- Granska en befintlig prioritering eller poängmodell.

**Inte för:** monetär kostnads-nyttoanalys (`kostnadsnyttoanalys`), riskbedömning av sannolikhet och konsekvens (`riskanalys`), portföljstyrning som helhet (`portfoljstyrning`), anbudsutvärdering i upphandling, där LOU och förfrågningsunderlaget styr (`anbudsutvardering`), prioriteringar av enskilda patienter eller brukare, eller vårdens prioriteringar enligt hälso- och sjukvårdslagen – där gäller den etiska plattformen och professionens bedömning.

## Grundregler

1. **Värderingar är inte tekniska.** Val av kriterier och vikter uttrycker värderingar. I politiskt styrda organisationer fastställs viktiga avvägningar av förtroendevalda eller av den som har mandat. Skillen strukturerar och synliggör – den bestämmer inte vad som är viktigast. Föreslå vikter bara som uttalade exempel att diskutera.
2. **Ingen falsk precision.** En totalpoäng på 3,47 mot 3,41 är inte en skillnad. Redovisa rangordningar som grupper eller intervall när skillnaderna är små, och visa vad som händer när vikterna ändras.
3. **Respektera skalornas natur.** Ordinala skalor (låg/medel/hög, 1–5 utan definierade avstånd) säger bara något om ordning. Att multiplicera eller summera dem förutsätter att avstånden är lika – säg det, definiera skalstegen konkret, eller använd metoder som inte kräver det.
4. **Transparens.** Varje bedömning ska kunna följas: kriterium, skala, poäng, motivering, källa. Det stärker legitimiteten och gör det möjligt för andra att pröva prioriteringen (offentlighetsprincipen gäller underlaget).

## Arbetsgång

### 1. Klargör beslutet

Vad ska prioriteras, av vem, med vilket mandat och när? Finns bindande ramar (lagkrav, politiska mål, budgettak, avtal)? Lagstadgade skyldigheter ska inte konkurrera i poängmodellen – sortera ut dem först som "måste".

### 2. Välj metod efter situationen

| Situation | Metod |
|---|---|
| Snabb sortering av många idéer i en workshop | Nytta/insats-matris (2×2) |
| Krav eller leveranser inom ett givet projekt och tidsram | MoSCoW (måste, bör, kan, inte nu) |
| Egna eller enhetens uppgifter över tid | Eisenhower (viktigt/brådskande) |
| Tidigt skede, få och skissartade alternativ som ska förbättras och sållas | Pughmatris: jämförelse mot ett referensalternativ med bättre/lika/sämre, utan vikter (valfri variant) |
| Ett tiotal alternativ, flera mål, behov av spårbarhet | Kriteriebaserad poängsättning med viktning |
| Stora, omstridda beslut med många intressenter | Formell MCDA med swing-viktning, känslighetsanalys och dokumenterad process |
| Få alternativ, ett dominerande mål | Kanske ingen matris alls – en välskriven jämförelse räcker |

Detaljer och fallgropar per metod: `references/metodik.md`.

### 3. Formulera kriterier

Bra kriterier är kopplade till mål, begripliga, mätbara eller bedömbara, **oberoende** av varandra (annars dubbelräknas samma sak), och tillsammans tillräckliga. Typiska kriterier: nytta för invånare, bidrag till politiska mål, lagkrav, risk vid att avstå, kostnad, genomförbarhet, tid till effekt, jämlikhet och tillgänglighet, beroenden. Håll antalet lågt (ofta 4–7).

### 4. Definiera skalor

Beskriv varje skalsteg konkret ("3 = berör fler än 1 000 invånare per år") så att olika bedömare ger samma poäng. Ange om låg eller hög är bra. Kostnad och insats ska vända åt rätt håll i sammanvägningen.

### 5. Poängsätt med motivering

Låt flera personer bedöma oberoende och jämför sedan – stora skillnader visar oklara kriterier eller olika information. Skriv kort motivering och källa per poäng. Markera osäkra bedömningar.

### 6. Vikta – och testa vikterna

- Vikter ska spegla hur mycket det betyder att gå från sämsta till bästa nivån på kriteriet, givet alternativen (swing-viktning), inte hur viktigt kriteriet låter i allmänhet.
- Gör alltid **känslighetsanalys**: ändras rangordningen om en vikt ändras med t.ex. ±50 %? Om vikterna är lika? Om den mest osäkra poängen ändras ett steg? Redovisa vilka alternativ som är robusta i topp, robusta i botten och känsliga.
- Har du inget beräkningsverktyg: räkna öppet i tabell så att användaren kan kontrollera, och begränsa känslighetsanalysen till några tydliga scenarier.

### 7. Redovisa

Presentera resultatet som underlag, inte beslut: grupperad rangordning (t.ex. tydlig topp, mittfält, låg prioritet), vad som driver resultatet, känslighet, osäkerheter, och vilka värderingsfrågor som återstår för beslutsfattaren.

## Leverans

Använd `templates/bedomningsmatris.md`. En standardleverans innehåller: beslutsfråga och ramar, metodval med motivering, kriterier och skaldefinitioner, poängtabell med motiveringar, vikter (märkta som förslag eller fastställda), resultat i grupper, känslighetsanalys, osäkerheter och öppna värderingsfrågor.

## Kvalitetskontroll

Se `references/kvalitetskriterier.md`. Minst: skalstegen är definierade; ordinalskalor används inte som intervallskalor utan förbehåll; känslighetsanalys finns; små skillnader presenteras inte som rangordning; lagkrav ligger utanför poängsättningen; värderingsfrågor är lämnade till beslutsfattaren.

## Mänsklig granskning

Ange att: (1) kriterier och vikter ska fastställas av den som har mandat – i politiskt styrda frågor de förtroendevalda, (2) poängsättningen bör göras eller granskas av flera personer med kunskap om alternativen, (3) controller eller ekonom granskar kostnadsuppgifter, (4) resultatet ska presenteras med sina osäkerheter i beslutsunderlaget.

## Referensfiler

- `references/metodik.md` – metoderna, MCDA-stegen, swing-viktning, känslighetsanalys, skalor.
- `references/begransningar.md` – fallgropar: falsk precision, ordinalskalor, förankring, strategiskt beteende.
- `references/svensk-kontext.md` – politisk och administrativ prioritering, offentlighet, likabehandling, vårdens prioriteringsplattform som kontext.
- `references/kvalitetskriterier.md` – checklista före leverans.
- `templates/bedomningsmatris.md` – mall.
- `examples/exempel.md` – exempel: prioritering av digitaliseringsinitiativ.
- `references/kallor.md` och `references/skillverket-principer.md`.
