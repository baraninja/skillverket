---
title: Verksamhetskompetens som digital infrastruktur – varför organisationer bör investera i mer än AI-modeller
slug: verksamhetskompetens-som-digital-infrastruktur
summary: Diskussionen om AI i offentlig sektor handlar mest om vilken modell som ska köpas in. Den här artikeln argumenterar för att den strukturerade, förvaltade verksamhetskompetensen kan vara en lika viktig investering – och redovisar vad som talar emot.
---

Den här artikeln är tredje delen i serien *Testa, förstå, tillämpa*. [Den första delen](insikt:nar-mindre-modell-overtraffar-storre) redovisar Skillverkets tester av mindre och större modeller, [den andra](insikt:skills-som-berakningsmassig-genvag) diskuterar varför strukturerade arbetsmetoder kan fungera som en beräkningsmässig genväg. Här handlar det om vad det kan betyda för organisationer. Texten är ett perspektiv: den skiljer på vad som är belagt, vad som är tolkning och vad som är hypotes.

## Organisationens viktigaste AI-tillgång kanske inte är AI-modellen

När kommuner, regioner och myndigheter diskuterar AI handlar mycket om modellval, licenser och leverantörer. Det är rimligt, men det riskerar att skymma en annan fråga: vad modellen faktiskt vet om hur verksamheten ska utföras.

En språkmodell kan skriva en text som liknar en tjänsteskrivelse. Den vet inte utan vidare vilka formella krav en beslutssats ska uppfylla, när ett konsekvensavsnitt behövs, eller att jäv och delegation ska kontrolleras. Den kunskapen finns i organisationen: i handböcker, rutiner, mallar och hos erfarna medarbetare.

> [!resultat] I Skillverkets bredaste test hittills besvarades 1 175 testfall för 92 skills av samma modell, med och utan skill. Andelen godkända fall steg från 40 till 85 procent när modellen fick tillgång till den strukturerade arbetsmetoden. Bedömningen gjordes av en blindad AI-bedömare, inte av mänskliga experter, och svaren blev i snitt drygt 50 procent längre.[@sv-sonnet]

Resultatet säger inte att modellen är oviktig. Det säger att samma modell presterade mycket olika beroende på vilken verksamhetskunskap den fick. Det gör det rimligt att se den kunskapen som en egen investering.

## Professionell kompetens som återanvändbar kunskap

Forskningen om kunskapshantering har länge skiljt mellan kunskap som kan skrivas ned och kunskap som inte kan det. Michael Polanyis formulering att "vi vet mer än vi kan säga" är fortfarande en användbar påminnelse om att en del yrkeskunnande sitter i omdöme och erfarenhet.[@polanyi] Ikujiro Nonaka beskrev hur organisatorisk kunskap uppstår i ett samspel mellan tyst och uttalad kunskap, där en del kan göras explicit och kombineras med annan.[@nonaka]

Hansen, Nohria och Tierney skilde mellan en *kodifieringsstrategi*, där kunskap skrivs ned för återanvändning, och en *personaliseringsstrategi*, där den delas mellan människor.[@hansen] Cowan, David och Foray hävdade att gränsen mellan de två delvis är ekonomisk: det lönar sig att kodifiera när nyttan av återanvändning överstiger kostnaden.[@cowan] Johnson, Lorenz och Lundvall invände att diskussionen riskerar att underskatta det lärande som bara sker i praktiken.[@johnson]

> [!tolkning] AI-assistenter ändrar inte den grundläggande gränsen, men de kan ändra kalkylen. En nedskriven arbetsmetod som tidigare bara lästes av människor kan nu också användas av en AI-assistent i det dagliga arbetet. Det kan göra det mer lönsamt att kodifiera – men bara den del av kunskapen som faktiskt låter sig skrivas ned.

## Från dokumentbibliotek till operativt metodstöd

De flesta organisationer har redan mycket kodifierad kunskap. Problemet är ofta att den är skriven för att läsas, inte för att användas i arbetet. Ett kunskapspaket – i Skillverkets fall en *skill* – samlar en arbetsmetod i en form som en AI-assistent kan följa: metodsteg, referenser, mallar, testfall och metadata om källor, version och riskklass.

{{figur:kunskapspaket}}
Figur 1. Kunskap som oftast är skriven för mänskliga läsare struktureras till ett kunskapspaket med metod, referenser, mallar, testfall och metadata.

