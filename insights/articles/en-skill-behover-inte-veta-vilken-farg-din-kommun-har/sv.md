---
title: En skill behöver inte veta vilken färg din kommun har
slug: en-skill-behover-inte-veta-vilken-farg-din-kommun-har
summary: Gemensamma metoder behöver inte ge generiska resultat. Genom att skilja mellan metod, kunskap, design och grafisk identitet kan organisationer återanvända AI-skills och samtidigt anpassa resultaten till sina egna förutsättningar. Microsoft 365 Copilot är ett konkret exempel, men principen gäller oavsett leverantör.
---

Tänk dig att Sveriges 290 kommuner vill använda samma AI-skill för att göra en konsekvensanalys. Var och en har sin egen grafiska profil, med egna färger, typsnitt och dokumentmallar. Behöver de därför 290 olika versioner av samma skill?

Knappast.

En bra metod för konsekvensanalys behöver inte veta vilken färg kommunens logotyp har. Den behöver däremot veta vilka perspektiv som ska belysas, hur underlaget ska värderas och hur slutsatserna ska kvalitetssäkras. Hur resultatet sedan ser ut är en annan fråga.

Det är en av grundtankarna bakom Skillverket. Många av skillsen är generiska och organisationsoberoende, och det är ett medvetet val. Genom att skilja mellan metod, kunskap, visuell design och grafisk identitet kan organisationer återanvända gemensamma metoder utan att ge upp sin egen identitet. Utvecklingen i bland annat Microsoft 365 Copilot är ett exempel på hur delarna kan börja samverka.

Att en skill är generisk betyder inte att den behöver vara enkel. En organisationsoberoende metodskill kan innehålla avancerade arbetssätt, detaljerade kvalitetskrav och omfattande sakkunskap om hur en uppgift ska genomföras. Det generiska ligger i att metoden inte är bunden till en viss organisation, inte i att den saknar djup.

## Fyra byggstenar

Den här artikeln utgår från fyra byggstenar som svarar på var sin fråga.

| Byggsten | Fråga |
|---|---|
| Metodskill | Hur ska arbetet genomföras? |
| Kunskapspaket | Vilken kunskap och vilka källor ska arbetet bygga på? |
| Designskill | Hur ska resultatet kommuniceras visuellt? |
| Grafisk profil | Hur ska resultatet följa organisationens grafiska identitet? |

En **metodskill** beskriver ett arbetssätt. Skillverkets [konsekvensanalys](skill:konsekvensanalys) går till exempel igenom berörda grupper, ekonomiska och rättsliga konsekvenser, fördelningseffekter, alternativ och osäkerheter. Den säger ingenting om färger eller typsnitt.

Ett **kunskapspaket** innehåller de sakuppgifter arbetet ska bygga på, med källor, giltighetstider och granskningsstatus. [Artikeln om kunskapspaket](insikt:fran-dokument-till-ai-anpassad-verksamhetskunskap) beskriver hur sådana paket kan förvaltas med verktyget knowledge-kit och användas av både människor och AI-system.

En **designskill** beskriver hur ett resultat blir begripligt och tillgängligt: hur en presentation byggs upp, vilket diagram som passar vilka data och hur kontrast och läsordning kontrolleras. Skillverkets [presentationsdesign](skill:presentationsdesign) och [statistikvisualisering](skill:statistikvisualisering) är sådana skills.

En **grafisk profil** innehåller organisationens egna färger, typsnitt, logotypregler och mallar. Microsoft 365 har en närliggande funktion som heter Brand Kit. I Skillverket gör skillen [grafisk profil](skill:grafisk-profil) om en organisations grafiska manual till designtokens, det vill säga namngivna värden för färger, typsnitt och mått i en JSON-fil som de visuella skillsen kan läsa.

En skill behöver alltså inte lösa hela arbetsuppgiften på egen hand. En av möjligheterna med Agent Skills är att flera specialiserade skills kan komplettera varandra. Metodskillen bidrar med analysmetoden, designskillen med principerna för visuell kommunikation och den grafiska profilen med organisationens identitet, medan kunskapspaketet ger sakuppgifterna. Det är kombinationen som skapar det verksamhetsanpassade stödet. Hur väl skills kan kombineras skiljer sig dock mellan AI-miljöer, vilket beskrivs längre fram.

