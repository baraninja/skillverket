---
title: Från öppen källkod till öppna arbetsmetoder – nästa steg för AI-samverkan i offentlig sektor?
slug: fran-oppen-kallkod-till-oppna-arbetsmetoder
summary: Offentliga organisationer i flera länder har börjat dela inte bara kod och data utan också arbetsmetoder och verksamhetskunskap i en form som AI-agenter kan använda. Artikeln går igenom vad inventeringen har hittat i Norden, Europa och andra delar av världen, hur det förhåller sig till de svenska satsningarna på gemensam AI-förmåga och vad som skulle krävas för att delade metoder och kunskapspaket ska gå att lita på.
---

Varför dela en färdig app när man kan dela receptet för att bygga den?

I norska Tønsberg finns ett litet initiativ som utgår från just den tanken. I stället för att bara dela färdiga digitala lösningar prövar det hur instruktionerna för att skapa dem kan paketeras, så att en AI-agent kan bygga nya lösningar efter andra verksamheters behov. Utseende och kod byggs på nytt varje gång, men efter en beskrivning av vad appen ska kunna, hur den byggs och vad som ska levereras.

Principen sammanfattas i fem norska ord: "vi deler oppskriften, ikke appen".[@tonsberg]

Tanken väcker en större fråga. Offentlig sektor har länge delat programkod, öppna data och digitala lösningar. Vad skulle hända om den också delade de arbetsmetoder och den verksamhetskunskap som AI-agenter behöver för att göra ett bra arbete?

Det är inte bara en tankelek. Myndigheter och kommuner i flera länder har börjat publicera beskrivningar av hur arbetet görs, skrivna så att en AI-agent kan följa dem: en skrivhandbok, en granskningsrutin, en riktlinje för AI-användning eller en metod för strategisk planering. Den här artikeln är en omvärldsanalys av den utvecklingen. Den beskriver vad inventeringen har hittat i Norden, Europa och några andra länder, hur det förhåller sig till de svenska satsningarna på gemensam AI-förmåga och vad som skulle krävas för att delade metoder och kunskapspaket ska bli tillförlitliga.

Skillverket, ett oberoende initiativ som inte ingår i SKR:s eller regeringens satsningar, publicerar själv skills och testresultat och är alltså en del av samma rörelse. Inventeringen, med källor, verifieringar och osäkerheter, finns i ett separat researchunderlag.[@sv-research]

## Tre sätt att dela samma sak

Skillnaden blir tydligast med ett exempel. Amsterdam har en skrivhandbok för kommunens texter. Traditionellt sprids en sådan handbok som ett dokument eller en webbsida som medarbetarna förväntas läsa. Det finns åtminstone tre sätt att dela den med AI-stöd.

Det första är att **dela en lösning**: kommunen bygger en skrivassistent, och andra kan använda den om de tar över appen och den plattform den kör på. Det andra är att **dela metoden**. Det har Amsterdam gjort. Kommunens innovationsteam har paketerat handboken som en skill, `amsterdam-stijl`, enligt den öppna standarden Agent Skills.[@amsterdam][@agentskills] En skill är en mapp med en instruktionsfil som AI-assistenten läser in när uppgiften kräver det. Kärnan i Amsterdams skill är en hållning om tilltal: texten ska inte gå från "kommunen" till "medborgaren", utan "van mij naar u/jou", från mig till dig. AI-miljöer som stöder standarden kan läsa skillen, och eftersom den har en öppen licens får andra kommuner kopiera och anpassa den.

Det tredje är att **dela kunskapen**: själva reglerna, ordlistorna och källorna som handboken bygger på, i en form där varje uppgift har en källa och ett datum och där både människor och AI-system läser samma underlag.

De tre formerna utesluter inte varandra, men de ställer olika krav. En app är ofta bunden till sin plattform. En metod och ett kunskapsunderlag kan i större utsträckning följa med när organisationen byter AI-modell eller leverantör. Amsterdams skill visar samtidigt en begränsning. Den saknar tester, och vissa formuleringar ger skäl att tro att den läses in även när den inte behövs. Att något är öppet publicerat säger ännu ingenting om hur väl det fungerar.

Det gäller också Tønsberg. Repot redovisar själv var skillsen står: en är i bruk, en har testats en gång och två har ännu inte prövats på en ny app. Det anger ingen organisation som avsändare, men namnet och arbetsmodellen som skillsen hänvisar till pekar mot innovationsarbetet i Tønsbergs kommun.[@tonsberg] Det är alltså ett litet experiment, inte en kommunal tjänst.

## Vad inventeringen hittade

