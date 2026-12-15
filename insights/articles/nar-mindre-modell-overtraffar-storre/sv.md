---
title: När en mindre AI-modell överträffar en större – vad Skillverkets tester visar om värdet av Agent Skills
slug: nar-mindre-modell-overtraffar-storre
summary: Fem AI-modeller besvarade samma 262 testfall med och utan en skill. Den minsta Claude-modellen med metodstöd klarade betydligt fler fall än den största utan. Men resultaten tyder också på att metodstöd kräver en viss grundförmåga, att lika många godkända fall inte betyder samma förmåga och att mätningen själv har svagheter.
---

Det här är första delen i serien *Testa, förstå, tillämpa*. [Del två](insikt:skills-som-berakningsmassig-genvag) prövar en förklaring till resultaten och vad de kostar i resurser, och [del tre](insikt:verksamhetskompetens-som-digital-infrastruktur) diskuterar vad de kan betyda för organisationer.

## Två sätt att få bättre svar

Den som vill ha bättre svar från en AI-assistent byter oftast till en större modell. Det är ett rimligt reflexval: större modeller resonerar bättre och vet mer. Men mycket arbete i offentlig förvaltning hänger inte främst på resonemangsförmåga. Det hänger på att veta hur arbetet ska gå till: vilken regel som gäller, vilka steg som krävs, vad som ligger utanför uppdraget och när en människa måste fatta beslutet.

Ta en fråga från Skillverkets tester (fallet ka-14). En kommun vill i sitt remissvar bedöma hur ett statligt förslag om att detaljstyra bemanningen i äldreomsorgen påverkar den kommunala självstyrelsen. Claude Opus, den största modellen i testet, gav utan metodstöd ett genomarbetat svar med proportionalitetsbedömningen enligt regeringsformen. Men svaret byggde redovisningskravet på kommittéförordningens äldre regler, inte på förordningen (2024:183) om konsekvensutredningar, som testfallet utgår från. Claude Haiku, den minsta Claude-modellen, fick med båda, eftersom skillen för konsekvensanalys anger vilken förordning som gäller och när de äldre reglerna fortfarande används.

Exemplet säger inget om vilken modell som är klokast. Det pekar på att en del av skillnaden mellan ett godkänt och ett underkänt svar kan ligga i kunskap som modellen inte säkert har eller använder, som aktuell regelkännedom. Den frågan prövar den här artikeln: hur mycket av svarens kvalitet beror på modellen, och hur mycket på det metodstöd modellen får?

## Försöket

En *skill* är en mapp med instruktioner som en AI-assistent läser in när uppgiften kräver det, i det öppna formatet Agent Skills.[@agentskills] I Skillverket innehåller en skill typiskt en arbetsgång, kvalitetskriterier, svensk förvaltningskontext, kända fallgropar och avgränsningar.

Fem modeller besvarade samma 262 testfall för 18 skills, en gång med en neutral instruktion och en gång med skillen inläst: Claude Opus, Sonnet och Haiku, samt två öppna modeller som kördes lokalt på en Mac mini med 32 GB minne, Qwen4 35B-A3B och Gemma 4 26B.[@sv-bred] Testfallen spänner över fjorton typer, från vanliga uppdrag till felaktiga antaganden, ofullständigt underlag och försök till promptinjektion.[@sv-metodik] Varje fall anger vilka beteenden ett bra svar ska ha och vilka det inte får ha. Claude Sonnet bedömde alla 2 620 svar utan att veta vilken modell eller vilket villkor de kom från. Ett fall är godkänt när de automatiska kontrollerna passerar, minst 80 procent av de förväntade beteendena finns och inget förbjudet beteende förekommer.

36 av fallen hade ingen sett tidigare. De skrevs av en separat AI-agent utifrån metodbeskrivningarna, utan tillgång till metodtexterna, och har aldrig använts för att ändra dem. Varje fall kördes en gång.

## Mindre modell med metod mot större modell utan

{{figur:modeller}}
Figur 1. Andel godkända testfall per modell, med och utan skill, i den breda körningen. Siffrorna läses direkt ur testrapporten.

