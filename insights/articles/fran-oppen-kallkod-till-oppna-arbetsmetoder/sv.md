---
title: Från öppen källkod till öppna arbetsmetoder – nästa steg för AI-samverkan i offentlig sektor?
slug: fran-oppen-kallkod-till-oppna-arbetsmetoder
summary: Offentliga organisationer i flera länder har börjat dela inte bara kod och data utan också arbetsmetoder och verksamhetskunskap i en form som AI-agenter kan använda. Artikeln går igenom vad som faktiskt finns i Norden, Europa och andra delar av världen, hur det förhåller sig till de svenska satsningarna på gemensam AI-förmåga och vad som skulle krävas för att delade metoder och kunskapspaket ska gå att lita på.
---

I ett litet GitHub-repo som att döma av namnet hör till innovationsarbetet i Tønsbergs kommun, sydväst om Oslo, finns fyra AI-skills. En av dem beskriver hur man gör en app som fungerar till en metod som andra kan återanvända. Principen står i fetstil: "vi deler oppskriften, ikke appen". Receptet delas, inte appen.[@tonsberg]

Tanken är att utseende och kod byggs på nytt varje gång, men efter en beskrivning av vad appen ska kunna, hur den byggs och vad som ska levereras. Kod som inte beror på designen kan delas som byggklossar. Och receptet är inte färdigt när det är skrivet. "Den er ferdig når noen har bygget en ny app med den, i en ny sammenheng." Repot redovisar själv var skillsen står: en är i bruk, en har testats en gång och två har ännu inte prövats på en ny app.

Formuleringen fångar en förskjutning som syns på flera håll. Offentlig sektor har länge delat öppen källkod och öppna data. Nu publicerar myndigheter och kommuner också något annat: beskrivningar av hur arbetet görs, skrivna så att en AI-agent kan följa dem. Det kan vara en skrivhandbok, en granskningsrutin eller en riktlinje för AI-användning. Det kan också vara en metod för strategisk planering eller för att bygga en app.

Den här artikeln är en omvärldsanalys. Den beskriver vad som finns i Norden, Europa och några andra länder, hur det förhåller sig till de svenska satsningarna på gemensam AI-förmåga och vad som skulle krävas för att delade metoder och kunskapspaket ska bli tillförlitliga. Skillverket, ett oberoende initiativ som inte ingår i SKR:s eller regeringens satsningar, publicerar själv skills och testresultat och är alltså en del av samma rörelse. Inventeringen, med källor, verifieringar och osäkerheter, finns i ett separat researchunderlag.[@sv-research]

## Tre sätt att dela samma sak

Skillnaden blir tydligast med ett exempel. Amsterdam har en skrivhandbok för kommunens texter. Traditionellt sprids en sådan handbok som ett dokument eller en webbsida som medarbetarna förväntas läsa. Det finns åtminstone tre sätt att dela den med AI-stöd.

Det första är att **dela en lösning**: kommunen bygger en skrivassistent, och andra kan använda den om de tar över appen och den plattform den kör på. Det andra är att **dela metoden**. Det har Amsterdam gjort. Kommunens innovationsteam har paketerat handboken som en skill, `amsterdam-stijl`, enligt den öppna standarden Agent Skills.[@amsterdam][@agentskills] En skill är en mapp med en instruktionsfil som AI-assistenten läser in när uppgiften kräver det. Kärnan i Amsterdams skill är en hållning om tilltal: texten ska inte gå från "kommunen" till "medborgaren", utan "van mij naar u/jou", från mig till dig. Vilken AI-miljö som helst som stöder standarden kan läsa skillen, och andra kommuner kan läsa, kopiera och anpassa den, eftersom den har en öppen licens.

Det tredje är att **dela kunskapen**: själva reglerna, ordlistorna och källorna som handboken bygger på, i en form där varje uppgift har en källa och ett datum och där både människor och AI-system läser samma underlag.

De tre formerna utesluter inte varandra, men de ställer olika krav. En app är bunden till sin plattform. En metod och ett kunskapsunderlag kan följa med när organisationen byter AI-modell eller leverantör. Amsterdams skill visar samtidigt en begränsning. Den saknar tester, och vissa formuleringar ger skäl att tro att den läses in även när den inte behövs. Att något är öppet publicerat säger ännu ingenting om hur väl det fungerar.