Inventeringen omfattade Norden, Nederländerna och övriga Europa, EU-nivån, Storbritannien och några länder utanför Europa, med sökningar på nationella språk både på och utanför GitHub. Den skilde mellan fem typer: Agent Skills, promptbibliotek (fristående instruktionstexter som användaren klistrar in), agentplattformar, kunskapsinfrastruktur och bredare samverkan. Sex exempel visar bredden.

**Norska Nav** är ett av de mest utvecklade exemplen, särskilt när det gäller att utvärdera hur AI-agenter väljer och använder skills. Repot `navikt/copilot` innehåller 46 skills under MIT-licens, tillsammans med en körmiljö för kodagenter och ett format för att paketera agenter.[@nav-copilot] Skälet för öppenheten är principiellt: "offentlig finansierte løsninger bør være offentlig tilgjengelige".[@nav-oppen] Nav har publicerat förregistrerade tester av om skillsen läses in när de ska, med en kontrollskill och frågor som ligger nära men utanför skillens område. Den 10 december 2026 redovisade Nav ett negativt resultat. Nya beskrivningar gjorde två skills sämre, och deras gamla beskrivningar behölls. "Resultatet er et hint, ikke en dom", skriver Nav om sina mätningar.[@nav-evals] Enligt Navs egna siffror ökade antalet sessioner i Navs agentverktyg från 766 i oktober till 1 609 i november 2026, och den skill som laddas oftast är den för klarspråk.[@nav-bruk]

**Den norska kommunsektorn** arbetar med frågan på två spår. KS Digital, de norska kommunernas digitaliseringsorganisation, har publicerat tio öppna skills för bland annat språkvård, universell utformning och säker kod. Repot beskriver sig som nytt och säger att skillsen är skrivna utan sökvägar eller kommandon som bara finns i ett verktyg.[@ks-skills] Samtidigt undersöker KS och KS Digital en möjlig gemensam nationell AI-satsning för kommuner och fylkeskommuner. Utgångspunkten är "gjenbrukbare komponenter i et modulært økosystem, uten å låse kommunesektoren til én eller noen få leverandører". I en marknadsdialog hösten 2026 frågade de bland annat hur kommunerna kan dela "oppsett, agenter, systemprompter, RAG-oppsett og integrasjoner" utan att dela personuppgifter eller sekretessbelagd information, och hur delade komponenter ska "godkjennes, versjoneres, forvaltes og avvikles". Dialogen är inget beslut. KS skriver uttryckligen att det inte är beslutat om någon upphandling ska göras, hur den i så fall ska utformas eller vad den ska omfatta.[@ks-dialog] Repot och dialogen hänvisar inte till varandra. Men tillsammans visar de att den norska kommunsektorn inte bara undersöker hur kommunerna kan få tillgång till gemensam AI-teknik, utan också hur de komponenter och instruktioner som gör tekniken användbar kan delas, kvalitetssäkras och förvaltas.

**Nederländerna** har en katalog med skills på developer.overheid.nl, ett experiment på uppdrag av inrikesministeriet. En del av den gör nationella tekniska standarder, till exempel för API:er och identitetshantering, till skills. Alla tio skills i den delen har ännu status "concept".[@overheid-standaarden] Det intressanta är styrningen. Varje skill ska gå igenom åtta steg från AI-utkast till godkännande av den som äger standarden, och den ska testas med minst två AI-assistenter, varav minst en med öppen källkod eller från Europa. Dokumentationen är ovanligt rak om gränserna. Skills ska inte ses som "een compliance garantie", och eftersom de styr hur annan programvara beter sig "moeten ze in bepaalde context als software worden behandeld".[@overheid-verantw] Registret beskriver sig självt som "een verkenning, geen vastgestelde standaard".[@overheid-register]

**Frankrike** visar hur en riktlinje kan bli en skill. DINUM, den franska statens digitaliseringsmyndighet, publicerar skills i två nivåer: officiella, som myndighetens AI-avdelning står bakom, och experimentella, som den inte står bakom. En av de officiella gör den statliga guiden för AI-användning till en skill för statsanställda. Hållningen är pedagogisk snarare än kontrollerande: flagga problemet tydligt, "sans bloquer", förklara regeln och föreslå ett alternativ som följer den.[@dinum]