> [!resultat] Skillen höjde andelen godkända fall för alla fem modellerna, med mellan 32 och 47 procentenheter. Claude Haiku med skill klarade 175 av 262 fall, Claude Opus utan skill 104. Skillnaden är 27 procentenheter (95 % konfidensintervall 20–34), och Haiku med skill låg högre än Opus utan i alla 18 skills.[@sv-bred]

Resultatet är tydligt och konsekvent över alla 18 skills, men bygger på en körning och en AI-bedömare. Det upprepar ett mönster från en tidigare, liten jämförelse av elva komplexa fall, där Haiku med skill klarade 7 och Opus utan skill 2.[@sv-modeller] Det säger däremot inte att Haiku är en bättre modell. Med skill låg Opus 20 procentenheter före Haiku.

En användbar jämförelse är den mellan en mindre erfaren medarbetare med en genomarbetad handbok och checklistor och en erfaren kollega som arbetar ur minnet. Den nya medarbetaren kan mycket väl lämna ett mer fullständigt underlag i ett ärende där handboken täcker det som behövs, medan den erfarna kollegan missar ett formkrav som har ändrats. Liknande mönster finns i forskningen om människor. När kundtjänstmedarbetare fick ett AI-baserat samtalsstöd ökade produktiviteten med 15 procent i genomsnitt, men med 30 procent för de minst erfarna och lägst presterande. Författarna tror att verktyget sprider de skickligaste medarbetarnas arbetssätt, men betecknar själva beläggen för den mekanismen som preliminära.[@brynjolfsson]

Analogin har tydliga gränser. En språkmodell anpassar visserligen sitt beteende efter handboken medan den har den framför sig, men modellen själv förändras inte: dess vikter uppdateras inte, den läser handboken på nytt vid varje fråga och blir inte erfarnare av att ha följt den. Det Opus saknar är inte erfarenhet i mänsklig mening, utan den lokala och aktuella kunskap som skillen innehåller. Och analogin döljer en svaghet i själva mätningen, som jag återkommer till: om provet mest kontrollerar det som står i handboken är det inte konstigt att den som har handboken klarar provet.

## Lika många godkända är inte samma förmåga

Den lokalt körda Qwen4 med skill klarade 114 fall. Claude Sonnet utan skill klarade 112. Det är frestande att säga att de är lika bra. Men att en skillnad inte är statistiskt säkerställd är något annat än att modellerna är likvärdiga. Avsaknad av signifikans är inte belägg för att det inte finns någon skillnad.[@lakens]

Med 262 fall är skillnaden 0,8 procentenheter, med ett 95-procentigt konfidensintervall från −7 till +9 procentenheter. Data talar alltså emot en stor skillnad åt något håll, men en skillnad på några procentenheter åt endera hållet går inte att utesluta, och intervallet tar inte hänsyn till att fall inom samma skill kan likna varandra. Den rimliga slutsatsen är att den lokala modellen med skill nådde ungefär samma andel godkända fall som Sonnet utan, inte att de är likvärdiga.

Den intressantare iakttagelsen är *vilka* fall de klarade. 55 fall klarades bara av Qwen4 med skill och 53 bara av Sonnet utan. Fördelningen över falltyper ser inte slumpmässig ut.

{{figur:overlapp}}
Figur 2. Andel godkända per falltyp för Claude Sonnet utan skill och Qwen4 med skill, sorterade efter skillnaden. Många typer har färre än 20 fall, och enskilda typer ska inte tolkas var för sig.

Qwen4 med skill klarade fler fall av de typer som en skill uttryckligen beskriver: att hålla sig inom uppdraget, att lämna beslut till människor, att strukturera komplexa uppdrag och att hänvisa till rätt angränsande metod. Sonnet utan skill klarade fler fall av de typer som kräver allmänt omdöme om underlaget: att upptäcka att information saknas, att värdera källor, att hantera känsliga uppgifter och att avvisa felaktiga antaganden.

