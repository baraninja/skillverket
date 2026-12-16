---
title: Vad gäller nu? Från dokument till AI-anpassad verksamhetskunskap
slug: fran-dokument-till-ai-anpassad-verksamhetskunskap
summary: En rådgivare i Tasjkent ska förklara vägen till arbete i Sverige för en sjuksköterska. Svaren finns hos två myndigheter och ändras över tid. Med det tänkta exemplet som utgångspunkt frågar artikeln hur verksamhetskunskap kan förvaltas så att människor och AI-system kan lita på samma underlag, och vad som återstår att pröva.
---

På ett rådgivningscenter för migranter i Tasjkent arbetar tre personer. De ska kunna svara på frågor om alla länder som besökarna är intresserade av. "Vi kan till exempel nyss ha talat om Sverige, och tjugo minuter senare kommer någon och frågar om Ryssland, med helt annan lagstiftning", berättade en av dem för Delegationen för migrationsstudier (Delmi). Ett samtal tar vanligtvis nästan en timme, eftersom "man svarar på en fråga, och sedan dyker nästa upp". Mycket av kontakten sker via Telegram och Instagram, och informationen ges oftast på enkel uzbekiska.[@delmi]

Tänk dig att nästa besökare är sjuksköterska och vill veta om det går att arbeta i Sverige. Personen är påhittad, men frågorna är de som de svenska reglerna ger upphov till. Går det att få arbetstillstånd? Vad krävs för att få arbeta som sjuksköterska? Hur bedöms en utbildning från Uzbekistan, hur mycket svenska behövs, och finns det en kortare väg?

Svaren finns, men på olika ställen. Socialstyrelsen beskriver en väg i fem steg. Först granskas utbildningen. Sedan följer ett kunskapsprov med en teoretisk och en praktisk del, en kurs i svenska författningar, praktisk tjänstgöring och till sist ansökan om legitimation. Svenska behövs från andra steget, till exempel på nivå C1. Vägen tar vanligtvis två till fyra år. Ett alternativ är en kompletterande utbildning vid ett svenskt lärosäte.[@sos-ssk] Migrationsverket kräver för arbetstillstånd normalt en lön på minst 90 procent av medianlönen. För sjuksköterskor med utländsk examen som håller på att bli legitimerade räcker 75 procent. Det är den medianlön som gällde när ansökan skickades in som räknas, och den ändrades i juni 2026.[@mv-anstalld]

Rådgivaren behöver alltså hitta uppgifter hos två myndigheter, förstå hur de hänger ihop, kontrollera att de fortfarande gäller och förklara dem på uzbekiska, innan nästa person kommer och frågar om Ryssland. En AI-assistent skulle kunna hjälpa till med att söka, sammanfatta och översätta. Men när regler ändras räcker det inte att den är bra på det. Den behöver också tillgång till ett aktuellt och tillförlitligt underlag. Den här artikeln handlar om det underlaget: hur kunskap kan byggas och förvaltas så att rådgivaren, den sökande och en arbetsgivare i Sverige kan lita på samma uppgifter, och så att AI-system kan använda dem.

## Ett problem som många delar

Delmi publicerade i december 2026 en rapport om hur reguljära migrationsvägar organiseras och hur information om dem förmedlas i Pakistan, Uzbekistan och Irak, och vad det innebär för Sverige.[@delmi] Studien bygger på 29 intervjuer med 48 personer hos myndigheter, organisationer och rådgivningscenter. Den är inte utformad för att mäta effekter, och potentiella migranter intervjuades inte. Rapporten beskriver ändå informationsproblemet konkret. "I Sverige är ansvar och information fördelade mellan flera aktörer", och mellan systemen i Sverige och i ursprungsländerna saknas "en varaktig länk som samlar verifierade möjligheter". Ändrade regler gör "uppdatering och källkontroll till en del av själva rådgivningspraktiken".[@delmi] Utan aktuell information om arbetsgivare, program, kvalifikationskrav och ansökningsvägar "stannar rådgivningen dock ofta vid generell orientering".[@delmi-pb]

Rapportens huvudpoäng är lika viktig. Information "kan inte kompensera för begränsade, selektiva eller svåråtkomliga migrationsvägar", och behovet är "inte främst fler fristående informationsinsatser, utan en varaktig institutionell länk mellan aktörer i Sverige och ursprungsländerna".[@delmi][@delmi-pb] Rapporten tar inte upp AI.