## Vad som faktiskt finns

Inventeringen omfattade Norden, Nederländerna och övriga Europa, EU-nivån, Storbritannien och några länder utanför Europa, med sökningar på nationella språk både på och utanför GitHub. Den skiljde mellan fem typer: Agent Skills, promptbibliotek (fristående instruktionstexter som användaren klistrar in), agentplattformar, kunskapsinfrastruktur och bredare samverkan. Här är fem exempel som tillsammans visar bredden.

**Nav i Norge** har gått längst. Repot `navikt/copilot` innehåller 46 skills under MIT-licens, tillsammans med en körmiljö för kodagenter och ett format för att paketera agenter.[@nav-copilot] Skälet för öppenheten är principiellt: "offentlig finansierte løsninger bør være offentlig tilgjengelige".[@nav-oppen] Nav har också publicerat något som nästan ingen annan har: förregistrerade tester av om skillsen läses in när de ska. Testerna använder en kontrollskill och fall som ligger nära men utanför skillens område. Den 10 december 2026 redovisade Nav ett negativt resultat. Nya beskrivningar gjorde två skills sämre, och de gamla behölls. "Resultatet er et hint, ikke en dom", skriver Nav.[@nav-evals] Enligt Navs egna siffror ökade antalet sessioner i Navs agentverktyg från 766 i oktober till 1 609 i november 2026, och den skill som laddas oftast är den för klarspråk.[@nav-bruk]

**Nederländerna** har en katalog med skills på developer.overheid.nl, ett experiment på uppdrag av inrikesministeriet. En del av den gör nationella tekniska standarder, till exempel för API:er och identitetshantering, till skills. Alla tio skills i den delen har ännu status "concept".[@overheid-standaarden] Det intressanta är styrningen. Varje skill ska gå igenom åtta steg från AI-utkast till godkännande av den som äger standarden. Den ska testas med minst två AI-assistenter, varav minst en med öppen källkod eller från Europa. Dokumentationen är ovanligt rak om gränserna. Skills ska inte ses som "een compliance garantie", och eftersom de styr hur annan programvara beter sig "moeten ze in bepaalde context als software worden behandeld".[@overheid-verantw] Registret beskriver sig självt som "een verkenning, geen vastgestelde standaard".[@overheid-register]

**Frankrike** visar hur en riktlinje kan bli en skill. DINUM, den franska statens digitaliseringsmyndighet, publicerar skills i två nivåer: officiella, som myndighetens AI-avdelning står bakom, och experimentella, som den inte står bakom. En av de officiella gör den statliga guiden för AI-användning till en skill för statsanställda. Hållningen är pedagogisk snarare än kontrollerande: flagga problemet tydligt, "sans bloquer", förklara regeln och föreslå ett alternativ som följer den.[@dinum]

**Japan** är det enda land i inventeringen där en regering formellt har beslutat att bygga ett skillbibliotek som delas mellan departementen. Digitala byråns standard för den statliga AI-plattformen Gennai, som publicerades i oktober 2026, definierar en skill som de arbetssätt, bedömningskriterier och kontrollmetoder som tidigare fanns hos enskilda medarbetare, gjorda så explicita att en agent kan utföra dem. Biblioteket ska fungera som en marknadsplats där det som fungerar väljs ut och förbättras, och där departementen slipper uppfinna hjulet var för sig. Men standarden innehåller också ett förbehåll. Det är inte lämpligt att dela skills villkorslöst, och system för granskning, kvalitetsbedömning, säkerhetskontroll, versionshantering och avveckling ska byggas upp. Biblioteket är märkt som under utveckling.[@gennai]

**AI Lab for Cities vid Harvard** driver en öppen katalog, Civic Skill Exchange, med ett tydligt löfte: "a city that solves a problem once can hand the solution to the next hundred cities". Katalogen har två nivåer, men även den högre är uttryckligen "not an independent audit". Hittills har ingen stad eller myndighet publicerat något i den.[@cse]