{{figur:byggstenar}}
Figur 1. Fyra byggstenar som kombineras till ett resultat. Exemplen är hämtade från Skillverket och Microsoft 365. Uppgifterna om vem som äger byggstenarna är ett förslag, inte en beskrivning av hur någon organisation arbetar i dag.

Artikeln [Verksamhetskompetens som digital infrastruktur](insikt:verksamhetskompetens-som-digital-infrastruktur) beskriver hur en organisation kan äga och förvalta sina arbetsmetoder oberoende av AI-modell. Artikeln om kunskapspaket beskriver hur kunskap kan förvaltas oberoende av AI-applikation. Den här artikeln lägger till de två visuella byggstenarna och visar hur gemensamma metoder kan kombineras med lokala förutsättningar och grafisk identitet. Tillsammans beskriver artiklarna en modell där varje del har ett eget syfte, en egen ägare och en egen takt för förändring.

## Tre kommuner, en metod

Tänk dig tre fiktiva kommuner, A, B och C, som ska presentera en konsekvensanalys för sina nämnder om en ändrad regel för skolskjuts. Alla tre använder samma metodskill för konsekvensanalys, ett gemensamt kunskapspaket om den nationella regleringen och samma designskill för presentationer. Det gemensamma kunskapspaketet kompletteras med respektive kommuns lokala skolskjutsreglemente, verksamhetsdata och ekonomiska förutsättningar. Kommun A har en grafisk profil med petrolblått, kommun B en med ockra och kommun C en med mörkblått.

{{figur:tre-kommuner}}
Figur 2. Tre fiktiva kommuner delar metod, nationell kunskap och design men har egna lokala underlag och grafiska profiler. Presentationerna får samma struktur men egna slutsatser och eget utseende. Konceptuell illustration.

Kommunerna behöver alltså inte komma fram till samma slutsatser. Deras förutsättningar skiljer sig åt. En ändrad skolskjutsregel kan till exempel få helt olika ekonomiska och praktiska konsekvenser i en glesbygdskommun och i en tätortskommun, även när konsekvenserna analyseras med samma metod. Däremot kan kommunerna använda samma metod för att komma fram till välgrundade slutsatser, redovisa dem på ett jämförbart sätt och presentera dem i sin egen grafiska identitet.

Resultatet blir tre presentationer med samma struktur. Var och en inleds med de viktigaste konsekvenserna och osäkerheterna, redovisar alternativen och visar kostnaderna i diagram som är valda efter vad de ska visa. Men innehållet bygger på kommunens eget underlag, och färger, typsnitt, logotyp och mall är kommunens egna.

Det intressanta är vad som händer när något ändras. Om den nationella regleringen ändras uppdateras det gemensamma kunskapspaketet, och om en kommun ändrar sitt reglemente uppdateras kommunens lokala underlag. Om metoden förbättras, till exempel med en tydligare analys av barnets bästa, ändras metodskillen. Och om kommun B byter grafisk profil ändras bara profilen. I samtliga fall kan förändringen i första hand hanteras i den berörda byggstenen, utan att de övriga behöver skrivas om från grunden. Kombinationen kan däremot behöva kvalitetssäkras på nytt.

## Vad separationen ger

Uppdelningen kan ge flera fördelar:

- **Stöd efter uppgift.** Användaren kan sätta samman de byggstenar som den aktuella uppgiften kräver, i stället för att leta efter en skill som gör allt.
- **Återanvändning.** Samma metod kan användas av många organisationer och i flera AI-miljöer, eftersom den inte är bunden till någon särskild profil.
- **Mindre dubbelarbete.** Instruktioner om färger och typsnitt behöver inte skrivas in i varje skill, och en metod behöver inte kopieras för varje profil.
- **Förändring där den hör hemma.** Metoden, kunskapen, designprinciperna och profilen kan få nya versioner i sin egen takt.
- **Tydligare testning.** En metodskill kan testas på om analysen blir korrekt och fullständig, och en profil på om färgerna har tillräcklig kontrast. Det blir lättare att se vad ett fel beror på. Men när metodskillen kombineras med ett kunskapspaket, en designskill och en grafisk profil behöver även helheten fungera. Modularitet förenklar kvalitetssäkringen, men ersätter den inte.
- **Tydligare ansvar.** Sakkunniga kan ansvara för metoder och kunskap, kommunikatörer för den grafiska profilen, IT för distributionen och verksamhetsutvecklare för hur byggstenarna kombineras.