> [!notera] Delmi har inte bedömt eller rekommenderat någon teknisk lösning. Rapporten används här för att beskriva problemet, inte som stöd för att det angreppssätt som artikeln diskuterar fungerar.

Delmis länk är institutionell, inte teknisk. Men med den splittrade information som rapporten beskriver är rådgivarens problem inte bara rådgivarens. När varje rådgivare, arbetsgivare och sökande gör sin egen sammanställning av samma regler blir resultatet lätt dubbelt arbete och olika besked. Det är en fråga om infrastruktur: om det finns ett gemensamt, kontrollerat underlag att utgå från.

Problemet är inte heller unikt för migration. En upphandlare som behöver veta vilket tröskelvärde som gäller, en personalhandläggare som ska tillämpa ett nytt avtal och en handläggare som ska ge besked om ett bidrag ställer samma tre frågor: vad gäller nu, enligt vilken källa, och från när? [Förra artikeln](insikt:verksamhetskompetens-som-digital-infrastruktur) handlade om arbetsmetoder; den här handlar om sådana sakuppgifter. De ändras ofta ett bestämt datum, och ett svar som var rätt i våras kan vara fel i dag.

När en organisation vill att AI ska bli bättre på den egna verksamheten ligger två svar nära till hands: köp en bättre modell eller anpassa en modell med egna data. Ett tredje får mindre uppmärksamhet: att förbättra den kunskap som modellen läser, i en strukturerad och förvaltningsbar form som jag kallar kunskapspaket.

