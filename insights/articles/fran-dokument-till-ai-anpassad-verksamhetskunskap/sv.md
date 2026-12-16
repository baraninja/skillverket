---
title: Vad gäller nu? Från dokument till AI-anpassad verksamhetskunskap
slug: fran-dokument-till-ai-anpassad-verksamhetskunskap
summary: En rådgivare i Tasjkent ska förklara vägen till arbete i Sverige för en sjuksköterska. Svaren finns hos två myndigheter och ändras över tid. Med det tänkta exemplet som utgångspunkt frågar artikeln hur verksamhetskunskap kan förvaltas som en egen resurs, oberoende av AI-modell, så att människor och AI-system kan lita på samma underlag, och vad som återstår att pröva.
---

På ett rådgivningscenter för migranter i Tasjkent arbetar tre personer. De ska kunna svara på frågor om alla länder som besökarna är intresserade av. "Vi kan till exempel nyss ha talat om Sverige, och tjugo minuter senare kommer någon och frågar om Ryssland, med helt annan lagstiftning", berättade en av dem för Delegationen för migrationsstudier (Delmi). Ett samtal tar vanligtvis nästan en timme, eftersom "man svarar på en fråga, och sedan dyker nästa upp". Mycket av kontakten sker via Telegram och Instagram, och informationen ges oftast på enkel uzbekiska.[@delmi]

Tänk dig att nästa besökare är sjuksköterska och vill veta om det går att arbeta i Sverige. Personen är påhittad, men frågorna är de som de svenska reglerna ger upphov till. Går det att få arbetstillstånd? Hur bedöms en utbildning från Uzbekistan, och hur mycket svenska behövs?

Svaren finns, men på olika ställen. Socialstyrelsen beskriver en väg i fem steg, från granskning av utbildningen via kunskapsprov, en kurs i svenska författningar och praktisk tjänstgöring till ansökan om legitimation. Svenska behövs från andra steget, och vägen tar vanligtvis två till fyra år.[@sos-ssk] För arbetstillstånd ställer Migrationsverket flera villkor, bland annat ett anställningsavtal och anställningsvillkor i nivå med kollektivavtal. Dessutom finns ett lönekrav: normalt minst 90 procent av medianlönen, men för sjuksköterskor med utländsk examen som håller på att bli legitimerade i Sverige räcker 75 procent. Det är medianlönen vid ansökan som räknas, och den ändrades i juni 2026.[@mv-anstalld]

Rådgivaren behöver alltså hitta uppgifter hos två myndigheter, förstå hur de hänger ihop, kontrollera att de fortfarande gäller och förklara dem på uzbekiska, innan nästa person frågar om Ryssland. En AI-assistent skulle kunna hjälpa till att söka, sammanfatta och översätta, men när regler ändras behöver den också ett aktuellt och tillförlitligt underlag. Den här artikeln handlar om det underlaget. Tesen är att verksamhetskunskap bör kunna förvaltas som en självständig organisatorisk resurs, oberoende av AI-modell, leverantör och användningsområde. Modeller byts ut. Kunskapen, källorna och granskningsarbetet kan leva vidare. Samma underlag kan då användas av rådgivaren, den sökande och en arbetsgivare i Sverige, och av de AI-system som hjälper dem.

## Ett problem som många delar

Delmi publicerade i december 2026 en rapport om hur reguljära migrationsvägar organiseras och hur information om dem förmedlas i Pakistan, Uzbekistan och Irak, och vad det innebär för Sverige.[@delmi] Studien bygger på 29 intervjuer med 48 personer hos myndigheter, organisationer och rådgivningscenter. Den är inte utformad för att mäta effekter, och potentiella migranter intervjuades inte. "I Sverige är ansvar och information fördelade mellan flera aktörer", och mellan systemen i Sverige och i ursprungsländerna saknas "en varaktig länk som samlar verifierade möjligheter". Ändrade regler gör "uppdatering och källkontroll till en del av själva rådgivningspraktiken".[@delmi]