> [!tolkning] Den sista punkten är kanske den viktigaste. En skill som blandar analysmetod, designråd och en viss kommuns färger blir svår att förvalta, eftersom ingen enskild funktion äger hela innehållet. När varje byggsten har en tydlig ägare kan den som kan mest om innehållet också ansvara för det.

## Var gränsen går

Separationen betyder inte att metodskillen ska vara likgiltig för hur resultatet presenteras. Vissa presentationskrav följer av metoden själv. I Skillverkets konsekvensanalys inleds till exempel standardleveransen med en sammanfattning av de viktigaste konsekvenserna och osäkerheterna, och skillen anger att resultatet ska redovisas som intervall i stället för som punktvärden när underlaget är osäkert. Det är inte designval. Det är krav som behövs för att analysen ska bli rätt förstådd.

Gränsen går alltså mellan **metodologiskt motiverade presentationskrav** och **organisationsspecifika eller rent estetiska val**. Krav på begriplighet, informationsstruktur, relevanta diagram och redovisning av osäkerhet hör hemma i metoden. Allmänna principer för presentationer, diagram och tillgänglighet hör hemma i en designskill. Färger, typsnitt, logotyper och mallar hör hemma i den grafiska profilen.

Alla fall är inte lika tydliga. Tillgänglighet är en grundläggande designprincip och i vissa sammanhang också ett rättsligt krav. För offentliga aktörer gäller till exempel lagen om tillgänglighet till digital offentlig service för webbplatser, mobilappar och dokument som publiceras där, men allt internt material omfattas inte.[@digg-dos][@dos-lagen] En grafisk profil kan samtidigt innehålla färger eller färgkombinationer som inte ger tillräcklig kontrast. Skillverkets skill för grafisk profil kontrollerar profilens färger mot kontrastkraven i WCAG 2.2 och föreslår justeringar, men organisationen beslutar själv. Kontrasten är bara en del av tillgängligheten. Rubrikstruktur, läsordning, alternativtexter och mycket annat avgör också om ett dokument eller en presentation är tillgänglig, och en godkänd färgkontroll innebär inte att materialet uppfyller alla rättsliga krav.

## Microsoft 365 Copilot som exempel

Microsoft 365 Copilot är ett aktuellt exempel på hur byggstenarna kan börja samverka. Den här genomgången bygger på Microsofts dokumentation som den såg ut i december 2026. Funktionerna ändras snabbt.

Ett **Brand Kit** kan enligt Microsoft innehålla logotyper, färgpaletter, typsnitt, bilder och mallar.[@ms-brandkit-gov] Brand Kits och skills i Copilot i PowerPoint blev allmänt tillgängliga i september 2026 för användare med licens för Microsoft 365 Copilot.[@ms-ga] Varumärkesansvariga kan dela skills med organisationen genom ett Brand Kit, och användaren kan välja ett Brand Kit och sedan lägga till skills i samma arbetsflöde.[@ms-brandskill] Det liknar en kombination av designskill och grafisk profil.

Tre funktioner är särskilt intressanta för frågan om hur strikt profilen ska styra:

- **Strikt efterlevnad.** Den som äger ett Brand Kit eller är varumärkesansvarig kan begränsa Copilot till mallens godkända layouter. Copilot lägger då inte till eller tar bort platshållare och skapar inga egna layouter. Med inställningen avstängd kan Copilot vara mer kreativ men använder fortfarande profilens färger, typsnitt och resurser. Användarna kan inte ändra inställningen.[@ms-mallinst]
- **Instruktioner i talaranteckningar.** Copilot läser instruktioner i mallens talaranteckningar varje gång en presentation skapas utifrån mallen. Microsoft kallar funktionen *note steering*.[@ms-mallinst]
- **Exempelbilder.** Copilot utgår i första hand från mallens exempelbilder och använder mallens bildbakgrunder (slide masters) bara när exempelbilderna inte räcker.[@ms-onbrand] En befintlig mall med få exempelbilder kan alltså behöva kompletteras för att fungera bra med Copilot.