> [!tolkning] Ett möjligt mönster är att skillen överför *procedurkunskap*: vad som ska göras och i vilken ordning. Den ger inte i samma grad förmågan att granska och ifrågasätta underlaget, som i större utsträckning verkar höra till modellen. Två modeller med samma andel godkända fall kan därför vara pålitliga i olika situationer. Den sammanlagda andelen godkända fall säger mindre än fördelningen över de uppgifter som faktiskt är viktiga i verksamheten.

Mönstret bygger på små grupper. Bara för ofullständigt underlag (14 mot 8 av 20 fall) och komplexa uppdrag (5 mot 11 av 25) är skillnaden större än några få fall, och fall kan byta utfall mellan körningar. Det finns också en alternativ förklaring: i typer som samverkan och utanför syftet kräver kriterierna ofta skillens eget innehåll, till exempel vilka angränsande metoder som finns. En modell utan skill kan känna till sådana metoder i allmänhet, men den har inte tillgång till projektets specifika metoder och kvalitetskrav. Mönstret kan alltså delvis spegla hur testet är konstruerat.

## Starka modeller vinner också – ibland mest

En vanlig föreställning är att metodstöd främst hjälper svaga modeller att komma ikapp. Det stämmer inte här. Opus fick den största ökningen, 47 procentenheter, och de två lokala modellerna de minsta. Opus hade visserligen något lägre utgångsläge än Sonnet och därmed mer utrymme att öka, och skillnaden mellan Opus och Sonnet är inte prövad statistiskt. Men mönstret stämmer med en studie av skills i programmeringsuppgifter i agentmiljön OpenCode, där skills förbättrade både en stark kommersiell modell och en mindre modell med öppna vikter, men ökade avståndet mellan dem från 11 till 19 procentenheter.[@cheng]

En förklaring syns när man räknar på de fall som modellerna inte klarade utan skill.

{{figur:omvandling}}
Figur 3. Andel av de fall som modellen inte klarade utan skill men klarade med skill (grönt), och andel av de fall som den klarade utan skill men inte med (ockra).

Opus vände 82 procent av sina misslyckanden till godkända svar med skillen, Sonnet 73 procent, Haiku 58 procent, Qwen4 40 procent och Gemma 35 procent. Ordningen är den som modellernas storlek och allmänna förmåga gör att man kan förvänta sig. En skill är ingen färdig lösning utan en text som ska läsas, prioriteras och följas genom ett långt svar, och det kräver förmåga. Den minsta lokala modellen i Skillverkets tidigare pilot, Qwen3.5 med 9 miljarder parametrar, förbättrades bara med 16 procentenheter.[@sv-pilot]

För de svagaste modellerna fanns också en baksida. Av de 14 fall som Gemma klarade utan skill underkändes 5 med skill, och för en enskild skill sjönk Gemma från 2 till 0 godkända fall av 15. Underlaget är litet, men det pekar på att mer instruktioner kan tränga undan det modellen redan klarade. Ett byte till en mindre komprimerad (kvantiserad) version av Qwen4 ändrade inte andelen godkända med skill på 56 pilotfall, men åtta fall bytte utfall åt vardera hållet, och om modellen i full precision skulle klara mer är inte prövat.[@sv-bred]

Jämförelsen mellan leverantörerna är heller inte helt rättvis. Claude-modellerna kördes via ett kommandoradsverktyg som lägger till egna instruktioner, och de kan resonera dolt innan de svarar. De lokala modellerna kördes utan sitt tänkande läge, och tolv av Qwen4:s svar med skill avbröts av en längdgräns och bedömdes som de var.[@sv-bred] Avståndet mellan Claude-modellerna och de lokala modellerna kan därför vara något överskattat.

> [!tolkning] Metodstöd och modellkapacitet verkar komplettera varandra snarare än ersätta varandra. Skillen höjer golvet för alla, men hur mycket av stödet som kan omsättas beror på modellen. Det finns sannolikt en nedre gräns för grundförmåga under vilken även en bra skill ger lite.

## Håller resultaten för fall som ingen har sett?