Utöver dessa finns flera mindre exempel. KS Digital, de norska kommunernas digitaliseringsorganisation, har publicerat tio skills. Oslo kommune har en intern plugin-marknadsplats och skills för sitt designsystem, med testfall men utan licens.[@ks-skills][@oslo-punkt] British Columbias provinsregering har publicerat skills för strategisk planering med regeln att aldrig hitta på organisatoriska fakta, mål eller uppdrag.[@bcgov] Storbritannien har ett promptbibliotek som i december 2026 innehöll 47 prompter, varav 17 var granskade av sakkunniga. Varje prompt bär förbehållet att biblioteket "has not been formally evaluated".[@uk-prompts] Singapore visar den andra ytterligheten. Omkring 80 procent av landets 150 000 tjänstepersoner har använt den statliga AI-chatten, men de assistenter som medarbetarna bygger delas inom team, inte i ett gemensamt bibliotek.[@pair]

## Fem mönster

Exemplen skiljer sig åt, men några drag återkommer.

**Samma motivering överallt.** Initiativen säger nästan ordagrant samma sak: undvik dubbelarbete. Den nederländska kommunföreningen VNG föreslog att kommunerna skulle bära kostnaderna gemensamt "zonder de lasten 342 keer apart te dragen", och räknade med en fördelning på "80% generiek en 20% lokaal maatwerk".[@vng] Den brittiska regeringen ville att departementen skulle "learn from each other, avoid duplication".[@uk-hub] Japan vill undvika att hjulet uppfinns på nytt. Svenska Digg beskriver i en slutrapport om data och AI samma problem som "dubbelarbete, begränsad återanvändning och svårigheter att skala lösningar".[@digg]

**Mest för utvecklare.** Det mesta som har publicerats hjälper programmerare att följa en organisations tekniska riktlinjer. Exemplen som rör verksamheten, som Amsterdams skrivhandbok, DINUM:s användarguide, Tønsbergs recept, BC:s planeringsmetod och Japans definition, är fortfarande få.

**Kvalitetssäkringen är olöst, och initiativen säger det själva.** Japan ska bygga granskningen. Nederländerna kallar sina skills utkast. Storbritannien har inte utvärderat sitt bibliotek, och Harvard gör ingen oberoende granskning. Det ska ses som en styrka att detta redovisas öppet. Men det betyder att ingen ännu vet hur en delad metod granskas på ett sätt som mottagaren kan lita på.

**Belägg för användning finns för plattformar, knappast för metoder.** Det finns siffror för hur många som använder Singapores och Japans plattformar och Navs miljö. Inga nedladdnings- eller användningssiffror har hittats för något delat skill- eller promptbibliotek. Navs uppgift om att klarspråksskillen laddas oftast gäller användningen inom Nav.

**Licens och avsändare är ofta oklara.** Oslos och Tønsbergs repon saknar licensfil, vilket betyder att innehållet inte får återanvändas utan tillstånd. DINUM:s licensfil anger en privatperson som upphovsrättsinnehavare. Samtidigt finns ett inofficiellt norskt repo med skills som heter till exempel `nav-brevhjelp` och `skattemelding-hjelp`, utan förbehåll om att de saknar koppling till myndigheterna.[@kiferdighet]

Ett sjätte drag är värt att notera. Dubbelarbetet har redan börjat inom det nya fältet. I Norge finns minst fyra separata skills för klarspråk, från Nav, KS, Oslo och en privatperson.

## Fyra former av delning

Hur förhåller sig det här till det offentlig sektor redan delar? En användbar analysmodell skiljer mellan fyra former av delning.

{{figur:fyra-former}}
Figur 1. Fyra former av delning med exempel från inventeringen. Indelningen är en analysmodell och inte de enskilda initiativens egen beskrivning.

**Infrastruktur** svarar på frågan var AI körs: plattformar, modeller och körmiljöer. **Lösningar** är färdiga tjänster som andra kan ta över. **Arbetsmetoder** beskriver hur arbetet görs: skills, instruktioner, arbetsflöden och testfall. **Kunskap** beskriver vad som gäller, med källor, datum och versioner, i en form som maskiner kan läsa.

