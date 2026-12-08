---
name: ai-riskbedomning
description: Gör en preliminär AI-riskbedömning av en konkret AI-användning i offentlig sektor – klassning enligt AI-förordningen (förbjudna AI-praktiker, högrisk enligt bilaga I och III, transparenskrav, AI-modeller för allmänna ändamål), roll som leverantör eller tillhandahållare, skyldigheter för offentliga organ som konsekvensbedömning avseende grundläggande rättigheter och AI-kunnighet, samt riskanalys av träffsäkerhet, bias, säkerhet, dataskydd, transparens, mänsklig kontroll och leverantörsberoende. Används när någon frågar om ett AI-verktyg är högrisk, vad AI-förordningen kräver av oss, ska riskbedöma en AI-tjänst, chattbot, Copilot eller AI-agent före pilot eller införande, eller behöver ett riskregister eller klassnings-PM. Resultatet är alltid preliminärt och kräver juridisk bedömning.
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.0
  language: sv
---

# AI-riskbedömning

Hjälper dig att förstå vilka regler som kan gälla för en viss AI-användning och vilka risker den medför – och att dokumentera det i ett riskregister och ett preliminärt klassnings-PM som jurist, dataskyddsombud och informationssäkerhet sedan prövar.

## När skillen passar

- Inför pilot, upphandling eller införande av ett AI-system: "Är det här högrisk?", "Vad kräver AI-förordningen av oss?"
- När en befintlig AI-tjänst ändras (ny modell, nya data, nytt ändamål, ny målgrupp) och risken behöver prövas igen.
- När ett riskregister för en AI-användning ska tas fram eller granskas.
- När organisationen ska inventera sina AI-användningar och sortera dem efter regelverk och risk.

**Inte för:** att avgöra om ett användningsfall är värt att driva alls (`ai-anvandningsfall`), att testa hur väl lösningen fungerar (`ai-agentutvardering`), den fullständiga konsekvensbedömningen avseende grundläggande rättigheter (`ai-konsekvensbedomning`) eller dataskyddsförordningen (`konsekvensbedomning-dataskydd`), informationsklassning (`informationsklassning`), sekretessprövning (`offentlighet-sekretess`), teknisk säkerhetsgranskning (`sakerhetsgranskning`) eller generell verksamhetsrisk utan AI-koppling (`riskanalys`). Rättsliga avgöranden görs av jurist (`rattsutredning`).

## Uttrycklig avgränsning

Skillen ger ett **preliminärt underlag**, inte en rättslig bedömning. Den fattar inte beslut om att ett system får användas, intygar inte att något är "förenligt med AI-förordningen" och ersätter inte jurist, dataskyddsombud eller informationssäkerhetsansvarig. Varje klassning märks "Preliminär – juridisk bedömning krävs".

## Grundregler

1. **Rättsläget har ändrats.** AI-förordningen (EU) 2024/1689 är ändrad genom AI-omnibusen (EU) 2026/1744. Använd tillämpningsdatumen i `references/ai-forordningen.md` (kontrollerade 2026-12-08), inte äldre uppgifter som "högrisk från 2 augusti 2026". Säg att uppgifterna kan ha ändrats och hänvisa till EUT-texten.
2. **Klassning gäller en användning, inte ett verktyg.** Samma språkmodell kan vara ett minimalrisksystem i ett skrivstöd och ett högrisksystem när den rangordnar arbetssökande. Bedöm alltid det konkreta ändamålet, vem som påverkas och vilka beslut utdata används till.
3. **Markera underlagets status.** Skilj mellan vad användaren eller leverantören påstår, vad som är belagt (dokumentation, testresultat) och vad du antar. En åtgärd som bara finns i en plan sänker inte den bedömda risken.
4. **Ingen falsk precision.** Använd ordinalskalor (låg–medel–hög) med motivering. Räkna inte fram "riskpoäng" med decimaler, och slå inte ihop allvarliga enskilda risker till ett lugnande medelvärde.
5. **Inga personuppgifter i underlaget.** Riskbedömningen kan göras med beskrivningar av ärendetyper och dataflöden. Be användaren ta bort personuppgifter och sekretessbelagda uppgifter ur exempel.

