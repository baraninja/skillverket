---
title: En skill behöver inte veta vilken färg din kommun har
slug: en-skill-behover-inte-veta-vilken-farg-din-kommun-har
summary: Om varför metod, kunskap, design och grafisk identitet bör hållas isär när organisationer arbetar med AI. Tre fiktiva kommuner som använder samma metod för konsekvensanalys men har olika grafiska profiler visar hur modulära byggstenar kan ge både gemensam kvalitet och lokal identitet. Microsoft 365 Copilot är ett aktuellt exempel, men principen gäller oavsett leverantör.
---

Tänk dig att Sveriges 290 kommuner vill använda samma AI-skill för att göra en konsekvensanalys. Alla har olika grafiska profiler, med egna färger, typsnitt och dokumentmallar. Behöver de därför 290 olika versioner av samma skill?

Knappast.

En bra metod för konsekvensanalys behöver inte veta vilken färg kommunens logotyp har. Den behöver däremot veta vilka perspektiv som ska belysas, hur underlaget ska värderas och hur slutsatserna ska kvalitetssäkras. Hur resultatet sedan ser ut är en annan fråga.

Det är en av grundtankarna bakom Skillverket. Många av skillsen är generiska och organisationsoberoende, och det är ett medvetet val. Genom att skilja mellan metod, kunskap, visuell design och grafisk identitet kan organisationer återanvända gemensamma metoder utan att ge upp sin egen identitet. Utvecklingen i bland annat Microsoft 365 Copilot visar hur de delarna kan börja samverka i praktiken.

## Fyra byggstenar

Den här artikeln utgår från fyra byggstenar som svarar på var sin fråga.

| Byggsten | Fråga |
|---|---|
| Metodskill | Hur ska arbetet genomföras? |
| Kunskapspaket | Vilken kunskap och vilka källor ska arbetet bygga på? |
| Designskill | Hur ska resultatet kommuniceras visuellt? |
| Grafisk profil | Hur ska resultatet följa organisationens grafiska identitet? |

En **metodskill** beskriver ett arbetssätt. Skillverkets [konsekvensanalys](skill:konsekvensanalys) går till exempel igenom berörda grupper, ekonomiska och rättsliga konsekvenser, fördelningseffekter, alternativ och osäkerheter. Den säger ingenting om färger eller typsnitt.

Ett **kunskapspaket** innehåller de sakuppgifter arbetet ska bygga på, med källor, giltighetstider och granskningsstatus. [Förra artikeln](insikt:fran-dokument-till-ai-anpassad-verksamhetskunskap) beskrev hur sådana paket kan förvaltas med verktyget knowledge-kit och användas av både människor och AI-system.

En **designskill** beskriver hur ett resultat blir begripligt och tillgängligt: hur en presentation byggs upp, vilket diagram som passar vilka data och hur kontrast och läsordning kontrolleras. Skillverkets [presentationsdesign](skill:presentationsdesign) och [statistikvisualisering](skill:statistikvisualisering) är sådana skills.

En **grafisk profil** innehåller organisationens egna färger, typsnitt, logotypregler och mallar. I Microsoft 365 heter motsvarigheten Brand Kit. I Skillverket gör skillen [grafisk profil](skill:grafisk-profil) om en organisations grafiska manual till designtokens, det vill säga namngivna värden för färger, typsnitt och mått i en JSON-fil som de visuella skillsen kan läsa.

{{figur:byggstenar}}
Figur 1. Fyra byggstenar som kombineras till ett resultat. Exemplen är hämtade från Skillverket och Microsoft 365. Uppgifterna om vem som äger byggstenarna är ett förslag, inte en beskrivning av hur någon organisation arbetar i dag.

[Artikeln om verksamhetskompetens](insikt:verksamhetskompetens-som-digital-infrastruktur) handlade om arbetsmetoder som organisationen kan äga oberoende av AI-modell. Artikeln om kunskapspaket handlade om sakuppgifterna. Den här artikeln lägger till de två visuella byggstenarna. Tillsammans beskriver de en modell där varje del har ett eget syfte, en egen ägare och en egen takt för förändring.

## Tre kommuner, en metod

Tänk dig tre fiktiva kommuner, A, B och C, som ska presentera en konsekvensanalys av en ändrad skolskjutsregel för sina nämnder. Alla tre använder samma metodskill, samma kunskapspaket med regler och källor och samma designskill för presentationer. Kommun A har en grafisk profil med petrolblått, kommun B en med ockra och kommun C en med mörkblått.