Skillverkets katalog visar hur det kan se ut i praktiken. [Tjänsteskrivelse](skill:tjansteskrivelse) innehåller metodik, kvalitetskriterier, svensk kontext och en mall, och kräver kontroll av beredning, jäv och delegation. [Offentlighet och sekretess](skill:offentlighet-sekretess) ger en strukturerad, preliminär analys inför prövning av en begäran om allmän handling – beslutet fattas av behörig tjänsteperson. [Konsekvensanalys](skill:konsekvensanalys) jämför förslag mot ett nollalternativ och tar upp när formella konsekvensutredningar krävs. [Datakvalitetsgranskning](skill:datakvalitetsgranskning) innehåller ett skript som profilerar data och en kvalitetslogg.

Andra exempel är [statistisk analys](skill:statistisk-analys), [kommunanalys](skill:kommunanalys), [utredningsmetodik](skill:utredningsmetodik), [intern kontroll](skill:intern-kontroll), [kompetensförsörjningsanalys](skill:kompetensforsorjningsanalys) och [verksamhetsplanering](skill:verksamhetsplanering). Varje skill har mellan 10 och 14 testfall som beskriver vad ett bra svar ska innehålla och vad det inte får innehålla.

Det finns forskningsstöd för idén att skilja modellens allmänna förmåga från ett externt kunskapslager. Lewis med flera visade att språkmodeller med tillgång till ett externt minne presterade bättre på kunskapsintensiva uppgifter,[@lewis] och Atlas-studien visade att en modell med hämtning kunde överträffa en betydligt större modell i en frågebesvarandeuppgift – med ett kunskapsindex som dessutom kan uppdateras utan att modellen ändras.[@atlas] SkillsBench, som ännu bara finns som preprint, fann att kurerade skills i genomsnitt höjde lösningsgraden från 33,9 till 50,5 procent i 87 uppgifter, och att uppgifter med en till tre skills förbättrades mer än uppgifter med fyra eller fler.[@skillsbench]

## Två kompletterande investeringsstrategier

En organisation kan förbättra sitt AI-stöd på två sätt. Den kan investera i *modellkapacitet*: större modeller, fler licenser, bättre integrationer. Den kan också investera i *strukturerad verksamhetskompetens*: att formulera, testa och förvalta sina arbetsmetoder så att de kan användas av flera modeller.

Strategierna utesluter inte varandra. Men de har olika egenskaper. Modellkapacitet köps ofta in och ändras när leverantören byter version. Strukturerad verksamhetskompetens byggs upp i organisationen och kan i princip följa med till nästa modell.

> [!hypotes] För många vardagliga förvaltningsuppgifter kan en mindre eller billigare modell med en väl förvaltad arbetsmetod ge tillräckligt bra resultat, medan de största modellerna behövs mer sällan. Det prövas i seriens första del och är inte belagt för offentlig förvaltning i allmänhet.

## Öppna standarder och leverantörsoberoende

Om verksamhetskompetensen ska vara en tillgång som organisationen äger, behöver den finnas i ett format som inte låser fast den hos en leverantör. Forskning om molntjänster pekar på standardiserade format och protokoll som ett av de viktigaste skydden mot inlåsning.[@opara]

Agent Skills är ett öppet format: en mapp med en `SKILL.md`-fil, valfria referenser, skript och resurser.[@agentskills] Formatet utvecklades av Anthropic och publicerades som öppen standard,[@anthropic] och stöds i dag av flera AI-miljöer. Model Context Protocol (MCP) är ett öppet protokoll för att koppla AI-assistenter till data och verktyg.[@mcp]

{{figur:plattformar}}
Figur 2. Samma kunskapspaket kan göras tillgängligt i flera AI-miljöer genom öppna format. Stödet varierar mellan plattformarna.

> [!notera] Specifikationen för Agent Skills beskriver mappstrukturen och filens fält, men inte versionshantering, testning eller säkerhetsmodell. Att ett kunskapspaket är versionerat och testat är god praxis som organisationen själv måste bygga upp – formatet garanterar det inte.

Skillverket exporterar samma skills till Claude Code, Codex, Gemini CLI och Microsoft 365 Copilot. Paketen är strukturellt kontrollerade mot respektive plattforms format. Testfallen har däremot hittills bara körts med Claude-modeller via kommandoraden. I Codex, Gemini CLI och Microsoft 365 Copilot är skillsen ännu inte funktionellt testade, och testprotokollen för dem är inte ifyllda. Att formatet är portabelt betyder alltså inte att resultaten är det.

## Möjligheter för kommuner och regioner

G20 beskrev 2023 digital offentlig infrastruktur som delade digitala system som kan byggas på öppna standarder och ge likvärdig tillgång till tjänster.[@g20] EU:s förordning om ett interoperabelt Europa räknar riktlinjer, begreppsramar och dokumenterade tekniska komponenter till återanvändbara interoperabilitetslösningar, och uppmanar offentliga organ att föredra lösningar utan restriktiva licensvillkor.[@interop]