Skills i Copilot Chat och Copilot i PowerPoint följer formatet i den öppna standarden Agent Skills, med en fil som heter SKILL.md.[@ms-createskills][@ms-pptskills][@agentskills] Det gör det i princip möjligt att använda samma generiska skill i Copilot och i andra AI-miljöer. Men stödet skiljer sig mellan olika delar av Copilot. I PowerPoint stöds till exempel inte bilder och PDF-filer i skillens kompletterande filer,[@ms-pptskills] medan Copilot Chat tar emot fler filtyper och kan köra skript, men skripten har ingen nätverksåtkomst utom när en webbläsare används.[@ms-chatskills] En skill som fungerar i Copilot Chat fungerar därför inte nödvändigtvis i PowerPoint.

> [!notera] Flera frågor är inte besvarade i den dokumentation som har gått att hitta. Det framgår inte hur Copilot prioriterar när en skill, ett Brand Kit, mallen och talaranteckningarna ger motstridiga instruktioner. Det framgår inte heller om Brand Kits och skills har särskilda begränsningar för EU eller för vissa språk, eller om skript i skills för PowerPoint körs. Microsofts sidor anger också olika uppgifter om vilka versioner av PowerPoint som stöds.

Det finns ännu få belägg för hur väl kombinationen fungerar. Microsofts egna demonstrationer och vägledningar beskriver hur funktionerna ska användas, men de är inga utvärderingar. Att representativa, ifyllda exempelbilder ger bättre resultat än tomma mallar är förenligt med Microsofts dokumentation om att Copilot utgår från exempelbilderna. I kommentarer till Microsofts blogginlägg har två användare rapporterat att knappen för Brand Kit hade försvunnit ur gränssnittet.[@ms-ga] Sådana självrapporterade erfarenheter säger något om att funktionen är ny, men inget om hur väl den fungerar i allmänhet. Någon oberoende jämförelse av exempelbilder eller av hur strikt styrning påverkar den visuella kvaliteten har inte gått att hitta.

## Samma princip i andra miljöer

Den här artikeln är inte en produktguide för Microsoft 365 Copilot. Samma uppdelning går att göra i andra AI-miljöer, eftersom flera av dem stöder Agent Skills och kan använda flera skills samtidigt.

- **Claude.** Anthropic beskriver att skills kan kombineras och att Claude själv avgör vilka som behövs för en uppgift.[@claude-skills] Ägare av organisationer med Team- eller Enterpriseabonnemang kan göra skills tillgängliga för alla användare.[@claude-help] Anthropics egen exempelsamling innehåller en skill som bara tillämpar Anthropics färger och typsnitt, alltså en ren grafisk profil, och separata skills för generisk design.[@anthropic-skills]
- **Claude Code.** Skills kan installeras centralt för en organisation, för en användare eller för ett projekt. Dokumentationen anger vilken som gäller när två skills har samma namn, och att användaren kan ladda flera skills i samma meddelande.[@cc-skills]
- **Codex och ChatGPT.** OpenAI anger att skills bygger på den öppna standarden, och ChatGPT kan använda en eller flera skills när de behövs.[@openai-skills][@chatgpt-skills]
- **Gemini.** Sedan hösten 2026 kan skills i Gemini-appen och Google Workspace byggas med SKILL.md, och flera skills kan användas i samma fråga.[@google-skills]

En organisation kan alltså paketera sin grafiska profil som en egen skill, med designtokens, mallar och regler, och kombinera den med generiska metod- och designskills. För själva designtokens finns ett leverantörsoberoende format: W3C:s gemenskapsgrupp för designtokens publicerade 2025 en första stabil version av ett filformat för att utbyta färger, typsnitt och mått mellan verktyg.[@dtcg] Det är dock en rapport från en gemenskapsgrupp, inte en W3C-standard.

> [!notera] Standarden Agent Skills garanterar inte att alla AI-miljöer stöder samma kombinationer, filtyper eller sätt att prioritera instruktioner. Specifikationen beskriver hur en skill ska se ut men inte vad som gäller när två skills ger motstridiga instruktioner, och den lämnar uttryckligen flera val till dem som bygger AI-miljöerna.[@agentskills][@agentskills-klient] Dokumentationen för Claude Code och Codex beskriver vad som händer när två skills har samma namn. Ingen av de genomgångna källorna från Anthropic, OpenAI eller Google beskriver vad som gäller när två skills säger emot varandra. Anthropics dokumentation om instruktionsfiler för Claude Code säger att Claude kan välja godtyckligt mellan två instruktioner som motsäger varandra.[@cc-memory]

