---
title: Verksamhetskompetens som digital infrastruktur – varför organisationer bör investera i mer än AI-modeller
slug: verksamhetskompetens-som-digital-infrastruktur
summary: Om metodstöd kan betyda lika mycket som modellval blir frågan vad en organisation själv bör äga, förvalta och dela. Artikeln diskuterar arbetsmetoder och testfall som långsiktiga tillgångar, vad det kostar att förvalta dem, vem som bär ansvaret och var kodifieringen tar slut.
---

Det här är tredje delen i serien *Testa, förstå, tillämpa*. [Den första delen](insikt:nar-mindre-modell-overtraffar-storre) redovisar Skillverkets tester och [den andra](insikt:skills-som-berakningsmassig-genvag) vad metodstödet kostar i resurser. Den här delen är ett perspektiv. Den bygger på testresultaten men handlar om frågor som testerna inte kan avgöra: vad organisationer bör äga, hur gemensam och lokal kunskap kan kombineras och var gränserna går.

## Det som fungerade i alla modeller

I den breda körningen besvarade fem modeller från tre leverantörer samma 262 testfall med och utan Skillverkets skills. Två av modellerna kördes lokalt på en vanlig dator. Modellerna skilde sig mycket åt i förmåga, men samma metodtexter, oförändrade, höjde andelen godkända fall kraftigt för alla fem.[@sv-bred]

För en organisation är det en viktigare iakttagelse än vilken modell som klarade sig bäst. Modeller kommer att bytas ut. Den kunskap som gjorde skillnad, om hur en konsekvensanalys ska göras eller när ett ärende måste lämnas till en människa, var inte bunden till någon av dem.

En reservation hör också hit. När andelen godkända med skill jämfördes per skill var sambandet mellan modellerna bara måttligt: korrelationerna, beräknade ur rapportens tabell per skill, låg mellan 0,19 och 0,65. Med 13–16 fall per skill drar slumpen ned sådana korrelationer, så sambandet kan vara starkare än det ser ut. Men data ger ingen grund för att anta att en metodtext som fungerar bra för en modell fungerar lika bra för en annan. Metoden kan följa med vid ett modellbyte, men dess effekt behöver mätas på nytt.

## Vad som lönar sig att skriva ned

Forskningen om kunskap i organisationer har länge skiljt mellan det som kan skrivas ned och det som inte kan det. Polanyis formulering att "vi vet mer än vi kan säga" påminner om att en del yrkeskunnande sitter i omdöme och erfarenhet.[@polanyi] Nonaka beskrev hur organisatorisk kunskap växer i ett samspel mellan tyst och uttalad kunskap.[@nonaka] Hansen, Nohria och Tierney skilde mellan att kodifiera kunskap för återanvändning och att dela den mellan människor, och menade att organisationer bör välja vilken strategi som ska dominera.[@hansen]

För den här diskussionen är två bidrag särskilt användbara. Cowan, David och Foray hävdade att gränsen mellan tyst och kodifierad kunskap delvis är ekonomisk: det lönar sig att skriva ned när nyttan av återanvändning överstiger kostnaden för att formulera och underhålla texten.[@cowan] Johnson, Lorenz och Lundvall invände att mycket lärande bara sker i praktiken och att en ensidig satsning på kodifiering riskerar att underskatta det.[@johnson]

> [!tolkning] AI-assistenter flyttar inte gränsen för vad som *kan* skrivas ned, men de ändrar kalkylen för vad som *lönar sig* att skriva ned. En arbetsmetod som tidigare lästes av ett fåtal medarbetare, ibland, kan nu användas i varje fråga som ställs till en AI-assistent. Nyttan av en väl formulerad metod ökar, och därmed också kostnaden för en dålig.

## Rutiner som organisationens minne

Organisationsforskningen har ett begrepp för det en skill innehåller: rutiner. Nelson och Winter beskrev rutiner som organisationens sätt att minnas hur saker görs, ett minne som till stor del finns i själva utförandet.[@nelson] Levitt och March beskrev hur organisationer lär genom att föra in erfarenheter i rutiner, men också att rutiner kan bevara inaktuell praxis och skapa en *kompetensfälla*, där organisationen blir så bra på ett invant arbetssätt att den slutar pröva bättre.[@levitt] Feldman och Pentland skilde mellan rutinens nedskrivna form och hur den faktiskt utförs, och argumenterade för att utförandet över tid ändrar rutinen.[@feldman]

