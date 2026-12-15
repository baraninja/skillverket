---
title: Från dokument till AI-anpassad verksamhetskunskap
slug: fran-dokument-till-ai-anpassad-verksamhetskunskap
summary: Ett alternativ till att träna egna AI-modeller är att investera i den kunskap modellerna får läsa. Artikeln skiljer mellan två möjliga nyttor av källbelagda kunskapspaket, bättre svar och bättre förvaltning, och diskuterar arkitektur, förvaltning, samverkan och hur nyttorna kan prövas. Ingen av dem är ännu belagd.
---

När en organisation vill att AI ska bli bättre på den egna verksamheten ligger två svar nära till hands: köp en bättre modell eller anpassa en modell med egna data. Ett tredje svar får mindre uppmärksamhet. Organisationen kan förbättra den kunskap som modellen får tillgång till när den svarar.

[Förra artikeln](insikt:verksamhetskompetens-som-digital-infrastruktur) handlade om arbetsmetoder, alltså hur ett arbete görs. Den här handlar om sakuppgifter: vad som gäller, enligt vilken källa, från när och till när. Metoder förändras också, men sakuppgifter som belopp, tröskelvärden och behörighetskrav ändras ofta ett bestämt datum, och ett svar som var rätt i våras kan vara fel i dag.

Artikeln diskuterar hur sådan kunskap kan göras tillgänglig för AI på ett strukturerat och förvaltningsbart sätt, i form av det jag kallar kunskapspaket. Den skiljer mellan två frågor som ofta blandas ihop. Den första är om kunskapspaket ger bättre svar från AI-system. Den andra är om de ger organisationen något annat av värde: enklare förvaltning, återanvändning, granskning, spårbarhet och rådighet över den egna kunskapen. Svaret på den andra frågan kan vara ja även om svaret på den första är nej. Ingen av frågorna är ännu besvarad.

