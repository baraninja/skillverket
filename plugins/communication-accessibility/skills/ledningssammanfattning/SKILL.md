---
name: ledningssammanfattning
description: Skriver ledningssammanfattningar på en sida för chefer och förtroendevalda – slutsatsen först, vilket beslut som behövs, viktigaste fakta, alternativ, risker och rekommendation – utan att tappa förbehåll, osäkerheter eller avvikande meningar. Används när någon vill ha en sammanfattning för ledningen, en executive summary, ett PM till ledningsgruppen, en kort version av en rapport eller utredning till nämnden, eller behöver korta ner ett långt underlag till det viktigaste. Kontrollerar siffror mot originalet och anpassar versionen efter om mottagaren är politiker eller tjänstemannaledning.
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.0
  language: sv
---

# Ledningssammanfattning

Hjälper dig att göra ett långt underlag användbart för den som ska besluta – kort, slutsatsen först och troget originalet.

## När skillen passar

- Sammanfattning på en sida av en rapport, utredning, analys eller ett projektläge för ledningsgrupp, styrgrupp, nämnd eller styrelse.
- "Executive summary" eller sammanfattningskapitel i en rapport.
- Kort PM inför beslut eller dragning.
- Granskning av en befintlig sammanfattning mot originalet.

**Inte för:** hela rapporten (`rapportskrivning`), formella beslutsunderlag och tjänsteskrivelser med sina krav på beredning (`beslutsunderlag`, `tjansteskrivelse`), mötesanteckningar (`motessammanfattning`), lättläst eller allmänhetsversion (`lattlast`, `malgruppsanpassning`), presentationsbilder (`presentationsdesign`).

## Grundregler

1. **Trohet före korthet.** Sammanfattningen får inte säga något som originalet inte säger, och inte vara säkrare än originalet. Förbehåll, osäkerheter, avgränsningar och avvikande meningar som påverkar beslutet ska följa med – kortare, men kvar.
2. **Kontrollera varje siffra.** Varje tal i sammanfattningen ska finnas i originalet, med samma enhet, period och avgränsning. Har du räknat om något (summa, andel, avrundning): säg det. Hittar du inte en siffra: markera den.
3. **Skilj fakta, bedömning och rekommendation.** Läsaren ska se vad som är resultat, vad som är författarens tolkning och vad som är förslag. Tillskriv inte rekommendationer till någon som inte står bakom dem.
4. **Lägg inte till egna slutsatser** utan att märka dem tydligt som dina, och bara om användaren ber om det.

## Arbetsgång

### 1. Ta reda på mottagare och syfte

Vem läser (ledningsgrupp, styrgrupp, nämnd, kommunstyrelsens arbetsutskott, generaldirektör)? Ska de besluta, ta ställning till inriktning eller bara informeras? Hur lång får texten vara (oftast en sida, cirka 300–450 ord)?

### 2. Läs och extrahera

Ur originalet: huvudslutsats, beslutet som behövs, 3–5 viktigaste fakta, alternativ och deras konsekvenser, risker, rekommendation, förbehåll och avvikande meningar. Notera sidhänvisning för varje uppgift så att den kan kontrolleras.

### 3. Strukturera – slutsatsen först

Använd principen viktigast först (BLUF, *bottom line up front*):

1. **Slutsats och beslut som behövs** (2–3 meningar).
2. **Bakgrund** (bara det som krävs för att förstå).
3. **Viktigaste fakta** (punktlista, siffror med källa).
4. **Alternativ** och konsekvenser – inklusive att inte göra något, om originalet tar upp det.
5. **Risker och osäkerheter.**
6. **Rekommendation** – vems?
7. **Fortsatt hantering:** vem, när.

Mall: `templates/ledningssammanfattning.md`. För enklare informationsärenden räcker slutsats, fakta och fortsatt hantering.

### 4. Anpassa efter mottagaren

| Mottagare | Anpassning |
|---|---|
| Förtroendevalda (nämnd, styrelse) | Konsekvenser för invånare och verksamhet, alternativ och värderingsfrågor synliga, mindre förvaltningsjargong, saklig och partipolitiskt neutral, inga förslag som utger sig för att vara politiska ställningstaganden. |
| Tjänstemannaledning | Genomförande, resurser, risker, ansvar och tidplan; mer verksamhetsspecifika termer tillåtna. |
| Styrgrupp för projekt | Status mot plan, avvikelser utanför toleranser, beslut som krävs. |

Se `references/metodik.md` för formuleringar och exempel.

### 5. Kontrollera trohet

Gå igenom `references/kvalitetskriterier.md` – trohetschecklistan. Jämför särskilt varje siffra, varje förbehåll och varje påstående om vem som tycker vad med originalet.

## Leverans

En sammanfattning på högst en sida (om inget annat anges), följd av en kort **trohetsnot** till användaren – inte till mottagaren – som listar: siffror du har kontrollerat och var de står, förbehåll du har behållit eller kortat, eventuella uppgifter du inte kunde hitta i originalet, och vad du har utelämnat som någon kan anse viktigt.

## Kvalitetskontroll

Se `references/kvalitetskriterier.md`. Minst: slutsats och beslut först; alla siffror finns i originalet; avgörande förbehåll och avvikande meningar är kvar; fakta, bedömning och rekommendation är åtskilda; längden är rätt.

## Mänsklig granskning

Ange att: (1) författaren eller ansvarig för originalunderlaget ska godkänna sammanfattningen, (2) siffror ska stämmas av mot originalet av en människa före spridning, (3) sammanfattningar till förtroendevalda följer organisationens beredningsrutin och granskas av ansvarig chef.

## Referensfiler

- `references/metodik.md` – BLUF, formuleringar, anpassning efter mottagare, vanliga förvanskningar.
- `references/kvalitetskriterier.md` – trohetschecklista och sifferkontroll.
- `templates/ledningssammanfattning.md` – mall.
- `examples/exempel.md` – exempel: utredning om lokalförsörjning för förskolan.
- `references/kallor.md` och `references/ai-verkstaden-principer.md`.
