---
title: Från dokument till AI-anpassad verksamhetskunskap
slug: fran-dokument-till-ai-anpassad-verksamhetskunskap
summary: Ett alternativ till att träna egna AI-modeller är att investera i kvaliteten på den kunskap som modellerna får tillgång till. Om det ger bättre svar är ännu inte prövat. Artikeln diskuterar vad som skiljer källbelagd, strukturerad kunskap från dokument, hur det förhåller sig till RAG och andra etablerade metoder, och vad två öppna verktyg för kunskapspaket kan och inte kan.
---

När en organisation vill att AI ska bli bättre på den egna verksamheten ligger två svar nära till hands: köp en bättre modell eller anpassa en modell med egna data. Ett tredje svar får mindre uppmärksamhet. Organisationen kan förbättra den kunskap som modellen får tillgång till när den svarar.

[Förra artikeln](insikt:verksamhetskompetens-som-digital-infrastruktur) handlade om arbetsmetoder, alltså hur ett arbete görs. Den här handlar om sakuppgifter: vad som gäller, enligt vilken källa, från när och till när. Metoder ändras sällan. Belopp, tröskelvärden och behörighetskrav kan ändras ett visst datum, och ett svar som var rätt i våras kan vara fel i dag.

Frågan är hur organisationer kan göra sådan kunskap tillgänglig för AI så att den är strukturerad, tillförlitlig, går att återanvända och går att förvalta över tid. Artikeln är ett perspektiv. Den bygger på forskning och etablerad praxis, på ett exempel som jag har prövat i praktiken och på två öppna verktyg som jag har utvecklat: [knowledge-kit](https://github.com/baraninja/knowledge-kit) och [knowledge-package-template](https://github.com/baraninja/knowledge-package-template). Verktygen är nya och har inte utvärderats mot andra lösningar. Det som sägs om deras nytta är därför hypoteser.

## Dokument är skrivna för läsare

Det mesta av en organisations kunskap finns i dokument: författningar, handböcker, webbsidor, beslut och promemorior. De är skrivna för att läsas av en människa som förstår sammanhanget och själv kan avgöra vad som är huvudregel, vad som är undantag och vad som har blivit inaktuellt.

Att ge en AI-modell tillgång till dokumenten är enkelt. Det vanligaste sättet kallas *retrieval-augmented generation*, RAG: när en fråga ställs söks relevanta textstycken fram och läggs in i modellens underlag. Tekniken beskrevs 2020, och en av poängerna var att kunskapen kan uppdateras genom att dokumentsamlingen byts ut, utan att modellen tränas om.[@lewis] RAG är i dag standardlösningen för att låta AI svara utifrån en organisations material, och ofta fungerar den bra.

Erfarenheterna visar också var det brister. En studie av tre RAG-system i drift identifierade sju typiska felkällor. Den första är att svaret inte finns i dokumenten alls. De övriga handlar om att rätt stycke inte hittas, inte kommer med i underlaget eller inte används rätt. Författarnas slutsatser var att ett sådant system bara går att validera i drift, att robustheten växer fram över tid och att metadata förbättrar sökningen.[@barnett] En studie av juridiska AI-verktyg med sökning i rättskällor fann att 17–33 procent av svaren innehöll påhittade eller felaktigt underbyggda uppgifter.[@magesh]

Ur en AI-modells perspektiv saknar dokument ofta just det som en erfaren läsare tillför:

- vilket påstående som gäller vid vilken tidpunkt
- vilken källa som väger tyngst när två säger olika saker
- vad som har kontrollerats, av vem och när
- vad dokumenten *inte* besvarar.

En människa hanterar detta med omdöme. En modell kan blanda en gammal och en ny version av samma sida och ändå formulera ett sammanhängande svar.

Med strukturerad verksamhetskunskap menar jag här kunskap som är uppdelad i avgränsade uppgifter, där varje uppgift bär sin egen kvalitetsinformation: en hänvisning till exakt plats i källan, en status för kontrollen mot källan, ett datum då den ska kontrolleras igen och, när det behövs, en giltighetsperiod. Det som skiljer sig från dokument är alltså inte filformatet, utan att kunskapen bär med sig uppgifter om sin egen tillförlitlighet.

{{figur:uppgift}}
Figur 1. En uppgift i ett kunskapspaket. Exemplet kommer från exempelpaketet i knowledge-package-template, som bygger på lagen om allmänna helgdagar.

## Inget nytt koncept, och det är en styrka

Tanken att bryta ned kunskap i kontrollerbara enheter med källor är gammal. Det är värt att säga tydligt, eftersom det finns mycket att lära av föregångarna.

- **Kunskapsteknik.** Expertsystemen på 1970- och 1980-talen byggde på att experters kunskap formaliserades i regler. Arbetet kallades *knowledge engineering*. Redan 1977 beskrev Edward Feigenbaum insamlingen av experternas kunskap som flaskhalsen när sådana system skulle byggas.[@feigenbaum]
- **Wikidata.** Varje påstående i Wikidata kan ha källhänvisningar, och påståenden kan rangordnas. Ett påstående som är känt för att vara fel markeras som föråldrat (*deprecated*), medan ett värde som var rätt tidigare får start- och slutdatum i stället.[@wikidata] Det är nästan exakt den modell som behövs för regler som ändras ett visst datum.
- **Nanopublikationer.** Inom forskningen har man föreslagit att publicera enskilda påståenden tillsammans med deras ursprung och uppgifter om publiceringen.[@groth] FAIR-principerna för forskningsdata kräver att data och metadata har detaljerade uppgifter om ursprung.[@fair]
- **Docs-as-code.** Dokumentation kan skrivas och förvaltas med samma verktyg som programkod: versionshantering, granskning av ändringar och automatiska kontroller.[@docsascode]
- **Skapa en gång, publicera överallt.** Den amerikanska radion NPR beskrev 2009 hur innehåll som hålls skilt från presentationen kan återanvändas i många kanaler från ett och samma förråd.[@cope]
- **Regler som kod.** OECD har beskrivit hur regler kan formuleras i en officiell version som både människor och maskiner kan läsa.[@mohun] Programspråket Catala har använts för att skriva skatte- och bidragsregler som körbar kod.[@catala]

> [!tolkning] Ett kunskapspaket, som begreppet används här, är en kombination av de här idéerna: avgränsade, källbelagda uppgifter som i Wikidata, förvaltade som kod och publicerade i flera kanaler från samma förråd. Det nya är i bästa fall kombinationen och att kanalerna nu också är AI-miljöer, via Agent Skills och Model Context Protocol (MCP). Något nytt angreppssätt är det inte.

Paketet ligger mellan vanlig vägledning och regler som kod. De flesta uppgifter är text med källor. Ett fåtal regler, till exempel en beloppsgräns som gäller från ett visst datum, kan göras beräkningsbara. Verktygen som beskrivs längre fram lagrar sådana värden strukturerat men räknar inte ut regler. Resten blir kvar som text, eftersom de flesta frågor i verksamheten inte går att reducera till en regel.

{{figur:spektrum}}
Figur 2. Fyra sätt att ge AI tillgång till verksamhetskunskap. De utesluter inte varandra.

## Ett komplement till RAG, inte ett alternativ

Det vore fel att ställa kunskapspaket mot RAG. Ett paket kan vara den dokumentsamling som RAG söker i. Ett litet paket kan också läggas in i sin helhet i modellens underlag. En jämförande studie fann att modeller med långt sammanhang i genomsnitt svarade bättre än RAG när resurserna räckte till, medan RAG var mycket billigare.[@li] Ett paket med några hundra uppgifter kan rymmas i sin helhet, ett arkiv med tiotusentals sidor kan det inte. Ett tredje sätt är att ett verktyg söker i paketet och lämnar uppgifterna med källor och status till modellen, vilket är vad en MCP-server gör.

Det finns också automatiska sätt att strukturera dokument. Microsofts GraphRAG låter en språkmodell bygga en kunskapsgraf ur texterna, vilket enligt författarna förbättrar svaren på frågor som kräver överblick över hela samlingen.[@graphrag] Grafen är då framtagen av en modell, inte kontrollerad mot källorna. Ett kunskapspaket är mindre och dyrare att bygga, men varje uppgift redovisar om och hur den har kontrollerats mot källan, och citaten kontrolleras automatiskt mot källans text. Teknikerna kan kombineras, så att automatiskt framtagna påståenden blir förslag som kontrolleras innan de förs in.

Det mest belysande exemplet från offentlig sektor är brittiska GOV.UK Chat, en AI-assistent som bara svarar utifrån vägledningen på GOV.UK. Den bygger på RAG, och utvecklarna har lagt till metadata och rangordning som gynnar auktoritativa och aktuella sidor.[@govuk-dev] I den senaste redovisade utvärderingen ökade andelen svar som bedömdes som korrekta från 76 till 90 procent. Ett svar räknades som korrekt bara om det uppfyllde alla krav som ställs på publicerat innehåll.[@govuk-chat]

> [!tolkning] GOV.UK Chat visar två saker. Väl förvaltat innehåll med metadata om aktualitet var en del av lösningen, inte ett alternativ till RAG. Och även med en mycket genomarbetad offentlig webbplats som underlag uppfyllde vart tionde svar inte kraven.

Det finns få studier som jämför ett kuraterat underlag med råa källor. En japansk studie av en chattbot för cancerinformation fann färre påhittade uppgifter när svaren byggde på en expertgranskad källa än när de byggde på webbsökning. På frågor som källan inte täckte avböjde chattboten oftare att svara.[@nishisako] Det är en studie inom ett område, men den pekar på en avvägning som kan gälla mer generellt: ett avgränsat underlag ger färre felaktiga svar men också färre svar.

### Varför inte träna en egen modell?

Att finjustera en modell med egna data är ett annat sätt att föra in kunskap. Forskningen tyder på att det passar dåligt för sakuppgifter. En jämförelse fann att RAG gav bättre resultat än finjustering, både för kunskap som modellen hade sett under träningen och för helt ny kunskap.[@ovadia] En annan studie fann att modeller lär sig ny faktakunskap långsamt genom finjustering, och att de blir mer benägna att hitta på när de väl har lärt sig den.[@gekhman] Finjustering lämpar sig bättre för form och beteende än för uppgifter som ändras ett visst datum. En uppgift i en modells vikter går inte heller att spåra till en källa eller rätta utan ny träning.

Det stöder artikelns utgångspunkt, men det visar inte att ett kunskapspaket ger bättre svar än välskötta dokument. Den frågan är obesvarad, och jag återkommer till hur den kan prövas.

## Ett exempel: information om vägar till arbete i Sverige

Ett område där behovet blir tydligt är information om reguljära migrationsvägar, alltså de lagliga vägarna till arbete och studier i Sverige för personer från länder utanför EU.

Delegationen för migrationsstudier (Delmi) publicerade i december 2026 en rapport om hur reguljära vägar organiseras och hur information om dem förmedlas i Pakistan, Uzbekistan och Irak, och vad det innebär för Sverige.[@delmi] Studien bygger på 29 intervjuer med 48 personer hos myndigheter, organisationer och rådgivningscenter i de tre länderna och i Sverige. Den är inte utformad för att mäta effekter, och potentiella migranter intervjuades inte. Rapporten beskriver ändå informationsproblemet konkret.

- **Informationen är utspridd.** "I Sverige är ansvar och information fördelade mellan flera aktörer", och mellan systemen i Sverige och i ursprungsländerna saknas "en varaktig länk som samlar verifierade möjligheter".[@delmi]
- **Reglerna ändras.** Lönekravet för arbetstillstånd höjdes till 90 procent av medianlönen den 1 juni 2026, med 75 procent för ett tjugotal bristyrken, och möjligheten till spårbyte avskaffades den 1 april 2025. Delmi konstaterar, utifrån en intervju med ett rådgivningscenter i Bagdad, att ändrade viseringsregler, antagningskrav och migrationspolitiska förutsättningar gör "uppdatering och källkontroll till en del av själva rådgivningspraktiken".[@delmi]
- **Målgrupperna behöver olika information.** Ett center i Erbil beskrev hur innehållet skiljer sig helt mellan ungdomscenter på landsbygden och universitet: "informationen [måste] verkligen skräddarsys till olika demografiska grupper".[@delmi]
- **Rådgivningen behöver aktuellt underlag.** "Utan aktuell information om arbetsgivare, program, kvalifikationskrav och ansökningsvägar stannar rådgivningen dock ofta vid generell orientering."[@delmi-pb] Rapporten rekommenderar att en nationell strategi klargör vilka aktörer som ansvarar för att rådgivare i tredjeland får aktuell information om svenska regler och krav.[@delmi]

Rapportens huvudpoäng är lika viktig. Information är mest användbar när den är kopplad till faktiska möjligheter till arbete eller studier, och den "kan inte kompensera för begränsade, selektiva eller svåråtkomliga migrationsvägar". Delmi skriver att behovet "inte främst [är] fler fristående informationsinsatser, utan en varaktig institutionell länk mellan aktörer i Sverige och ursprungsländerna".[@delmi][@delmi-pb] Rapporten tar inte upp AI eller chattbotar.

> [!notera] Delmi har inte bedömt eller rekommenderat någon teknisk lösning. Rapporten används här för att beskriva problemet, inte som stöd för att lösningen nedan fungerar.

### Idén: ett underlag för flera målgrupper

Det som gör exemplet intressant är att samma sakuppgifter behövs av många. En potentiell migrant vill veta vilken väg som passar. En arbetsgivare vill veta vad en anställning kräver. En rådgivare i Bagdad eller Tasjkent behöver aktuella uppgifter om svenska regler. En handläggare behöver kunna kontrollera vad som sades och på vilken grund. I dag hämtar var och en uppgifterna från Migrationsverket, Socialstyrelsen, Svenska institutet och andra källor, och sammanställer dem själv.

Idén är att bygga ett gemensamt, källbelagt kunskapsunderlag om vägarna och låta flera tjänster läsa från det:

- en publik vägledning på flera språk
- AI-stöd för potentiella migranter, där svaren hänvisar till uppgifterna och deras källor
- kunskapsstöd för arbetsgivare och rekryterare
- stöd för rådgivare, myndigheter och andra organisationer
- ett granskningsverktyg där sakkunniga kontrollerar och rättar uppgifterna.

{{figur:ettunderlag}}
Figur 3. Ett gemensamt kunskapsunderlag kan läsas av flera tjänster för olika målgrupper. Sakkunnigas bedömningar går tillbaka till underlaget, inte till varje tjänst för sig.

Jag har prövat idén i ett prototypprojekt, Legal Pathways, om första arbetstillstånd i Sverige och om legitimation för några reglerade yrken. Koden är inte publik, och prototypen är inte en färdig tjänst. Den tyder ändå på att angreppssättet går att genomföra, och den visar var svårigheterna ligger:

- **Datum var svårare än innehållet.** För lönekravet avgör beslutsdatumet om kravet gäller, medan ansökningsdatumet avgör beloppet. Sådana regler blev beräkningsbara regler i stället för fritext, så att svaret blir rätt även för den som frågar om ett ärende som redan är inlämnat.
- **Källornas egen text behövs.** AI-agenternas verktyg för att hämta webbsidor lämnar ofta sammanfattningar i stället för källans text, och vissa myndigheters webbplatser stoppar automatisk hämtning. Kontrollen behöver därför göras mot sparade kopior av källornas text.
- **Källorna säger ibland olika saker.** En myndighets vägledning kunde avvika från lagtexten. Sådana konflikter behövde redovisas öppet i stället för att lösas i tysthet.
- **Förvaltningen är huvudarbetet.** Reglerna ändrades flera gånger under 2025 och 2026. Varje ändring kräver att berörda uppgifter kontrolleras igen.
- **Mänsklig granskning är flaskhalsen.** Agenterna kunde kontrollera många uppgifter mot källorna. Bara en liten del hann granskas av en människa, och den skillnaden behöver synas i varje svar.

> [!hypotes] Ett gemensamt underlag kan minska risken att webbvägledningen, chattboten och rådgivarnas material säger olika saker, och göra att en regeländring bara behöver föras in på ett ställe. Det har inte undersökts.

Lika viktigt är vad ett sådant underlag inte kan göra. Det skapar inga nya vägar och ingen matchning mellan arbetsgivare och arbetssökande, och det ersätter inte den institutionella länk som Delmi efterlyser. Det löser inte heller förtroendeproblemet. Delmi konstaterar att informella källor, som nätverk av familj och tidigare migranter och ibland smugglare, kan uppfattas som mer trovärdiga än officiella kanaler, och att informationen därför "behöver vara mer än korrekt": den behöver också vara anpassad till situationen, uppdaterad och kopplad till möjligheter som känns verkliga.[@delmi] Erfarenheterna av AI-chattbotar på området är dessutom blandade. Finska Migrationsverket stängde sin chattbot 2024 med motiveringen att den inte kunde möta kundernas behov.[@migri]

## Från exempel till verktyg

Knowledge-kit och knowledge-package-template är ett försök att göra arbetssättet återanvändbart inom andra områden. Båda är publika på GitHub och kan användas av vem som helst.

**Mallen** beskriver formatet. Ett paket är en mapp med vanliga textfiler: ett manifest som säger vad paketet täcker och inte täcker, ett källregister, en fil per uppgift och anteckningar om öppna frågor, källkonflikter och sådant som ska bevakas. Det följer med ett litet exempelpaket om allmänna helgdagar. Mallen har licensen CC0, så den som skapar ett paket väljer själv licens för innehållet.[@kpt]

**Verktygslådan** innehåller det som behövs för att arbeta med paketen:[@kk]

- kommandot `kp`, som kontrollerar paketet, hämtar källornas text, letar upp varje citat i den och bygger en versionsmärkt utgåva
- en MCP-server som bara kan läsa, med fyra verktyg: information om paketet, sökning, en enskild uppgift och en enskild källa
- en granskningswebb där en sakkunnig markerar varje uppgift som Stämmer, Fel eller Oklart utan att behöva redigera några filer
- en återkommande kontroll som tar fram de källor som ska kontrolleras igen och låter en AI-agent jämföra uppgifterna med källornas aktuella text; ändringar i sak blir förslag till en människa
- färdiga leveransformer: en skill för Microsoft 365 Copilot, ett plugin för Claude Code och en MCP-server att driva på egen server
- skills för Claude Code som stöder varje steg, från ett första utkast till underhåll.

Tre begrepp hålls isär i formatet. Kontrollen mot källan säger vad en AI-agent eller människa såg när uppgiften jämfördes med källan. Den mänskliga granskningen gäller en viss version av uppgiften, och en ändring i påståendet eller källhänvisningen kräver en ny granskning. Granskningsdatumet säger när uppgiften ska kontrolleras igen, inte att den har slutat gälla.

Den sakkunniga behöver inte vara AI-utvecklare. Granskningen sker i en webbläsare, och resultatet är en fil med bedömningarna. Den som förvaltar paketet för in dem efter att först ha sett vad som skulle ändras, och ingen bedömning skriver över en annan.

> [!notera] Verktygen är nya. Båda kodförråden skapades i december 2026, och kommandot `kp` har version 0.1.9. De automatiska testerna av verktygen går igenom, och verktygen har prövats i några egna testpaket. Gränssnitt och skills är på svenska. Sökningen bygger på ord och ordformer, inte på semantisk sökning. Citatkontrollen säger att citatet finns i källans text, inte att påståendet följer av det. Granskarens namn kontrolleras inte. Copilot-leveransen är kontrollerad mot plattformens format men inte provad i Copilot. Ingen har jämfört svarens kvalitet med och utan ett paket.

## Var det kan passa i kommuner och regioner

Angreppssättet passar bäst där sakuppgifter är många, ändras återkommande, kommer från flera källor och efterfrågas av olika målgrupper. Några exempel från kommuner och regioner:

- **Arbetsgivarpolitik.** Bestämmelser i kollektivavtal och lagar, och vad som ändras efter en avtalsrörelse. Chefer, HR och fackliga företrädare behöver samma uppgifter för olika syften.
- **Offentlig upphandling.** Tröskelvärden som EU-kommissionen vanligtvis ändrar vartannat år, regler om direktupphandling och vägledning från flera myndigheter.
- **Kompetensförsörjning.** Behörighetskrav, legitimationsvägar och stöd för omställning och studier, som ändras med politiska beslut.
- **Informationssäkerhet.** Föreskrifter och krav som har ändrats i snabb takt de senaste åren, och som både verksamheten och leverantörerna behöver känna till.
- **Krisberedskap.** Ansvar och skyldigheter enligt lag och avtal, där uppgifterna måste vara rätt just när de behövs.
- **Kommunal ekonomi.** Skatteunderlagsprognoser, utjämningssystemet och regler för budget och redovisning, med uppgifter som gäller ett visst år.

Paketen kan delas mellan organisationer. Ett gemensamt paket om lagar och avtal kan kompletteras med ett lokalt om egna riktlinjer, på samma sätt som [förra artikeln](insikt:verksamhetskompetens-som-digital-infrastruktur) beskrev för arbetsmetoder. Upphovsrätten behöver hanteras. Lagtext och myndighetsbeslut är fria enligt 9 § upphovsrättslagen, men för rapporter och annat material gäller utgivarens villkor, och citaten bör hållas korta.

## Kostnader, risker och när det inte är rätt väg

**Förvaltningen kostar.** Samma flaskhals som i expertsystemen gäller: kunskapen måste hämtas fram, kontrolleras och hållas aktuell. AI-agenter kan göra en stor del av kontrollen mot källorna, men den mänskliga granskningen går inte att automatisera bort. Ett paket som ingen förvaltar blir sämre än dokumenten det byggde på, eftersom det ser mer tillförlitligt ut än det är.

**Uppdelningen kan tappa sammanhang.** En uppgift som lyfts ur sitt sammanhang kan bli missvisande. Bedömningar som ska ta hänsyn till den enskildes situation går inte att skriva som uppgifter, och de bör markeras som just bedömningar som myndigheten gör.

**Status kan uppfattas som garanti.** "Kontrollerad mot källan av AI-agent" kan läsas som om uppgiften är granskad. Skillnaden mellan agentens kontroll och mänsklig granskning måste synas i varje svar, och ingen av dem betyder att myndigheten står bakom uppgiften.

**Paketet är inte källan.** Ett paket som någon annan än den ansvariga myndigheten har byggt är en sammanställning, inte ett officiellt besked. Det måste framgå, och det är ett skäl till att paketet bör förvaltas av, eller tillsammans med, dem som äger källorna.

Det finns också situationer där ett kunskapspaket inte är rätt lösning:

- när kunskapen är liten och stabil, så att välskötta dokument räcker
- när kunskapen främst är erfarenhet och omdöme, som inte låter sig skrivas ned som uppgifter
- när frågorna kräver överblick över stora textsamlingar, där RAG eller GraphRAG passar bättre
- när ingen har mandat och tid att förvalta paketet.

## Vad som behöver prövas

Den centrala frågan är om strukturerad, källbelagd kunskap ger bättre svar än samma källor som vanliga dokument. Ett rimligt försök skulle låta samma modeller besvara samma frågor under fem villkor:

1. utan kunskapsstöd
2. med de ursprungliga dokumenten, via RAG eller i sin helhet
3. med samma uppgifter som i paketet, men som löpande text utan status, datum och källhänvisningar
4. med kunskapspaketet via MCP eller i sin helhet
5. med paketet och uttryckliga regler för hur status och datum ska redovisas.

Jämförelsen mellan villkor 3 och 4 skiljer effekten av strukturen från effekten av urvalet.

Frågorna bör innehålla frågor som underlaget inte täcker, för att mäta om modellen avstår, och frågor om regler som nyligen har ändrats, för att se om modellen håller sig till rätt datum. Svaren kan bedömas påstående för påstående mot källorna, på samma sätt som etablerade mått för faktaprecision,[@factscore] och källhänvisningarna kan kontrolleras för sig.[@alce] Sakkunniga bör bedöma ett urval, och kostnaden för att bygga och förvalta paketet bör redovisas. Utan den siffran går det inte att avgöra om förbättringen är värd priset.

Migrationsvägarna är ett bra testområde, eftersom reglerna ändras ofta och ett fel får verkliga konsekvenser.

## Öppna frågor

- **Vem ska äga ett gemensamt paket** när källorna tillhör en myndighet men behovet finns hos många?
- **Hur små ska uppgifterna vara** för att gå att kontrollera utan att tappa sitt sammanhang?
- **Kan mänsklig granskning skalas upp**, och vad ska ett svar säga om de uppgifter som ingen människa har granskat?
- **Hur hittar och litar organisationer på varandras paket?** Det kan kräva register, signering och gemensamma regler för kvalitet.
- **Ger strukturen bättre svar?** Det är den empiriska frågan som avgör om investeringen lönar sig.

Argumentet i artikeln är därför försiktigt. Organisationer som vill göra AI bättre på sin verksamhet har ett alternativ till att träna egna modeller: att ta hand om den kunskap som modellerna läser. Hur stor skillnaden blir i praktiken är en öppen fråga. Svaret avgör hur mycket det är värt att investera i kunskapen.

Skillverket är ett oberoende och öppet experiment, inte ett officiellt initiativ från någon arbetsgivare eller offentlig organisation. Knowledge-kit och knowledge-package-template är öppna för granskning och vidareutveckling.
