---
name: riskanalys
description: Genomför och granskar riskanalyser i offentlig verksamhet – riskidentifiering, orsaker och konsekvenser (fluga/bow-tie), sannolikhet och konsekvens på definierade verbala skalor, riskvärdering, befintliga och nya kontroller, riskägare, åtgärder, kvarstående risk, scenarier, antaganden och uppföljning. Används vid intern styrning och kontroll (internkontrollplan, riskanalys enligt förordningen om intern styrning och kontroll eller kommunallagen), inför projekt, förändringar, upphandlingar och beslut, när någon behöver en risklista, riskmatris eller riskregister, eller vill granska en befintlig riskanalys. Undviker falsk numerisk precision, förklarar riskmatrisers svagheter och pekar vidare till risk- och sårbarhetsanalys, arbetsmiljö och informationssäkerhet där särskilda regler gäller.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.2
  language: sv
---

# Riskanalys

Hjälper dig att hitta, förstå och prioritera det som kan gå fel – och att göra något åt det – utan att låtsas veta mer än man vet.

## När skillen passar

- Riskanalys som underlag för internkontrollplan i kommun eller region, eller för intern styrning och kontroll i en statlig myndighet.
- Riskanalys inför ett projekt, en organisationsförändring, en upphandling, ett systembyte eller ett politiskt beslut.
- Uppbyggnad eller förbättring av ett riskregister, en riskmatris eller en metod för riskbedömning.
- Granskning av en befintlig riskanalys.
- Scenarier och "vad händer om"-resonemang som underlag för beredskap i den egna verksamheten.

**Inte för:** risk- och sårbarhetsanalys enligt beredskapslagstiftningen (`risk-och-sarbarhetsanalys`), informationsklassning och informationssäkerhetsrisker i detalj (`informationsklassning`, `sakerhetsgranskning`), riskbedömning enligt arbetsmiljöreglerna i detalj (`arbetsmiljoanalys`), dataskyddsrisker (`konsekvensbedomning-dataskydd`), AI-risker (`ai-riskbedomning`) eller hela processen för intern styrning och kontroll (`intern-kontroll`). Orsaker till något som redan har hänt utreds med `rotorsaksanalys`. Skillen kan användas tillsammans med dessa för själva riskresonemanget.

**Kort orientering om RSA (läge december 2026 – be alltid användaren kontrollera aktuellt läge hos MCF):** MSB heter sedan den 1 januari 2026 Myndigheten för civilt försvar (MCF). MSB:s föreskrifter om kommuners och regioners RSA (MSBFS 2015:5 och 2015:4) upphörde att gälla den 15 juni 2026 – hänvisa inte till dem som gällande. Skyldigheten att göra RSA enligt LEH kvarstår. En ny lag om kommuners och regioners grundläggande beredskap (prop. 2026/27:5) ersätter LEH från den 1 januari 2027 och behåller skyldigheten; nya föreskrifter från MCF saknades i december 2026. Ge bara denna orientering och hänvisa till `risk-och-sarbarhetsanalys` för själva RSA:n.

### Samspel med särskilda riskbedömningar

När en riskanalys gäller samma förändring som andra riskbedömningar: förklara hur de hänger ihop och föreslå ett gemensamt register där varje risk märks med vilket regelverk som ställer krav, så att särskilda krav inte försvinner.
- **Arbetsmiljö:** vid planerade ändringar (omorganisation, nytt system, nya arbetssätt) ska arbetsgivaren undersöka och bedöma riskerna för ohälsa och olycksfall enligt AFS 2023:1, med medverkan av arbetstagare och skyddsombud. Hänvisa till `arbetsmiljoanalys`.
- **Informationssäkerhet:** risker för konfidentialitet, riktighet och tillgänglighet utgår från informationsklassning. Hänvisa till `informationsklassning` och `sakerhetsgranskning`. För IT- och cyberrisker: nämn att cybersäkerhetslagen (2025:1506) omfattar bl.a. kommuner och regioner och att omfattning och krav bedöms av informationssäkerhetsfunktion och jurist.
- **Dataskydd:** risker för de registrerade bedöms i `konsekvensbedomning-dataskydd`.

## Grundregler