**Japan** är, bland de initiativ som inventeringen har identifierat, det enda där en regering i ett styrdokument har slagit fast att ett skillbibliotek ska byggas för hela statsförvaltningen. Det japanska initiativet är särskilt intressant eftersom ambitionen sträcker sig bortom systemutveckling. Digitala byråns standard för den statliga AI-plattformen Gennai beskriver skills som ett sätt att göra tyst kunskap explicit. Medarbetare ska i dialog med AI beskriva arbetets syfte, bedömningskriterier, referensmaterial, arbetsmoment, kontroller, undantag och format, så att det som tidigare berodde på enskilda personers erfarenhet blir reproducerbart och möjligt att granska.[@gennai]

Skillsen ska sedan delas i Gennai-biblioteket (源内ライブラリ), både inom och mellan departementen. Biblioteket är tänkt att fungera som en marknadsplats, där betyg och användning avgör vad som väljs ut och förbättras och där befintliga skills kan vidareutvecklas, så att departementen slipper "uppfinna hjulet" var för sig. Det ska omfatta ett brett spektrum av förvaltningsuppgifter, bland annat utredning, statistik och dataanalys, policyutveckling, lagstiftningsarbete, handläggning, bidrag, upphandling, planering, budget, dokumentproduktion, översättning, personalfrågor, utbildning, kommunikation, krisberedskap och revision.[@gennai]

Här behöver tre saker hållas isär. *Inriktningen är beslutad*: standarden säger att biblioteket ska byggas. *Funktionerna är planerade*: standarden konstaterar att det inte är lämpligt att dela skills villkorslöst, och att system för granskning, kvalitetsbedömning, säkerhetskontroll, versionshantering och avveckling behöver byggas upp. Bilden av biblioteket är märkt "開発中", under utveckling. *I drift finns plattformen*: i december 2026 erbjöd Gennai 36 AI-tillämpningar till departementen och myndigheterna.[@gennai] Sedan oktober 2026 rullas en agentmiljö ut till de omkring 180 000 statsanställda, och Digitala byrån planerar att släppa agentmiljön som öppen källkod omkring februari 2027.[@gennai-sida] Den andra upplagan av standarden, från december 2026, ändrar framför allt säkerhetsreglerna för agentmiljön. Avsnittet om biblioteket är oförändrat sedan den första upplagan i oktober.[@gennai]

**AI Lab for Cities vid Harvard** driver en öppen katalog, Civic Skill Exchange, med ett tydligt löfte: "a city that solves a problem once can hand the solution to the next hundred cities". Katalogen har två nivåer, men även den högre är uttryckligen "not an independent audit". Vid inventeringen hade ingen stad eller myndighet publicerat något i den.[@cse]

Utöver dessa finns flera mindre exempel. Oslo kommune har en intern plugin-marknadsplats och skills för sitt designsystem, med testfall men utan licensfil.[@oslo-punkt] British Columbias provinsregering har publicerat skills för strategisk planering med regeln att aldrig hitta på organisatoriska fakta, mål eller uppdrag.[@bcgov] Storbritannien har ett promptbibliotek som i december 2026 innehöll 47 prompter, varav 17 var granskade av sakkunniga. Varje prompt bär förbehållet att biblioteket "has not been formally evaluated".[@uk-prompts] Singapore visar den andra ytterligheten. Omkring 80 procent av landets 150 000 tjänstepersoner har använt den statliga AI-chatten, men de assistenter som medarbetarna bygger delas inom team, inte i ett gemensamt bibliotek.[@pair]

## Mönster

Exemplen skiljer sig åt, men några drag återkommer i det material som inventeringen har gått igenom.

**Samma motivering.** Initiativen säger ofta nästan ordagrant samma sak: undvik dubbelarbete. Den nederländska kommunföreningen VNG föreslog att kommunerna skulle bära kostnaderna gemensamt "zonder de lasten 342 keer apart te dragen", och räknade med en fördelning på "80% generiek en 20% lokaal maatwerk".[@vng] Den brittiska regeringen ville att departementen skulle "learn from each other, avoid duplication".[@uk-hub] Japan vill undvika att hjulet uppfinns på nytt, och KS beskriver hur kommunerna i dag gör samma bedömningar var för sig.[@ks-dialog] KS Digital skriver att kommunerna i stor utsträckning redan har tillgång till verktygen, och att det som saknas är "felles måter å jobbe på – strukturer, standarder og løsninger som kan brukes på tvers". Texten handlar om AI i allmänhet, inte om skills.[@ksd-samarbeid] Svenska Digg beskriver i en slutrapport om data och AI samma problem som "dubbelarbete, begränsad återanvändning och svårigheter att skala lösningar".[@digg]