Rapportens huvudpoäng är lika viktig. Information "kan inte kompensera för begränsade, selektiva eller svåråtkomliga migrationsvägar", och behovet är "inte främst fler fristående informationsinsatser, utan en varaktig institutionell länk mellan aktörer i Sverige och ursprungsländerna".[@delmi][@delmi-pb] Rapporten tar inte upp AI.

> [!notera] Delmi har inte bedömt eller rekommenderat någon teknisk lösning. Rapporten används här för att beskriva problemet, inte som stöd för att det angreppssätt som artikeln diskuterar fungerar.

Delmis länk är institutionell, inte teknisk. Men när varje rådgivare, arbetsgivare och sökande gör sin egen sammanställning av samma splittrade regler blir resultatet lätt dubbelt arbete och olika besked. Därmed blir det en fråga om infrastruktur: om det finns ett gemensamt, kontrollerat underlag att utgå från.

Problemet är inte heller unikt för migration. En upphandlare som behöver veta vilket tröskelvärde som gäller, en personalhandläggare som ska tillämpa ett nytt avtal och en handläggare som ska ge besked om ett bidrag ställer samma tre frågor: vad gäller nu, enligt vilken källa, och från när? Sådana uppgifter ändras ofta ett bestämt datum, och ett svar som var rätt i våras kan vara fel i dag.

[Förra artikeln](insikt:verksamhetskompetens-som-digital-infrastruktur) handlade om arbetsmetoder: Agent Skills som beskriver hur ett arbete ska utföras och som organisationen kan äga och förvalta oberoende av modellen. Den här handlar om de sakuppgifter som arbetet ska bygga på. De två kompletterar varandra. En skill kan beskriva hur rådgivaren går igenom vägen till legitimation, och ett kunskapspaket kan ge de aktuella uppgifterna om lönekrav och kunskapsprov.