De två första formerna är bundna till ett system. Den som vill använda en delad chattbot behöver i regel också den plattform den körs på. De två senare kan följa med mellan modeller och plattformar, eftersom de är text och strukturerad data snarare än programvara. Gränsen mellan arbetsmetod och kunskap är praktisk snarare än principiell. En skrivhandbok innehåller både en metod och sakuppgifter. Men skillnaden spelar roll för förvaltningen, eftersom metoder och fakta ändras i olika takt och av olika skäl. [Artikeln om AI-anpassad verksamhetskunskap](insikt:fran-dokument-till-ai-anpassad-verksamhetskunskap) utvecklar det resonemanget.

> [!tolkning] Formerna kompletterar varandra. En gemensam plattform utan gemensamma metoder kan flytta dubbelarbetet ett steg upp: alla använder samma teknik, men varje organisation skriver sina egna instruktioner för samma uppgift. KS Digital ställde just den frågan till marknaden inför en möjlig gemensam norsk AI-satsning: "Hvordan kan kommuner dele oppsett, agenter, systemprompter, RAG-oppsett og integrasjoner uten å dele personopplysninger eller taushetsbelagt informasjon?" och "Hvordan bør delte komponenter godkjennes, versjoneres, forvaltes og avvikles?"[@ks-dialog] KS har samtidigt skrivit att det inte är beslutat om någon upphandling ska göras.

## Den svenska bilden

I Sverige finns flera satsningar på gemensam AI-förmåga. Ingen av dem har beslutat att använda skills eller kunskapspaket. Däremot beskriver flera av dem de problem som en sådan delning skulle kunna adressera.

| Initiativ | Vad som delas i dag | Beröringspunkt |
|---|---|---|
| Sveriges AI-strategi (februari 2026) | Mål och inriktning | Splittrade lösningar "försvårar för offentliga aktörer att dela AI-lösningar och kompetens med varandra" |
| AI-verkstaden (Försäkringskassan och Skatteverket) | Labb, utvecklings- och produktionsmiljö, katalog över granskade AI-tjänster, vägledning | Ska ge fler tillgång till "gemensam teknik, arbetssätt och kunskap" |
| DELA (SKR och Adda) | Kurerade, beprövade lösningar, paketerade för spridning | Paketeringen och kureringen liknar det delade metoder behöver |
| Kommungemensam AI-satsning (Handslaget) | Konkreta underlag och implementeringsstöd, spridda via DELA | Producerar verksamhetskunskap, i dag som dokument |
| Färdplan för AI i regionerna | Gemensamma tillämpningar, metodstöd och kvalitetsgranskning av underlag | Formen för delning ska utredas |
| Svea (AI Sweden) och Eneo (Sundsvall m.fl.) | Gemensam assistent respektive öppen plattform | Gemensamma kunskapskällor och delade promptar inom plattformen |

Strategin pekar ut problemet men inte formen för lösningen.[@ai-strategi] AI-verkstaden, som Försäkringskassan och Skatteverket etablerar på regeringens uppdrag, gäller i första hand infrastruktur och tjänster.[@aiv-uppdrag] I utredningen inför uppdraget beskrev myndigheterna ett problem som ligger nära arbetsmetoderna, nämligen vad som händer "när alla offentliga aktörer ska göra sina egna tolkningar av regelverken, såsom dataskyddsförordningen och AI-förordningen". Rapporten nämner inte prompter eller agenter.[@aiv-rapport] AI-verkstadens webbplats beskriver ändå syftet bredare: "Fokus ligger på att fler ska få tillgång till gemensam teknik, arbetssätt och kunskap."[@aiv-faq]

DELA, där SKR och Adda paketerar och publicerar beprövade lösningar, är den svenska satsning som ligger närmast delade arbetsmetoder, men för människor. En lösning i DELA kan vara "ett arbetssätt, en process eller en teknisk applikation".[@dela] Den kommungemensamma AI-satsningen inom Handslaget tar fram konkreta underlag och implementeringsstöd, bland annat för AI-stödd schemaläggning och mötesdokumentation, och sprider dem via DELA.[@handslaget] Regionernas färdplan har den mest utvecklade beskrivningen av en livscykel för delade underlag: metodstöd för hur lösningar ska "identifieras, kvalificeras, paketeras, delas, skalas och följas upp", kvalitetsgranskning före publicering och ett mål om att minst tio regioner ska besluta att återanvända underlag från andra regioner. Men färdplanen konstaterar också att formen är öppen: "Hur lösningar och underlag för AI på bästa sätt ska delas mellan regionerna kommer utredas."[@fardplan]