Två frågor blandas ofta ihop. Den första är om kunskapspaket ger bättre svar från AI-system. Den andra är om de ger organisationen något annat av värde: enklare förvaltning, återanvändning, granskning, spårbarhet och rådighet över den egna kunskapen. Svaret på den andra frågan kan vara ja även om svaret på den första är nej. Ingen av de två nyttorna har ännu utvärderats systematiskt för det arbetssätt som beskrivs här. Artikeln är ett perspektiv. Den bygger på forskning och etablerad praxis, på en prototyp som jag har byggt och på två öppna verktyg som jag har utvecklat: [knowledge-kit](https://github.com/baraninja/knowledge-kit) och [knowledge-package-template](https://github.com/baraninja/knowledge-package-template).

## När AI läser dokumenten

Det mesta av en organisations kunskap finns i dokument som är skrivna för en människa som förstår sammanhanget. Att koppla dokumenten till en AI-modell går i dag ganska snabbt. Det vanligaste sättet kallas *retrieval-augmented generation*, RAG: när en fråga ställs söks relevanta textstycken fram och läggs in i modellens underlag. Tekniken beskrevs 2020, och en av poängerna var att kunskapen kan uppdateras utan att modellen tränas om.[@lewis] Att få en sådan lösning att fungera väl är svårare. En studie av tre RAG-system i drift identifierade sju typiska felkällor, från att svaret inte finns i dokumenten alls till att rätt stycke inte hittas, inte kommer med eller inte används rätt. Författarna drog slutsatsen att systemen bara går att validera i drift, och i ett av fallen hjälpte det att lägga till metadata som filnamn och avsnittsnummer.[@barnett] En studie av juridiska AI-verktyg med sökning i rättskällor fann att 17–33 procent av svaren innehöll påhittade eller felaktigt underbyggda uppgifter.[@magesh]

Anta att rådgivaren ställer sjuksköterskans frågor till en AI-assistent som söker på webben. Den kan hitta Migrationsverkets aktuella sida, men också äldre nyhetsartiklar, sidor från rekryteringsföretag och inlägg i sociala medier där lönekravet anges med en tidigare medianlön eller utan undantaget för vårdyrken. Enligt Delmi präglas den digitala miljön i Uzbekistan dessutom av falska jobberbjudanden och vilseledande information, och rådgivarnas arbete består lika mycket i att sålla bort fel som i att sprida rätt.[@delmi] En assistent som sammanfattar det den hittar kan formulera ett sammanhängande svar av en gammal och en ny version av samma regel, utan att det märks.

Ur en AI-modells perspektiv saknar dokument ofta just det som en erfaren läsare tillför: vilket påstående som gäller vid vilken tidpunkt, vilken källa som väger tyngst när två säger olika saker, vad som har kontrollerats och av vem, och vad dokumenten *inte* besvarar.

Med ett kunskapspaket menar jag en samling avgränsade uppgifter där varje uppgift bär sin egen kvalitetsinformation: en hänvisning till exakt plats i källan, en status för kontrollen mot källan, ett datum då den ska kontrolleras igen och, när det behövs, en giltighetsperiod. Det som skiljer sig från dokument är inte filformatet, utan att kunskapen bär med sig uppgifter om sin egen tillförlitlighet. I ett sådant paket skulle uppgiften att 75 procent räcker för sjuksköterskor under legitimation ha en hänvisning till Migrationsverkets sida och utlänningsförordningen, en status och ett datum då den senast kontrollerades.

{{figur:uppgift}}
Figur 1. En uppgift i ett kunskapspaket. Exemplet kommer från exempelpaketet i knowledge-package-template, som bygger på lagen om allmänna helgdagar.

## Inget nytt koncept

Tanken att bryta ned kunskap i kontrollerbara enheter med källor är gammal, och föregångarna har mycket att lära ut.

- **Kunskapsteknik.** Expertsystemen på 1970- och 1980-talen byggde på att experters kunskap formaliserades i regler. Redan 1977 beskrev Edward Feigenbaum insamlingen av experternas kunskap som flaskhalsen.[@feigenbaum]
- **Wikidata.** Påståenden kan ha källhänvisningar och rangordnas. Ett påstående som är känt för att vara fel markeras som föråldrat, medan ett värde som var rätt tidigare får start- och slutdatum.[@wikidata] Det är nära den modell som behövs för regler som ändras ett visst datum.
- **Nanopublikationer och FAIR.** Forskare har föreslagit att enskilda påståenden publiceras med sitt ursprung,[@groth] och FAIR-principerna kräver detaljerade ursprungsuppgifter.[@fair]
- **Docs-as-code och flerkanalspublicering.** Dokumentation kan förvaltas med samma verktyg som programkod: versionshantering, granskning och automatiska kontroller.[@docsascode] Den amerikanska radion NPR beskrev 2009 hur innehåll som hålls skilt från presentationen kan återanvändas i många kanaler.[@cope]
- **Regler som kod.** OECD har beskrivit hur regler kan formuleras i en officiell version som både människor och maskiner kan läsa,[@mohun] och plattformen OpenFisca[@openfisca] och programspråket Catala[@catala] har använts för att skriva skatte- och bidragsregler som körbar kod.

> [!tolkning] Ett kunskapspaket, som begreppet används här, kombinerar de här idéerna: avgränsade, källbelagda uppgifter som i Wikidata, förvaltade som kod och publicerade i flera kanaler från samma förråd. Det nya är i bästa fall kombinationen. Det som gör idéerna mer intressanta nu är att språkmodeller kan arbeta i båda ändar. De kan hjälpa till att bygga och förvalta kunskapen: föreslå uppgifter ur källtexter, leta upp citat och bevaka ändringar, alltså en del av det arbete som var expertsystemens flaskhals. Och de kan använda kunskapen i ett samtal, på rådgivarens eller den sökandes språk, via Agent Skills och Model Context Protocol (MCP). Sakkunnig granskning behövs fortfarande, men om stödet fungerar kan den ägnas mer åt bedömning och mindre åt insamling.

Paketet ligger mellan vanlig vägledning och regler som kod. De flesta uppgifter är text med källor. En regel som en beloppsgräns från ett visst datum kan i princip göras beräkningsbar, men de flesta frågor i en verksamhet går inte att reducera till regler.

{{figur:spektrum}}
Figur 2. Fyra sätt att ge AI tillgång till verksamhetskunskap. De utesluter inte varandra.

## Ett komplement till RAG

Det vore fel att ställa kunskapspaket mot RAG. Ett paket kan vara den samling som RAG söker i. Ett litet paket kan läggas in i sin helhet i modellens underlag; en jämförande studie fann att modeller med långt sammanhang i genomsnitt svarade bättre än RAG när resurserna räckte till, medan RAG var mycket billigare.[@li] Ett tredje sätt är att ett verktyg söker i paketet och lämnar uppgifterna med källor och status till modellen, vilket är vad en MCP-server gör.

Det finns också automatiska sätt att strukturera dokument. Microsofts GraphRAG låter en språkmodell bygga en kunskapsgraf ur texterna, vilket enligt författarna förbättrar svaren på frågor som kräver överblick över hela samlingen.[@graphrag] Grafens påståenden tas då fram av en modell och granskas i standardutförandet inte ett och ett mot källorna. Målen skiljer sig också: GraphRAG är gjort för överblick över stora textmängder, ett kunskapspaket för enskilda uppgifter som måste stämma. Ett kunskapspaket är normalt mer avgränsat och kan kräva mer arbete per uppgift, eftersom det också dokumenterar om och hur varje uppgift har kontrollerats. Teknikerna kan kombineras, så att automatiskt framtagna påståenden blir förslag som kontrolleras innan de förs in.

Ett belysande exempel från offentlig sektor är brittiska GOV.UK Chat, som bara svarar utifrån vägledningen på GOV.UK. Den bygger på RAG, och utvecklarna har lagt till metadata och rangordning som gynnar auktoritativa och aktuella sidor.[@govuk-dev] I den senaste redovisade utvärderingen ökade andelen svar som bedömdes som korrekta från 76 till 90 procent. Ett svar räknades som korrekt bara om det uppfyllde alla krav som ställs på publicerat innehåll.[@govuk-chat] Väl förvaltat innehåll med metadata om aktualitet var alltså en del av lösningen, inte ett alternativ till RAG.

Två studier ger skäl till försiktighet med att i stället finjustera en modell med egna sakuppgifter. I den ena gav RAG bättre resultat än finjustering, både för kunskap som modellen hade sett under träningen och för ny kunskap.[@ovadia] I den andra lärde sig modellerna ny faktakunskap långsamt och blev mer benägna att hitta på när de väl hade lärt sig den.[@gekhman] Resultaten gäller de uppställningar som prövades, men de talar för att uppgifter som ändras ett visst datum hör hemma utanför modellen, där de kan spåras och rättas.

## Två slags nytta

Diskussionen om AI och kunskap handlar oftast om svarskvalitet. Ett kunskapspaket kan tänkas ge organisationen nytta även om svaren inte blir bättre än med välskötta dokument och RAG:

- **Förvaltning.** En regeländring förs in på ett ställe och når alla kanaler som läser från paketet.
- **Granskning.** Sakkunniga bedömer avgränsade påståenden med källa, i stället för långa texter eller AI-instruktioner.
- **Spårbarhet.** Det går att se vilken version av vilken uppgift, med vilken källa, som låg till grund för ett svar.
- **Portabilitet.** Kunskapen ligger i öppna textformat och kan flyttas mellan modeller, AI-plattformar och presentationsformer.
- **Samverkan.** Flera organisationer kan förvalta ett gemensamt paket i stället för att var och en bygger sitt eget.
- **Rådighet.** Organisationen äger och förstår sin kunskapsbas, i stället för att den byggs upp i en leverantörs söktjänst eller assistent.

> [!hypotes] De organisatoriska nyttorna kan vara lika viktiga som effekten på svaren, och de kan finnas även när svaren inte blir bättre. Men de är inte självklara. Uppdelningen i uppgifter kostar tid, och ett format som ingen annan använder ger begränsad portabilitet. Nyttorna behöver undersökas på samma sätt som svarskvaliteten.

## Ett underlag, flera användare

Sjuksköterskans frågor behöver besvaras på fler ställen än i Tasjkent. Den sökande vill själv kunna läsa om vägen, på sitt eget språk och i sin egen takt. En region i Sverige som vill anställa behöver veta vilken lön som krävs och vad som gäller under den praktiska tjänstgöringen. Idén är ett gemensamt, källbelagt underlag som flera tjänster läser från.

Jag har prövat idén i en prototyp, Legal Pathways, om första arbetstillstånd i Sverige och legitimation för några reglerade yrken. Koden är inte publik, och prototypen är inte en färdig tjänst. Den tyder ändå på att angreppssättet går att genomföra, och den visar var svårigheterna ligger:

- **Datum var svårare än innehållet.** För lönekravet avgör beslutsdatumet om kravet gäller, medan ansökningsdatumet avgör beloppet. Prototypen gjorde sådana regler beräkningsbara, så att samma datumlogik tillämpas varje gång i stället för att formuleras om i varje svar.
- **Källornas egen text behövs.** AI-agenters hämtverktyg lämnar ofta sammanfattningar, och vissa myndigheter stoppar automatisk hämtning, så kontrollen behöver göras mot sparade kopior av källornas text.
- **Källorna säger ibland olika saker.** En myndighets vägledning kunde avvika från lagtexten, och sådana konflikter behövde redovisas öppet.
- **Mänsklig granskning är flaskhalsen.** Agenterna kontrollerade många uppgifter mot källorna, men bara en liten del hann granskas av en människa.

Erfarenheterna pekar mot en princip som går att generalisera: kunskapen bör kunna förvaltas oberoende av den modell, den AI-plattform och den presentationsform som används för att nå den. Det går att beskriva som fyra lager.

1. **Kunskapslagret** innehåller uppgifterna, källregistret, öppna frågor och källkonflikter, i öppna textformat.
2. **Förvaltningslagret** innehåller det som håller kunskapen korrekt: kontroll mot källorna, bevakning av förändringar, sakkunnig granskning och versionshantering.
3. **Distributionslagret** gör en viss utgåva av kunskapen tillgänglig i olika former: för AI-assistenter via MCP eller skills, för människor via webben.
4. **Användningslagret** är de tjänster där kunskapen används, i exemplet rådgivarens assistent, vägledningen för den sökande och stödet till arbetsgivaren.

{{figur:arkitektur}}
Figur 3. Kunskapen förvaltas i två lager och görs tillgänglig genom ett tredje. Tjänsterna i användningslagret är exempel. Heldragna rutor finns i knowledge-kit och knowledge-package-template, streckade beskriver principen men ingår inte i verktygen.

Tanken med uppdelningen är att lagren ska kunna bytas var för sig. Om rådgivningscentret byter AI-tjänst ska kunskapen och förvaltningen kunna vara desamma; det som behöver göras om är i första hand leveransen och tjänsten. En vägledning på uzbekiska kan bygga på samma utgåva som de övriga, även om texten måste översättas och översättningen granskas. En regeländring förs in och granskas på ett ställe, oberoende av var den sedan visas. Hur väl uppdelningen håller i praktiken är en av de saker som behöver prövas.

Knowledge-package-template och knowledge-kit är en implementation av de två första lagren och en del av det tredje. Mallen beskriver formatet: ett manifest som säger vad paketet täcker och inte täcker, ett källregister, en fil per uppgift och anteckningar om öppna frågor, konflikter och bevakningspunkter.[@kpt] Verktygslådan innehåller kommandot `kp`, som kontrollerar paketet, hämtar källornas text, letar upp varje citat i den och bygger en versionsmärkt utgåva; en granskningswebb där sakkunniga markerar uppgifter som Stämmer, Fel eller Oklart utan att redigera filer; stöd för återkommande kontroll mot källorna; en MCP-server som bara kan läsa; och färdiga leveransformer för Microsoft 365 Copilot, Claude Code och egen server.[@kk] Användningslagret ingår inte. Verktygen bygger ingen publik vägledning eller chattbot.

> [!notera] Verktygen skapades i december 2026, och `kp` har version 0.1.9. De har prövats på några egna testpaket. Gränssnittet är på svenska, sökningen bygger på ord och ordformer, citatkontrollen visar att citatet finns i källan men inte att påståendet följer av det, och granskarens namn kontrolleras inte. Copilot-leveransen har inte provats i Copilot. Ingen har jämfört svarens kvalitet med och utan ett paket.

## När reglerna ändras

Förvaltningen avgör om ett kunskapspaket blir en tillgång eller en belastning, och lönekravet visar vad den innebär. När Migrationsverket anger en ny medianlön ändras beloppet för nya ansökningar, men inte för dem som redan är inlämnade. Har sjuksköterskan i exemplet redan sökt gäller det gamla beloppet; nästa sökande får det nya. Så här är det tänkt att en sådan ändring ska gå genom ett kunskapspaket:

1. **Källan ändras.** Migrationsverket publicerar det nya beloppet. Paketet har en bevakningspunkt för just den uppgiften, med en ungefärlig tidpunkt då den brukar ändras.
2. **Ändringen upptäcks.** Den återkommande kontrollen väljer ut källor vars bevakningsfönster är öppet eller vars granskningsdatum har passerat, och en AI-agent jämför källans aktuella text med paketets uppgifter.
3. **Ett ändringsförslag tas fram.** Om bara kontrolldatumen behöver flyttas kan det föras in direkt, men först efter en kontroll av att citaten finns i källans aktuella text. En ändring i sak blir i stället ett förslag till en människa, med vad paketet säger, vad källan säger och citatet som belägg.
4. **Sakkunnig granskning.** Den nya eller ändrade uppgiften får ett nytt fingeravtryck, så tidigare godkännanden gäller inte för den. En sakkunnig granskar den i granskningswebben.
5. **Ny version.** Det nya beloppet blir en ny uppgift med en egen giltighetsperiod, och det gamla ligger kvar, eftersom det fortfarande gäller för äldre ansökningar. Ändringen förs in i versionshanteringen, och `kp build` skapar en ny utgåva med ett eget id.
6. **Distribution.** En MCP-server som läser paketets utgåva direkt hämtar den nya automatiskt. Leveranser som har paketerats, för Copilot eller som MCP-server på en egen server, måste byggas om och publiceras på nytt.

{{figur:livscykel}}
Figur 4. En uppgifts livscykel från ändring i källan till ny utgåva. Steg 2–5 och en del av steg 6 stöds av knowledge-kit. Schemaläggningen av kontrollen och publiceringen av leveranserna sker utanför verktygen.

För steg 3 kan förslagen läggas som ett utkast till ändring i kodförrådet, som en människa måste godkänna. Kedjan har prövats i tester, men den har inte körts igenom på en verklig regeländring. Om den fungerar som tänkt får rådgivaren i Tasjkent, den sökande och arbetsgivaren det nya beloppet från samma utgåva, och det går i efterhand att se vilket belopp som gällde när. Livscykeln visar också var kostnaden ligger. Kontrollen kan delvis automatiseras, men varje ändring i sak kräver en sakkunnigs tid.

## Gemensamma och lokala paket

Det som gäller för migration gäller också för kommuner och regioner. En stor del av den kunskap de behöver är densamma i hela landet: lagar, föreskrifter, centrala avtal och myndigheters vägledning. Det som skiljer är det lokala: egna riktlinjer, delegationsordningar och lokala avtal. Det talar för samma uppdelning som förra artikeln föreslog för arbetsmetoder: gemensamma paket för det som gäller alla och lokala paket för det som bara gäller en organisation.

Det väcker frågor om ansvar. Ett gemensamt paket behöver en namngiven förvaltare, till exempel en myndighet, en kommunal samarbetsorganisation eller en grupp kommuner som turas om, och en överenskommelse om hur ofta det kontrolleras och vem som granskar. Ett lokalt paket förvaltas av organisationen själv. Vid användningen kan en assistent läsa både det gemensamma och det lokala paketet, men vilken uppgift som gäller när de säger olika saker måste avgöras av regler som verktygen i dag inte har. En MCP-server kan visserligen tillhandahålla flera paket, men den rangordnar dem inte.

Gemensamma paket kan vara värda att pröva för upphandling, där EU-kommissionen vanligtvis ändrar tröskelvärdena vartannat år, för arbetsgivarfrågor som ändras efter avtalsrörelser, och för behörighetskrav och legitimationsvägar, alltså samma uppgifter som rekryterande regioner och rådgivaren i Tasjkent behöver.

**Publik och intern kunskap måste hållas isär.** Ett paket om lagar och myndigheters vägledning kan vara öppet. Ett paket om interna rutiner, säkerhetsåtgärder eller beredskapsplaner kan innehålla uppgifter som inte ska spridas. Formatet har ingen informationsklassning per uppgift, och åtkomsten styrs av var paketet lagras och vem som får läsa det: behörigheten till kodförrådet och, för en MCP-server på nätet, en åtkomstnyckel. Det betyder att klassningen i praktiken görs per paket, och att uppgifter med olika skyddsbehov bör ligga i olika paket. Kunskapspaket är dessutom avsedda för generell kunskap, inte för uppgifter om enskilda personer eller ärenden.

**Upphovsrätten behöver hanteras.** Sakuppgifter i sig skyddas inte, men formuleringar kan göra det. Författningar, myndighetsbeslut och yttranden av svenska myndigheter omfattas inte av upphovsrätt enligt 9 § upphovsrättslagen. För rapporter och annat material gäller upphovsrätten, men det är tillåtet att citera i den omfattning som ändamålet motiverar och i enlighet med god sed (22 §). Uppgifterna bör därför formuleras med egna ord och citaten hållas korta. Fullständiga textkopior av skyddat material kan användas för kontroll men bör inte spridas, och knowledge-kit checkar inte in dem som standard.

## Det som underlaget inte kan svara på

Ett kunskapspaket blir aldrig fullständigt, och det viktigaste kan vara hur det hanterar sina gränser. Sjuksköterskans samtal innehåller tre sorters frågor som underlaget inte ska besvara som om det visste.

**Frågor utanför underlaget.** Ett svenskt paket säger inget om Ryssland, Korea eller Japan, som rådgivaren också får frågor om. Paketets manifest anger vad det täcker, och en assistent som läser det bör säga att frågan ligger utanför, inte gissa. Det är samma avvägning som en japansk studie av en chattbot för cancerinformation pekar på: när svaren byggde på en expertgranskad källa blev de påhittade uppgifterna färre än med webbsökning, men på frågor som källan inte täckte avböjde chattboten att svara.[@nishisako] Ett avgränsat underlag kan ge färre felaktiga svar men också färre svar.

**Individuella bedömningar.** Om just den här utbildningen räcker avgör Socialstyrelsen när den granskas. Underlaget kan beskriva vägen, vem som beslutar och hur lång tid det brukar ta, men inte förutsäga utfallet. Sådana frågor bör markeras som bedömningar som myndigheten gör.

**Uppgifter som ingen sakkunnig har granskat.** Ett svar bör visa skillnaden mellan en uppgift som en sakkunnig har granskat och en som bara har kontrollerats mot källan av en AI-agent. Annars kan status uppfattas som en garanti. Ingen status, inte ens sakkunnig granskning, betyder att myndigheten står bakom uppgiften. Ett paket som någon annan än den ansvariga myndigheten har byggt är en sammanställning, inte ett officiellt besked.

Det finns också gränser som inget underlag kan flytta. Det skapar inga nya vägar, ersätter inte den institutionella länk Delmi efterlyser och löser inte förtroendeproblemet. Informella källor kan uppfattas som mer trovärdiga än officiella kanaler, och informationen "behöver vara mer än korrekt": den behöver också vara anpassad till situationen, uppdaterad och kopplad till möjligheter som känns verkliga.[@delmi] Erfarenheterna av AI-chattbotar på området är dessutom blandade; finska Migrationsverket stängde sin chattbot 2024 med motiveringen att den inte kunde möta kundernas behov.[@migri]

Till sist finns risker i själva angreppssättet. Ett paket som inte förvaltas kan bli sämre än dokumenten det byggde på, eftersom inaktuella uppgifter kan se mer tillförlitliga ut än de är. En uppgift som lyfts ur sitt sammanhang kan bli missvisande. Ett kunskapspaket är sannolikt inte rätt lösning när kunskapen är liten och stabil, när den främst består av erfarenhet och omdöme, när frågorna kräver överblick över stora textsamlingar, eller när ingen har mandat och tid att förvalta paketet.

## Vad som behöver prövas

Båda slagen av nytta behöver undersökas.

**Svarskvalitet.** Ett försök bör kunna skilja mellan flera saker som lätt blandas ihop: *vilka* uppgifter modellen får (urvalet), *hur* de är uppdelade (strukturen), *vad* som följer med dem (metadata som status, datum och källor), *hur* modellen instrueras att använda dem, och *på vilket sätt* de når modellen (hela underlaget, sökning eller ett MCP-verktyg). Ett sätt är att låta samma modeller besvara samma frågor i en serie villkor där en sak ändras i taget:

1. inget kunskapsstöd
2. hela dokumentsamlingen via RAG
3. bara de källavsnitt som paketet bygger på, som löpande text (urval)
4. paketets uppgifter som löpande text, utan status, datum och källor (struktur)
5. uppgifterna med metadata (metadata)
6. uppgifterna med metadata och uttryckliga regler för hur status och datum ska redovisas (instruktioner).

Mellan två intilliggande villkor ska bara en sak skilja. Därför bör villkor 3–6 ges i sin helhet i modellens underlag, vilket förutsätter ett litet paket. Mellan villkor 2 och 3 skiljer både urval och leveranssätt, så urvalet bör också prövas via RAG. Steget från 3 till 4 ändrar både uppdelning och ordalydelse, eftersom uppgifterna är skrivna med egna ord. Effekten av distributionen mäts för sig, genom att villkor 5 eller 6 levereras i sin helhet, via RAG och via ett MCP-verktyg med samma innehåll. Frågorna bör spegla sjuksköterskans samtal: sådana som underlaget täcker, sådana det inte täcker, regler som nyligen har ändrats, frågor där källorna säger olika saker och frågor som kräver en individuell bedömning. Svaren kan bedömas påstående för påstående mot källorna[@factscore] och källhänvisningarna för sig,[@alce] med sakkunniga som bedömer ett urval utan att veta vilket villkor svaret kommer från. Försöket bör omfatta flera modeller och upprepade körningar.

**Organisatorisk nytta och kostnad.** De nyttor som räknades upp ovan kan undersökas i en pilot där ett paket förvaltas under en längre tid, helst jämfört med ett likartat område som förvaltas som dokument:

- hur lång tid det tar från en ändring i källan till att alla kanaler visar rätt uppgift
- hur ofta olika kanaler ger olika besked
- hur mycket tid uppbyggnad, kontroll och sakkunnig granskning tar, per uppgift och per månad
- hur stor andel av uppgifterna som har granskats av en människa, och hur den andelen utvecklas
- vad det kostar att byta modell eller plattform, prövat genom att samma paket används i två miljöer
- om det i efterhand går att rekonstruera vilken version och källa som låg bakom ett visst svar
- hur sakkunniga och förvaltare upplever arbetet.

Utan siffror på kostnaden går det inte att avgöra om nyttan är värd priset. Migrationsvägarna är ett bra testområde, eftersom reglerna ändras ofta och fel får verkliga konsekvenser.

## Öppna frågor

- **Vem ska äga ett gemensamt paket** när källorna tillhör en myndighet men behovet finns hos många?
- **Hur små ska uppgifterna vara** för att gå att kontrollera utan att tappa sitt sammanhang?
- **Kan mänsklig granskning skalas upp**, och vad ska ett svar säga om uppgifter som ingen människa har granskat?
- **Hur hittar och litar organisationer på varandras paket?** Det kan kräva register, signering och gemensamma kvalitetsregler.

## Tillbaka i Tasjkent

Ett bättre kunskapsunderlag skulle inte göra samtalet med sjuksköterskan överflödigt. Enligt Delmi är rådgivningen också ett förklaringsarbete och ett tillitsbyggande arbete. En företrädare för IOM i Tasjkent berättade att man ibland måste sätta sig ned och "steg för steg, bit för bit" förklara vad som kommer att hända och hur människor kan kontrollera det som sägs.[@delmi] Det arbetet kan inget kunskapspaket ta över. Vägen till legitimation blir inte heller kortare.

Det som skulle kunna ändras är grunden som rådgivaren står på. Uppgifterna om lönekrav, kunskapsprov och språkkrav skulle vara desamma som den sökande läser själv och som arbetsgivaren i Sverige utgår från. Varje uppgift skulle ha en källa och ett datum. Svaret skulle visa vad som har granskats av en sakkunnig och vad som bara har kontrollerats av en AI-agent. Och när en fråga kräver Socialstyrelsens bedömning skulle underlaget säga det i stället för att gissa.

Det är därför frågan handlar om infrastruktur snarare än om ett enskilt verktyg: samma uppgifter, gemensamt och löpande förvaltade, tillgängliga för alla som behöver dem. Samma sak gäller upphandlaren, personalhandläggaren och alla andra som behöver veta vad som gäller nu. Artikelns argument är att kunskapen som människor och AI-system läser är värd att ta hand om, både för svarens skull och för organisationens. Hur stor nyttan blir i praktiken, och vad den kostar, är det som behöver undersökas.

Skillverket är ett oberoende och öppet experiment, inte ett officiellt initiativ från någon arbetsgivare eller offentlig organisation. Knowledge-kit och knowledge-package-template är öppna för granskning och vidareutveckling.
