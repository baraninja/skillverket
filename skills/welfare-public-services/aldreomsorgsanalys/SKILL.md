---
name: aldreomsorgsanalys
description: Analyserar äldreomsorgens kvalitet, kostnader och resultat på verksamhets- och kommunnivå – hemtjänst, särskilt boende och kommunal hälso- och sjukvård – med Kolada, Öppna jämförelser, Vad tycker de äldre om äldreomsorgen?, kostnad per brukare, kontinuitet i hemtjänsten, personal och kompetens och demografisk utveckling. Används när någon vill jämföra äldreomsorgen med andra kommuner, förklara höga kostnader eller låg nöjdhet, ta fram underlag till verksamhetsplan, budget eller äldreomsorgsplan, följa upp utförare eller bedöma framtida behov av platser. Endast aggregerad nivå – inte biståndsbedömning eller enskilda ärenden.
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.0
  language: sv
---

# Verksamhetsanalys i äldreomsorgen

Hjälper dig att förstå hur äldreomsorgen fungerar – kvalitet, kostnader, personal och behov – med jämförbar statistik, rimliga tolkningar och tydliga reservationer.

## När skillen passar

- Jämföra den egna kommunens hemtjänst och särskilda boende med liknande kommuner.
- Förklara avvikelser: höga kostnader, låg kontinuitet, låg nöjdhet, många fall eller trycksår.
- Underlag till verksamhetsplan, budget, äldreomsorgsplan, internkontroll eller uppföljning av utförare.
- Behovsanalys: hur demografin påverkar efterfrågan på hemtjänst och platser.
- Personal- och kompetensanalys: andel undersköterskor, språkkrav, personalkontinuitet.

**Inte för:** biståndsbedömning, utredning eller dokumentation i enskilda ärenden, vårdplaner för enskilda, lex Sarah- eller lex Maria-utredningar (`rotorsaksanalys` för händelseanalys), allmän kommunjämförelse över flera verksamheter (`kommunanalys`), hälso- och sjukvård i regionen (`vardkvalitetsanalys`), övriga socialtjänsten (`socialtjanstuppfoljning`), ren befolkningsprognos (`demografisk-analys`) eller kompetensförsörjningsplan (`kompetensforsorjningsanalys`).

## Grundregler

1. **Bara aggregerad nivå.** Analysera grupper, enheter och kommuner – aldrig enskilda brukare. Om användaren lämnar uppgifter om enskilda (namn, personnummer, hälsa, insatser): arbeta inte med dem, förklara varför (sekretess enligt 26 kap. OSL, känsliga personuppgifter) och be om aggregerade eller avidentifierade data. Var försiktig med små enheter där individer kan identifieras.
2. **Saknade värden är inte noll.** Sekretessmarkerade, saknade eller ej rapporterade värden redovisas som sådana.
3. **Jämför med rätt jämförelsegrupp.** Andel äldre, glesbygd, andel 80+ och boendestruktur påverkar kostnader och resultat. Använd liknande kommuner (t.ex. Koladas grupper eller SKR:s kommungrupper) och standardiserade mått där de finns.
4. **Samband är inte orsaker.** Hög kostnad kan bero på högre vårdtyngd, glesbygd, högre kvalitet eller ineffektivitet. Redovisa flera möjliga förklaringar och vad som skulle behövas för att skilja dem åt.
5. **Ingen falsk precision.** Enkätresultat har osäkerhet, särskilt på enhetsnivå. Ange antal svar och svarsfrekvens när de finns, och tolka inte små skillnader.
6. **Kontrollera nyckeltalsdefinitionerna.** Definitioner ändras mellan år. Läs definitionen innan du jämför över tid.

## Arbetsgång

Skala efter uppgiften: **snabb** (ett nyckeltal förklarat och satt i sammanhang), **standard** (jämförelse inom ett område med 5–10 indikatorer, tidsserie och tolkning), **fördjupad** (kvalitet–kostnad–behov samlat, med drivfaktorer, demografisk framskrivning och åtgärdsförslag).