Distinktionen säger något viktigt om skills. En skill är rutinens nedskrivna form, inte utförandet. När en AI-assistent följer den uppstår ett nytt utförande, och det kan avvika både från texten och från hur erfarna handläggare gör. Därför behövs testfall: de jämför hur metoden faktiskt utförs med hur den var tänkt. Det är också därför kompetensfällan är en verklig risk. En skill som används i tusentals ärenden sprider sina fel lika effektivt som sina styrkor, och den som inte prövar alternativ upptäcker inte när metoden har blivit fel.

## Köpa förmåga eller bygga kapacitet

Diskussionen om AI i offentlig sektor ställs ofta som en upphandlingsfråga: vilken modell, vilken leverantör, vilken licens. Modellkapacitet går att köpa. Organisationsforskningen ger skäl att tro att den inte räcker.

Cohen och Levinthal införde begreppet *absorptionsförmåga*: en organisations förmåga att känna igen värdet av ny kunskap, ta till sig den och tillämpa den. Förmågan bygger på kunskap som organisationen redan har.[@cohen] Begreppet utvecklades för företag och teknikutveckling, men logiken går att överföra. En organisation som köper AI utan egen förmåga att avgöra vad ett bra svar är får svårt att avgöra när verktyget gör fel.

Ett av de mest citerade fältexperimenten med generativ AI i kunskapsarbete gör poängen konkret. Konsulter som fick tillgång till en språkmodell lämnade resultat av omkring 30 procent högre kvalitet på uppgifter som låg inom modellens förmåga. På en uppgift som låg utanför den var de som använde AI 19 procentenheter mindre benägna att komma fram till rätt svar än de som arbetade utan.[@dellacqua] Gränsen för vad modellen klarade var ojämn och inte synlig för användarna.

> [!tolkning] Testfall är ett sätt att kartlägga den gränsen för den egna verksamheten. I Skillverkets tester visade de till exempel att en lokal modell med metodstöd klarade ungefär lika många fall som en större modell utan, men färre i falltypen ofullständigt underlag, 8 mot 14 av 20 fall.[@sv-bred] Det är en indikation, inte ett säkerställt resultat, men det är just den sortens kunskap organisationen behöver. Den följer inte med när modellen köps. Den måste byggas i organisationen, och den är en del av organisationens absorptionsförmåga för AI.

## Vad en organisation bör äga

Om metoder och modeller är olika investeringar går det att säga mer precist vad en organisation bör äga själv. Tre saker framträder.

Den första är *arbetsmetoderna*, formulerade så att de kan användas av både människor och AI-assistenter. Det är den del som oftast diskuteras.

Den andra, som oftare förbises, är *testfallen*: beskrivningar av vad ett bra svar ska innehålla och vad det aldrig får innehålla, i realistiska situationer. Testfallen är organisationens operativa definition av god kvalitet. De överlever modellbyten, och de är ett av få systematiska sätt att avgöra om en ny modell eller en ändrad metod är bättre eller sämre än den gamla. Andra sätt är bedömningar av verksamhetsexperter och uppföljning av verkliga ärenden, och testfallen behöver kompletteras med dem, eftersom testfall och metod ofta bygger på samma beskrivningar. Skillverkets erfarenhet visar att de måste användas med disciplin. När tre skills förbättrades mot sina egna testfall generaliserade två av dem dåligt till nya fall.[@sv-fordjupad] Testfall som används för att förbättra en metod kan inte samtidigt vara den oberoende kontrollen av den.

Den tredje är *spårbarheten*: vem som har ändrat vad, varför och med vilket underlag. Den gör det möjligt att utkräva ansvar och att i efterhand förstå varför ett svar blev som det blev.

Modellen behöver organisationen inte äga på samma sätt. Den är i princip utbytbar, men i praktiken är ett byte sällan enkelt. Integrationer med verksamhetssystem, avtal och upphandling, säkerhets- och dataskyddsbedömningar, utbildning och omtestning kostar, och vid lokal drift tillkommer hårdvara, drift och kompetens som organisationen själv måste stå för. Leverantörsberoendet kan därför vara stort även när modellen formellt sett är en tjänst.[@opara] Det är just därför metoder och testfall bör finnas i öppna format och vara oberoende av en viss modell: de minskar kostnaden för ett byte och gör det möjligt att pröva om bytet faktiskt är en förbättring.