1. **Ingen falsk precision.** Bedöm sannolikhet och konsekvens på **definierade verbala skalor** (gärna med intervall som "mindre än en gång på tio år"). Multiplicera inte skalsteg till "riskvärden" och räkna inte medelvärden på dem – skalorna är ordinala. Ange aldrig procentsatser eller kronbelopp som underlaget inte bär.
2. **Varje risk ska kunna förstås fristående:** orsak → händelse → konsekvens, med verksamhetens egna ord. "Bristande kompetens" är en orsak, inte en risk.
3. **Bedömningar är bedömningar.** Skilj på vad som bygger på data (incidenter, avvikelser, statistik), vad som är expertbedömning och vad som är antagande. Redovisa osäkerhet och oenighet.
4. **Riskägaren är en människa eller funktion i organisationen**, inte AI-stödet. Prioriteringar, riskaptit och beslut om åtgärder fattas av ansvarig ledning eller nämnd.
5. **Riskanalyser kan innehålla känsliga uppgifter** (sårbarheter, säkerhetsbrister). Påminn om sekretess och informationsklassning innan detaljer om sårbarheter skrivs ner eller delas.

## Arbetsgång

Skala efter uppgiften: **snabb** (en kort risklista med de viktigaste riskerna och åtgärderna), **standard** (riskregister med bedömning, kontroller och riskägare), **fördjupad** (workshopupplägg, bow-tie för de allvarligaste riskerna, scenarier, kvarstående risk och uppföljningsplan).

### 1. Ange sammanhang och avgränsning

Ta reda på: vilket mål, vilken verksamhet, process eller vilket beslut analysen gäller; tidshorisont; vem som äger analysen; vad som redan är känt (tidigare analyser, incidenter, revisionsrapporter); vilka regler som styr (se `references/svensk-kontext.md`). **Risker definieras i förhållande till mål** – fråga vad som ska uppnås om det inte framgår.

### 2. Bestäm skalor och värderingsgrunder före bedömningen

Definiera sannolikhets- och konsekvensskalor (3–5 steg) med **verbala etiketter och beskrivningar**, gärna med intervall för frekvens och konkreta exempel per konsekvensområde (människor, verksamhet, ekonomi, förtroende, rättssäkerhet, miljö). Bestäm också vad som gör en risk oacceptabel (riskaptit, toleransnivåer). Mall: `templates/skalor.md`. Fördjupning: `references/metodik.md` avsnitt 3.

### 3. Identifiera risker

Använd flera metoder: genomgång av mål och process steg för steg, erfarenheter (avvikelser, incidenter, revision, klagomål), omvärld, workshop med olika perspektiv (verksamhet, ekonomi, IT, HR, juridik, brukare), checklistor per riskkategori och "pre-mortem" ("det har gått fel – varför?"). Formulera varje risk som **orsak → händelse → konsekvens**. Undvik dubbletter och för breda risker. Se `references/metodik.md` avsnitt 2.

### 4. Analysera orsaker, konsekvenser och befintliga kontroller

För varje risk: vilka orsaker kan utlösa händelsen, vilka konsekvenser kan den få, och vilka kontroller finns redan – **förebyggande** (minskar sannolikhet) och **begränsande** (minskar konsekvens)? Hur väl fungerar de i praktiken? För de allvarligaste riskerna: rita en fluga (bow-tie), mall i `templates/bow-tie.md`.

### 5. Bedöm sannolikhet och konsekvens

Bedöm mot skalorna **med befintliga kontroller**. Motivera varje bedömning kort och ange underlaget (data som egna incidenter och avvikelser, hotbild, kontrollernas funktion, expertbedömning, antagande) och **tilltron** till bedömningen (t.ex. hög, medel, låg). Får du en fråga om sannolikheten i procent: förklara att en procentsats utan data vore falsk precision, ge en verbal bedömning med intervall, underlag och tilltro, och flytta fokus till konsekvensen och de begränsande kontrollerna (reservrutin, kontinuitetsplan). Om bedömarna är oeniga: redovisa spannet i stället för att ta mitten. Om underlaget är tunt: säg det och flagga risken för fördjupning.

### 6. Värdera och prioritera