{{figur:tre-kommuner}}
Figur 2. Tre fiktiva kommuner använder samma metod, kunskap och design men får presentationer i sina egna grafiska profiler. Konceptuell illustration.

Resultatet blir tre presentationer med samma struktur. Var och en inleds med de viktigaste konsekvenserna och osäkerheterna, redovisar alternativen och visar kostnaderna i diagram som är valda efter vad de ska visa. Men färger, typsnitt, logotyp och mall är kommunens egna.

Det intressanta är vad som händer när något ändras. Om skolskjutsreglerna ändras uppdateras kunskapspaketet. Om metoden förbättras, till exempel med en tydligare analys av barnets bästa, ändras metodskillen. Och om kommun B byter grafisk profil ändras bara profilen. I alla tre fallen påverkas bara en byggsten, och de andra kan lämnas orörda.

## Vad separationen ger

Uppdelningen kan ge flera fördelar:

- **Återanvändning.** Samma metod kan användas av många organisationer och i flera AI-miljöer, eftersom den inte är bunden till någon särskild profil.
- **Mindre dubbelarbete.** Instruktioner om färger och typsnitt behöver inte skrivas in i varje skill, och en metod behöver inte kopieras för varje profil.
- **Egen versionshantering.** Metoden, kunskapen, designprinciperna och profilen kan få nya versioner i sin egen takt.
- **Enklare testning.** En metodskill kan testas på om analysen blir korrekt och fullständig, och en profil på om färgerna har tillräcklig kontrast. Det blir lättare att se vad ett fel beror på.
- **Byte av profil utan ny metod.** En kommun som byter grafisk profil behöver inte ändra sina analysmetoder.
- **Bättre metod utan nya riktlinjer.** En förbättrad analysmetod kräver inga ändringar i de grafiska riktlinjerna.
- **Tydligare ansvar.** Sakkunniga kan ansvara för metoder och kunskap, kommunikatörer för den grafiska profilen, IT för distributionen och verksamhetsutvecklare för hur byggstenarna kombineras.

> [!tolkning] Den sista punkten är kanske den viktigaste. En skill som blandar analysmetod, designråd och en viss kommuns färger blir svår att förvalta, eftersom ingen enskild funktion äger hela innehållet. När varje byggsten har en tydlig ägare kan den som kan mest om innehållet också ansvara för det.

## Var gränsen går

Separationen betyder inte att metodskillen ska vara likgiltig för hur resultatet presenteras. Vissa presentationskrav följer av metoden själv. I Skillverkets konsekvensanalys inleds till exempel standardleveransen med en sammanfattning av de viktigaste konsekvenserna och osäkerheterna, och skillen anger att resultatet ska redovisas som intervall i stället för som punktvärden när underlaget är osäkert. Det är inte designval. Det är krav som behövs för att analysen ska bli rätt förstådd.

Gränsen går alltså mellan **metodologiskt motiverade presentationskrav** och **organisationsspecifika eller rent estetiska val**. Krav på begriplighet, informationsstruktur, relevanta diagram och redovisning av osäkerhet hör hemma i metoden. Allmänna principer för presentationer, diagram och tillgänglighet hör hemma i en designskill. Färger, typsnitt, logotyper och mallar hör hemma i den grafiska profilen.

Alla fall är inte lika tydliga. Tillgänglighet är både en allmän designprincip och ett lagkrav, och en grafisk profil kan innehålla färger som inte ger tillräcklig kontrast. Skillverkets skill för grafisk profil löser det genom att kontrollera profilens färger mot WCAG 2.2 och föreslå justeringar, men låta organisationen själv besluta om dem.

## Microsoft 365 Copilot som exempel

Microsoft 365 Copilot är ett aktuellt exempel på hur byggstenarna kan börja samverka. Den här genomgången bygger på Microsofts dokumentation som den såg ut i december 2026. Funktionerna ändras snabbt.

Ett **Brand Kit** kan enligt Microsoft innehålla logotyper, färgpaletter, typsnitt, bilder och mallar.[@ms-brandkit-gov] Brand Kits och skills i Copilot i PowerPoint blev allmänt tillgängliga i september 2026 för användare med licens för Microsoft 365 Copilot.[@ms-ga] Varumärkesansvariga kan dela skills med organisationen genom ett Brand Kit, och användaren kan välja ett Brand Kit och sedan lägga till skills i samma arbetsflöde.[@ms-brandskill] Det motsvarar i praktiken en kombination av designskill och grafisk profil.