Det ligger nära till hands att dra slutsatsen att mindre organisationer kan välja billigare modeller och kompensera med bättre metoder. Testerna ger visst stöd för det, men inte obegränsat. De lokala modellerna förblev klart svagare även med metodstöd, och metodstödet gav inte mindre till de största modellerna än till de minsta.[@sv-bred]

## Gemensam grund och lokal kunskap

En arbetsmetod för tjänsteskrivelser, intern kontroll eller konsekvensanalys är i stora delar densamma i landets 290 kommuner. Det som skiljer sig är den lokala nivån: delegationsordningen, egna riktlinjer och mallar, nämndernas praxis och verksamhetens förutsättningar.

Det talar för en uppbyggnad i två lager. Det gemensamma lagret innehåller metoden, de rättsliga ramarna och kvalitetskriterierna. Det kan formuleras, testas och förvaltas gemensamt i stället för att byggas om i varje organisation. Det lokala lagret innehåller det som bara gäller i en viss organisation och kan bara förvaltas där. Gränsen mellan lagren behöver vara uttalad, så att en kommun kan ta emot en uppdaterad gemensam metod utan att förlora sina lokala tillägg.

EU:s förordning om ett interoperabelt Europa räknar riktlinjer, konceptuella ramverk och dokumenterade tekniska komponenter till återanvändbara interoperabilitetslösningar, och den ålägger offentliga organ att prioritera lösningar utan restriktiva licensvillkor när de är likvärdiga med andra. Förordningen gäller gränsöverskridande digitala tjänster.[@interop] G20 har beskrivit digital offentlig infrastruktur som delade system byggda på öppna standarder.[@g20] Ingen av källorna handlar om metodstöd för AI, men tankefiguren är överförbar.

För att en gemensam metod ska kunna förvaltas oberoende av leverantör måste den finnas i ett öppet format. Forskning om molntjänster pekar på standardiserade format som ett av de viktigaste skydden mot inlåsning.[@opara] Agent Skills är ett sådant format: en mapp med en `SKILL.md`-fil och valfria referenser, skript och resurser.[@agentskills] Det utvecklades av Anthropic och har publicerats som öppen specifikation.[@anthropic] Model Context Protocol är ett motsvarande öppet protokoll för att koppla AI-assistenter till data och verktyg.[@mcp]

{{figur:plattformar}}
Figur 1. Samma kunskapsunderlag kan göras tillgängligt i flera AI-miljöer genom öppna format. Stödet varierar mellan plattformarna.

Portabiliteten har gränser som bör sägas tydligt. Specifikationen beskriver mappstruktur och fält, men inte versionshantering, testning eller säkerhetsmodell. Skillverkets paket för Claude Code, Codex, Gemini CLI och Microsoft 365 Copilot är strukturellt kontrollerade mot respektive format. Funktionellt har Skillverkets skills hittills bara testats med Claude-modeller via kommandoraden, och 18 av dem dessutom med två öppna modeller som kördes lokalt. Att formatet är portabelt betyder inte att effekten är det.

## Ansvar, kvalitet och säkerhet

En skill som används i myndighetsutövning är verksamhetskritisk dokumentation och behöver förvaltas som sådan, med ägare, kvalitetssäkring, versionshantering, källor och en plan för uppdateringar.

{{figur:kretslopp}}
Figur 2. Förvaltning, testning, användning och återkoppling som ett kretslopp med mänskligt ansvar i centrum.

Ett exempel från ett helt annat område visar både vad sådan dokumentation kan åstadkomma och vad den förutsätter. När WHO:s checklista för säker kirurgi infördes på åtta sjukhus i olika länder sjönk dödligheten efter operation från 1,5 till 0,8 procent och komplikationerna från 11,0 till 7,0 procent.[@haynes] Studien jämförde perioder före och efter införandet, inte slumpmässigt fördelade grupper, och författarna talar om ett samband, inte en bevisad effekt. Checklistan ersatte inte kirurgernas kompetens. Den säkrade att vissa steg inte hoppades över, och den fungerade genom att teamet använde den tillsammans. En skill kan fylla en liknande funktion: den tar hand om det som är lätt att glömma, så att det professionella omdömet kan ägnas åt det som kräver omdöme.