**Mest för utvecklare.** Det mesta som har publicerats hjälper programmerare att följa en organisations tekniska riktlinjer. Exemplen som rör verksamheten, som Amsterdams skrivhandbok, DINUM:s användarguide, Tønsbergs recept, BC:s planeringsmetod och Japans bibliotek, är fortfarande få.

**Kvalitetssäkringen är under uppbyggnad, och initiativen säger det själva.** Japan ska bygga granskningen, Nederländerna kallar sina skills utkast, Storbritannien har inte utvärderat sitt bibliotek och Harvard gör ingen oberoende granskning. Att det redovisas öppet är en styrka. Inventeringen visar flera ansatser till kvalitetssäkring, men det finns fortfarande begränsade belägg för vilka granskningsmodeller som fungerar bäst när metoder ska återanvändas mellan organisationer.

**Belägg för användning finns främst för plattformar.** Det finns siffror för hur många som använder Singapores och Japans plattformar och Navs miljö. Inventeringen har inte hittat några nedladdnings- eller användningssiffror för delade skill- eller promptbibliotek. Navs uppgift om att klarspråksskillen laddas oftast gäller användningen inom Nav.

**Dubbelarbetet har redan börjat.** I Norge finns minst fyra separata skills för klarspråk, från Nav, KS, Oslo och en privatperson. Samtidigt finns ett inofficiellt norskt repo med skills som heter till exempel `nav-brevhjelp` och `skattemelding-hjelp`, utan förbehåll om att de saknar koppling till myndigheterna.[@kiferdighet]

## Fyra former av delning

Hur förhåller sig det här till det offentlig sektor redan delar? En användbar analysmodell skiljer mellan fyra former av delning.

{{figur:fyra-former}}
Figur 1. Fyra former av delning med exempel från inventeringen. Indelningen är en analysmodell och inte de enskilda initiativens egen beskrivning.

**Infrastruktur** svarar på frågan var AI körs: plattformar, modeller och körmiljöer. **Lösningar** är färdiga tjänster som andra kan ta över. **Arbetsmetoder** beskriver hur arbetet görs: skills, instruktioner, arbetsflöden och testfall. **Kunskap** beskriver vad som gäller, med källor, datum och versioner, i en form som maskiner kan läsa.

Infrastruktur och färdiga digitala lösningar är ofta beroende av en viss teknisk miljö. Den som vill använda en delad chattbot behöver i regel också den plattform den körs på. Arbetsmetoder och strukturerade kunskapsunderlag kan däremot i större utsträckning utformas för att användas i flera olika AI-miljöer, eftersom de i grunden är text och strukturerad data. Gränsen mellan arbetsmetod och kunskap är praktisk snarare än principiell. En skrivhandbok innehåller både en metod och sakuppgifter. Men skillnaden spelar roll för förvaltningen, eftersom metoder och fakta ändras i olika takt och av olika skäl. [Artikeln om AI-anpassad verksamhetskunskap](insikt:fran-dokument-till-ai-anpassad-verksamhetskunskap) utvecklar det resonemanget.

> [!tolkning] Formerna kompletterar varandra. En gemensam plattform utan gemensamma metoder kan flytta dubbelarbetet ett steg upp: alla använder samma teknik, men varje organisation skriver sina egna instruktioner för samma uppgift. Det är just den risken som KS Digitals frågor om delade agenter och systemprompter tar sikte på.

## Den svenska bilden

I Sverige finns flera satsningar på gemensam AI-förmåga. Inventeringen har inte hittat något beslut i någon av dem om att använda skills eller kunskapspaket. Däremot beskriver flera av dem de problem som en sådan delning skulle kunna adressera.

| Initiativ | Läge december 2026 | Vad som delas | Beröringspunkt |
|---|---|---|---|
| Sveriges AI-strategi | Beslutad februari 2026 | Mål och inriktning | Splittrade lösningar "försvårar för offentliga aktörer att dela AI-lösningar och kompetens med varandra" |
| AI-verkstaden (Försäkringskassan och Skatteverket) | Pilot sedan juli 2026, byggs ut successivt till 2030 | AI-tjänster, labbmiljö och vägledning | Ska ge fler tillgång till "gemensam teknik, arbetssätt och kunskap" |
| Dela Digitalt (SKR och Göteborgsregionen) | I drift sedan 2016 | Användarnas egna idéer, metoder och verktyg | Erfarenhetsutbyte utan granskning |
| DELA (SKR och Adda) | I drift | Beprövade lösningar med visad nytta, paketerade av SKR och Adda | Paketering och kurering |
| Kommungemensam AI-satsning (Handslaget) | Pågår; implementeringsstöd planeras till våren 2027 | Konkreta underlag, spridda via DELA | Producerar verksamhetskunskap, i dag som dokument |
| Färdplan för AI i regionerna | Mål och aktiviteter till 2030 | Gemensamma tillämpningar, metodstöd, kvalitetsgranskning | Formen för delning ska utredas |
| Svea (AI Sweden) | Etapp 3 till mars 2027; öppen källkod planerad | Gemensam assistent med kunskapskällor | Gemensamma kunskapskällor |
| Eneo (Sundsvall, Ånge och en användarförening) | I drift, öppen källkod | Plattform för assistenter | Delade promptar och tillämpningar inom plattformen |

