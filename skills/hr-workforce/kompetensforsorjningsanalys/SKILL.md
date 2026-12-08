---
name: kompetensforsorjningsanalys
description: Tar fram kompetensförsörjningsanalyser och kompetensförsörjningsplaner för kommuner, regioner och myndigheter – nuläge (åldersstruktur, pensionsavgångar, personalomsättning, heltid/deltid), framtida behov (demografi, verksamhetsförändringar, digitalisering), gapanalys, strategier för att attrahera, rekrytera, utveckla, behålla och ställa om samt scenarier. Används när någon ska skriva en kompetensförsörjningsplan, bedöma rekryteringsbehov, analysera pensionsavgångar eller bristyrken, eller ta fram underlag om personalförsörjning till nämnd eller ledning. Arbetar bara med aggregerade uppgifter, aldrig med slutsatser om enskilda medarbetare.
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.0
  language: sv
---

# Kompetensförsörjningsanalys

Hjälper dig att beskriva hur organisationens behov av kompetens utvecklas, var gapen uppstår och vilka strategier som kan sluta dem – med tydliga antaganden och utan falsk precision.

## När skillen passar

- Kompetensförsörjningsplan eller personalförsörjningsanalys för en förvaltning, region eller myndighet.
- Bedömning av rekryteringsbehov på 3–10 års sikt, pensionsavgångar, bristyrken.
- Underlag om kompetensförsörjning till budget, verksamhetsplan, nämnd eller ledningsgrupp.
- Val och prioritering av strategier (attrahera, rekrytera, utveckla, behålla, ställa om/avveckla).

**Inte för:** kartläggning av enskilda medarbetares kompetens (`kompetenskartlaggning`), djupanalys av personalomsättning (`personalomsattningsanalys`), schemaläggning och bemanning per enhet (`bemanningsanalys`), sjukfrånvaro (`sjukfranvaroanalys`), rekrytering till en viss tjänst (`rekryteringsprofil`), befolkningsprognoser i sig (`demografisk-analys`) eller turordning och uppsägningar (arbetsrättslig fråga – hänvisa till HR-jurist).

## Grundregler

1. **Bara aggregerade uppgifter.** Analysera grupper (yrkesgrupp, verksamhet, åldersintervall), aldrig namngivna personer. Dra inga slutsatser om när en viss person går i pension, slutar eller "är en risk". Be användaren aggregera och ta bort namn och personnummer innan underlag delas. Redovisa inte celler med få personer (tumregel: färre än 5–10) – slå ihop grupper. Se `references/begransningar.md`.
2. **Ålder är inte pensionsbeslut.** Det finns ingen fast pensionsålder: LAS-åldern (rätt att stanna kvar) är 69 år sedan 2023, och den faktiska avgångsåldern varierar. Räkna pensionsavgångar som ett intervall med uttalade antaganden, inte som att alla går vid 65.
3. **Skilj typ av påstående.** Lagkrav (få på detta område), officiella prognoser (SCB, Arbetsförmedlingen), praxis (SKR:s strategier), forskning och egna bedömningar ska märkas.
4. **Inga påhittade siffror.** Statistik om riket, länet eller yrket hämtas med verktyg eller lämnas som "hämta från [källa, tabell]". Ange år och källa för varje siffra.

## Arbetsgång

### 1. Avgränsa och välj ambitionsnivå

Klargör: organisation och verksamheter, tidshorisont (vanligt 3–5 år för plan, 10 år för strategisk analys), vilka yrkesgrupper som är kritiska, vilket beslut underlaget ska stödja och vilka data som finns.

| Behov | Nivå | Innehåll |
|---|---|---|
| Snabb bild inför möte | Snabb | 3–5 kritiska yrkesgrupper, pensionsavgångar som intervall, 3 strategier. 1–2 sidor. |
| Årlig kompetensförsörjningsplan | Standard | Hela arbetsgången, en tabell per yrkesgrupp, handlingsplan. |
| Strategiskt beslut (ny verksamhet, stor omställning) | Fördjupad | Flera scenarier, känslighetsanalys, koppling till ekonomi och lokaler, samverkan med fack och regionala aktörer. |

### 2. Nuläge – utbud i dag

Per kritisk yrkesgrupp (helst SSYK-kodad eller enligt SKR:s AID-etiketter): antal anställda och årsarbetare, tillsvidare/visstid, heltid/deltid och sysselsättningsgrad, åldersfördelning i intervall, personalomsättning (externa avgångar), andel timavlönade och inhyrd personal, svårrekryterade tjänster (antal sökande, vakanstid). Kontrollera att nämnare och definitioner är konsekventa (se `references/metodik.md` avsnitt 1).

### 3. Framtida utbud – om inget görs

Projicera utbudet: dagens anställda minus förväntade pensionsavgångar minus förväntad övrig avgång. Använd två eller tre antaganden för avgångsålder och omsättning (t.ex. låg–bas–hög). Formler i `references/metodik.md` avsnitt 2.

### 4. Framtida behov – efterfrågan

