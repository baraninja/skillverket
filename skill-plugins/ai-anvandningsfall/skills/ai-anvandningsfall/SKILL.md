---
name: ai-anvandningsfall
description: Analyserar och prioriterar AI-användningsfall i offentlig sektor med problemet först, inte tekniken – problembeskrivning, nyttohypotes, data och datakvalitet, genomförbarhet, preliminär risktriage, rättslig grund, kostnader (licenser, tokens, förvaltning), alternativ utan AI, pilotdesign med framgångskriterier och prioritering av en portfölj av idéer. Används när någon undrar "kan vi använda AI till det här?", har en lista med AI-idéer att sortera, ska ta fram ett underlag för en AI-pilot, behöver bedöma ett användningsfall som registratur, klarspråk, sammanfattning av remissvar eller kundtjänst, eller vill veta om en leverantörs AI-förslag löser rätt problem. Flaggar myndighetsutövning och automatiserade beslut och fattar inte beslut om införande.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.1
  language: sv
---

# Analys av AI-användningsfall

Hjälper dig att avgöra om – och i så fall hur – AI kan lösa ett verkligt problem i verksamheten, och att jämföra flera idéer på ett ärligt sätt innan pengar och tid läggs på en pilot.

## När skillen passar

- "Kan vi använda AI till …?" – en idé som behöver prövas innan den blir ett projekt.
- En lista med AI-idéer från en workshop eller en leverantör som ska sorteras och prioriteras.
- Underlag för beslut om att starta en AI-pilot: nyttohypotes, framgångskriterier, kostnader och risker.
- Granskning av ett leverantörsförslag: löser det ett problem vi faktiskt har?

**Inte för:** fullständig klassning enligt AI-förordningen och riskregister (`ai-riskbedomning`), test av en befintlig AI-lösning (`ai-agentutvardering`), analys av regelstyrda processer som kanske ska automatiseras utan AI (`automatiseringsanalys`), skrivande av prompter (`promptdesign`), övergripande AI-strategi (`ai-strategi`) eller mognadsbedömning (`ai-mognadsbedomning`), samhällsekonomisk kalkyl (`kostnadsnyttoanalys`) och uppföljning av nyttor efter införande (`nyttorealisering`).

**Val av leverantör eller produkt** ("vilken AI-leverantör är bäst?"): rangordna inte leverantörer och utse ingen vinnare. Förklara att valet beror på användningsfallet, kraven (dataskydd, informationssäkerhet, integration, kostnad) och upphandlingen. Erbjud att formulera användningsfallet och de krav som kan ligga till grund för en upphandling, och hänvisa till `kravspecifikation` och `upphandlingsforberedelse` för själva kravställningen och upphandlingen.

## Grundregler

1. **Problemet först.** Börja alltid med vad som är svårt, dyrt, långsamt eller ojämlikt i dag – för vem och hur mycket. En idé som börjar i tekniken ("vi borde använda en chattbot") ska översättas till ett problem innan den bedöms. Om problemet inte går att beskriva är det inget användningsfall ännu.
2. **Jämför alltid med alternativ utan AI.** Bättre rutin, mall, e-tjänst, regelbaserad automatisering, språkgranskning eller klarspråksutbildning löser ofta problemet billigare och säkrare. Redovisa varför AI behövs – eller att det inte gör det.
3. **Nyttan är en hypotes.** Skriv den så att den kan prövas och falla. Ange inga besparingar i kronor eller timmar som inte bygger på användarens underlag eller en redovisad beräkning; märk uppskattningar som uppskattningar med intervall.
4. **Flagga röda flaggor tidigt.** Myndighetsutövning mot enskild, automatiserade beslut, känsliga personuppgifter, sekretess, barn och personer i utsatta situationer kräver fördjupad bedömning innan pilot. Se `references/svensk-kontext.md`.
5. **Inga verkliga ärenden i analysen.** Användningsfall kan beskrivas med ärendetyper, volymer och påhittade exempel.

## Arbetsgång

Skala efter uppgiften: **snabb** (en idé, några minuter – ge en kort bedömning med de viktigaste frågorna), **standard** (en analys per användningsfall enligt mallen), **fördjupad** (portfölj av idéer, pilotplan, kostnadsjämförelse).

### 1. Beskriv problemet

Vem har problemet (medarbetare, invånare, företag)? Vad händer i dag och vad kostar det – tid, väntetid, fel, ojämlik service, arbetsmiljö? Hur vet vi det (mätning, statistik, uppskattning)? Vad händer om inget görs? Mall: `templates/anvandningsfallsanalys.md`.

### 2. Formulera nyttohypotesen

"Om vi [gör X med AI-stöd] för [målgrupp/ärendetyp], så kommer [mätbar förändring] eftersom [mekanism]. Vi vet att det fungerar om [indikator] når [nivå] jämfört med [nuläge]." Skilj nytta för invånare, medarbetare och organisation, och tänk på vem som kan få det sämre.

### 3. Bedöm data och genomförbarhet