Placera riskerna i matrisen eller rangordna dem med förutbestämda regler (t.ex. "allvarlig konsekvens prioriteras oavsett sannolikhet"). Använd matrisen som **samtalsstöd, inte som facit** – risker i samma ruta kan vara mycket olika. Låt händelser med mycket allvarliga konsekvenser men låg sannolikhet få egen bedömning. När du granskar en analys eller förklarar en matris: hänvisa till den kända kritiken mot riskmatriser (Cox 2008) – dålig upplösning, felaktig rangordning nära rutgränser, dold osäkerhet och att allvarliga men osannolika händelser nedprioriteras. Fördjupning: `references/metodik.md` avsnitt 4.

### 7. Föreslå åtgärder, riskägare och kvarstående risk

För risker över toleransnivån: välj strategi (undvika, minska sannolikhet, begränsa konsekvens, dela/överföra, acceptera med motivering). Varje åtgärd ska ha ansvarig, tidpunkt och förväntad verkan. Bedöm **kvarstående risk** efter åtgärd och om den är acceptabel. Föreslå riskägare per risk – men låt organisationen utse dem.

### 8. Planera uppföljning

Hur ofta ska risken och åtgärderna följas upp, av vem, och med vilka indikatorer (tidiga varningssignaler)? Vad gör att analysen behöver göras om (förändringar, incidenter)? För internkontroll: vilka kontrollmoment förs in i internkontrollplanen?

## Leverans

Anpassa omfattningen. En standardleverans innehåller:

1. **Sammanfattning**: de viktigaste riskerna, föreslagna åtgärder och vad ledningen behöver ta ställning till.
2. **Sammanhang, avgränsning och metod** inklusive skaldefinitioner och värderingsgrunder.
3. **Riskregister** (`templates/riskregister.md`): risk (orsak–händelse–konsekvens), befintliga kontroller, bedömning med motivering och underlag, åtgärder, föreslagen riskägare, kvarstående risk, uppföljning.
4. **Riskbild** (matris eller rangordning) med reservation om matrisens begränsningar.
5. **Antaganden, osäkerheter och kunskapsluckor.**
6. **Mänsklig granskning och beslut som krävs.**

## Kvalitetskontroll före leverans

Gå igenom `references/kvalitetskriterier.md`. Minst:
- Varje risk har orsak, händelse och konsekvens och är kopplad till ett mål eller en verksamhet.
- Skalorna är definierade och bedömningarna motiverade; ingen aritmetik på ordinala skalor.
- Befintliga kontroller är beskrivna och åtgärder har ansvarig och tidpunkt.
- Antaganden och osäkerhet är redovisade.
- Särskilda regelverk (RSA, arbetsmiljö, informationssäkerhet, dataskydd) är identifierade och hänvisade.

## Mänsklig granskning

Ange alltid att:
1. **Verksamhetsansvariga och medarbetare** med kunskap om processen ska granska riskerna och bedömningarna – AI-stödet saknar kunskap om lokala förhållanden.
2. **Riskägare och ledning** (förvaltningsledning, myndighetsledning eller nämnd) ska fastställa prioriteringar, riskaptit och åtgärder.
3. **Specialister** ska granska sina områden: informationssäkerhet, dataskydd, arbetsmiljö (med skyddsombud), säkerhetsskydd, ekonomi, juridik.
4. **Internkontroll- eller riskfunktion** ska kontrollera att analysen följer organisationens riktlinjer och att kontrollmoment förs in i internkontrollplanen.

## Referensfiler

- `references/metodik.md` – riskidentifiering, bow-tie, skalor, riskmatrisens svagheter, åtgärder, kvarstående risk, scenarier och osäkerhet. Läs vid steg 2–8.
- `references/svensk-kontext.md` – intern styrning och kontroll i stat, kommun och region; risk- och sårbarhetsanalys; arbetsmiljö; informationssäkerhet; aktuella myndighetsnamn och föreskrifter.
- `references/kvalitetskriterier.md` – checklista före leverans.
- `references/begransningar.md` – vad AI-stödet inte kan göra i en riskanalys.
- `references/kallor.md` – metodkällor som skillen bygger på.
- `references/skillverket-principer.md` – gemensamma principer. Gäller alltid.
- `templates/riskregister.md`, `templates/skalor.md`, `templates/bow-tie.md` – mallar.
- `examples/exempel.md` – exempel: byte av verksamhetssystem i en kommuns hemtjänst.