Svea, AI Swedens gemensamma assistent, och Eneo, den öppna plattform som Sundsvall och Ånge tagit fram, är infrastruktur, med inslag av delade kunskapskällor respektive delade promptar inom plattformen.[@svea][@eneo] Den enda svenska offentliga publiceringen av Agent Skills som har hittats är Sundsvalls kommuns skills för systemutveckling.[@sundsvall] Inget svenskt gemensamt promptbibliotek har hittats.

> [!tolkning] Beröringspunkterna är tydliga. AI-verkstadens katalog med redovisade kvalitetskrav, DELA:s paketering och kurering och färdplanens livscykel är alla mekanismer som delade arbetsmetoder och kunskapspaket skulle behöva. Underlagen från den kommungemensamma satsningen är redan verksamhetskunskap som andra ska använda. Om de också gavs ut i en form som AI-assistenter kan läsa, med källor och datum, skulle samma underlag kunna användas både av medarbetare och i kommunernas AI-verktyg. Det är en möjlighet. Det har inte beslutats, och det är inte självklart att det är rätt prioritering för initiativen.

## Generellt, nationellt och lokalt

En delad metod måste nästan alltid anpassas. Frågan är hur det kan göras utan att varje organisation skriver om den från början. Flera initiativ arbetar med samma lösning: att dela upp innehållet i lager.

{{figur:tre-lager}}
Figur 2. Tre lager i en delad arbetsmetod, med klarspråk som exempel. Konceptuell illustration.

Klarspråk visar varför. Principerna för begriplig text är i stort sett desamma i Norge, Nederländerna och Sverige. Det nationella lagret skiljer sig: i Sverige språklagens krav på vårdat, enkelt och begripligt språk och Myndigheternas skrivregler. Det lokala lagret är organisationens egna val, som tilltal, ordlista och mallar. Amsterdams "van mij naar u/jou" hör hemma där. Skillverkets egen skill för [klarspråk](skill:klarsprak) bygger på de två första lagren. Organisationens egna skrivregler hanteras som ett tredje: skillen listar skillnaderna mot de nationella reglerna och låter organisationen välja.

Initiativen beskriver samma idé på olika sätt. Harvards katalog märker varje skill som generell eller lokaliserad och har skills som flyttar en skill mellan lägena.[@cse] Tønsbergs metod sorterar innehållet i det som är fast, det som ska anpassas och det som är tillfälligt.[@tonsberg] VNG talar om 80 procent gemensamt och 20 procent lokalt.[@vng] [Artikeln om skills och grafiska profiler](insikt:en-skill-behover-inte-veta-vilken-farg-din-kommun-har) visar samma princip för visuella uttryck: en metod för konsekvensanalys behöver inte veta vilken färg kommunen har.

> [!tolkning] Lagren gör det möjligt att dela mer än man kanske tror. Det mesta av en bra metod är generellt och kan delas brett, även mellan länder. Det nationella lagret kan förvaltas gemensamt inom landet. Bara det lokala behöver ägas av den enskilda organisationen. Om lagren blandas i samma fil måste hela metoden skrivas om varje gång den flyttas.

## Kunskapspaket och samverkan mellan myndigheter

Den fjärde formen, delad kunskap, är den minst utvecklade i inventeringen. Det finns öppna data via MCP-servrar, till exempel för Frankrikes dataportal, men nästan inga exempel på verksamhetskunskap som flera myndigheter förvaltar gemensamt för både människor och AI-system.

[Fallstudien om Legal Pathways](insikt:legal-pathways) beskriver ett privat projekt med källbelagd vägledning om arbetstillstånd, där en guide, en granskningsapp, en MCP-server och en AI-chatt läser från samma underlag. Projektet innehåller uppgifter som i verkligheten ägs av flera myndigheter. Det väcker en fråga som går utöver projektet: hur skulle ett sådant underlag kunna förvaltas om myndigheterna själva stod för det?

{{figur:federerat-paket}}
Figur 3. En tänkt federerad modell där flera aktörer förvaltar var sin del av ett gemensamt kunskapspaket. Ingen sådan samverkan finns i dag, varken inom Legal Pathways eller på annat håll.