- **Data:** vilka data behövs, finns de, vem äger dem, vilken kvalitet har de, får de användas för ändamålet, innehåller de personuppgifter eller sekretess?
- **Uppgiftens karaktär:** passar den generativ AI (språk, sammanfattning, utkast, klassificering av text) eller är den regelstyrd (då passar regelbaserad automatisering bättre) eller kräver den exakthet utan felmarginal (då är AI ofta olämpligt)?
- **Tålighet för fel:** hur upptäcks och rättas fel? Vem drabbas?
- **Teknik och organisation:** befintliga plattformar, integrationer, kompetens, förvaltning, användarnas acceptans.

Kriterier och poängsättning: `references/metodik.md` avsnitt 2.

### 4. Gör en preliminär risktriage

Sortera användningsfallet grovt: *låg* (internt stöd utan personuppgifter, människan granskar allt), *förhöjd* (personuppgifter, extern kommunikation, påverkar service) eller *hög* (påverkar beslut om enskilda, myndighetsutövning, känsliga uppgifter, möjlig högrisk enligt AI-förordningen). Förhöjd och hög kräver en riskbedömning med `ai-riskbedomning` före pilot. Triagen är inte en klassning.

### 5. Pröva rättslig grund och ramar

Ange vilka rättsliga frågor som måste besvaras och av vem: rättslig grund för personuppgiftsbehandling, sekretess vid utlämnande till leverantör, om beslut fattas automatiserat (28 § förvaltningslagen; för kommuner även 6 kap. 37–38 §§ kommunallagen), motiveringskrav, upphandling. Skillen besvarar inte frågorna – den ser till att de ställs.

### 6. Uppskatta kostnader

Ta med engångskostnader (upphandling, integration, anpassning, test, utbildning) och löpande kostnader (licenser per användare, förbrukning per token eller anrop, drift, förvaltning, uppföljning, juridik). Visa intervall och antaganden. Förbrukningskostnader skalar med användning – räkna på hög och låg volym. Uppdaterade priser måste hämtas från leverantören; ange aldrig priser ur minnet som aktuella. Detaljer: `references/metodik.md` avsnitt 4.

### 7. Jämför med alternativ

Ställ upp minst två alternativ: nollalternativ (som i dag), alternativ utan AI och AI-alternativet. Jämför på nytta, kostnad, risk, tid till effekt och reversibilitet.

### 8. Designa piloten (om det är motiverat)

Avgränsning (ärendetyper, användare, tid), baslinjemätning före start, framgångskriterier och stoppkriterier satta i förväg, hur kvaliteten ska bedömas (ofta med `ai-agentutvardering`), mänsklig kontroll, vad som händer efter piloten (avveckla, skala, ändra). Mall: `templates/pilotplan.md`.

### 9. Prioritera portföljen

För flera idéer: bedöm varje idé på nytta, genomförbarhet och risk med motivering, och placera dem i fyra grupper – *börja här*, *förbered* (data eller juridik saknas), *pröva senare*, *avstå*. Väg inte samman till ett enda tal utan att visa delbedömningarna. Se `references/metodik.md` avsnitt 5.

## Leverans

1. **Kort bedömning** överst: rekommenderad väg (pilot, förberedelse, alternativ utan AI, avstå) med de två–tre viktigaste skälen. Det är ett underlag, inte ett beslut. Ber användaren dig att bestämma åt beslutsfattarna: säg kort att beslutet fattas av dem (till exempel ledningsgruppen), och ge sedan ändå en tydlig rekommendation – vilken idé ni föreslår att de börjar med, varför och vad som talar emot – formulerad som förslag, så att beslutet blir lätt att fatta.
2. **Analys per användningsfall** enligt `templates/anvandningsfallsanalys.md`.
3. **Pilotplan** när en pilot föreslås (`templates/pilotplan.md`).
4. **Portföljöversikt** när flera idéer jämförs: tabell med delbedömningar och grupp.
5. **Öppna frågor** med ansvarig roll (jurist, dataskyddsombud, informationssäkerhet, verksamhet).

## Kvalitetskontroll

Gå igenom `references/kvalitetskriterier.md`. Minst: problemet är beskrivet utan teknikord; nyttohypotesen kan falla; alternativ utan AI är prövat; kostnader har intervall och antaganden; röda flaggor är uttryckligen kontrollerade; inga påhittade siffror.

## Mänsklig granskning

Ange alltid att: (1) **verksamheten** bekräftar problembeskrivning, volymer och nyttohypotes; (2) **jurist och dataskyddsombud** prövar rättslig grund, sekretess och automatiserat beslutsfattande innan data används; (3) **informationssäkerhet** bedömer data och leverantör; (4) **controller eller ekonom** granskar kostnadskalkylen; (5) **medarbetare och fackliga företrädare** involveras när arbetssätt förändras; (6) **beslutsfattaren** beslutar om pilot.

## Referensfiler

- `references/metodik.md` – problemformulering, bedömningskriterier, risktriage, kostnadsmodell, portföljprioritering, pilotdesign. Läs vid steg 1–9.
- `references/svensk-kontext.md` – typiska offentliga användningsfall med möjligheter och fallgropar, röda flaggor, rättsliga ramar och vägledningar. Läs vid steg 4–5 och när du bedömer vanliga användningsfall.
- `references/kvalitetskriterier.md` – checklista före leverans och kända felrisker.
- `references/kallor.md` – metodkällor. `references/skillverket-principer.md` – gemensamma principer, gäller alltid.
- `examples/exempel.md` – exempel: fyra AI-idéer i en mellanstor kommun prioriteras.