Strategin pekar ut problemet men inte formen för lösningen.[@ai-strategi] AI-verkstaden, som Försäkringskassan och Skatteverket etablerar på regeringens uppdrag, gäller i första hand infrastruktur och tjänster.[@aiv-uppdrag] I utredningen inför uppdraget beskrev myndigheterna ett problem som ligger nära arbetsmetoderna, nämligen vad som händer "när alla offentliga aktörer ska göra sina egna tolkningar av regelverken, såsom dataskyddsförordningen och AI-förordningen". Rapporten nämner inte prompter eller agenter.[@aiv-rapport] Verksamheten är i en pilotfas och ska byggas ut successivt fram till 2030.[@aiv-fk] Verkstadens webbplats beskriver syftet bredare än infrastruktur: "Fokus ligger på att fler ska få tillgång till gemensam teknik, arbetssätt och kunskap."[@aiv-faq] I vilken form arbetssätten ska delas framgår inte.

Två plattformar som SKR står bakom visar olika sätt att dela. **Dela Digitalt** är en mötesplats där enskilda personer och verksamheter delar utvecklingsidéer, metoder och verktyg och själva ansvarar för innehållet.[@dela-digitalt] **DELA** är kurerat. Där publiceras lösningar som är "skarpt implementerad i minst en kommunal eller regional verksamhet", har påvisade effekter och går att använda i en majoritet av kommuner eller regioner. En lösning kan vara ett verktyg, ett arbetssätt, en process eller en applikation, och SKR och Adda paketerar den tillsammans med den som delar.[@dela] Den kommungemensamma AI-satsningen inom Handslaget tar fram konkreta underlag och implementeringsstöd, bland annat för AI-stödd schemaläggning och mötesdokumentation, och ska sprida dem via DELA.[@handslaget] Regionernas färdplan har den mest utvecklade beskrivningen av en livscykel för delade underlag som inventeringen har hittat: metodstöd för hur lösningar ska "identifieras, kvalificeras, paketeras, delas, skalas och följas upp", kvalitetsgranskning före publicering och ett mål om att minst tio regioner ska besluta att återanvända underlag från andra regioner. Men färdplanen konstaterar också att formen är öppen: "Hur lösningar och underlag för AI på bästa sätt ska delas mellan regionerna kommer utredas."[@fardplan]

Svea, AI Swedens gemensamma assistent, och Eneo, den öppna plattform som Sundsvall och Ånge tagit fram, är infrastruktur, med inslag av gemensamma kunskapskällor respektive delade promptar inom plattformen. AI Sweden planerar att släppa Sveas källkod under första kvartalet 2027, men utan innehållet i de nationella kunskapskällorna.[@svea][@eneo] Den enda svenska offentliga publiceringen av Agent Skills som inventeringen har hittat är Sundsvalls kommuns skills för systemutveckling.[@sundsvall]

> [!tolkning] Ett experiment med skills är inte en beprövad lösning och uppfyller inte DELA:s kriterier bara för att det är öppet publicerat. Men skills och kunskapspaket skulle kunna bli kompletterande format för det som redan tas fram. När kommuner eller regioner gemensamt tar fram ett metodstöd behöver resultatet inte stanna vid en rapport eller en vägledning. Ett implementeringsstöd för AI-stödd schemaläggning skulle till exempel kunna ges ut som en vägledning för medarbetare, en beräkningsmall för nyttokalkylen, en skill för AI-assistenter och gemensamma testfall. Om kunskapsunderlaget också görs maskinläsbart, med källor och datum, kan flera AI-tjänster använda det utan att varje organisation behöver återskapa innehållet. Det kräver inga nya organisationer, bara fler format från de samarbeten som redan finns. Det är en möjlighet, inget som har beslutats, och det är inte självklart att det är rätt prioritering för initiativen.

## Generellt, nationellt och lokalt

En delad metod måste nästan alltid anpassas. Frågan är hur det kan göras utan att varje organisation skriver om den från början. Flera initiativ arbetar med samma lösning: att dela upp innehållet i lager.