> [!hypotes] En möjlig modell är federerad. Migrationsverket förvaltar uppgifterna om arbetstillstånd och lönekrav, Socialstyrelsen om legitimation inom vården, UHR om bedömning av utländsk utbildning, Skolverket om lärarlegitimation, Arbetsförmedlingen om yrken och matchning och lärosätena om kompletterande utbildning. Varje del har källor, datum och en ägare. Delarna sätts samman till ett gemensamt maskinläsbart paket som kan användas för vägledning till allmänheten, i AI-assistenter, som stöd för handläggare och arbetsgivare, i Agent Skills och via API eller MCP. Myndigheterna behöver då inte bygga en gemensam app eller chattbot. De behöver komma överens om formatet och om hur ändringar och motstridiga uppgifter hanteras.

Modellen har tydliga förutsättningar som inte finns i dag. Någon måste hålla ihop paketet. Varje myndighet måste kunna ange vad som gäller och från när, och ta ansvar för sin del också när den används i andras tjänster. Och konflikter mellan uppgifter måste kunna synliggöras i stället för att jämnas ut. Det nederländska arbetet ger en ledtråd. Varje skill för standarderna har en fil som redovisar kända motsägelser mellan källorna, till exempel när den publicerade versionen av en standard skiljer sig från versionen i källkoden, och källorna bevakas så att en ändring upptäcks.[@overheid-verantw]

Samma mönster finns på andra områden där kunskapen är spridd. **Sjukfrånvaro och rehabilitering** berör Försäkringskassan, arbetsgivare, regionerna, Arbetsförmedlingen och arbetsmiljöregler. **Kompetensförsörjning** berör prognoser, utbildningsutbud och regler om validering hos flera myndigheter. **Offentlig upphandling** bygger på lagstiftning, vägledning från tillsynsmyndigheten och stöd från flera nationella aktörer. På alla tre områdena läser den som söker vägledning i dag flera källor och sätter själv ihop bilden. Om det skulle löna sig att förvalta kunskapen gemensamt är en öppen fråga. Svaret beror bland annat på hur ofta den ändras och hur många som behöver den.

## Vad som krävs

Inventeringen visar inte vad som fungerar, men den visar vilka frågor de som har kommit längst brottas med.

**Kvalitetssäkring och test.** Nav testar om skills läses in när de ska och redovisar även negativa utfall.[@nav-evals] Oslo har testfall där ingen skill ska aktiveras.[@oslo-punkt] Nederländerna kräver test med minst två AI-assistenter.[@overheid-verantw] Ingen av dem har publicerat systematiska resultat om skillsen gör arbetet bättre. Det är också den svåraste frågan. En delad metod behöver testfall som följer med den, så att mottagaren kan pröva den i sin egen miljö. [Artikeln om verksamhetskompetens som digital infrastruktur](insikt:verksamhetskompetens-som-digital-infrastruktur) beskriver varför testfallen är en tillgång i sig.

**Säkerhet.** En skill är text, men den styr vad en agent gör. Oslo kommune avråder sina utvecklare från att installera plugins från tredje part, "fordi de kan inneholde skadevare".[@oslo-ki] En delad metod behöver granskas med samma allvar som delad kod, särskilt om den innehåller skript eller ger agenten tillgång till system.

**Licenser.** Utan licens får innehållet inte återanvändas, hur öppet det än är publicerat. EU:s förordning om ett interoperabelt Europa ger en förebild. Den räknar riktlinjer och dokumenterade tekniska komponenter till interoperabilitetslösningar, förordar licenser utan restriktioner och kräver att lösningar som delas via den europeiska portalen underhålls.[@interop] Skyldigheten att dela gäller bara lösningar för gränsöverskridande offentliga tjänster, så för de flesta skills är förordningen en förebild snarare än ett krav.

**Källor och aktualitet.** En metod som bygger på regler blir fel när reglerna ändras. Därför behöver varje uppgift en källa och ett datum, och någon måste bevaka källorna.