När en organisation vill att AI ska bli bättre på den egna verksamheten ligger två svar nära till hands: köp en bättre modell eller anpassa en modell med egna data. Ett tredje får mindre uppmärksamhet: att förbättra den kunskap som modellen läser, i en förvaltningsbar form som jag kallar kunskapspaket. Två frågor blandas då lätt ihop. Ger kunskapspaket bättre svar från AI-system? Och ger de organisationen något annat av värde, som enklare förvaltning, granskning, spårbarhet och rådighet över den egna kunskapen? Svaret på den andra frågan kan vara ja även om svaret på den första är nej. Ingen av de två nyttorna har ännu utvärderats systematiskt för det arbetssätt som beskrivs här. Artikeln är ett perspektiv som bygger på forskning och etablerad praxis, på en prototyp som jag har byggt och på två öppna verktyg som jag har utvecklat: [knowledge-kit](https://github.com/baraninja/knowledge-kit) och [knowledge-package-template](https://github.com/baraninja/knowledge-package-template).

## När AI läser dokumenten

En stor del av en organisations dokumenterade kunskap finns i texter som är skrivna för människor som känner sammanhanget. Ett vanligt sätt att koppla dem till en AI-modell kallas *retrieval-augmented generation*, RAG: när en fråga ställs söks relevanta textstycken fram och läggs in i modellens underlag. En av poängerna när tekniken beskrevs 2020 var att kunskapen kan uppdateras utan att modellen tränas om.[@lewis] Att få det att fungera väl är svårare. En studie av tre RAG-system i drift fann sju typiska felkällor, från att svaret saknas i dokumenten till att rätt stycke inte hittas eller inte används. Enligt författarna går sådana system bara att validera i drift.[@barnett] En studie av juridiska AI-verktyg med sökning i rättskällor fann att 17–33 procent av svaren innehöll påhittade eller felaktigt underbyggda uppgifter.[@magesh]

Anta att rådgivaren ställer sjuksköterskans frågor till en AI-assistent som söker på webben. Den kan hitta Migrationsverkets aktuella sida, men också äldre artiklar och inlägg där lönekravet anges med en tidigare medianlön eller utan undantaget för vårdyrken. Enligt Delmi präglas den digitala miljön i Uzbekistan dessutom av falska jobberbjudanden och vilseledande information, och rådgivarnas arbete består lika mycket i att sålla bort fel som i att sprida rätt.[@delmi] En assistent som sammanfattar det den hittar kan väva ihop en gammal och en ny version av samma regel till ett sammanhängande svar, utan att det märks.

För en AI-modell saknar dokumenten ofta just det som en erfaren läsare tillför: vilket påstående som gäller vid vilken tidpunkt, vilken källa som väger tyngst när två säger olika saker, vad som har kontrollerats och av vem, och vad dokumenten *inte* besvarar.

Med ett kunskapspaket menar jag en samling avgränsade uppgifter där varje uppgift bär sin egen kvalitetsinformation: en hänvisning till exakt plats i källan, en status för kontrollen mot källan, ett datum då den ska kontrolleras igen och, när det behövs, en giltighetsperiod. Det som skiljer paketet från dokument är inte filformatet, utan att kunskapen bär med sig uppgifter om sin egen tillförlitlighet. Figur 1 visar hur undantaget för sjuksköterskor under legitimation kan se ut som en uppgift i ett sådant paket.

{{figur:uppgift}}
Figur 1. En uppgift i ett kunskapspaket. Exemplet är konstruerat för artikeln utifrån Migrationsverkets sida om arbetstillstånd för anställda, och fälten följer formatet i knowledge-package-template.

## Inget nytt koncept

Tanken att bryta ned kunskap i kontrollerbara enheter med källor är gammal.

- **Kunskapsteknik.** Expertsystemen på 1970- och 1980-talen byggde på att experters kunskap formaliserades i regler. Redan 1977 beskrev Edward Feigenbaum insamlingen av experternas kunskap som flaskhalsen.[@feigenbaum]
- **Wikidata.** Påståenden kan ha källhänvisningar, och ett värde som var rätt tidigare får start- och slutdatum i stället för att tas bort.[@wikidata] Det är nära den modell som behövs för regler som ändras ett visst datum.
- **Nanopublikationer och FAIR.** Forskare har föreslagit att enskilda påståenden publiceras med sitt ursprung,[@groth] och FAIR-principerna kräver detaljerade ursprungsuppgifter.[@fair]
- **Docs-as-code och flerkanalspublicering.** Dokumentation kan förvaltas med samma verktyg som programkod,[@docsascode] och innehåll som hålls skilt från presentationen kan återanvändas i många kanaler, som den amerikanska radion NPR beskrev 2009.[@cope]
- **Regler som kod.** OECD har beskrivit hur regler kan formuleras i en officiell version som både människor och maskiner kan läsa,[@mohun] och plattformen OpenFisca[@openfisca] och programspråket Catala[@catala] har använts för att skriva skatte- och bidragsregler som körbar kod.

> [!tolkning] Ett kunskapspaket, som begreppet används här, kombinerar de här idéerna: avgränsade, källbelagda uppgifter som i Wikidata, förvaltade som kod och publicerade i flera kanaler från samma förråd. Det nya är i bästa fall kombinationen. Det som gör idéerna mer intressanta nu är att språkmodeller kan arbeta i båda ändar. De kan hjälpa till att bygga och förvalta kunskapen genom att föreslå uppgifter ur källtexter, leta upp citat och bevaka ändringar, alltså en del av expertsystemens flaskhals. Och de kan använda kunskapen i ett samtal, på rådgivarens eller den sökandes språk, via Agent Skills och Model Context Protocol (MCP). Sakkunniga behövs fortfarande, men kan i bästa fall ägna sig mer åt bedömning och mindre åt insamling.

Paketet ligger mellan vanlig vägledning och regler som kod. De flesta uppgifter är text med källor; en beloppsgräns från ett visst datum kan göras beräkningsbar, men många frågor i en verksamhet går inte att reducera till regler.

{{figur:spektrum}}
Figur 2. Fyra sätt att ge AI tillgång till verksamhetskunskap. De utesluter inte varandra.

## Ett komplement till RAG

Kunskapspaket och RAG är inte konkurrerande angreppssätt. Ett paket kan vara den samling som RAG söker i, och ett litet paket kan läggas in i sin helhet i modellens underlag; en jämförande studie fann att modeller som fick hela texten i sitt underlag i genomsnitt svarade bättre än med RAG när resurserna räckte till, medan RAG var mycket billigare.[@li] Ett tredje sätt är att ett verktyg söker i paketet och lämnar uppgifterna med källor och status till modellen, något som en MCP-server kan göra möjligt.

Dokument kan också struktureras automatiskt. Microsofts GraphRAG låter en språkmodell bygga en kunskapsgraf ur texterna, vilket enligt författarna förbättrar svaren på frågor som kräver överblick över hela samlingen.[@graphrag] Påståendena i grafen granskas i standardutförandet inte ett och ett mot källorna. GraphRAG är gjort för överblick, ett kunskapspaket för enskilda uppgifter som måste stämma, och paketet kan kräva mer arbete per uppgift eftersom det dokumenterar hur varje uppgift har kontrollerats. Teknikerna kan kombineras, så att automatiskt framtagna påståenden blir förslag som kontrolleras innan de förs in.

Brittiska GOV.UK Chat, som bara svarar utifrån vägledningen på GOV.UK, bygger på RAG med metadata och rangordning som gynnar auktoritativa och aktuella sidor.[@govuk-dev] I den senaste redovisade utvärderingen ökade andelen korrekta svar från 76 till 90 procent, och ett svar räknades bara som korrekt om det uppfyllde alla krav som ställs på publicerat innehåll.[@govuk-chat] Där var väl förvaltat innehåll en del av lösningen, inte ett alternativ till RAG.

Två studier ger skäl till försiktighet med att i stället finjustera en modell med egna sakuppgifter. I den ena gav RAG bättre resultat än finjustering, både för känd och för ny kunskap.[@ovadia] I den andra lärde sig modellerna ny faktakunskap långsamt och blev sedan mer benägna att hitta på.[@gekhman] Resultaten gäller de uppställningar som prövades, men de talar för att uppgifter som ändras ett visst datum hör hemma utanför modellen, där de kan spåras och rättas.

## Två slags nytta

Ett kunskapspaket kan tänkas ge organisationen nytta även om svaren inte blir bättre än med välskötta dokument och RAG:

- **Förvaltning.** En regeländring kan föras in på ett ställe och sedan nå alla kanaler som är anslutna till paketet.
- **Granskning.** Sakkunniga kan bedöma avgränsade påståenden med källa, i stället för långa texter eller AI-instruktioner.
- **Spårbarhet.** Det blir möjligt att se vilken version av vilken uppgift, med vilken källa, som låg till grund för ett svar.
- **Portabilitet och rådighet.** Kunskapen ligger i öppna textformat som organisationen äger och kan flytta mellan modeller, leverantörer och presentationsformer, i stället för att den byggs upp i en leverantörs söktjänst eller assistent.
- **Samverkan.** Flera organisationer kan förvalta ett gemensamt paket i stället för att var och en bygger sitt eget.

> [!hypotes] De organisatoriska nyttorna kan vara lika viktiga som effekten på svaren. Men de är inte självklara. Uppdelningen i uppgifter kostar tid, och ett format som ingen annan använder ger begränsad portabilitet. Nyttorna behöver undersökas på samma sätt som svarskvaliteten.

## Ett underlag, flera användare

Sjuksköterskans frågor behöver besvaras på fler ställen än i Tasjkent. Den sökande vill läsa om vägen på sitt eget språk, och en region i Sverige som vill anställa behöver veta vilken lön som krävs. Idén är ett gemensamt, källbelagt underlag som flera tjänster läser från.

Jag har prövat idén i en prototyp, Legal Pathways, om första arbetstillstånd i Sverige och legitimation för några reglerade yrken. Koden är inte publik, och prototypen är inte en färdig tjänst, men den tyder på att angreppssättet går att genomföra och visar var svårigheterna ligger:

- **Datum var svårare än innehållet.** För lönekravet avgör beslutsdatumet om kravet gäller och ansökningsdatumet beloppet. Prototypen gjorde sådana regler beräkningsbara, så att datumlogiken blir densamma i varje svar.
- **Källornas egen text behövdes.** Hämtverktyg lämnar ofta sammanfattningar och vissa myndigheter stoppar automatisk hämtning, så kontrollen behövde göras mot sparade kopior av källorna.
- **Källorna sade ibland olika saker.** En myndighets vägledning kunde avvika från lagtexten, och sådana konflikter behövde redovisas öppet.
- **Mänsklig granskning var flaskhalsen.** Agenterna kontrollerade många uppgifter mot källorna, men bara en liten del hann granskas av en människa.

Erfarenheterna pekar mot artikelns tes: kunskapen ska kunna förvaltas oberoende av den modell, den AI-plattform och den presentationsform som används för att nå den. Det kan beskrivas som fyra lager: ett *kunskapslager* med uppgifter, källregister, öppna frågor och källkonflikter i öppna textformat; ett *förvaltningslager* med kontroll mot källorna, bevakning, sakkunnig granskning och versionshantering; ett *distributionslager* som gör en utgåva tillgänglig via MCP, skills eller webben; och ett *användningslager* med tjänsterna, i exemplet rådgivarens assistent, vägledningen för den sökande och stödet till arbetsgivaren.

{{figur:arkitektur}}
Figur 3. Kunskapen förvaltas i två lager och görs tillgänglig genom ett tredje. Tjänsterna i användningslagret är exempel. Heldragna rutor finns i knowledge-kit och knowledge-package-template, streckade beskriver principen men ingår inte i verktygen.

Tanken är att lagren ska kunna bytas var för sig. Byter rådgivningscentret AI-tjänst ska kunskapen och förvaltningen kunna vara desamma. En regeländring kan föras in och granskas på ett ställe, oberoende av var den sedan visas, men en vägledning på uzbekiska måste fortfarande översättas och översättningen granskas. Hur väl uppdelningen håller i praktiken behöver prövas.

Knowledge-package-template och knowledge-kit omfattar de två första lagren och en del av det tredje. Mallen beskriver formatet: ett manifest över vad paketet täcker, ett källregister, en fil per uppgift och anteckningar om öppna frågor, konflikter och bevakningspunkter.[@kpt] Verktygslådan har kommandot `kp`, som kontrollerar paketet, hämtar källornas text, letar upp varje citat i den och bygger en versionsmärkt utgåva. Där finns också en granskningswebb där sakkunniga markerar uppgifter som Stämmer, Fel eller Oklart, stöd för återkommande kontroll, en MCP-server som bara kan läsa och färdiga leveranser för Microsoft 365 Copilot, Claude Code och egen server.[@kk] Användningslagret ingår inte; verktygen bygger ingen publik vägledning eller chattbot.

> [!notera] Verktygen skapades i december 2026, och `kp` har version 0.1.9. De har prövats på några egna testpaket. Gränssnittet är på svenska, sökningen bygger på ord och ordformer, citatkontrollen visar att citatet finns i källan men inte att påståendet följer av det, och granskarens namn kontrolleras inte. Copilot-leveransen har inte provats i Copilot. Svarskvaliteten med och utan ett paket har ännu inte utvärderats systematiskt.

## När reglerna ändras

Förvaltningen avgör om ett kunskapspaket blir en tillgång eller en belastning. När SCB publicerar en ny medianlön ändras beloppet för nya ansökningar, men inte för dem som redan är inlämnade. Så här är det tänkt att en sådan ändring ska gå genom ett paket:

1. **Källan ändras.** Migrationsverket uppdaterar beloppet på sin webbplats. Paketet har en bevakningspunkt för uppgiften, med en ungefärlig tidpunkt då den brukar ändras.
2. **Ändringen upptäcks.** Den återkommande kontrollen väljer ut de källor som står på tur att kontrolleras, och en AI-agent jämför källans text med paketets uppgifter.
3. **Ett ändringsförslag tas fram.** Behöver bara kontrolldatumen flyttas kan det föras in direkt, efter en kontroll av att citaten finns kvar i källan. En ändring i sak blir ett förslag till en människa, med paketets och källans lydelse som belägg.
4. **Sakkunnig granskning.** Den ändrade uppgiften får ett nytt fingeravtryck, så tidigare godkännanden gäller inte. En sakkunnig granskar den i granskningswebben.
5. **Ny version.** Det nya beloppet blir en ny uppgift med egen giltighetsperiod, och det gamla ligger kvar eftersom det gäller för äldre ansökningar. `kp build` skapar en ny utgåva med ett eget id.
6. **Distribution.** En MCP-server som läser utgåvan direkt hämtar den nya automatiskt. Paketerade leveranser, för Copilot eller som egen server, måste byggas om och publiceras på nytt.

{{figur:livscykel}}
Figur 4. En uppgifts livscykel från ändring i källan till ny utgåva. Steg 2–5 och en del av steg 6 stöds av knowledge-kit. Schemaläggningen av kontrollen och publiceringen av leveranserna sker utanför verktygen.

Kedjan har prövats i tester men inte på en verklig regeländring. Om den fungerar som tänkt får rådgivaren, den sökande och arbetsgivaren det nya beloppet från samma utgåva, och det går i efterhand att se vilket belopp som gällde när. Kontrollen kan delvis automatiseras, men varje ändring i sak kräver en sakkunnigs tid.

## Gemensamma och lokala paket

Samma resonemang gäller kommuner och regioner. Mycket av den kunskap de behöver är densamma i hela landet: lagar, föreskrifter, centrala avtal och myndigheters vägledning. Det som skiljer är egna riktlinjer, delegationsordningar och lokala avtal. Det talar för samma uppdelning som förra artikeln föreslog för arbetsmetoder: gemensamma paket för det som gäller alla och lokala för det som bara gäller en organisation.

Ett gemensamt paket behöver en namngiven förvaltare, till exempel en myndighet, en kommunal samarbetsorganisation eller en grupp kommuner, och en överenskommelse om hur ofta det kontrolleras och vem som granskar. En assistent kan läsa både ett gemensamt och ett lokalt paket, men vilken uppgift som gäller när de säger olika saker måste avgöras av regler som verktygen i dag inte har. En MCP-server kan tillhandahålla flera paket men rangordnar dem inte.

Gemensamma paket kan vara värda att pröva för upphandling, där EU-kommissionen vanligtvis ändrar tröskelvärdena vartannat år, och för behörighetskrav och legitimationsvägar, som både rekryterande regioner och rådgivaren i Tasjkent behöver.

**Publik och intern kunskap måste hållas isär.** Ett paket om lagar och myndigheters vägledning kan vara öppet. Ett paket om interna rutiner, säkerhetsåtgärder eller beredskapsplaner kan innehålla uppgifter som inte ska spridas. Formatet har ingen informationsklassning per uppgift. Åtkomsten styrs av var paketet lagras och vem som får läsa det, så klassningen görs i praktiken per paket, och uppgifter med olika skyddsbehov bör ligga i olika paket. Kunskapspaket är dessutom avsedda för generell kunskap, inte för uppgifter om enskilda personer eller ärenden.

**Upphovsrätten behöver hanteras.** Sakuppgifter skyddas inte, men formuleringar kan göra det. Författningar och svenska myndigheters beslut och yttranden är undantagna enligt 9 § upphovsrättslagen; för rapporter och annat material gäller citaträtten i 22 §. Uppgifterna bör därför formuleras med egna ord och citaten hållas korta. Fullständiga kopior av skyddat material bör bara användas för kontroll och inte spridas, och knowledge-kit checkar inte in dem som standard.

## Det som underlaget inte kan svara på

Ett kunskapspaket blir aldrig fullständigt. Sjuksköterskans samtal innehåller tre sorters frågor som underlaget inte ska besvara som om det visste.

**Frågor utanför underlaget.** Ett svenskt paket säger inget om Ryssland. Manifestet anger vad paketet täcker, och en assistent bör säga att frågan ligger utanför i stället för att gissa. En japansk studie av en chattbot för cancerinformation pekar på avvägningen: med en expertgranskad källa blev de påhittade uppgifterna färre än med webbsökning, men på frågor som källan inte täckte avböjde chattboten att svara.[@nishisako] Ett avgränsat underlag kan ge färre felaktiga svar men också färre svar.

**Individuella bedömningar.** Om just den här utbildningen räcker avgör Socialstyrelsen. Underlaget kan beskriva vägen och vem som beslutar men inte förutsäga utfallet, och sådana frågor bör markeras som myndighetens bedömningar.

**Uppgifter som ingen sakkunnig har granskat.** Ett svar bör skilja mellan uppgifter som en sakkunnig har granskat och sådana som bara en AI-agent har kontrollerat mot källan, annars kan status uppfattas som en garanti. Varken kontroll mot källan eller sakkunnig granskning innebär att myndigheten står bakom uppgiften. Ett paket som någon annan än den ansvariga myndigheten har byggt är en sammanställning, inte ett officiellt besked.

Det finns också gränser som inget underlag kan flytta. Det skapar inga nya vägar, ersätter inte den institutionella länk Delmi efterlyser och löser inte förtroendeproblemet. Informella källor kan uppfattas som mer trovärdiga än officiella kanaler, och informationen "behöver vara mer än korrekt": den behöver också vara anpassad till situationen, uppdaterad och kopplad till möjligheter som känns verkliga.[@delmi] Erfarenheterna av AI-chattbotar på området är dessutom blandade; finska Migrationsverket stängde sin chattbot 2024 med motiveringen att den inte kunde möta kundernas behov.[@migri]

Till sist finns risker i själva angreppssättet. Ett paket som inte förvaltas kan bli sämre än dokumenten det byggde på, eftersom inaktuella uppgifter ser tillförlitliga ut, och en uppgift som lyfts ur sitt sammanhang kan bli missvisande. Ett kunskapspaket är sannolikt inte rätt lösning när kunskapen är liten och stabil, när den främst består av erfarenhet och omdöme, när frågorna kräver överblick över stora textsamlingar, eller när ingen har mandat och tid att förvalta paketet.

## Vad som behöver prövas

**Svarskvalitet.** Ett försök bör kunna skilja mellan *vilka* uppgifter modellen får (urval), *hur* de är uppdelade och formulerade (struktur), *vad* som följer med dem (metadata som status, datum och källor), *hur* modellen instrueras att använda dem och *på vilket sätt* de når modellen (hela underlaget, sökning eller ett MCP-verktyg). Samma modeller kan få besvara samma frågor i en serie villkor där en sak ändras i taget:

1. inget kunskapsstöd
2. hela dokumentsamlingen via RAG
3. bara de källavsnitt som paketet bygger på, som löpande text (urval)
4. paketets uppgifter som löpande text, utan status, datum och källor (struktur)
5. uppgifterna med metadata (metadata)
6. uppgifterna med metadata och uttryckliga regler för hur status och datum ska redovisas (instruktioner).

Villkor 3–6 bör ges i sin helhet i modellens underlag, vilket förutsätter ett litet paket. Helt rena blir jämförelserna ändå inte. Mellan villkor 2 och 3 skiljer både urval och leveranssätt, så urvalet bör också prövas via RAG. Steget från 3 till 4 ändrar både uppdelning och ordalydelse, eftersom uppgifterna är skrivna med egna ord. Ett mellanvillkor där varje uppgift återges med sitt ordagranna citat ur källan kan skilja de två åt, även om citaten innehåller mindre text än källavsnitten. Effekten av distributionen mäts för sig, genom att villkor 5 eller 6 levereras i sin helhet, via RAG och via ett MCP-verktyg med samma innehåll. Frågorna bör spegla sjuksköterskans samtal, med frågor utanför underlaget, nyligen ändrade regler, källkonflikter och individuella bedömningar. Svaren kan bedömas påstående för påstående mot källorna[@factscore] och källhänvisningarna för sig,[@alce] med sakkunniga som bedömer ett urval utan att veta vilket villkor svaret kommer från, i flera modeller och upprepade körningar. Ett fullständigt försöksprotokoll behöver tas fram separat.

**Organisatorisk nytta och kostnad.** De nyttor som räknades upp ovan kan undersökas i en pilot där ett paket förvaltas under en längre tid, helst jämfört med ett likartat område som förvaltas som dokument:

- tiden från en ändring i källan till att alla kanaler visar rätt uppgift
- hur ofta olika kanaler ger olika besked
- tiden för uppbyggnad, kontroll och sakkunnig granskning, per uppgift och per månad
- andelen uppgifter som en människa har granskat, och hur den utvecklas
- kostnaden för att byta modell eller plattform, prövad med samma paket i två miljöer
- om det i efterhand går att se vilken version och källa som låg bakom ett svar
- hur sakkunniga och förvaltare upplever arbetet.

Utan siffror på kostnaden går det inte att avgöra om nyttan är värd priset. Migrationsvägarna är ett bra testområde, eftersom reglerna ändras ofta och fel får verkliga konsekvenser.

## Öppna frågor

- **Vem ska äga ett gemensamt paket** när källorna tillhör en myndighet men behovet finns hos många?
- **Hur små ska uppgifterna vara** för att gå att kontrollera utan att tappa sitt sammanhang?
- **Kan mänsklig granskning skalas upp**, och vad ska ett svar säga om uppgifter som ingen människa har granskat?
- **Hur hittar och litar organisationer på varandras paket?** Det kan kräva register, signering och gemensamma kvalitetsregler.

## Tillbaka i Tasjkent

Ett bättre kunskapsunderlag skulle inte göra samtalet med sjuksköterskan överflödigt. Enligt Delmi är rådgivningen också ett förklaringsarbete och ett tillitsbyggande arbete. En företrädare för IOM i Tasjkent berättade att man ibland måste sätta sig ned och "steg för steg, bit för bit" förklara vad som kommer att hända och hur människor kan kontrollera det som sägs.[@delmi] Det arbetet kan inget kunskapspaket ta över. Vägen till legitimation blir inte heller kortare.

Det som skulle kunna ändras är grunden som rådgivaren står på. Uppgifterna om lönekrav, kunskapsprov och språkkrav skulle vara desamma som den sökande och arbetsgivaren läser, var och en med källa och datum. Svaret skulle visa vad en sakkunnig har granskat och vad bara en AI-agent har kontrollerat, och när en fråga kräver Socialstyrelsens bedömning skulle underlaget säga det.

Det är därför frågan handlar om infrastruktur snarare än om ett enskilt verktyg: samma uppgifter, gemensamt och löpande förvaltade, tillgängliga för alla som behöver dem, oavsett vilken modell eller tjänst som läser dem. Samma sak gäller upphandlaren, personalhandläggaren och alla andra som behöver veta vad som gäller nu. Kunskapen som människor och AI-system läser är värd att ta hand om, både för svarens skull och för organisationens. Hur stor nyttan blir i praktiken, och vad den kostar, är det som behöver undersökas.

Skillverket är ett oberoende och öppet experiment, inte ett officiellt initiativ från någon arbetsgivare eller offentlig organisation. Knowledge-kit och knowledge-package-template är öppna för granskning och vidareutveckling.