{{figur:tre-lager}}
Figur 2. Tre lager i en delad arbetsmetod, med klarspråk som exempel. Konceptuell illustration.

Klarspråk visar varför. Principerna för begriplig text är i stort sett desamma i Norge, Nederländerna och Sverige. Det nationella lagret skiljer sig: i Sverige språklagens krav på vårdat, enkelt och begripligt språk och Myndigheternas skrivregler. Det lokala lagret är organisationens egna val, som tilltal, ordlista och mallar. Amsterdams "van mij naar u/jou" hör hemma där. Skillverkets egen skill för [klarspråk](skill:klarsprak) bygger på de två första lagren. Organisationens egna skrivregler hanteras som ett tredje: skillen listar skillnaderna mot de nationella reglerna och låter organisationen välja.

Initiativen beskriver samma idé på olika sätt. Harvards katalog märker varje skill som generell eller lokaliserad.[@cse] Tønsbergs metod sorterar innehållet i det som är fast, det som ska anpassas och det som är tillfälligt.[@tonsberg] VNG talar om 80 procent gemensamt och 20 procent lokalt.[@vng] [Artikeln om skills och grafiska profiler](insikt:en-skill-behover-inte-veta-vilken-farg-din-kommun-har) visar samma princip för visuella uttryck: en metod för konsekvensanalys behöver inte veta vilken färg kommunen har.

> [!tolkning] Lagren gör det möjligt att dela mer än man kanske tror. Det mesta av en bra metod är generellt och kan delas brett, även mellan länder. Det nationella lagret kan förvaltas gemensamt inom landet. Bara det lokala behöver ägas av den enskilda organisationen. Om lagren blandas i samma fil måste hela metoden skrivas om varje gång den flyttas.

## Kunskapspaket och samverkan mellan myndigheter

Den fjärde formen, delad kunskap, är den minst utvecklade i inventeringen. Det finns öppna data via MCP-servrar, till exempel för Frankrikes dataportal, och gemensamma kunskapskällor inom enskilda plattformar, som i Svea. Men inventeringen har knappt hittat några exempel på verksamhetskunskap som flera myndigheter förvaltar gemensamt för både människor och AI-system. Det är synd, för det är där en del av den största nyttan kan finnas.

Tänk på en sjuksköterska som är utbildad utanför EU och överväger att arbeta i Sverige. Personen behöver förstå reglerna för arbetstillstånd, kraven för svensk legitimation, möjligheterna till kompletterande utbildning och hur arbetsmarknaden ser ut. Informationen finns hos flera organisationer: Migrationsverket, Socialstyrelsen, lärosätena och Arbetsförmedlingen. Men för den enskilda personen är det inte organisationernas olika ansvarsområden som är det viktiga. Det är vägen framåt.

[Fallstudien om Legal Pathways](insikt:legal-pathways) beskriver ett privat projekt med källbelagd vägledning om arbetstillstånd och legitimation, där en guide, en granskningsapp, en MCP-server och en AI-chatt läser från samma underlag. Projektet innehåller uppgifter som i verkligheten ägs av flera myndigheter. Det väcker en fråga som går utöver projektet: hur skulle ett sådant underlag kunna förvaltas om myndigheterna själva stod för var sin del?

{{figur:federerat-paket}}
Figur 3. Illustrationen visar en möjlig framtida samverkansmodell, inte ett befintligt myndighetssamarbete inom Legal Pathways eller på annat håll.

> [!hypotes] En möjlig modell är federerad. Migrationsverket förvaltar uppgifterna om arbetstillstånd och lönekrav, Socialstyrelsen om legitimation inom vården, UHR om bedömning av utländsk utbildning, Skolverket om lärarlegitimation, Arbetsförmedlingen om yrken och matchning och lärosätena om kompletterande utbildning. Varje del har källor, datum och en ägare. Delarna sätts samman till ett gemensamt maskinläsbart paket som kan användas för vägledning till allmänheten, i AI-assistenter, som stöd för handläggare och arbetsgivare, i Agent Skills och via API eller MCP. Myndigheterna behöver då inte nödvändigtvis utveckla en gemensam AI-assistent för att erbjuda mer sammanhängande vägledning. De kan också samverka kring den underliggande kunskapen och låta den användas i många olika tjänster, egna och andras.