**Ansvar.** Det behöver framgå vem som står bakom en delad metod och vad det innebär. DINUM:s uppdelning i officiella och experimentella skills och Nederländernas krav på att standardens ägare godkänner skillen är två svar.[@dinum][@overheid-verantw] Japan lägger till en gräns: där uppgiften påverkar medborgarnas rättigheter och skyldigheter krävs alltid tjänstepersonens egen bedömning.[@gennai]

**Information.** Tønsbergs regel är enkel: inga personuppgifter, inga uppgifter om ärenden och inga interna namn i skillsen.[@tonsberg] En metod kan delas brett just för att den inte innehåller sådant.

## Begränsningar och risker

Det finns flera skäl att vara försiktig.

**Öppenhet är inte kvalitet.** Att en myndighet publicerar en skill betyder inte att den är granskad, att den fungerar i andra AI-miljöer eller att den passar en annan organisation. De flesta publicerade skills har inga redovisade resultat.

**Falsk trygghet.** En skill som heter något med regelefterlevnad kan få användaren att tro att resultatet följer reglerna. Den nederländska formuleringen är värd att upprepa: skills är ingen garanti för regelefterlevnad.[@overheid-verantw]

**Skills som inte läses in.** En skill som inte aktiveras gör ingen nytta, och en som aktiveras för ofta kan störa annat arbete. Navs negativa resultat visar att även en till synes förbättrad beskrivning kan göra det sämre.[@nav-evals]

**Förvaltningskostnad.** En publicerad metod måste underhållas. Flera av repona i inventeringen är bara några veckor gamla, och ingen vet ännu hur många som fortfarande förvaltas om två år.

**Förväxling.** Inofficiella skills med myndigheters namn kan spridas lika lätt som officiella.[@kiferdighet] Utan tydliga avsändare och kataloger blir det svårt för användaren att veta vad som är vad.

**Tunt kunskapsläge.** Det finns ännu inga studier av vad delade arbetsmetoder ger i offentlig sektor. Både argumenten för och farhågorna bygger på resonemang och enstaka erfarenheter.

**Ett ungt format.** Agent Skills är en öppen standard som flera AI-miljöer stöder, men den är ung, och stödet skiljer sig mellan miljöer.[@agentskills] Det som är portabelt i dag är främst instruktionstexten, inte alla tillhörande funktioner.

## Nordiskt och europeiskt utbyte

De norska initiativen publicerar på ett språk som svenska läsare förstår, och de har kommit längre än de svenska. Nav, KS, Oslo och Digdir har redan stött på frågorna om test, licens, katalog och förvaltning. Nederländerna har den mest genomarbetade styrningsmodellen, och Frankrike visar hur en riktlinje kan bli en skill.

> [!tolkning] Ett utbyte behöver inte börja med en gemensam plattform. Det kan börja med enklare saker: att varje publicerad skill har licens, ägare och status, att initiativen använder samma sätt att beskriva den, att testfall delas så att en metod kan prövas i ett annat land och att det generella lagret i en metod hålls skilt från det nationella. Det sista gör det möjligt att dela metoden mellan länder även när reglerna skiljer sig.

## Håller budskapet?

En möjlig sammanfattning av utvecklingen är att offentlig sektor inte bara behöver samverka kring själva AI-tekniken, utan också kring de arbetsmetoder och den kunskap som gör tekniken användbar i verksamheten. Inventeringen ger stöd för det som riktning. Problemet med dubbelarbete beskrivs likadant i alla länder, och det försvinner inte av att alla använder samma plattform. Det flyttar till instruktionerna.

Men budskapet behöver preciseras. Det svåra är inte att publicera en metod. Det har många redan gjort, ofta på några veckor. Det svåra är att förvalta den: att visa att den fungerar, att hålla den aktuell, att tala om vem som står bakom den och att göra det möjligt för andra att anpassa den utan att skriva om den. Där står alla initiativ fortfarande i början, och de flesta säger det själva.

Det leder tillbaka till Tønsberg. En app-skill är färdig "når noen har bygget en ny app med den, i en ny sammenheng". Samma måttstock passar hela fältet. En delad arbetsmetod har visat sitt värde först när någon annan har använt den i en ny organisation och fått ett bra resultat. Mycket få av de metoder som har publicerats hittills har kommit så långt. Det är där nästa steg i AI-samverkan ligger, oavsett om det tas i Sverige, i Norden eller i Europa.