Tre funktioner är särskilt intressanta för frågan om hur strikt profilen ska styra:

- **Strikt efterlevnad.** Den som äger ett Brand Kit eller är varumärkesansvarig kan begränsa Copilot till mallens godkända layouter. Copilot lägger då inte till eller tar bort platshållare och skapar inga egna layouter. Med inställningen avstängd kan Copilot vara mer kreativ men använder fortfarande profilens färger, typsnitt och resurser. Användarna kan inte ändra inställningen.[@ms-mallinst]
- **Instruktioner i talaranteckningar.** Copilot läser instruktioner i mallens talaranteckningar varje gång en presentation skapas utifrån mallen.[@ms-mallinst]
- **Exempelbilder.** Copilot utgår i första hand från mallens exempelbilder och använder mallens bildbakgrunder (slide masters) bara när exempelbilderna inte räcker.[@ms-onbrand] En befintlig mall med få exempelbilder kan alltså behöva kompletteras för att fungera bra med Copilot.

Skills i Copilot Chat och Copilot i PowerPoint följer formatet i den öppna standarden Agent Skills, med en fil som heter SKILL.md.[@ms-createskills][@ms-pptskills][@agentskills] Det gör det möjligt att använda samma generiska skill i Copilot och i andra AI-miljöer. Men stödet skiljer sig mellan olika delar av Copilot. I PowerPoint stöds till exempel inte bilder och PDF-filer i skillens kompletterande filer,[@ms-pptskills] medan Copilot Chat tar emot fler filtyper och kan köra skript, som då saknar nätverksåtkomst utom när en webbläsare används.[@ms-chatskills] En skill som fungerar i Copilot Chat fungerar därför inte nödvändigtvis i PowerPoint.

> [!notera] Flera frågor är inte besvarade i den dokumentation som har gått att hitta. Det framgår inte hur Copilot prioriterar när en skill, ett Brand Kit, mallen och talaranteckningarna ger motstridiga instruktioner. Det framgår inte heller om Brand Kits och skills har särskilda begränsningar för EU eller för vissa språk, eller om skript i skills för PowerPoint körs. Microsofts sidor anger också olika uppgifter om vilka versioner av PowerPoint som stöds.

Det finns ännu få belägg för hur väl kombinationen fungerar. Microsofts egna demonstrationer och vägledningar beskriver hur funktionerna ska användas, men de är inga utvärderingar. Att representativa, ifyllda exempelbilder ger bättre resultat än tomma mallar är förenligt med Microsofts dokumentation om att Copilot utgår från exempelbilderna, men någon oberoende jämförelse har inte gått att hitta. I kommentarer till Microsofts blogginlägg har två användare rapporterat att knappen för Brand Kit hade försvunnit ur gränssnittet.[@ms-ga] Sådana självrapporterade erfarenheter säger något om att funktionen är ny, men inget om hur väl den fungerar i allmänhet. Någon oberoende utvärdering av hur strikt styrning påverkar den visuella kvaliteten har inte heller gått att hitta.

## Samma princip i andra miljöer

Den här artikeln är inte en produktguide för Microsoft 365 Copilot. Samma uppdelning går att göra i andra AI-miljöer, eftersom flera av dem stöder Agent Skills och kan använda flera skills samtidigt.

- **Claude.** Anthropic beskriver att skills kan kombineras och att Claude själv avgör vilka som behövs för en uppgift.[@claude-skills] Ägare av Team- och Enterpriseorganisationer kan göra skills tillgängliga för alla användare.[@claude-help] Anthropics egen exempelsamling innehåller en skill som bara tillämpar Anthropics färger och typsnitt, alltså en ren grafisk profil, och separata skills för generisk design.[@anthropic-skills]
- **Claude Code.** Skills kan installeras centralt för en organisation, för en användare eller för ett projekt. Dokumentationen anger vilken som gäller när två skills har samma namn, och att användaren kan ladda flera skills i samma meddelande.[@cc-skills]
- **Codex och ChatGPT.** OpenAI anger att skills bygger på den öppna standarden, och ChatGPT kan använda en eller flera skills när de behövs.[@openai-skills][@chatgpt-skills]
- **Gemini.** Sedan hösten 2026 kan skills i Gemini-appen och Google Workspace byggas med SKILL.md, och flera skills kan användas i samma fråga.[@google-skills]