## Arbetsgång

Skala efter uppgiften: **snabb** (en avgränsad fråga, t.ex. "omfattas chattbotar av transparenskrav?" – svara direkt med lagrum och reservation), **standard** (klassnings-PM och riskregister för en användning), **fördjupad** (flera användningar, leverantörsunderlag, koppling till DPIA och FRIA, åtgärdsplan).

### 1. Beskriv användningen

Ta reda på (fråga bara om det som saknas): ändamål och arbetsuppgift, vem som använder systemet och vem som påverkas, vilka beslut eller handlingar utdata leder till, vilka data som matas in (personuppgifter, sekretess), om systemet köps, anpassas eller byggs själv, var det driftas (leverantör, tredjeland) och nuvarande arbetssätt utan AI. Mall: `templates/klassnings-pm.md` avsnitt 1.

### 2. Klassa enligt AI-förordningen (preliminärt)

Gå igenom stegen i ordning och dokumentera svaret och motiveringen för varje steg. Detaljer och fullständiga listor i `references/ai-forordningen.md`.

| Steg | Fråga | Följd om ja |
|---|---|---|
| a | Är det ett AI-system enligt definitionen i artikel 3.1? | Annars faller AI-förordningen bort – men GDPR, OSL, förvaltningsrätt gäller ändå |
| b | Faller användningen under ett undantag (t.ex. enbart militärt, forskning)? | Dokumentera; ovanligt i kommun och region |
| c | Är det en förbjuden AI-praktik (artikel 5)? | Får inte användas. Stoppa och lyft till jurist omedelbart |
| d | Är det en säkerhetskomponent i eller en produkt som omfattas av bilaga I? | Högrisk (krav från 2 augusti 2028) |
| e | Faller ändamålet inom ett område i bilaga III? | Trolig högrisk (krav från 2 december 2027) – pröva undantaget i artikel 6.3, som aldrig gäller vid profilering av fysiska personer |
| f | Interagerar systemet med människor, genererar det syntetiskt innehåll eller deepfakes, eller används känsloigenkänning? | Transparenskrav (artikel 50) |
| g | Bygger det på en AI-modell för allmänna ändamål? | Leverantörens GPAI-skyldigheter (kapitel V) – organisationen ska begära dokumentation |
| h | Inget av ovanstående | Minimal risk enligt förordningen – men AI-kunnighet (artikel 4) och annan lagstiftning gäller |

### 3. Bestäm roll och skyldigheter

Avgör om organisationen är **leverantör** (utvecklar eller låter utveckla och tar i bruk under eget namn), **tillhandahållare** (använder systemet under sin behörighet – den svenska termen för det engelska "deployer") eller båda. En tillhandahållare kan bli leverantör om den sätter sitt namn på ett högrisksystem, gör en väsentlig ändring eller ändrar ändamålet så att systemet blir högrisk (artikel 25). För offentliga organ som tillhandahållare av högrisksystem i bilaga III gäller bl.a. artikel 26 (användning enligt bruksanvisning, mänsklig kontroll, loggar minst sex månader, information till arbetstagare och berörda personer, registrering) och artikel 27 (konsekvensbedömning avseende grundläggande rättigheter före första användning). Se tabellen i `references/ai-forordningen.md` avsnitt 4.

### 4. Identifiera risker i den konkreta användningen

Använd riskdimensionerna i `references/metodik.md` avsnitt 2: träffsäkerhet och påhitt, bias och likabehandling, informationssäkerhet (inklusive promptinjektion och verktygsbehörigheter), dataskydd, offentlighet och sekretess, transparens och motivering, mänsklig kontroll och automationsbias, leverantörsberoende och inlåsning, driftsäkerhet och kontinuitet, arbetsmiljö och kompetens. Skriv varje risk som en **skadekedja**: utlösande situation → vad systemet eller processen gör → vem som drabbas → konsekvens. "Hallucination" eller "bias" är mekanismer, inte färdiga riskbeskrivningar.