Modellen är hypotetisk, och mycket skulle behöva utredas innan den kan prövas. Vem håller ihop paketet, och med vilket mandat? Vilka rättsliga förutsättningar finns för att en myndighets uppgifter används i en annan myndighets eller en privat aktörs tjänst? Hur ansvarar varje myndighet för sin del när den återges i ett sammanhang som myndigheten inte kontrollerar? Hur förvaltas källorna, och hur hanteras motstridiga uppgifter så att de synliggörs i stället för att jämnas ut? Det nederländska arbetet ger en ledtråd. Varje skill för standarderna har en fil som redovisar kända motsägelser mellan källorna, till exempel när den publicerade versionen av en standard skiljer sig från versionen i källkoden, och källorna bevakas så att en ändring upptäcks.[@overheid-verantw]

Samma mönster finns på andra områden där kunskapen är spridd. **Sjukfrånvaro och rehabilitering** berör Försäkringskassan, arbetsgivare, regionerna, Arbetsförmedlingen och arbetsmiljöregler. **Kompetensförsörjning** berör prognoser, utbildningsutbud och regler om validering hos flera myndigheter. **Offentlig upphandling** bygger på lagstiftning, vägledning från tillsynsmyndigheten och stöd från flera nationella aktörer. På alla tre områdena läser den som söker vägledning i dag flera källor och sätter själv ihop bilden. Om det skulle löna sig att förvalta kunskapen gemensamt är en öppen fråga. Svaret beror bland annat på hur ofta den ändras och hur många som behöver den.

## Vad som krävs

Inventeringen visar inte vad som fungerar bäst, men den visar vilka frågor de mest utvecklade initiativen brottas med.

**Test.** Nav testar om skills läses in när de ska och redovisar även negativa utfall.[@nav-evals] Oslo har testfall där ingen skill ska aktiveras.[@oslo-punkt] Nederländerna kräver test med minst två AI-assistenter.[@overheid-verantw] Inventeringen har inte hittat några publicerade, systematiska resultat om skillsen gör arbetet bättre. En delad metod behöver testfall som följer med den, så att mottagaren kan pröva den i sin egen miljö. Den norska kommunsektorn prövar ett sätt att göra sådana tester möjliga utan riktiga personuppgifter. KS Digital bygger SandboKS, en övningskommun med syntetiska invånare, ärenden och data, där fackmiljöer, utvecklare och leverantörer ska kunna testa AI på kommunala uppgifter och dela tester och erfarenheter med andra. De första scenarierna gäller färdtjänstkort och utdrag ur belastningsregistret, och en pilot med två till tre kommuner var planerad till november och december 2026. KS Digital påpekar själva att ett lyckat test i SandboKS inte betyder att en lösning är klar att användas i verksamheten.[@ksd-sandboks] SandboKS gäller AI-lösningar i allmänhet, inte skills, men visar hur en gemensam testmiljö skulle kunna se ut. [Artikeln om verksamhetskompetens som digital infrastruktur](insikt:verksamhetskompetens-som-digital-infrastruktur) beskriver varför testfallen är en tillgång i sig.

**Portabilitet.** Agent Skills är en öppen standard som flera AI-miljöer stöder, men det betyder inte att en skill fungerar likadant överallt.[@agentskills] Det som i första hand går att flytta är instruktionerna, metodstödet och vissa resurser, som mallar och referenstexter. Skript, kopplingar till verktyg, behörigheter, integrationer och den automatiska aktiveringen kan behöva anpassas och testas separat i varje miljö. KS Digital har tagit konsekvensen och skrivit sina skills utan sökvägar och kommandon som bara finns i ett verktyg.[@ks-skills] Även kunskapspaket behöver en överenskommen struktur för att olika tjänster ska kunna läsa dem.

**Säkerhet.** En skill är text, men den styr vad en agent gör. Oslo kommune avråder sina utvecklare från att installera plugins från tredje part, "fordi de kan inneholde skadevare".[@oslo-ki] En delad metod behöver granskas med samma allvar som delad kod, särskilt om den innehåller skript eller ger agenten tillgång till system.

**Licenser.** Licensen avgör vad mottagaren får göra med innehållet. Ett öppet publicerat repo utan licens kan läsas, och idéerna i det kan diskuteras och refereras med källhänvisning. Men att kopiera texten, ändra den och sprida den vidare kräver i regel upphovsrättshavarens tillstånd. Med en öppen licens är de rättigheterna givna på förhand, ibland med villkor om att ändringar ska delas vidare under samma licens. EU:s förordning om ett interoperabelt Europa ger en förebild. Den räknar riktlinjer och dokumenterade tekniska komponenter till interoperabilitetslösningar, förordar licenser utan restriktioner och kräver att lösningar som delas via den europeiska portalen underhålls.[@interop] Skyldigheten att dela gäller bara lösningar för gränsöverskridande offentliga tjänster, så för de flesta skills är förordningen en förebild snarare än ett krav.