Schön beskrev den professionella praktikern som någon som reflekterar *i* handling, som märker när en situation inte passar mallen och anpassar sig.[@schon] Det är just den förmågan en skill saknar, och den riskerar att trängas undan om användaren slutar granska det AI-assistenten lämnar. Forskningen om automation visar att överförtroende uppstår hos både nybörjare och experter och är svårt att träna bort.[@parasuraman] En studie av juridiska AI-verktyg med hämtning fann att 17–33 procent av svaren innehöll påhittade eller felaktigt underbyggda uppgifter, trots att leverantörerna påstod att verktygen inte hittade på.[@magesh] EU:s AI-förordning kräver för högrisksystem att människor ska kunna utöva effektiv tillsyn och vara medvetna om risken att lita för mycket på systemets resultat.[@aiact]

Säkerhetsfrågorna är av två slag. Det första är att skills är instruktioner och ibland kod som en AI-assistent följer. De kan innehålla skadliga instruktioner eller skript och bör bara installeras från källor som organisationen litar på och har granskat.[@anthropic][@sok] Det andra är var känslig information hamnar. Informationsklassning och behörighetsstyrning ligger utanför metodtexterna och måste hanteras i den miljö där de används. Lokalt körda modeller kan låta känslig information stanna i organisationen, men i Skillverkets tester var de också de modeller som klarade minst, och deras svar behöver granskas noggrant.[@sv-bred] Avvägningen mellan informationssäkerhet och kvalitet går alltså inte att lösa enbart med metodstöd.

## Vad förvaltningen kostar

Att skriva en skill kostar lite jämfört med att hålla den korrekt. Skillverkets 172 skills innehåller enligt katalogens metadata tillsammans omkring 1 600 källhänvisningar. Lagar, föreskrifter och vägledningar ändras, och en enda inaktuell hänvisning kan göra att en metod som var rätt förra året leder fel i år. Varje ändring behöver dessutom testas. Den breda körningen som ligger till grund för den här serien omfattade 2 620 svar, som vart och ett bedömdes av en AI-modell.

Den viktigaste kostnaden har ännu inte betalats. Ingen av Skillverkets skills är granskad av en namngiven person med relevant verksamhetskompetens, och ingen har en namngiven ägare. Statusen "funktionellt testad" bygger på AI-bedömning. Det är den största skillnaden mellan ett experiment och en förvaltad infrastruktur, och den kostnaden består av tid för kvalificerade medarbetare som inte går att automatisera bort.

## Var kodifieringen tar slut

Det finns kunskap som inte bör skrivas in i en skill även om det vore möjligt. Bedömningar som ska ta hänsyn till den enskilda människans situation, som i biståndsbedömning eller barnavård, kan stödjas med struktur och kontrollfrågor men inte avgöras av en metodtext. Relationer, förtroende och kännedom om den lokala verksamheten låter sig inte skrivas ned fullt ut.[@polanyi][@johnson]

Argyris och Schön skilde mellan lärande som förbättrar en rutin och lärande som ifrågasätter de antaganden rutinen bygger på.[@argyris] En skill kan stödja det första: den kan testas, rättas och förbättras. Det andra kräver människor som reflekterar över verksamheten, och det kräver att organisationen behåller den kompetensen även när metoderna finns nedskrivna. Om de erfarna medarbetarna försvinner när metoderna har kodifierats, försvinner också förmågan att upptäcka när metoderna har blivit fel.

Det långsiktiga argumentet är därför inte att organisationer ska automatisera sin kompetens, utan att de ska ta hand om den: formulera den, pröva den, dela den där det går och behålla de människor som kan ifrågasätta den. AI-modeller kommer att bytas ut flera gånger de kommande åren. Arbetsmetoder, testfall och kunskapen om var modellerna brister kan bestå.

Skillverket är ett oberoende och öppet experiment, inte ett officiellt initiativ från någon arbetsgivare eller offentlig organisation. Katalogen, testerna och rådata är öppna för granskning, inklusive de resultat som talar emot.