Den avsedda prioriteringen behöver därför skrivas in i skillsen själva. En designskill kan till exempel ange att organisationens mall och grafiska profil ska gå före skillens egna standardval. Det gör den avsedda ordningen tydligare, men garanterar inte att AI-systemet alltid följer den. Kombinationen behöver alltså också prövas i den AI-miljö där den ska användas.

En enkel prioriteringsprincip kan se ut så här:

1. Metodologiska krav ska inte åsidosättas av estetiska preferenser.
2. Tillämpliga tillgänglighetskrav ska inte åsidosättas av grafiska riktlinjer.
3. Organisationens godkända grafiska profil går normalt före designskillens neutrala standardval.

Det är en rekommenderad designprincip för den som skriver skills, inte en teknisk ordning som AI-miljöerna upprätthåller av sig själva.

## Så ser det ut i Skillverket

En genomgång av Skillverkets skills visar att mycket av uppdelningen redan finns. Skillstandarden skiljer mellan metodskills, som beskriver arbetssättet, och produktionsskills, som producerar filen, och anger att en grafisk profil i JSON ersätter skillsens standardfärger och standardtypsnitt.[@sv-standard] Skillen för grafisk profil är själv en produktionsskill. Metodskills som processkartläggning och begreppskartor hänvisar till produktionsskills när resultatet ska bli ett färdigt diagram. Skillen för dokumentdesign säger uttryckligen att organisationens mall eller grafiska profil går före skillens egna designuttryck. Skillen för presentationsdesign ber användaren öppna organisationens mall eller välja ett Brand Kit innan något skapas i PowerPoint.

Uppdelningen är alltså inte bara en tänkt framtida modell. En kommun som har en grafisk manual i PDF kan låta skillen för grafisk profil föra över färger, typsnitt och logotypregler till en JSON-fil, kontrollera kontrasten och få frågor om det som saknas i manualen. Kommunikationsavdelningen granskar och godkänner profilen. Samma fil kan sedan läsas av skillsen för presentationsdesign, dokumentdesign, infografik och flera andra visuella skills, utan att instruktionerna för hur en bra presentation eller rapport byggs upp behöver skrivas om. Skillen för grafisk profil kan också exportera profilen till en PowerPoint-mall, Word-formatmallar och stilfiler för webb och diagram. När ingen profil finns använder de visuella skillsen ett neutralt designuttryck. Genomgången hittade ingen skill som innehåller en verklig organisations färger, typsnitt eller logotyp. Exemplen använder den fiktiva kommunen Exempelkommun.

Det som är byggt är dock inte detsamma som det som är prövat. Profilformatet, kontrollerna och exporterna finns. Skillen för grafisk profil har också testats separat. I Skillverkets [breda körning med Claude Sonnet i december 2026](testresultat:2026-12-11-sonnet-alla-skills-data.md) klarade den 12 av 13 testfall. Ett fall räknas som godkänt när svaret klarar alla automatiska kontroller, uppfyller minst 80 procent av de förväntade beteendena och inte innehåller något förbjudet beteende, bedömt av en AI-modell. I testet lästes bara skillens instruktioner, och skripten kördes inte. Resultatet säger därför inget om hur profilen fungerar tillsammans med andra visuella skills, vilket inte har testats systematiskt, och inte heller om hur kombinationen fungerar i Microsoft 365 Copilot eller andra AI-miljöer. Skillverkets profil i JSON och Microsofts Brand Kit är olika lösningar som bygger på en liknande princip. Profilen kan ge en mall och värden att lägga in i ett Brand Kit, men den är inget Brand Kit.

Genomgången visar också var uppdelningen kan bli tydligare. Allmänna råd om kontrast och färgval upprepas i flera skills och skulle kunna samlas på ett ställe. Genomgången hittade också hänvisningar som saknades eller pekade fel. Skillen för rapportskrivning frågade till exempel efter organisationens grafiska profil utan att hänvisa till skillen för grafisk profil, och några skills hänvisade till en planerad skill för visuell kommunikation som inte finns. De hänvisningarna har rättats efter genomgången. Råden om kontrast och färgval har inte samlats.

## Anpassa utan att bygga om