**Källor och aktualitet.** En metod som bygger på regler blir fel när reglerna ändras. Därför behöver varje uppgift en källa och ett datum, och någon måste bevaka källorna. Det är kunskapspaketens särskilda styrka och särskilda kostnad.

**Ansvar.** Det behöver framgå vem som står bakom en delad metod och vad det innebär. DINUM:s uppdelning i officiella och experimentella skills och Nederländernas krav på att standardens ägare godkänner skillen är två svar.[@dinum][@overheid-verantw] Japan lägger till en gräns: där uppgiften påverkar medborgarnas rättigheter och skyldigheter krävs tjänstepersonens egen kontroll och bedömning.[@gennai]

**Information.** Tønsbergs regel är enkel: inga personuppgifter, inga uppgifter om ärenden och inga interna namn i skillsen.[@tonsberg] En metod kan delas brett just för att den inte innehåller sådant.

## Risker

Fyra risker förtjänar särskild uppmärksamhet.

**Falsk trygghet.** En skill med regelefterlevnad i namnet kan få användaren att tro att resultatet följer reglerna. Den nederländska formuleringen är värd att upprepa: skills är ingen garanti för regelefterlevnad.[@overheid-verantw] Att en myndighet publicerar en skill betyder inte heller att den är granskad eller passar en annan organisation.

**Förvaltningskostnad.** En publicerad metod måste underhållas. Flera av repona i inventeringen är bara några veckor gamla, och ingen vet ännu hur många som fortfarande förvaltas om två år.

**Förväxling.** Inofficiella skills med myndigheters namn kan spridas lika lätt som officiella.[@kiferdighet] Utan tydliga avsändare och kataloger blir det svårt för användaren att veta vad som är vad.

**Tunt kunskapsläge.** Inventeringen har inte hittat några studier av vad delade arbetsmetoder ger i offentlig sektor. Både argumenten för och farhågorna bygger hittills mest på resonemang och enstaka erfarenheter.

## Nordiskt och europeiskt utbyte

De norska initiativen publicerar på ett språk som svenska läsare förstår, och i flera avseenden har de kommit längre än de svenska. Nav, KS, Oslo och Digdir har redan stött på frågorna om test, licens, katalog och förvaltning. Nederländerna har en av de mest genomarbetade styrningsmodellerna i inventeringen, och Frankrike visar hur en riktlinje kan bli en skill.

> [!tolkning] Ett utbyte behöver inte börja med en gemensam plattform. Det kan börja med enklare saker: att varje publicerad skill har licens, ägare och status, att initiativen använder samma sätt att beskriva den, att testfall delas så att en metod kan prövas i ett annat land och att det generella lagret i en metod hålls skilt från det nationella. Det sista gör det möjligt att dela metoden mellan länder även när reglerna skiljer sig.

## Nästa steg

Offentlig sektor har under lång tid byggt upp former för att dela digitala lösningar, standarder och erfarenheter. AI-agenter skapar en möjlighet att också dela de arbetsmetoder och den verksamhetskunskap som ligger bakom lösningarna.

Det innebär inte att alla organisationer behöver använda samma AI-modell, samma plattform eller samma applikation. Det som skulle kunna förvaltas gemensamt är i stället delar av de metoder, kunskapsunderlag och kvalitetskriterier som olika organisationer behöver. Inventeringen ger stöd för det som riktning. Problemet med dubbelarbete beskrivs på liknande sätt i de länder som har undersökts, och det försvinner inte av att alla använder samma plattform. Det flyttar till instruktionerna.

Det svåra är inte att publicera en metod. Det har många redan gjort, ofta på några veckor. Det svåra är att förvalta den: att visa att den fungerar, att hålla den aktuell, att tala om vem som står bakom den och att göra det möjligt för andra att anpassa den utan att skriva om den. Där står de flesta initiativ fortfarande i början, och de säger det själva. Om de frågorna får svar kan nästa steg i AI-samverkan handla om mer än att dela teknik. Det kan också handla om att bygga och förvalta gemensam verksamhetskompetens i en form som både människor och AI kan använda.

Receptet från Tønsberg är en bra måttstock. Det är inte färdigt när det är skrivet, utan "når noen har bygget en ny app med den, i en ny sammenheng". Detsamma gäller varje delad arbetsmetod och varje kunskapspaket. Värdet visar sig först när någon annan har lagat rätten i sitt eget kök och fått ett bra resultat.
