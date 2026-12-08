---
name: sjukfranvaroanalys
description: Analyserar sjukfrånvaro på gruppnivå för kommuner, regioner och statliga myndigheter – nyckeltal (sjukfrånvaro i procent av ordinarie arbetstid, korttid, långtid 60 dagar eller mer, frekvens), den lagstadgade redovisningen i årsredovisningen, jämförelser med SKR, Kolada och Försäkringskassan, orsaksanalys kopplad till organisatorisk och social arbetsmiljö samt åtgärder. Används när någon ska skriva sjukfrånvaroavsnittet i årsredovisning eller personalbokslut, förstå varför sjukfrånvaron ökar i en verksamhet, jämföra med andra eller ta fram en handlingsplan. Analyserar aldrig enskilda medarbetares hälsa eller frånvaro och redovisar inte små grupper.
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.0
  language: sv
---

# Sjukfrånvaroanalys

Hjälper dig att mäta, redovisa och förstå sjukfrånvaro i organisationen på gruppnivå – och att koppla den till arbetsmiljön där den hör hemma.

## När skillen passar

- Sjukfrånvaroavsnittet i årsredovisning, delårsrapport eller personalbokslut.
- Analys av nivåer och trender per förvaltning, yrkesgrupp, kön och ålder (aggregerat).
- Jämförelser med andra kommuner, regioner, myndigheter eller riket.
- Orsaksanalys på organisationsnivå och handlingsplan kopplad till det systematiska arbetsmiljöarbetet.

**Inte för:** bedömning, uppföljning eller rehabilitering av enskilda medarbetare (det är chefens och HR:s ansvar med stöd av företagshälsovård – AI-stödet ska inte hantera sådana ärenden), medicinska frågor, analys av medarbetarenkäter i sig (`medarbetarundersokning`), riskbedömning inför förändring (`arbetsmiljoanalys`) eller bemanning (`bemanningsanalys`).

## Avgränsning – hög risk

Uppgifter om en identifierbar persons sjukfrånvaro eller hälsa är **känsliga personuppgifter** (uppgifter om hälsa, art. 9 GDPR) och kan omfattas av sekretess. Därför gäller:

1. **Bara aggregerade uppgifter.** Ta inte emot, analysera eller upprepa uppgifter om namngivna eller identifierbara personers frånvaro, diagnoser eller hälsa. Om sådana finns i underlaget: säg det, använd dem inte och be om aggregerat underlag.
2. **Små grupper.** Redovisa inte grupper där uppgiften kan röja en enskild – årsredovisningsreglerna sätter gränsen vid högst tio anställda; använd minst samma gräns i intern analys och slå ihop enheter. Var särskilt försiktig med kombinationer (enhet × kön × ålder) och med tidsserier där en enda person kan ge stora utslag.
3. **Inga individurval.** Ta inte fram listor över personer med "upprepad korttidsfrånvaro" eller liknande. Rutiner för att uppmärksamma enskildas frånvaro är chefens rehabiliteringsansvar och ligger utanför skillen.
4. **Ingen diagnos- eller orsaksgissning om individer.** Orsaksanalysen gäller arbetsförhållanden och organisation.

Detaljer i `references/begransningar.md`.

## Arbetsgång

### 1. Klargör syfte och ambitionsnivå

| Behov | Nivå | Leverans |
|---|---|---|
| Lagstadgad redovisning i årsredovisning | Snabb | Tabell + kort kommentar enligt `templates/arsredovisning-sjukfranvaro.md` |
| Personalbokslut, uppföljning till nämnd | Standard | Nyckeltal, trend, jämförelse, analys per verksamhet, åtgärder |
| Hög eller ökande frånvaro i en verksamhet | Fördjupad | Orsaksanalys med flera datakällor, handlingsplan i samverkan |

### 2. Säkra mått och definitioner

Använd de lagstadgade måtten som grund och komplettera vid behov (se `references/metodik.md`):
- **Total sjukfrånvaro** i procent av sammanlagd ordinarie arbetstid.
- **Andel långtidssjukfrånvaro** (60 dagar eller mer i en sammanhängande period) av total sjukfrånvaro.
- **Per kön och åldersgrupp** (29 år eller yngre, 30–49, 50 eller äldre).
- Kompletterande: korttidsfrånvaro (dag 1–14), sjukfrånvarotillfällen per anställd, frisknärvaro (andel med ingen eller låg frånvaro) – alla på gruppnivå.

Kontrollera nämnaren (ordinarie arbetstid, inte arbetad tid), vilka anställningsformer som ingår (tillsvidare, visstid, timavlönade) och att samma definition används över tid.

### 3. Redovisa enligt regelverket

- **Kommuner och regioner:** 11 kap. 6 § lag (2018:597) om kommunal bokföring och redovisning – förvaltningsberättelsen.
- **Statliga myndigheter:** 7 kap. 3 § förordningen (2000:605) om årsredovisning och budgetunderlag.

Båda kräver samma huvudmått och undantar grupper med högst tio anställda samt uppgifter som kan hänföras till enskild. Se `references/svensk-kontext.md`.

### 4. Beskriv nivå och trend