En organisation kan alltså paketera sin grafiska profil som en egen skill, med designtokens, mallar och regler, och kombinera den med generiska metod- och designskills. För själva designtokens finns ett leverantörsoberoende format: W3C:s gemenskapsgrupp för designtokens publicerade 2025 en första stabil version av ett filformat för att utbyta färger, typsnitt och mått mellan verktyg.[@dtcg] Det är dock en rapport från en gemenskapsgrupp, inte en W3C-standard.

> [!notera] Standarden Agent Skills garanterar inte att alla AI-miljöer stöder samma kombinationer, filtyper eller sätt att prioritera instruktioner. Specifikationen beskriver hur en skill ska se ut men inte vad som gäller när två skills ger motstridiga instruktioner, och den lämnar uttryckligen flera val till dem som bygger AI-miljöerna.[@agentskills][@agentskills-klient] Dokumentationen för Claude Code och Codex beskriver vad som händer när två skills har samma namn. Ingen av de genomgångna källorna från Anthropic, OpenAI eller Google beskriver vad som gäller när två skills säger emot varandra. Anthropics dokumentation om instruktionsfiler för Claude Code säger att Claude kan välja godtyckligt mellan två instruktioner som motsäger varandra.[@cc-memory]

Slutsatsen är att prioriteringen behöver skrivas in i skillsen själva. En designskill kan till exempel ange att organisationens mall och profil går före skillens egna standardval. Då blir ordningen tydlig, oavsett hur AI-miljön hanterar konflikter.

## Så ser det ut i Skillverket

En genomgång av Skillverkets skills visar att mycket av uppdelningen redan finns. Skillstandarden skiljer mellan metodskills, som beskriver arbetssättet, och produktionsskills, som producerar filen, och anger att en grafisk profil i JSON ersätter färger och typsnitt.[@sv-standard] Metodskills som processkartläggning och begreppskartor hänvisar till produktionsskills när resultatet ska bli ett färdigt diagram. Skillen för dokumentdesign säger uttryckligen att organisationens mall eller profil går före skillens egna designuttryck. Skillen för presentationsdesign ber användaren öppna organisationens mall eller välja Brand Kit innan något skapas i PowerPoint.

Den grafiska profilen är samlad i en enda skill. Den gör om organisationens manual till designtokens, kontrollerar kontrasten och exporterar profilen till PowerPoint, Word, webben och diagram. Övriga visuella skills läser profilen när den finns och använder annars ett neutralt designuttryck. Genomgången hittade ingen skill som innehåller en verklig organisations färger, typsnitt eller logotyp. Exemplen använder den fiktiva Exempelkommun.

Genomgången visar också var uppdelningen kan bli tydligare. Allmänna råd om kontrast och färgval upprepas i flera skills och skulle kunna samlas på ett ställe. Några skills som inte är visuella, som rapportskrivning, frågar efter organisationens grafiska profil utan att hänvisa till skillen för grafisk profil. Inga ändringar har gjorts i skillsen inom ramen för den här artikeln.

## Ett möjligt designbibliotek

Skillverket har i dag ett Metodbibliotek med generiska metodskills. En möjlig utvecklingsriktning är ett motsvarande designbibliotek med generiska skills för visuell kommunikation. Flera byggstenar finns redan i kategorin visuell kommunikation, bland annat för presentationsdesign, dokumentdesign, datavisualisering, tillgänglighetsgranskning och visuell granskning mot en grafisk profil. Ett designbibliotek skulle kunna samla dem och kompletteras med skills för till exempel:

- visuellt berättande
- AI-anpassning av grafiska manualer, så att en manual skriven för formgivare också kan användas av AI-system
- kvalitetsgranskning av PowerPoint-mallar, till exempel om mallen har tillräckligt många representativa exempelbilder och använder platshållare i stället för fria textrutor.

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

Sveriges 290 kommuner behöver alltså inte 290 versioner av samma metod för konsekvensanalys. De behöver en gemensam metod som håller hög kvalitet, gemensamma kunskapspaket som hålls aktuella, generiska designprinciper som gör resultatet begripligt och tillgängligt, och var sin grafisk profil.

Den uppdelningen gör det möjligt att samarbeta om det som är gemensamt och behålla det som är lokalt. En metod som förbättras i en kommun kan komma alla till del. En kommun som byter grafisk profil behöver inte göra om sina analysmetoder. Och den som bäst kan respektive del kan ta ansvar för just den.