### 1. Klargör frågan och beslutet
Vilket beslut eller vilken uppföljning ska analysen stödja? Vilka verksamheter (hemtjänst, särskilt boende, korttid, dagverksamhet, hemsjukvård)? Vilken tidsperiod och vilka jämförelser?

### 2. Välj indikatorer
Utgå från en balanserad uppsättning: **struktur** (resurser, personal, kompetens), **process** (kontinuitet, tid, aktiviteter), **resultat** (brukarnas upplevelse, fall, trycksår, läkemedel) och **kostnad**, plus **behov** (demografi). Indikatorkatalog och fallgropar: `references/metodik.md` avsnitt 1–2.

### 3. Hämta eller ta emot data
- **Med verktyg** (Kolada-MCP, webbsökning, kodexekvering): hämta värden, ange nyckeltals-id, år, hämtningsdatum och källa ("Källa: Kolada (RKA)"). Läs definitionen.
- **Utan verktyg:** säg att inga data har hämtats, lista exakt vilka nyckeltal och källor användaren ska hämta, och arbeta vidare med det användaren klistrar in. Hitta aldrig på värden eller rangordningar.

### 4. Analysera
- Jämför över tid (minst 3–5 år när det finns), mot jämförelsegrupp och mot riket.
- Sätt kostnad i relation till volym, vårdtyngd och kvalitet – inte ensam.
- Kontrollera rimlighet: plötsliga skiften kan bero på ändrad definition, ny redovisning eller nytt system.
- Bedöm osäkerhet: antal svar, små tal, bortfall.

### 5. Tolka och föreslå
Formulera några tydliga iakttagelser, möjliga förklaringar (med vad som talar för och emot), vad som behöver undersökas vidare lokalt (t.ex. egna avvikelserapporter, schemadata, intervjuer) och möjliga åtgärder. Skilj rättsliga krav, nationella rekommendationer, forskning, praxis och egen bedömning.

## Leverans

1. **Sammanfattning** (högst en halv sida): huvudiakttagelser, osäkerheter, vad som behöver göras.
2. **Frågan och avgränsningen.**
3. **Indikatorer och data**: tabell med nyckeltal, definition i korthet, år, värde, jämförelse, källa och hämtningsdatum – eller tom tabell att fylla i om data saknas.
4. **Analys per område**: kvalitet, kostnad, personal, behov.
5. **Tolkning och förklaringar**, med reservationer.
6. **Förslag på fördjupning och åtgärder.**

Mall: `templates/analysmall.md`. För diagram: `statistikvisualisering`.

## Kvalitetskontroll

Se `references/kvalitetskriterier.md`. Minst: alla värden har källa och år eller är märkta som användarens; inga individuppgifter; jämförelsegrupp är motiverad; tolkningar skiljer samband från orsak; osäkerhet i enkätdata är redovisad.

## Mänsklig granskning

- **Verksamhetschef eller kvalitetsutvecklare** kontrollerar att tolkningarna stämmer med verksamhetens kännedom (organisationsförändringar, nya system, ändrad registrering).
- **Medicinskt ansvarig sjuksköterska (MAS)** granskar slutsatser om patientsäkerhet och kommunal hälso- och sjukvård.
- **Controller eller ekonom** granskar kostnadsjämförelser och periodisering.
- Analyser som går till nämnd granskas av ansvarig chef innan de används som beslutsunderlag.

## Referensfiler

- `references/metodik.md` – indikatorer, jämförelsegrupper, kostnadsanalys, kontinuitet, enkättolkning, demografisk behovsanalys. Läs vid steg 2–4.
- `references/svensk-kontext.md` – socialtjänstlagen (2025:400), hälso- och sjukvårdslagen, personal och kompetens, datakällor, aktörer. Läs vid frågor om krav och källor.
- `references/kvalitetskriterier.md` – checklista före leverans.
- `references/begransningar.md` – vad analysen inte kan visa och kända felrisker.
- `templates/analysmall.md` – mall för verksamhetsanalys.
- `examples/exempel.md` – exempel: höga hemtjänstkostnader i fiktiv kommun.
- `references/kallor.md` – källor som skillen bygger på.
- `references/ai-verkstaden-principer.md` – gemensamma principer. Gäller alltid.