> [!tolkning] Ingen av dessa källor handlar om verksamhetskunskap för AI-assistenter. Men tankefiguren är överförbar: en arbetsmetod för tjänsteskrivelser eller intern kontroll är i stort sett densamma i landets 290 kommuner. Om den formuleras, testas och delas öppet kan den förvaltas gemensamt i stället för att byggas om i varje organisation.

Det skulle kunna ge mindre kommuner tillgång till samma metodstöd som större, och göra det lättare att jämföra och förbättra arbetssätt över organisationsgränser. Det förutsätter dock att någon tar ansvar för förvaltningen.

## Styrning, förvaltning och ansvar

Ett kunskapspaket som används i myndighetsarbete behöver förvaltas som annan verksamhetskritisk dokumentation. Det gäller ägarskap, kvalitetssäkring, versionshantering, källor och uppdateringar. Levitt och March beskrev hur organisationer lär genom att föra in erfarenheter i rutiner – men också att rutiner kan bära med sig fel slutsatser och inaktuell praxis.[@levitt] Feldman och Pentland visade att en nedskriven rutin aldrig är densamma som hur arbetet faktiskt utförs, och att utförandet förändrar rutinen över tid.[@feldman]

{{figur:kretslopp}}
Figur 3. Förvaltning, testning, användning och återkoppling som ett kretslopp med mänskligt ansvar i centrum.

I Skillverket är en del av detta byggt, och en del är fortfarande ambitioner:

- **Byggt:** versionsnummer och ändringslogg för varje skill, källregister med datum för nästa kontroll, riskklass (8 skills har hög, 86 medel och 78 låg risk), testfall som körs som regressionstester och en bevakning som flaggar ändrade källor utan att ändra innehållet automatiskt.
- **Inte byggt:** namngivna ägare per skill, och mänsklig metodgranskning. Ingen av de 172 skillsen är ännu granskad av en namngiven person med relevant kompetens. Statusen "funktionellt testad" bygger på AI-bedömning.

Informationsklassning och behörighetsstyrning ligger utanför kunskapspaketen. De måste hanteras i den miljö där AI-assistenten används. Och ansvaret för beslut ligger kvar hos människor. EU:s AI-förordning kräver för högrisksystem att människor ska kunna utöva effektiv tillsyn och vara medvetna om risken att lita för mycket på systemets resultat.[@aiact]

## Begränsningar och risker

Det finns starka skäl att inte överdriva argumentet.

- **Allt kan inte kodifieras.** Omdöme, relationer och lokal kännedom låter sig inte skrivas ned fullt ut.[@polanyi][@johnson] Ett kunskapspaket stödjer arbetet men ersätter inte erfarna medarbetare.
- **Bättre svar kan öka överförtroendet.** Forskning om automation visar att överförtroende uppstår hos både nybörjare och experter, och inte kan tränas bort.[@parasuraman] En studie av juridiska AI-verktyg med hämtning fann felaktiga svar i 17–33 procent av fallen, trots att leverantörerna påstod motsatsen.[@magesh]
- **Kunskapspaket är en attackyta.** Skills kan innehålla skadliga instruktioner eller skript, och bör bara installeras från betrodda källor.[@anthropic][@sok]
- **Förvaltning kostar.** Längre svar ger högre kostnad per fråga, och varje paket kräver tid för uppdatering och granskning. Den kostnaden finns kvar efter att paketet är skrivet.
- **Evidensbasen är smal.** Skillverkets resultat bygger på AI-bedömning, och den externa forskningen om agent-skills vilar i hög grad på en enda benchmark som ännu inte är färdigpublicerad.[@sok]

## Ett långsiktigt perspektiv

Argyris och Schön skilde mellan lärande som förbättrar en rutin och lärande som ifrågasätter om rutinen alls är rätt.[@argyris] Ett kunskapspaket kan stödja det första: det kan testas, rättas och förbättras. Det andra kräver människor som reflekterar över verksamheten.

Det långsiktiga argumentet är därför inte att organisationer ska automatisera sin kompetens, utan att de ska ta hand om den. AI-modeller kommer att bytas ut flera gånger de kommande åren. En organisation som har formulerat, testat och förvaltat sina arbetsmetoder har något som består efter varje modellbyte.

Skillverket är ett oberoende och öppet experiment, inte ett officiellt initiativ från någon arbetsgivare eller offentlig organisation. Katalogen, testerna och rådata är öppna för granskning – inklusive de resultat som talar emot.