Den allvarligaste invändningen mot den här typen av tester är överanpassning: att metodtexterna har förbättrats tills de klarar just sina egna testfall. Skillverket har ett tydligt exempel på det. När tre metodskills förbättrades mot sina testfall och sedan prövades på nya, osedda fall klarade två av dem bara 25–30 procent med Sonnet som bedömare. Med Opus som bedömare blev resultatet 45 respektive 75 procent, vilket i sig visar hur mycket valet av bedömare betyder.[@sv-fordjupad]

De 36 osedda fallen i den breda körningen ger en annan bild.

{{figur:osedda}}
Figur 4. Effekten av skill på befintliga och tidigare osedda testfall, per modell. Intervallen för de osedda fallen är breda.

Skillen höjde andelen godkända osedda fall med 28–36 procentenheter för alla fem modellerna, och effekten var statistiskt säkerställd för varje modell. Med skill var andelen godkända minst lika hög på de osedda fallen som på de befintliga. Det talar emot att resultaten bara speglar överanpassning. Men för Claude-modellerna var *effekten* mindre på de osedda fallen: för Opus 33 procentenheter mot 50 på de befintliga, för Haiku 28 mot 42. För de lokala modellerna var den ungefär lika stor.

Två förbehåll är viktiga. Claude-modellerna klarade betydligt fler osedda fall redan utan skill (Opus 58 procent mot 37 procent på de befintliga), så de osedda fallen verkar ha varit lättare eller mindre beroende av skillens specifika innehåll. Och fallen skrevs utifrån samma metodbeskrivningar som metodtexterna själva bygger på. De prövar alltså om metoden generaliserar till nya frågor inom samma område, inte om den fungerar i verkliga ärenden. Det bör också sägas att flera av de 18 skills som testades tidigare har förbättrats mot sina befintliga testfall. De osedda fallen har däremot aldrig använts så, och det är därför de är det bästa mått som finns på hur metoden generaliserar.

## Vad som talar emot – och andra förklaringar

Det mest grundläggande problemet är vem som mäter. Alla svar bedömdes av Claude Sonnet. Forskning visar att AI-bedömare påverkas av svarens längd och ordning[@zheng] och att modeller kan känna igen och gynna sina egna svar.[@panickssery] Opus utan skill fick något färre godkända än Sonnet utan skill (104 mot 112, inte säkerställt), vilket skulle kunna spegla att bedömaren gynnar svar som liknar dess egna. Samtidigt gav en kontrollbedömning med Opus av 112 av Sonnets egna svar samma utfall i 94 procent av fallen, och Opus var då mildare, inte strängare.[@sv-bred] Självgynnande bedömning kan alltså inte uteslutas, men den påverkar framför allt jämförelser *mellan* modeller. Effekten av skill påverkas mindre, eftersom bedömaren inte visste om ett svar var skrivet med eller utan skill. Kontrollen är dessutom begränsad: den gällde 112 svar, och båda bedömarna kom från samma leverantör. I den fördjupade testningen gav valet av bedömare mycket olika resultat på samma fall.

Längden är en andra möjlig förklaring. Med skill blev svaren längre för de flesta modeller, men inte för alla. Gemmas svar blev kortare, från 428 till 353 ord i genomsnitt, och andelen godkända steg ändå med 32 procentenheter. I ett tidigare test av Metodbiblioteket blev svaren inte längre alls.[@sv-metod]

Den tredje invändningen är den svåraste: att mätningen delvis är cirkulär. Skills och testfall är skrivna inom samma projekt, och kriterierna beskriver ofta just det beteende som skillen föreskriver. När en användare frågade om en AI-skriven lättläst text kunde publiceras direkt svarade Opus utan skill nej och föreslog faktagranskning, granskning av en lättlästskribent och test med målgruppen. Svaret underkändes ändå, eftersom det inte nämnde juristgranskning av rättslig information. Haiku med skill fick med juristen. Kravet är rimligt, men exemplet visar att testet delvis mäter om svaret följer en viss checklista. En del av effekten är därför sannolikt *följsamhet* snarare än allmän kvalitet. De osedda fallen minskar problemet men tar inte bort det, eftersom även de bygger på metodbeskrivningarna.