En organisation som vill använda en skill från Skillverket behöver inte nödvändigtvis ändra själva skillen. Om anpassningen handlar om grafisk profil, dokumentmallar eller visuella preferenser kan den ofta tillföras separat. Detsamma gäller lokal kunskap: kommunens eget reglemente och egna data kan läggas i ett lokalt kunskapspaket i stället för i metoden.

Samma resonemang gäller den som vill bidra till Skillverket. En förbättring av själva metoden kan komma många organisationer till del, medan organisationsspecifika anpassningar ofta gör större nytta som kompletterande byggstenar. Om en kommun till exempel utvecklar ett bättre sätt att analysera fördelningseffekter kan det vara en värdefull förbättring av den gemensamma skillen för konsekvensanalys. Om kommunen i stället vill att resultatet ska presenteras med kommunens färger, typsnitt och logotyp görs den anpassningen normalt i den grafiska profilen.

Lokal anpassning är alltså önskvärd. Frågan är bara på vilken nivå den görs bäst.

## Ett möjligt designbibliotek

Skillverket har i dag ett Metodbibliotek med generiska metodskills. En möjlig utvecklingsriktning är ett motsvarande designbibliotek. Det behöver inte börja från noll. Kategorin visuell kommunikation har redan 19 skills, bland annat för presentationsdesign, dokumentdesign, datavisualisering, visuell granskning och grafisk profil. Ett designbibliotek skulle kunna samla och vidareutveckla dem, tydliggöra hur de kombineras och komplettera dem med stöd för att förbereda och kvalitetssäkra organisationernas egna grafiska profiler och mallar, till exempel:

- granskning av PowerPoint-mallar inför användning med AI, som om mallen har tillräckligt många representativa exempelbilder, använder platshållare i stället för fria textrutor och har tydliga instruktioner i talaranteckningarna.
- en samlad beskrivning av hur de visuella skillsen kombineras och vilken prioriteringsordning som gäller, där också de upprepade råden om kontrast och färgval kan samlas.

> [!hypotes] Ett designbibliotek är en idé, inte något som finns i dag. Om det byggs bör det följa samma princip som den här artikeln beskriver: generiska skills som läser organisationens profil, inte skills som innehåller den.

## Hur nyttan kan prövas

Att uppdelningen är lättare att förvalta är ett argument om organisation och ansvar. Om den också ger bättre resultat är en empirisk fråga som ännu inte har prövats. Ett försök skulle kunna jämföra fyra villkor för samma uppgift, till exempel att presentera en konsekvensanalys:

1. AI utan designskill och utan grafisk profil.
2. AI med en generisk designskill.
3. AI med grafisk profil, till exempel ett Brand Kit.
4. AI med både designskill och grafisk profil.

Villkor 3 och 4 kan dessutom köras med strikt respektive flexibel styrning av layouterna. Relevanta utfall är visuell kvalitet, efterlevnad av den grafiska profilen, tillgänglighet, faktatrohet mot underlaget, hur lätt resultatet är att redigera och hur mycket efterarbete som behövs. Profilens efterlevnad och tillgängligheten kan delvis kontrolleras automatiskt, till exempel kontrasten och vilka färger och typsnitt som används. Visuell kvalitet behöver bedömas av människor som inte vet vilket villkor de bedömer.

> [!hypotes] En rimlig förväntan är att designskillen främst påverkar begriplighet och tillgänglighet, och att profilen främst påverkar efterlevnaden av de grafiska riktlinjerna. Strikt styrning kan öka efterlevnaden men minska flexibiliteten. Det är förväntningar, inte resultat. Försöket har inte genomförts.

## Tillbaka till 290 kommuner

Sveriges 290 kommuner behöver inte 290 versioner av samma metod för konsekvensanalys. De kan samarbeta om metoder, kunskap och designprinciper och samtidigt komplettera dem med sina egna förutsättningar och sin egen grafiska identitet.

En metod som förbättras i en kommun kan komma många andra till del. En kommun som byter grafisk profil behöver inte göra om sina analysmetoder. Och den som bäst känner respektive byggsten kan ta ansvar för dess innehåll och kvalitet.

Att en skill är generisk betyder inte att resultatet behöver vara det. Det betyder att samma byggsten kan bidra till många olika resultat, anpassade till olika verksamheter och behov.

Det är en av grundtankarna bakom Skillverket.