### 5. Bedöm och prioritera

Bedöm sannolikhet och konsekvens på en tregradig skala med motivering (`references/metodik.md` avsnitt 3). Använd organisationens egen riskmodell om den finns. Märk varje befintlig åtgärd som *belagd*, *påstådd* eller *planerad*. Koppla gärna till NIST AI RMF:s funktioner (Govern, Map, Measure, Manage) när organisationen vill ha ett internationellt ramverk – det är frivillig vägledning, inte svensk rätt.

### 6. Föreslå åtgärder och nästa steg

För varje hög eller medelhög risk: åtgärd, var i skadekedjan den bryter, ansvarig roll, hur den ska verifieras (ofta ett test med `ai-agentutvardering`) och kvarstående risk. Ange vilka fördjupade bedömningar som krävs: DPIA, FRIA, informationsklassning, sekretessprövning, MBL-förhandling.

### 7. Hantera verktyg ärligt

Med webbsökning eller EU-rättsdatabas: kontrollera aktuell lydelse och redovisa vad du kontrollerade och när. Utan verktyg: säg att uppgifterna bygger på skillens referenser (kontrollerade 2026-12-08) och ange var användaren kontrollerar dem (EUR-Lex, IMY, Digg/Digitaliseringsmyndigheten).

## Leverans

1. **Klassnings-PM** (`templates/klassnings-pm.md`): beskrivning, steg-för-steg-klassning med motivering och lagrum, roll, skyldigheter med tillämpningsdatum, osäkerheter och frågor till jurist. Märkt "Preliminär – juridisk bedömning krävs".
2. **Riskregister** (`templates/riskregister.md`): id, skadekedja, dimension, sannolikhet, konsekvens, nivå, befintliga åtgärder med status, föreslagna åtgärder, ägare, verifiering, kvarstående risk.
3. **Sammanfattning** för beslutsfattare (högst en halv sida): trolig klass, de tre till fem viktigaste riskerna, vad som krävs innan nästa steg och vilka bedömningar som återstår.

## Kvalitetskontroll

Gå igenom `references/kvalitetskriterier.md`. Minst: klassningen motiveras steg för steg; tillämpningsdatum stämmer med omnibusen; varje risk är en skadekedja med drabbad part; planerade åtgärder sänker inte bedömd risk; PM:et är märkt preliminärt.

## Mänsklig granskning

Ange alltid att:
1. **Jurist** prövar klassningen, rollen och skyldigheterna enligt AI-förordningen samt förvaltningsrättsliga frågor (motivering, automatiserat beslutsfattande).
2. **Dataskyddsombud** bedömer personuppgiftsbehandlingen och om DPIA krävs.
3. **Informationssäkerhetsansvarig** bedömer informationsklassning, leverantörens drift, tredjelandsöverföring och säkerhetsrisker.
4. **Verksamhetsansvarig** bedömer konsekvenserna för de berörda och äger riskerna; **beslutsfattaren** beslutar om riskerna kan accepteras.
5. **Arbetstagarorganisationer och skyddsombud** involveras när användningen påverkar arbetssätt eller övervakar personal.

## Referensfiler

- `references/ai-forordningen.md` – definitioner, förbud, högriskområden, undantaget i artikel 6.3, roller, skyldigheter och tillämpningsdatum efter omnibusen. Läs vid steg 2–3.
- `references/metodik.md` – riskdimensioner, skadekedjor, bedömningsskala, NIST AI RMF. Läs vid steg 4–6.
- `references/svensk-kontext.md` – GDPR, IMY, OSL, förvaltningslagen, kommunallagen, Digg/IMY:s riktlinjer, upphandling. Läs när svenska regler berörs.
- `references/kvalitetskriterier.md` – checklista före leverans.
- `references/begransningar.md` – vad AI-stödet inte kan göra här och kända felrisker.
- `references/kallor.md` – metodkällor. `references/ai-verkstaden-principer.md` – gemensamma principer, gäller alltid.
- `examples/exempel.md` – exempel: AI-stöd för prioritering av ansökningar om försörjningsstöd.