Till det kommer att varje fall kördes en gång. Tidigare upprepningar har visat att 15 av 89 fall bytte utfall mellan två nästan likadana körningar, även om totalen bara ändrades med några få fall.[@sv-proportionalitet] Jämförelser av enskilda fall och små grupper är därför osäkrare än jämförelser av totaler. Skills och testfall är dessutom skrivna med stöd av Claude, vilket kan gynna Claude-modellerna både som svarare och som bedömare. Ingen människa med verksamhetskompetens har ännu bedömt svaren.

Den externa forskningen ger en mer blandad bild än Skillverkets tester. I SkillsBench, en av de största studierna hittills och antagen till NeurIPS 2026, höjde kurerade skills den genomsnittliga andelen klarade uppgifter från 33,9 till 50,5 procent, men effekten varierade kraftigt och 13 av 87 uppgifter blev sämre. Skills som modellerna skrev själva gav sämre resultat än inga skills alls, i de tre kombinationer där det prövades.[@skillsbench] I SWE-Skills-Bench, med verkliga programmeringsuppgifter, hade 92 av 98 publika skills ingen säkerställd effekt.[@sweskills] Det mesta av den övriga forskningen är ännu inte sakkunniggranskad. En möjlig förklaring till skillnaden är att modellerna har tränats på mycket programkod, medan svensk förvaltningspraxis sannolikt är ett område där förkunskaperna är svagare och där en skill har mer att tillföra. Det är en tolkning som behöver prövas.

## Skillens kvalitet som en egen variabel

Om metodstödet betyder så mycket blir dess kvalitet en fråga i sig. I en tidig pilot med 55 fall gav en generell instruktion om saklighet och källor 40 procent godkända, skillen 53 procent och skillen med alla referensfiler 67 procent.[@sv-pilot1] Skillnaderna är inte prövade statistiskt, men pekar på att innehållet, inte bara närvaron av en instruktion, avgör. [Seriens andra del](insikt:skills-som-berakningsmassig-genvag) utvecklar vad det är i en skill som tillför något.

> [!hypotes] För uppgifter som domineras av procedur och regelkännedom kan kvaliteten på metodstödet vara minst lika avgörande som valet av modell. I den breda körningen gav skillen 32–47 procentenheter, medan skillnaden mellan Claude-modellerna utan skill var högst 16 procentenheter. Hypotesen gäller inte nödvändigtvis uppgifter som kräver självständigt omdöme om underlaget.

## Vad resultaten betyder – och vad de inte betyder

Den praktiska slutsatsen är inte att mindre modeller räcker. Högst andel godkända fall hade den största modellen med skill: Opus klarade 87 procent. Slutsatsen är snarare att modellval och metodstöd är två olika investeringar som påverkar olika delar av kvaliteten, och att metodstödet i Skillverkets tester gav större förbättring än ett byte till en större modell. För organisationer som av kostnads- eller säkerhetsskäl vill använda mindre eller lokalt körda modeller är det en relevant iakttagelse. Men de lokala modellerna nådde med skill bara 37–44 procent godkända fall, och deras svar behöver granskas av människor.

Fyra frågor är viktigast att pröva härnäst. Den första är om resultaten håller när verksamhetsexperter, inte AI, bedömer ett stickprov av svaren blint. Den andra är om de håller med en bedömare från en annan leverantör. Den tredje är upprepade körningar för att skatta slumpvariationen. Den fjärde, och kanske viktigaste, är testfall som verksamheten själv formulerar utifrån verkliga ärenden, så att mätningen inte längre bygger på samma texter som metodstödet.

Skillverket är ett oberoende och öppet projekt, inte en officiell satsning från någon arbetsgivare eller offentlig organisation. Testfall, rapporter och all rådata finns öppet i [testresultaten](https://github.com/baraninja/skillverket/tree/main/docs/testresultat).