Artikeln är ett perspektiv. Den bygger på forskning och etablerad praxis, på en prototyp som jag har byggt och på två öppna verktyg som jag har utvecklat: [knowledge-kit](https://github.com/baraninja/knowledge-kit) och [knowledge-package-template](https://github.com/baraninja/knowledge-package-template).

## Dokument är skrivna för läsare

Det mesta av en organisations kunskap finns i dokument: författningar, handböcker, webbsidor, beslut och promemorior. De är skrivna för att läsas av en människa som förstår sammanhanget och själv kan avgöra vad som är huvudregel, vad som är undantag och vad som har blivit inaktuellt.

Att koppla dokumenten till en AI-modell går i dag ganska snabbt. Det vanligaste sättet kallas *retrieval-augmented generation*, RAG: när en fråga ställs söks relevanta textstycken fram och läggs in i modellens underlag. Tekniken beskrevs 2020, och en av poängerna var att kunskapen kan uppdateras genom att dokumentsamlingen byts ut, utan att modellen tränas om.[@lewis] Att få en sådan lösning att fungera väl är svårare. En studie av tre RAG-system i drift identifierade sju typiska felkällor. Den första är att svaret inte finns i dokumenten alls, de övriga att rätt stycke inte hittas, inte kommer med eller inte används rätt. Författarna drog slutsatsen att systemen bara går att validera i drift och att metadata förbättrar sökningen.[@barnett] En studie av juridiska AI-verktyg med sökning i rättskällor fann att 17–33 procent av svaren innehöll påhittade eller felaktigt underbyggda uppgifter.[@magesh]

Ur en AI-modells perspektiv saknar dokument ofta just det som en erfaren läsare tillför: vilket påstående som gäller vid vilken tidpunkt, vilken källa som väger tyngst när två säger olika saker, vad som har kontrollerats och av vem, och vad dokumenten *inte* besvarar. En modell kan blanda en gammal och en ny version av samma sida och ändå formulera ett sammanhängande svar.

Med ett kunskapspaket menar jag här en samling avgränsade uppgifter där varje uppgift bär sin egen kvalitetsinformation: en hänvisning till exakt plats i källan, en status för kontrollen mot källan, ett datum då den ska kontrolleras igen och, när det behövs, en giltighetsperiod. Det som skiljer sig från dokument är inte filformatet, utan att kunskapen bär med sig uppgifter om sin egen tillförlitlighet.

{{figur:uppgift}}
Figur 1. En uppgift i ett kunskapspaket. Exemplet kommer från exempelpaketet i knowledge-package-template, som bygger på lagen om allmänna helgdagar.

## Inget nytt koncept

Tanken att bryta ned kunskap i kontrollerbara enheter med källor är gammal, och föregångarna har mycket att lära ut.

- **Kunskapsteknik.** Expertsystemen på 1970- och 1980-talen byggde på att experters kunskap formaliserades i regler. Redan 1977 beskrev Edward Feigenbaum insamlingen av experternas kunskap som flaskhalsen.[@feigenbaum]
- **Wikidata.** Påståenden kan ha källhänvisningar och rangordnas. Ett påstående som är känt för att vara fel markeras som föråldrat, medan ett värde som var rätt tidigare får start- och slutdatum.[@wikidata] Det är nära den modell som behövs för regler som ändras ett visst datum.
- **Nanopublikationer och FAIR.** Inom forskningen har man föreslagit att publicera enskilda påståenden tillsammans med deras ursprung,[@groth] och FAIR-principerna kräver detaljerade uppgifter om ursprung för data och metadata.[@fair]
- **Docs-as-code och flerkanalspublicering.** Dokumentation kan förvaltas med samma verktyg som programkod: versionshantering, granskning och automatiska kontroller.[@docsascode] Den amerikanska radion NPR beskrev 2009 hur innehåll som hålls skilt från presentationen kan återanvändas i många kanaler.[@cope]
- **Regler som kod.** OECD har beskrivit hur regler kan formuleras i en officiell version som både människor och maskiner kan läsa,[@mohun] och programspråket Catala har använts för att skriva skatte- och bidragsregler som körbar kod.[@catala]

> [!tolkning] Ett kunskapspaket, som begreppet används här, kombinerar de här idéerna: avgränsade, källbelagda uppgifter som i Wikidata, förvaltade som kod och publicerade i flera kanaler från samma förråd. Det nya är i bästa fall kombinationen och att kanalerna nu också är AI-miljöer, via Agent Skills och Model Context Protocol (MCP).

Paketet ligger mellan vanlig vägledning och regler som kod. De flesta uppgifter är text med källor. En regel som en beloppsgräns från ett visst datum kan i princip göras beräkningsbar, men de flesta frågor i en verksamhet går inte att reducera till regler.

{{figur:spektrum}}
Figur 2. Fyra sätt att ge AI tillgång till verksamhetskunskap. De utesluter inte varandra.

## Ett komplement till RAG

Det vore fel att ställa kunskapspaket mot RAG. Ett paket kan vara den samling som RAG söker i. Ett litet paket kan läggas in i sin helhet i modellens underlag; en jämförande studie fann att modeller med långt sammanhang i genomsnitt svarade bättre än RAG när resurserna räckte till, medan RAG var mycket billigare.[@li] Ett tredje sätt är att ett verktyg söker i paketet och lämnar uppgifterna med källor och status till modellen, vilket är vad en MCP-server gör.

Det finns också automatiska sätt att strukturera dokument. Microsofts GraphRAG låter en språkmodell bygga en kunskapsgraf ur texterna, vilket enligt författarna förbättrar svaren på frågor som kräver överblick över hela samlingen.[@graphrag] Grafen tas då fram av en modell och kontrolleras inte mot källorna. Ett kunskapspaket är mindre och dyrare att bygga, men varje uppgift redovisar om och hur den har kontrollerats. Teknikerna kan kombineras, så att automatiskt framtagna påståenden blir förslag som kontrolleras innan de förs in.

Det mest belysande exemplet från offentlig sektor är brittiska GOV.UK Chat, som bara svarar utifrån vägledningen på GOV.UK. Den bygger på RAG, och utvecklarna har lagt till metadata och rangordning som gynnar auktoritativa och aktuella sidor.[@govuk-dev] I den senaste redovisade utvärderingen ökade andelen svar som bedömdes som korrekta från 76 till 90 procent. Ett svar räknades som korrekt bara om det uppfyllde alla krav som ställs på publicerat innehåll.[@govuk-chat] Väl förvaltat innehåll med metadata om aktualitet var alltså en del av lösningen, inte ett alternativ till RAG.

Få studier jämför ett kuraterat underlag med råa källor. En japansk studie av en chattbot för cancerinformation fann färre påhittade uppgifter när svaren byggde på en expertgranskad källa än när de byggde på webbsökning, men på frågor som källan inte täckte avböjde chattboten att svara.[@nishisako] Det pekar på en avvägning som kan gälla mer generellt: ett avgränsat underlag kan ge färre felaktiga svar men också färre svar.

Att i stället finjustera en modell med egna data är ett annat sätt att föra in kunskap. Två studier ger skäl till försiktighet när det gäller sakuppgifter. I den ena gav RAG bättre resultat än finjustering, både för kunskap som modellen hade sett under träningen och för ny kunskap.[@ovadia] I den andra lärde sig modellerna ny faktakunskap långsamt genom finjustering och blev mer benägna att hitta på när de väl hade lärt sig den.[@gekhman] Resultaten gäller de uppställningar som prövades, men de talar för att uppgifter som ändras ett visst datum hör hemma utanför modellen, där de kan spåras till en källa och rättas utan ny träning.

## Två slags nytta

Diskussionen om AI och kunskap handlar oftast om svarskvalitet. Den frågan är viktig, men den är inte den enda. Ett kunskapspaket kan tänkas ge organisationen nytta även om svaren inte blir bättre än med välskötta dokument och RAG:

- **Förvaltning.** En regeländring förs in på ett ställe och når alla kanaler som läser från paketet.
- **Granskning.** Sakkunniga bedömer avgränsade påståenden med källa, i stället för långa texter eller AI-instruktioner.
- **Spårbarhet.** Det går att se vilken version av vilken uppgift, med vilken källa, som låg till grund för ett svar.
- **Portabilitet.** Kunskapen ligger i öppna textformat och kan flyttas mellan modeller, AI-plattformar och presentationsformer.
- **Samverkan.** Flera organisationer kan förvalta ett gemensamt paket i stället för att var och en bygger sitt eget.
- **Rådighet.** Organisationen äger och förstår sin kunskapsbas, i stället för att den byggs upp i en leverantörs söktjänst eller assistent.

> [!hypotes] De organisatoriska nyttorna kan vara lika viktiga som effekten på svaren, och de kan finnas även när svaren inte blir bättre. Men de är inte självklara. Uppdelningen i uppgifter kostar tid, och ett format som ingen annan använder ger begränsad portabilitet. Nyttorna behöver undersökas på samma sätt som svarskvaliteten.

## Ett exempel: information om vägar till arbete i Sverige

Ett område där behovet blir tydligt är information om reguljära migrationsvägar, alltså de lagliga vägarna till arbete och studier i Sverige för personer från länder utanför EU.

Delegationen för migrationsstudier (Delmi) publicerade i december 2026 en rapport om hur reguljära vägar organiseras och hur information om dem förmedlas i Pakistan, Uzbekistan och Irak, och vad det innebär för Sverige.[@delmi] Studien bygger på 29 intervjuer med 48 personer hos myndigheter, organisationer och rådgivningscenter. Den är inte utformad för att mäta effekter, och potentiella migranter intervjuades inte. Rapporten beskriver ändå informationsproblemet konkret:

- **Informationen är utspridd.** "I Sverige är ansvar och information fördelade mellan flera aktörer", och mellan systemen i Sverige och i ursprungsländerna saknas "en varaktig länk som samlar verifierade möjligheter".[@delmi]
- **Reglerna ändras.** Lönekravet för arbetstillstånd höjdes till 90 procent av medianlönen den 1 juni 2026, med 75 procent för ett tjugotal bristyrken. Delmi konstaterar, utifrån en intervju med ett rådgivningscenter i Bagdad, att ändrade regler gör "uppdatering och källkontroll till en del av själva rådgivningspraktiken".[@delmi]
- **Målgrupperna behöver olika information.** Ett center i Erbil beskrev hur innehållet skiljer sig helt mellan ungdomscenter på landsbygden och universitet.[@delmi]
- **Rådgivningen behöver aktuellt underlag.** "Utan aktuell information om arbetsgivare, program, kvalifikationskrav och ansökningsvägar stannar rådgivningen dock ofta vid generell orientering."[@delmi-pb]

Rapportens huvudpoäng är lika viktig. Information "kan inte kompensera för begränsade, selektiva eller svåråtkomliga migrationsvägar", och behovet är "inte främst fler fristående informationsinsatser, utan en varaktig institutionell länk mellan aktörer i Sverige och ursprungsländerna".[@delmi][@delmi-pb] Rapporten tar inte upp AI.

> [!notera] Delmi har inte bedömt eller rekommenderat någon teknisk lösning. Rapporten används här för att beskriva problemet, inte som stöd för att lösningen nedan fungerar.

Samma sakuppgifter behövs av många. En potentiell migrant vill veta vilken väg som passar, en arbetsgivare vad en anställning kräver, en rådgivare i Bagdad eller Tasjkent vad som gäller nu, och en handläggare på vilken grund något sades. I dag hämtar var och en uppgifterna från Migrationsverket, Socialstyrelsen och andra källor och sammanställer dem själv. Idén är ett gemensamt, källbelagt underlag som flera tjänster läser från: en publik vägledning på flera språk, AI-stöd för potentiella migranter, kunskapsstöd för arbetsgivare och rådgivare, och ett granskningsverktyg för sakkunniga.

Jag har prövat idén i en prototyp, Legal Pathways, om första arbetstillstånd i Sverige och legitimation för några reglerade yrken. Koden är inte publik, och prototypen är inte en färdig tjänst. Den tyder ändå på att angreppssättet går att genomföra, och den visar var svårigheterna ligger:

- **Datum var svårare än innehållet.** För lönekravet avgör beslutsdatumet om kravet gäller, medan ansökningsdatumet avgör beloppet. Prototypen gjorde sådana regler beräkningsbara, så att samma datumlogik tillämpas varje gång i stället för att formuleras om i varje svar.
- **Källornas egen text behövs.** AI-agenters verktyg för att hämta webbsidor lämnar ofta sammanfattningar, och vissa myndigheters webbplatser stoppar automatisk hämtning. Kontrollen behöver göras mot sparade kopior av källornas text.
- **Källorna säger ibland olika saker.** En myndighets vägledning kunde avvika från lagtexten, och sådana konflikter behövde redovisas öppet.
- **Mänsklig granskning är flaskhalsen.** Agenterna kontrollerade många uppgifter mot källorna, men bara en liten del hann granskas av en människa. Den skillnaden behöver synas i varje svar.

Lika viktigt är vad ett sådant underlag inte kan göra. Det skapar inga nya vägar, ersätter inte den institutionella länk Delmi efterlyser och löser inte förtroendeproblemet. Informella källor kan uppfattas som mer trovärdiga än officiella kanaler, och informationen "behöver vara mer än korrekt": den behöver också vara anpassad till situationen, uppdaterad och kopplad till möjligheter som känns verkliga.[@delmi] Erfarenheterna av AI-chattbotar på området är dessutom blandade; finska Migrationsverket stängde sin chattbot 2024 med motiveringen att den inte kunde möta kundernas behov.[@migri]

## En arkitektur i fyra lager

Exemplet pekar på en princip som går att generalisera: kunskapen bör kunna förvaltas oberoende av den modell, den AI-plattform och den presentationsform som används för att nå den. Det går att beskriva som fyra lager.

1. **Kunskapslagret** innehåller uppgifterna, källregistret, öppna frågor och källkonflikter, i öppna textformat.
2. **Förvaltningslagret** innehåller det som håller kunskapen korrekt: kontroll mot källorna, bevakning av förändringar, sakkunnig granskning och versionshantering.
3. **Distributionslagret** gör en viss utgåva av kunskapen tillgänglig i olika former: för AI-assistenter via MCP eller skills, för människor via webben.
4. **Användningslagret** är de tjänster där kunskapen används: assistenter, vägledningar, handläggarstöd.

{{figur:arkitektur}}
Figur 3. Kunskapen förvaltas i två lager och görs tillgänglig genom ett tredje. Heldragna rutor finns i knowledge-kit och knowledge-package-template, streckade beskriver principen men ingår inte i verktygen.

Värdet av uppdelningen ligger i att lagren kan bytas var för sig. En ny modell eller AI-plattform påverkar bara de två översta lagren. En ny kanal, som en vägledning på ett nytt språk, läser samma utgåva som de övriga. En regeländring förs in i kunskapslagret och granskas i förvaltningslagret, oberoende av var den sedan visas. Det är samma tanke som bakom flerkanalspublicering och docs-as-code, tillämpad på kunskap som AI ska använda.

Knowledge-package-template och knowledge-kit är en implementation av de två första lagren och en del av det tredje. Mallen beskriver formatet: ett manifest som säger vad paketet täcker och inte täcker, ett källregister, en fil per uppgift och anteckningar om öppna frågor, konflikter och bevakningspunkter.[@kpt] Verktygslådan innehåller kommandot `kp`, som kontrollerar paketet, hämtar källornas text, letar upp varje citat i den och bygger en versionsmärkt utgåva; en granskningswebb där sakkunniga markerar uppgifter som Stämmer, Fel eller Oklart utan att redigera filer; en återkommande kontroll mot källorna; en MCP-server som bara kan läsa; och färdiga leveransformer för Microsoft 365 Copilot, Claude Code och egen server.[@kk] Användningslagret ingår inte. Verktygen bygger ingen publik vägledning eller chattbot.

> [!notera] Verktygen skapades i december 2026, och `kp` har version 0.1.9. De har prövats på några egna testpaket. Gränssnittet är på svenska, sökningen bygger på ord och ordformer, citatkontrollen visar att citatet finns i källan men inte att påståendet följer av det, och granskarens namn kontrolleras inte. Copilot-leveransen har inte provats i Copilot. Ingen har jämfört svarens kvalitet med och utan ett paket.

## En uppgifts livscykel

Förvaltningen är det som avgör om ett kunskapspaket blir en tillgång eller en belastning. Ett exempel från migrationsområdet visar vad den innebär. Lönekravet för arbetstillstånd räknas från medianlönen. När Migrationsverket anger en ny medianlön ändras beloppet för nya ansökningar, men inte för dem som redan är inlämnade. Så här är det tänkt att en sådan ändring ska gå genom ett kunskapspaket:

1. **Källan ändras.** Migrationsverket publicerar det nya beloppet. Paketet har en bevakningspunkt för just den uppgiften, med en ungefärlig tidpunkt då den brukar ändras.
2. **Ändringen upptäcks.** Den återkommande kontrollen väljer ut källor vars bevakningsfönster är öppet eller vars granskningsdatum har passerat. En AI-agent hämtar källans aktuella text och jämför den med paketets uppgifter.
3. **Ett ändringsförslag tas fram.** Om bara kontrolldatumen behöver flyttas kan det föras in direkt, men först efter en kontroll av att citaten finns i källans aktuella text. En ändring i sak blir i stället ett förslag till en människa, med vad paketet säger, vad källan säger och citatet som belägg.
4. **Sakkunnig granskning.** Den nya eller ändrade uppgiften får ett nytt fingeravtryck, så tidigare godkännanden gäller inte för den. En sakkunnig granskar den i granskningswebben.
5. **Ny version.** Det nya beloppet blir en ny uppgift med en egen giltighetsperiod, och det gamla ligger kvar, eftersom det fortfarande gäller för äldre ansökningar. Ändringen förs in i versionshanteringen, och `kp build` skapar en ny utgåva med ett eget id.
6. **Distribution.** En MCP-server som läser paketets utgåva direkt hämtar den nya automatiskt. Leveranser som har paketerats, för Copilot eller som MCP-server på en egen server, måste byggas om och publiceras på nytt.

{{figur:livscykel}}
Figur 4. En uppgifts livscykel från ändring i källan till ny utgåva. Steg 2–5 och en del av steg 6 stöds av knowledge-kit. Schemaläggningen av kontrollen och publiceringen av leveranserna sker utanför verktygen.

För steg 3 kan förslagen läggas som ett utkast till ändring i kodförrådet, som en människa måste godkänna. Kedjan har prövats i tester, men den har inte körts igenom på en verklig regeländring. Livscykeln visar också var kostnaden ligger. Kontrollen kan i stor utsträckning automatiseras, men varje ändring i sak kräver en sakkunnigs tid.

## Gemensamma och lokala paket

En stor del av den kunskap som kommuner och regioner behöver är densamma i hela landet: lagar, föreskrifter, centrala avtal och myndigheters vägledning. Det som skiljer är det lokala: egna riktlinjer, delegationsordningar och lokala avtal. Det talar för samma uppdelning som [förra artikeln](insikt:verksamhetskompetens-som-digital-infrastruktur) föreslog för arbetsmetoder: gemensamma paket för det som gäller alla och lokala paket för det som bara gäller en organisation.

Det väcker frågor om ansvar. Ett gemensamt paket behöver en namngiven förvaltare, till exempel en myndighet, en kommunal samarbetsorganisation eller en grupp kommuner som turas om, och en överenskommelse om hur ofta det kontrolleras och vem som granskar. Ett lokalt paket förvaltas av organisationen själv. Vid användningen kan en assistent läsa både det gemensamma och det lokala paketet, men vilken uppgift som gäller när de säger olika saker måste avgöras av regler som verktygen i dag inte har. En MCP-server kan visserligen tillhandahålla flera paket, men den rangordnar dem inte.

Några exempel där gemensamma paket kan vara värda att pröva:

- **Upphandling:** tröskelvärden, som EU-kommissionen vanligtvis ändrar vartannat år, och regler om direktupphandling.
- **Arbetsgivarfrågor:** bestämmelser i lagar och centrala kollektivavtal, som ändras efter avtalsrörelser.
- **Kompetensförsörjning:** behörighetskrav och legitimationsvägar.
- **Informationssäkerhet, krisberedskap och kommunal ekonomi:** krav och uppgifter som gäller ett visst år eller ändras med nya föreskrifter.

**Publik och intern kunskap måste hållas isär.** Ett paket om lagar och myndigheters vägledning kan vara öppet. Ett paket om interna rutiner, säkerhetsåtgärder eller beredskapsplaner kan innehålla uppgifter som inte ska spridas. Formatet har ingen informationsklassning per uppgift, och åtkomsten styrs av var paketet lagras och vem som får läsa det: behörigheten till kodförrådet och, för en MCP-server på nätet, en åtkomstnyckel. Det betyder att klassningen i praktiken görs per paket, och att uppgifter med olika skyddsbehov bör ligga i olika paket. Kunskapspaket är dessutom avsedda för generell kunskap, inte för uppgifter om enskilda personer eller ärenden. Var AI-tjänsten som läser paketet körs är en separat fråga, som måste bedömas i den miljö där den används.

**Upphovsrätten behöver hanteras.** Sakuppgifter i sig skyddas inte, men formuleringar kan göra det. Författningar, myndighetsbeslut och yttranden av svenska myndigheter omfattas inte av upphovsrätt enligt 9 § upphovsrättslagen. För rapporter och annat material gäller upphovsrätten, men det är tillåtet att citera i den omfattning som ändamålet motiverar och i enlighet med god sed (22 §). Det talar för att uppgifterna formuleras med egna ord, att citaten hålls korta och att fullständiga textkopior av skyddat material används för kontroll men inte sprids. Knowledge-kit checkar därför inte in sådana kopior som standard.

## Risker och när det inte är rätt väg

**Förvaltningen kostar.** Samma flaskhals som i expertsystemen gäller: kunskapen måste hämtas fram, kontrolleras och hållas aktuell. Ett paket som inte förvaltas kan bli sämre än dokumenten det byggde på, eftersom inaktuella uppgifter kan se mer tillförlitliga ut än de är.

**Uppdelningen kan tappa sammanhang.** En uppgift som lyfts ur sitt sammanhang kan bli missvisande. Bedömningar som ska ta hänsyn till den enskildes situation går inte att skriva som uppgifter, och de bör markeras som bedömningar som myndigheten gör.

**Status kan uppfattas som garanti.** "Kontrollerad mot källan av AI-agent" kan läsas som om uppgiften är granskad, och ingen status betyder att myndigheten står bakom uppgiften. Ett paket som någon annan än den ansvariga myndigheten har byggt är en sammanställning, inte ett officiellt besked.

Ett kunskapspaket är sannolikt inte rätt lösning när kunskapen är liten och stabil, när den främst består av erfarenhet och omdöme, när frågorna kräver överblick över stora textsamlingar, eller när ingen har mandat och tid att förvalta paketet.

## Vad som behöver prövas

Båda slagen av nytta behöver undersökas.

**Svarskvalitet.** Ett försök bör kunna skilja mellan flera saker som lätt blandas ihop: *vilka* uppgifter modellen får (urvalet), *hur* de är uppdelade (strukturen), *vad* som följer med dem (metadata som status, datum och källor), *hur* modellen instrueras att använda dem, och *på vilket sätt* de når modellen (hela underlaget, sökning eller ett MCP-verktyg). Ett sätt är att låta samma modeller besvara samma frågor i en serie villkor där en sak ändras i taget:

1. inget kunskapsstöd
2. hela dokumentsamlingen via RAG
3. bara de källavsnitt som paketet bygger på, som löpande text (urval)
4. paketets uppgifter som löpande text, utan status, datum och källor (struktur)
5. uppgifterna med metadata (metadata)
6. uppgifterna med metadata och uttryckliga regler för hur status och datum ska redovisas (instruktioner).

Villkor 5 eller 6 kan sedan levereras på olika sätt, i sin helhet, via RAG och via ett MCP-verktyg, med samma innehåll, för att mäta effekten av distributionen. Frågorna bör delas in i sådana som underlaget täcker, sådana det inte täcker, regler som nyligen har ändrats, frågor där källorna säger olika saker och frågor som kräver en individuell bedömning. Svaren kan bedömas påstående för påstående mot källorna[@factscore] och källhänvisningarna för sig,[@alce] med sakkunniga som bedömer ett urval utan att veta vilket villkor svaret kommer från. Försöket bör omfatta flera modeller och upprepade körningar.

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

Artikelns argument är att kunskapen som AI-system läser är värd att ta hand om, både för svarens skull och för organisationens. Hur stor nyttan blir i praktiken, och vad den kostar, är det som behöver undersökas.

Skillverket är ett oberoende och öppet experiment, inte ett officiellt initiativ från någon arbetsgivare eller offentlig organisation. Knowledge-kit och knowledge-package-template är öppna för granskning och vidareutveckling.