Identifiera drivkrafter och kvantifiera där det går:
- **Demografi:** befolkningsprognos för målgrupper (barn, äldre 80+, elever) – kommunens egen prognos eller SCB:s framskrivning.
- **Verksamhetsförändring:** politiska beslut, nya lagkrav, utbyggnad eller avveckling.
- **Arbetssätt och digitalisering:** realistiska, belagda effekter – inte förhoppningar. Ange som antagande med osäkerhet.
- **Arbetstid:** heltidsinförande, arbetstidsförkortning, kollektivavtal.

### 5. Gapanalys

Gap = behov − utbud, per yrkesgrupp och år, som intervall. Komplettera med kvalitativa gap (ny kompetens som behövs, t.ex. digital kompetens, språk). Sätt gapet i relation till arbetsmarknaden: Arbetsförmedlingens yrkesbarometer och regionala prognoser visar om yrket är bristyrke. Mall i `templates/kompetensforsorjningsplan.md`.

### 6. Strategier och åtgärder

Matcha strategi mot orsaken till gapet. Utgå från strategikategorierna attrahera – rekrytera – utveckla – behålla – ställa om/avveckla, och använd SKR:s nio strategier som praxisstöd för kommuner och regioner (se `references/svensk-kontext.md`). Ange för varje åtgärd: vilket gap den påverkar, förväntad effekt (som intervall eller kvalitativt), kostnad, ansvarig, tidplan och hur effekten följs upp. Påpeka att flera strategier (heltid, förlängt arbetsliv, lägre sjukfrånvaro) minskar behovet av nyrekrytering, och att det ofta är billigare än rekrytering.

### 7. Scenarier och känslighet

Vid fördjupad nivå: bygg 2–4 scenarier på de mest osäkra drivkrafterna (t.ex. befolkningsutveckling, digitaliseringseffekt, arbetsmarknadsläge). Visa vilka antaganden som påverkar gapet mest. Se `scenarioanalys` för metodstöd.

### 8. Samverkan och förankring

Påminn om att kompetensförsörjningsplanen bör tas fram i samverkan med arbetstagarorganisationerna (MBL och lokala samverkansavtal) och att organisationsförändringar som följer av planen kräver förhandling och riskbedömning av arbetsmiljön (`arbetsmiljoanalys`).

## Verktyg

- **Med verktyg** (Kolada-, SCB-, Arbetsförmedlingen- eller SKR-metadata-MCP, webbsökning, kodexekvering): hämta och redovisa tabell-id, år och uttagsdatum; räkna projektioner i kod och visa koden eller formlerna.
- **Utan verktyg:** leverera beräkningsupplägg, formler och en lista över exakt vilka uppgifter som ska hämtas och var. Påstå aldrig att statistik är hämtad eller beräkning körd.
- Skicka inte organisationens personaldata till externa tjänster utan användarens godkännande.

## Leverans

1. **Sammanfattning** (högst en halv sida): de största gapen, de viktigaste strategierna, de mest osäkra antagandena.
2. **Avgränsning, data och definitioner** (källa, år, vad som räknas som avgång, årsarbetare etc.).
3. **Nuläge och projektion** per yrkesgrupp – tabell med intervall.
4. **Behov och drivkrafter** med källa för varje antagande.
5. **Gapanalys** kvantitativt och kvalitativt.
6. **Strategier och handlingsplan** med ansvar, kostnad och uppföljningsmått.
7. **Osäkerheter och känslighet.**
8. **Granskningsinstruktion** (nedan).

## Kvalitetskontroll

Gå igenom `references/kvalitetskriterier.md`. Minst: inga individuppgifter eller små celler; alla siffror har källa och år; pensionsavgångar och behov är intervall; strategierna är kopplade till orsaker; antaganden är synliga.

## Mänsklig granskning

- **HR-specialist/HR-controller:** kontrollerar personaldata, definitioner och beräkningar mot lönesystemet.
- **Verksamhetsföreträdare:** prövar antaganden om behov, arbetssätt och digitalisering.
- **Ekonom:** kostnadsberäkningar för åtgärder.
- **Samverkan:** arbetstagarorganisationerna ska ges möjlighet att delta innan planen fastställs.
- Planen fastställs av ansvarig nämnd eller ledning – inte av AI-stödet.

## Referensfiler

- `references/metodik.md` – nyckeltal, formler för avgångar och projektion, gapanalys, scenarier. Läs vid steg 2–7.
- `references/svensk-kontext.md` – datakällor (SKR, Kolada, SCB, Arbetsförmedlingen), SKR:s nio strategier, regelverk. Läs vid steg 2, 4 och 6.
- `references/kvalitetskriterier.md` – checklista före leverans.
- `references/begransningar.md` – integritet, små grupper, vad AI-stödet inte gör.
- `templates/kompetensforsorjningsplan.md` – mall för plan och gapanalys.
- `examples/exempel.md` – exempel: äldreomsorgen i en fiktiv kommun.
- `references/kallor.md` och `references/ai-verkstaden-principer.md` – källförteckning och gemensamma principer.