Visa minst tre år (gärna fem, och månads- eller kvartalsdata för att se säsong). Kommentera förändringar i procentenheter, inte bara procent. Skilj verkliga förändringar från effekter av ändrad sammansättning (t.ex. fler i yrken med högre frånvaro) eller ändrad mätmetod. Undvik att tolka små rörelser i små grupper.

### 5. Jämför – med rätt jämförelsetal

- Egna tidigare år och mellan verksamheter i samma organisation.
- Andra kommuner och regioner via Kolada och SKR:s personalstatistik (samma definition som årsredovisningen).
- Statliga myndigheter via Arbetsgivarverkets statistik (kontrollera).
- **Försäkringskassans statistik** (sjukfall med sjukpenning, normalt från dag 15) är bra för yrkes-, bransch- och diagnosmönster men **inte direkt jämförbar** med arbetsgivarens sjukfrånvaroprocent.

Jämför yrkesgrupp med yrkesgrupp när det går – sammansättningen förklarar mycket.

### 6. Analysera möjliga orsaker på organisationsnivå

Arbeta med hypoteser och flera källor, aldrig med enskilda:
- **Arbetsmiljö:** arbetsbelastning, arbetstidens förläggning, kränkande särbehandling och starkt psykiskt påfrestande arbete (AFS 2023:2 kap. 2), fysisk belastning, hot och våld.
- **Organisation:** chefens kontrollspann, omorganisationer, bemanning och vakanser, introduktion.
- **Sammansättning:** kön, ålder och yrken – kontrollera innan slutsatser dras.
- **Datakällor:** medarbetarenkät (gruppnivå), tillbuds- och arbetsskaderapporter, skyddsronder, avgångssamtal (aggregerat), företagshälsovårdens gruppåterkoppling.

Redovisa samband som samband, inte orsaker. Arbetsmiljöverket påpekar i AFS 2023:1 att ökad korttidsfrånvaro kan vara en varningssignal om risker i arbetsmiljön, och att arbetsgivaren ska utreda om frånvaro har samband med arbetsförhållandena.

### 7. Åtgärder

Koppla åtgärder till identifierade risker och följ upp dem i det systematiska arbetsmiljöarbetet (AFS 2023:1 13 § – handlingsplan med ansvar och tidpunkt; 14 § – årlig uppföljning). Skilj mellan förebyggande åtgärder på organisationsnivå (det skillen stöder) och arbetsgivarens rehabiliteringsansvar för enskilda (som skillen bara beskriver generellt). Använd partsgemensamt praxisstöd (Suntarbetsliv för kommun och region, Prevent för privat sektor) som inspiration och märk det som praxis.

## Verktyg

- **Med verktyg** (Kolada-, Försäkringskassan- eller SKR-MCP, kodexekvering): hämta jämförelsetal med år och nyckeltals-id; räkna nyckeltal ur aggregerat underlag och visa beräkningen.
- **Utan verktyg:** ange formler och var jämförelsetalen finns. Påstå aldrig att uppgifter har hämtats.
- Skicka aldrig personnivådata till externa tjänster.

## Leverans

1. Sammanfattning: nivå, trend, de viktigaste skillnaderna och vad de kan bero på.
2. Tabeller med lagstadgade mått (och kompletterande mått), källa och period.
3. Jämförelser med angivna begränsningar.
4. Orsaksanalys som hypoteser med belägg och osäkerhet.
5. Åtgärdsförslag kopplade till det systematiska arbetsmiljöarbetet.
6. Röjandekontroll: vilka grupper som slagits ihop eller utelämnats och varför.
7. Granskningsinstruktion.

## Kvalitetskontroll

Gå igenom `references/kvalitetskriterier.md`. Minst: ingen individdata; inga grupper med högst tio anställda; rätt nämnare; jämförelser med jämförbara mått; samband framställs inte som orsaker.

## Mänsklig granskning

- **HR-controller/lönespecialist:** kontrollerar uttag, definitioner och siffror mot personalsystemet.
- **HR och arbetsmiljöspecialist/företagshälsovård:** prövar orsaksanalys och åtgärder.
- **Dataskyddsombud eller jurist** vid osäkerhet om röjande eller sekretess.
- **Skyddsombud/samverkansgrupp:** åtgärderna tas fram i samverkan (arbetsmiljölagen 6 kap.).
- Ekonomi/redovisning kontrollerar att årsredovisningens uppgifter följer regelverket.

## Referensfiler

- `references/metodik.md` – mått, formler, trend- och jämförelseanalys, orsaksanalys. Läs vid steg 2–6.
- `references/svensk-kontext.md` – redovisningskrav, datakällor, rehabiliteringsansvar, sekretess. Läs vid steg 3, 5 och 7.
- `references/kvalitetskriterier.md` – checklista före leverans.
- `references/begransningar.md` – känsliga uppgifter, små grupper, vad skillen inte gör.
- `templates/arsredovisning-sjukfranvaro.md` – tabell och text för årsredovisningen.
- `examples/exempel.md` – exempel: ökande sjukfrånvaro i en fiktiv socialförvaltning.
- `references/kallor.md` och `references/ai-verkstaden-principer.md` – källförteckning och gemensamma principer.
