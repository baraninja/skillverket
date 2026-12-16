# Arbetsanteckningar: Från dokument till AI-anpassad verksamhetskunskap

Artikel: `insights/articles/fran-dokument-till-ai-anpassad-verksamhetskunskap/` (utkast, etapp 1, december 2026).
Anteckningarna dokumenterar redaktionella och metodologiska beslut, kunskapsluckor och förslag till nästa etapp.

## Tes och avgränsning

**Tes.** Organisationer kan göra AI bättre på sin verksamhet utan att träna egna modeller, genom att investera i kvaliteten på den kunskap modellerna får läsa: avgränsade uppgifter med källhänvisning, kontrollstatus, datum och mänsklig granskning. Om det ger bättre svar än välskötta dokument är obesvarat och presenteras som en hypotes.

**Avgränsning.**

- Artikeln handlar om sakuppgifter (vad som gäller, enligt vilken källa, när). Arbetsmetoder behandlades i [artikel 3 i serien](../../insights/articles/verksamhetskompetens-som-digital-infrastruktur/sv.md), som den nya artikeln hänvisar till.
- Migrationsexemplet är ett fördjupat praktiskt exempel, inte en migrationspolitisk analys. Delmis rapport används bara för problembeskrivningen.
- Artikeln ingår inte i serien *Testa, förstå, tillämpa*, eftersom den inte bygger på Skillverkets tester. Den länkas som relaterad.

## Redaktionella beslut

1. **Typ: perspektiv.** Det finns inga egna tester av kunskapspaketens effekt, så artikeln kan inte vara en analys eller experimentrapport.
2. **Inte ett nytt koncept.** Föregångarna redovisas tidigt (kunskapsteknik, Wikidata, nanopublikationer, FAIR, docs-as-code, COPE, regler som kod). Det enda som kan vara nytt är kombinationen och distributionen till AI-miljöer, och det formuleras som en tolkning.
3. **Ingen motsättning mot RAG.** Paketet beskrivs som underlag för RAG, som helt sammanhang eller via MCP. GOV.UK Chat används som exempel på att förvaltat innehåll och RAG hör ihop.
4. **Delmi.** Rapporten citeras bara för problemet. En notera-ruta säger uttryckligen att Delmi inte har bedömt någon teknisk lösning, och artikeln återger rapportens huvudpoäng: att information inte kan kompensera för begränsade vägar och att behovet främst är en institutionell länk, inte fler informationsinsatser. Rapporten nämner inte AI eller chattbotar, och artikeln säger det.
5. **Legal Pathways som prövad idé.** Enligt författarens anvisning beskrivs prototypen som en idé som har prövats, inte som ett färdigt projekt. Repot är privat och länkas inte. Artikeln nämner bara lärdomar på en övergripande nivå och inga siffror ur prototypen.
6. **Det publika i fokus.** knowledge-kit och knowledge-package-template beskrivs utifrån det som går att se och använda på GitHub. Mognadsgraden redovisas i en notera-ruta.
7. **Terminologi.** "Kunskapspaket" används för konceptet, eftersom verktygen heter så. "Kunskapsunderlag" används i allmän betydelse. I artikel 3 ersattes "kunskapspaket" med "kunskapsunderlag" i en figur; det gällde skills, inte det här konceptet.
8. **Författarröst.** "Jag" används för författarens egna verktyg, prototyp och resonemang. Inget "vi".

## Vad som kontrollerades och hur

- **Verktygen** kontrollerades mot källkoden i knowledge-kit (motor 0.1.9) och knowledge-package-template (mall 0.4.2): format, MCP-serverns fyra verktyg, granskningswebben, `kp recheck`, leveransformerna, licenser och testsviten (146 tester, alla gick igenom vid kontrollen). Artikelns begränsningar (ordbaserad sökning, citatkontrollens räckvidd, okontrollerat granskarnamn, Copilot-leveransen ej provad i Copilot, ingen jämförande utvärdering) kommer från samma genomgång.
- **Delmi 2026:13** lästes i den svenska rapporten (sammanfattning, kapitel 1, 3, 4.1, 5, 6.2–6.3, 7.2–7.3, 8.2–8.3, 9–11 i sin helhet, övriga kapitel genom sökning) och båda policy briefs i sin helhet. Citaten är kontrollerade mot den utlästa texten (sidorna 37, 157, 170, 183, 198, 206 och policy briefens s. 3). Den engelska versionen användes för de engelska citaten.
- **Externa källor** har kontrollerats mot primärkällan där det gick (bibliografiska uppgifter, DOI och de påståenden artikeln bygger på). Källnoten anger när bara sammanfattningen lästes.
- **Oberoende granskning:** en separat granskning jämförde språkversionerna och kontrollerade påståendena om verktygen och Delmi. Den ledde bland annat till att ett citat återställdes till rapportens ordalydelse ("svåråtkomliga"), att ett citat om Bagdad tillskrevs Delmi i stället för rådgivningscentret, att undantaget om 75 procent för bristyrken lades till, att påståendet om att varje uppgift är kontrollerad mildrades, och att testförslaget fick ett villkor som skiljer strukturens effekt från urvalets.

## Kunskapsluckor

- **Ingen empirisk jämförelse** mellan kunskapspaket, dokument och inget stöd finns, varken i Skillverket, i verktygen eller i prototypen.
- **Få studier** jämför kuraterade och råa källor för AI-svar. Artikeln stöder sig på en studie (cancerinformation) och GOV.UK:s egna redovisningar.
- **Svensk offentlig sektor:** det har inte gått att hitta svensk vägledning om strukturerade kunskapsunderlag för AI. Status för den nationella AI-strategin efter regeringsskiftet och för förvaltningsgemensam digital infrastruktur när DIGG går upp i Digitaliseringsmyndigheten den 1 januari 2027 har inte kontrollerats och nämns därför inte.
- **Kostnader:** det finns ingen redovisning av vad det kostar att bygga och förvalta ett paket.

## Förslag till nästa etapp

1. **Författarens granskning** av tes, ton och exemplen från kommuner och regioner. Författaren bör särskilt bekräfta de fyra lärdomarna från prototypen och formuleringen att koden inte är publik.
2. **Ett litet jämförande test** enligt artikelns avsnitt *Vad som behöver prövas*, till exempel på exempelpaketet om allmänna helgdagar eller ett nytt paket inom upphandling, med fyra villkor och frågor utanför täckningen och kring datumgränser. Resultatet kan bli en egen experimentrapport.
3. **Redovisa förvaltningskostnaden** för ett verkligt paket: timmar för uppbyggnad, agentkontroll och mänsklig granskning.
4. **Fördjupa jämförelsen med regler som kod** (OpenFisca, Catala, Kanadas och New South Wales projekt) om artikeln ska riktas till utredare med juridisk inriktning. Nuvarande status för de projekten är inte kontrollerad.
5. **Ägarskap och delning:** ett avsnitt eller en egen artikel om vem som bör förvalta gemensamma paket och hur de kan delas (register, signering, licenser).
6. **Ett publikt exempel från kommunal verksamhet** i stället för, eller vid sidan av, migrationsexemplet.
7. **Kontrollera före publicering:** att GOV.UK-siffrorna fortfarande är de senast redovisade, och att länkarna i källregistret fungerar.

## Andra bearbetningen (december 2026)

Författaren bad om en andra redaktionell och metodologisk bearbetning i sju punkter. Så här hanterades de.

1. **Bredare tes.** Artikeln skiljer nu mellan två frågor: om kunskapspaket ger bättre svar och om de ger organisatorisk nytta (förvaltning, granskning, spårbarhet, portabilitet, samverkan, rådighet). Ett nytt avsnitt, *Två slags nytta*, beskriver de organisatoriska nyttorna som hypoteser, med de motskäl som finns: kostnaden för uppdelningen och att ett format som få använder ger begränsad portabilitet. Ingressen och avslutningen är omskrivna.
2. **Arkitektur i fyra lager.** Det nya avsnittet beskriver kunskaps-, förvaltnings-, distributions- och användningslagret. En ny figur (3) markerar vad som finns i verktygen och vad som bara är princip. Beskrivningen av knowledge-kit och mallen ligger nu där och ersätter det tidigare avsnittet *Från exempel till verktyg*. Figuren *Ett underlag, flera tjänster* togs bort, eftersom arkitekturfiguren täcker samma sak.
3. **Livscykel.** Exemplet är en ny medianlön, som ändrar lönekravets belopp för nya ansökningar men inte för inlämnade. Det kommer från migrationsområdet, men stegen beskrivs som knowledge-kit stöder dem, inte som Legal Pathways gjorde. **Kritisk bedömning:** prototypens underhållsflöde har knappt körts, och ingen del av kedjan har körts på en verklig regeländring. Ett "verkligt" exempel ur prototypen hade därför gett en missvisande bild. Artikeln säger uttryckligen att kedjan bara har prövats i tester. Implementerat enligt koden:
   - bevakningspunkter och `kp recheck queue` (steg 2)
   - agentjämförelse och import som bara flyttar datum när citaten finns i en samma dag hämtad textkopia; ändringar i sak blir förslag, eventuellt som utkast-PR (steg 3)
   - fingeravtryck och granskningswebb (steg 4)
   - utgåve-id (steg 5)
   - MCP-servern läser om exporten när filen ändras; paketerade leveranser måste byggas om (steg 6)
   
   Utanför verktygen: schemaläggning och publicering.
4. **Organisationsperspektiv.** Det nya avsnittet *Gemensamma och lokala paket* tar upp ansvarsfördelning, förvaltare och samverkan. Det säger att verktygen saknar regler för vilken uppgift som gäller när ett gemensamt och ett lokalt paket säger olika saker; `kp mcp-http` kan servera flera paket men rangordnar dem inte. Om informationsklassning: formatet har ingen klassning per uppgift, och åtkomsten styrs av lagringen (repo-behörighet, åtkomstnyckel för MCP via HTTP). Därför görs klassningen per paket. Kommunexemplen flyttades hit och kortades.
5. **Kategoriska formuleringar.** Följande ändrades:
   - "Metoder ändras sällan" blev "Metoder förändras också, men sakuppgifter … ändras ofta ett bestämt datum".
   - "Att ge AI tillgång till dokument är enkelt" blev "går i dag ganska snabbt … att få det att fungera väl är svårare".
   - Beräkningsbara regler gör inte svaret rätt; de gör att samma datumlogik tillämpas varje gång.
   - Ett oförvaltat paket "kan bli" sämre.
   - Finjusteringen begränsas till "två studier … i de uppställningar som prövades".
   - **Upphovsrätt:** det tidigare "fria" ersattes med en korrekt beskrivning. Sakuppgifter skyddas inte. 9 § upphovsrättslagen undantar författningar, myndighetsbeslut och yttranden av svenska myndigheter. Annat material skyddas men får citeras enligt 22 §. Därför skrivs uppgifterna med egna ord, citaten hålls korta och fullständiga textkopior sprids inte.
6. **Testförslaget** har sex villkor. Varje villkor ändrar en sak i taget: urval, struktur, metadata och instruktioner. Distributionsmekanismen jämförs separat med samma innehåll. Frågorna delas in i fem typer, bedömningen sker blint av sakkunniga, och flera modeller och körningar ingår. Ett nytt delavsnitt föreslår hur organisatorisk nytta och kostnad kan mätas i en pilot: ledtid, inkonsekvens mellan kanaler, tidsåtgång, andel granskat, bytesinsats, spårbarhet och upplevelse.
7. **Redaktionellt.** Artikeln har ungefär samma längd (cirka 4 000 ord på svenska), trots tre nya avsnitt. Delmi-avsnittet, föregångarna, RAG-avsnittet, verktygsbeskrivningen och riskavsnittet kortades. Upprepningar togs bort, bland annat samma reservation i flera rutor. Mognadsgraden redovisas på ett ställe, i en notera-ruta. Den saknade empirin redovisas i ingressen och i testavsnittet.

**Förslag som inte genomfördes fullt ut:** artikeln blev ingen teknisk rapport. Detaljer som fingeravtryckets innehåll, leveransernas kontroller och prototypens siffror lämnades utanför. Bedömningen var att de inte bär argumentet. De går att läsa i verktygens dokumentation.

**Nya kunskapsluckor:**
- **Livscykeln:** den har inte körts på en verklig ändring.
- **Gemensamma och lokala paket:** det finns ingen mekanism för företräde mellan dem.
- **Klassning:** det finns ingen klassning per uppgift.
- **Organisatoriska nyttor:** de är helt oprövade.

## Tredje bearbetningen: dramaturgi (december 2026)

Författaren bad om en mer berättande inledning och dramaturgi. Artikeln skulle börja i Tasjkent, och exemplet skulle bli en röd tråd.

**Finns en verklig situation i Delmi 2026:13?** Ja, delvis. Kapitlet om Uzbekistan beskriver rådgivningen vid Migrant Resource Centre i Tasjkent (sv s. 126 och 133–135, en s. 128 och 135–137). Rapporten tar upp:
- att verksamheten bara har tre personer
- att ett samtal tar nästan en timme
- att frågor om Sverige följs av frågor om Ryssland tjugo minuter senare
- att kontakten sker via Telegram och Instagram, på enkel uzbekiska
- att många falska jobberbjudanden granskas
- att IOM förklarar "steg för steg, bit för bit"

Rapporten beskriver däremot ingen sjuksköterska och inget enskilt ärende. Inledningen bygger därför på Delmis verkliga beskrivning av rådgivningen. Sjuksköterskan anges uttryckligen som påhittad: "Personen är påhittad, men frågorna är de som de svenska reglerna ger upphov till." Ingen person har fått ett namn. Sjuksköterskan omtalas utan pronomen.

**Nya sakuppgifter och källor.** Kontrollerade mot myndigheternas sidor 15 december 2026:
- **`sos-ssk`, Socialstyrelsen:** fem steg, svenska från steg 2 (till exempel C1), kunskapsprov hos Göteborgs universitet, vanligtvis 2–4 år, kompletterande utbildning som alternativ.
- **`mv-anstalld`, Migrationsverket:** 90 procent av medianlönen; 75 procent för läkare, tandläkare och sjuksköterskor med utländsk examen som håller på att bli legitimerade; det är medianlönen vid ansökan som gäller; ny medianlön från 16 juni 2026.

**Den röda tråden:**
- **Inledning:** rådgivarens uppgift.
- **När AI läser dokumenten:** webbsök som blandar versioner, plus Delmis iakttagelse om falska jobberbjudanden.
- **Ett underlag, flera användare:** rådgivare, sökande och arbetsgivare. Figur 3:s användningslager visar nu dessa tre som exempel.
- **När reglerna ändras:** gammalt och nytt belopp beroende på ansökningsdag.
- **Det som underlaget inte kan svara på** (nytt avsnitt): frågor utanför underlaget (Ryssland, Korea, Japan), individuell bedömning (Socialstyrelsens granskning) och ogranskade uppgifter. Riskavsnittet har flyttats in här.
- **Testförslaget:** frågekategorierna kopplas till samtalet.
- **Tillbaka i Tasjkent** (ny avslutning): samtalet tar fortfarande en timme. Det som kan ändras är grunden.

Exemplet används inte i avsnitten om föregångare, RAG eller nyttor. Avsnittet om gemensamma och lokala paket knyter tillbaka till kommuner och regioner, så att den generella relevansen behålls.

**Övrigt:**
- Ny titel: *Vad gäller nu? Från dokument till AI-anpassad verksamhetskunskap*. Slug och id är oförändrade.
- Ny ingress.
- Delmi-avsnittet är flyttat fram och komprimerat. Erbil-punkten är borttagen.
- Den engelska versionen är bearbetad för engelsk läsare. Delmi-citaten följer den officiella engelska utgåvan.

**Kostnad:** texten blev längre, cirka 4 700 ord på svenska mot tidigare 4 000. Om den behöver kortas kan avsnittet *Ett komplement till RAG* och listan över föregångare kortas utan att dramaturgin påverkas.

## Slutbearbetning (december 2026)

**Riktade ändringar:**
- **Ingress:** kortad från cirka 70 till 45 ord.
- **Kunskapsteknik:** tolkningsrutan förklarar nu varför de gamla idéerna blir intressanta med språkmodeller. De kan stödja både uppbyggnad och förvaltning (föreslå uppgifter, leta upp citat, bevaka ändringar) och användning (samtal på rådgivarens eller den sökandes språk). Rutan säger också att sakkunnig granskning behövs fortfarande.
- **Infrastruktur:**
  - Ett nytt stycke efter Delmi-avsnittet kopplar rådgivarens behov till frågan om ett gemensamt, kontrollerat underlag. Det säger uttryckligen att Delmis länk är institutionell, inte teknisk.
  - Inledningens sista stycke och avslutningen knyter an till samma tanke.
- **Samtalets längd:** antagandet att samtalet skulle ta en timme även med bättre underlag är ersatt. Nu står att ett bättre underlag "knappast" gör samtalet mycket kortare, med Delmis förklaring att samtalen är interaktiva.
- **GraphRAG:** jämförelsen är preciserad. Påståendena granskas inte ett och ett mot källorna i standardutförandet. Målen skiljer sig: överblick över stora textmängder mot enskilda uppgifter. Ett paket är "i regel" dyrare.
- **Arkitekturlagren:** de beskrivs nu som en avsikt ("ska kunna bytas"). Texten tar upp att en vägledning på uzbekiska kräver översättning som granskas, och att hållbarheten behöver prövas. Påståendet om flerkanalspublicering är struket som upprepning.
- **Försöksdesignen:**
  - Intilliggande villkor ska skilja i en sak. Därför ges villkor 3–6 i sin helhet, vilket kräver ett litet paket.
  - Villkor 2 och 3 skiljer i både urval och leverans, så urvalet bör också prövas via RAG.
  - Steget från 3 till 4 ändrar både uppdelning och ordalydelse.
  - Distributionen mäts för sig.

**Faktagranskning:**
- **Migrationsverket:** 90 och 75 procent, medianlönen vid ansökan, ny medianlön 16 juni 2026. Kontrollerat.
- **Socialstyrelsen:** fem steg, svenska från steg 2, C1, 2–4 år, kompletterande utbildning. Kontrollerat. I den engelska versionen är "health-care legislation" ändrat till "Swedish legislation".
- **Delmi:**
  - Citaten om Tasjkent är kontrollerade mot den svenska och den engelska utgåvan.
  - "mer än korrekt" heter "more than accurate" i den engelska utgåvan och är rättat.
  - Rapporten publicerades den 1 december 2026.
- **Barnett:** metadata-lärdomen bygger på ett av tre fall och gällde filnamn och styckenummer. Den är omformulerad i stället för att stå som en allmän slutsats.
- **Verktygen:** kontrollerade mot koden.
  - Sökningen har en lätt svensk ordstamning.
  - `kp mcp-http` serverar ett eller flera paket.
  - `get_package_info` redovisar täckningen.
  - Den återkommande kontrollen beskrivs nu som "stöd för", eftersom schemaläggningen sker utanför verktygen.
- **"Det mest belysande exemplet":** ändrat till "Ett belysande exempel".

**Längd:** de nya resonemangen vägdes delvis upp med strykningar:
- kommunexemplen i löptext
- en mening om var AI-tjänsten körs
- en dubblering i avsnittet om ett underlag för flera användare
- kortare formuleringar i RAG- och förvaltningsavsnitten

Nettot är cirka 90 ord mer på svenska och 100 på engelska, ungefär två procent.

## Sista formuleringskontroll och publiceringskontroll (december 2026)

**Formuleringar.** Författarens fem förslag är genomförda, med små anpassningar till omgivande text:
1. **GraphRAG:** ett kunskapspaket är "normalt mer avgränsat och kan kräva mer arbete per uppgift". Det tidigare "dyrare att bygga" är struket. Samma påstående fanns i figur 2 och är ändrat där till "kräver mer arbete".
2. **Avslutningen:** ett bättre underlag gör inte samtalet överflödigt; rådgivningen är också förklarings- och tillitsarbete. IOM-citatet är kvar. Antagandet om samtalets längd är borta.
3. **Nyttorna:** "Ingen av de två nyttorna har ännu utvärderats systematiskt för det arbetssätt som beskrivs här."
4. **Inledningen:** det räcker inte att assistenten är bra på att söka, sammanfatta och översätta. Den behöver också ett aktuellt och tillförlitligt underlag. Det tidigare påståendet om vad modellen "vet" är borttaget.
5. **Infrastruktur:** "samma uppgifter, gemensamt och löpande förvaltade, tillgängliga för alla som behöver dem".

**Fyra kategorier.** Texten är genomläst för att skilja implementerad funktion, prototyperfarenhet, potentiell nytta och belagda resultat. Det ledde till tre ändringar:
- "Kontrollen kan i stor utsträckning automatiseras" blev "delvis", eftersom omfattningen inte är prövad.
- En tvetydig mening om status och myndighetens ansvar är förtydligad.
- Meningen om 75-procentsuppgiften i ett paket är omformulerad för läsbarhetens skull.

**Kontroller:**
- **Länkar:** alla 15 externa länkar och 12 DOI:er svarar med 200.
- **Versioner:** knowledge-kit har v0.1.9 och knowledge-package-template v0.4.2 på GitHub. Båda repona är publika med licenserna Apache-2.0 respektive CC0-1.0, och artikeln och källregistret stämmer med det.
- **Författarröst:** inget "vi" eller "we" utanför citat. "Jag" används bara för eget resonemang och egna verktyg.
- **Figurer:** granskade i ljust och mörkt läge och i 390 px bredd. Figur 1 har fått rätt versaler i lagens namn.
- **Automatiska kontroller:** validate ger 0 fel, pytest 304 passerade. Publish-check visar inga fynd i artikeln. Dess blockerare gäller paketlänkar som saknas när bara webbplatsen byggs.

**Kvarstående, inte blockerande:**
- Texten i figurerna är liten i mobil, som i övriga insiktsartiklar.
- Figur 2 nämnde OpenFisca utan källa. Åtgärdat 2026-12-16: OpenFisca Documentation (openfisca.org/doc) finns i källregistret och citeras i brödtexten bredvid Catala.
- Artikeln är cirka 4 800 ord (24 minuters läsning).
- Före publicering behöver `status` sättas till `published` och `published` till publiceringsdagen.

## Avgränsad slutbearbetning 2026-12-16

**Tes.** Inledningen säger nu uttryckligen att verksamhetskunskap bör kunna förvaltas som en självständig organisatorisk resurs, oberoende av AI-modell, leverantör och användningsområde: modeller byts ut, medan kunskap, källor och granskningsarbete kan leva vidare. Ingressen nämner samma sak kort. Avsnittet om lagren hänvisar tillbaka till tesen i stället för att formulera en ny princip.

**Koppling till förra artikeln.** Ett nytt stycke i avsnittet "Ett problem som många delar" säger att Agent Skills beskriver hur arbetet ska utföras och att kunskapspaket ger de sakuppgifter arbetet bygger på. De två kompletterar varandra, med rådgivaren som exempel.

**Förkortning.** Brödtexten är cirka 10 procent kortare på svenska (från 4 738 till 4 247 ord, utan frontmatter) och cirka 9 procent på engelska (från 5 245 till 4 786 ord). Strukna eller förenklade delar:
- **Inledningen:** detaljer om legitimationsvägen (teoretisk och praktisk del av provet, nivå C1, kompletterande utbildning) och frågan om en kortare väg.
- **Delmi:** en upprepad mening om generell orientering, ur policy briefen. Policy briefen citeras fortfarande.
- **Barnett:** detaljen om metadata.
- **Lagren:** listan över de fyra lagren är skriven som löptext.
- **Nyttorna:** portabilitet och rådighet är sammanslagna.
- **Övrigt:** förkortade livscykelsteg, upphovsrättsstycket, utvärderingslistan och delar av avslutningen.

Reservationerna om Delmi, sakkunnig granskning, informationsklassning och förvaltningskostnader är kvar.

**Figur 1** visar nu uppgiften om att 75 procent av medianlönen räcker för sjuksköterskor med utländsk examen under legitimation. Uppgiften kontrollerades 2026-12-16 mot Migrationsverkets sida (källan mv-anstalld). Där står att den som omfattas av undantagen "måste lönen vara minst 75 procent av medianlönen i Sverige vid tidpunkten för ansökan", och att undantaget gäller "Läkare, tandläkare och sjuksköterskor med utländsk examen som håller på att bli legitimerade i Sverige" (under "Vissa vårdyrken"). Bildtexten säger att exemplet är konstruerat för artikeln. Det finns inte som fil i något publicerat paket.

**Försöksdesign.** Strukturen beskrivs nu som uppdelning och formulering. Ett mellanvillkor föreslås där varje uppgift ges med sitt ordagranna citat ur källan, så att uppdelning kan skiljas från ändrad ordalydelse. Förbehållet är att citaten innehåller mindre text än källavsnitten. Texten säger också att ett fullständigt försöksprotokoll behöver tas fram separat.

**Metadata.** AI-redovisningen beskriver nu bearbetningen i flera omgångar och kontrollen av figur 1. Ändringsloggen har fått en ny post, och läsdatumet för mv-anstalld är uppdaterat till 2026-12-16.

**Kontroller:**
- validate ger 0 fel och pytest 304 passerade.
- Samma 28 källhänvisningar och 12 rubriker finns i båda språken.
- Figur 1 är granskad i ljust och mörkt läge och i mobilbredd.
- Inget "vi" eller "we" förekommer utanför citat.

**Kvarstår:**
- Texten i figurerna är liten i mobil.
- Status är fortfarande `draft`.

## Språklig slutbearbetning 2026-12-16

**Författarens förslag.** Alla fem är genomförda och anpassade till sammanhanget:
- "En stor del av en organisations dokumenterade kunskap finns i texter …"
- "Ett vanligt sätt"
- "något som en MCP-server kan göra möjligt"
- "En regeländring kan föras in på ett ställe och sedan nå alla kanaler som är anslutna till paketet"
- "Svarskvaliteten med och utan ett paket har ännu inte utvärderats systematiskt."

**Genomgång av svepande påståenden och möjligheter som framställdes som fakta:**
- **Nyttorna** granskning, spårbarhet och ändringar på ett ställe beskrivs nu som möjligheter ("kan", "blir möjligt").
- **"De flesta frågor"** är ändrat till "många frågor".
- **GOV.UK-slutsatsen** gäller nu just det fallet ("Där var …") och är inte längre en generell slutsats.
- **Barnetts slutsats** tillskrivs författarna.
- **Prototyperfarenheterna** står i preteritum.
- **Upphovsrätten:** fullständiga kopior av skyddat material "bör bara användas för kontroll", i stället för att texten säger att de får användas.

**Källkontroll, granskning och myndighetsbesked.** Meningen lyder nu "Varken kontroll mot källan eller sakkunnig granskning innebär att myndigheten står bakom uppgiften."

**Migrationsexemplet**, kontrollerat 2026-12-16 mot Migrationsverkets sida:
- **Flera villkor.** Lönekravet beskrivs nu som ett av flera villkor för arbetstillstånd, tillsammans med till exempel anställningsavtal och anställningsvillkor i nivå med kollektivavtal. Därmed kan undantaget inte läsas som en generell rätt till arbetstillstånd.
- **Vem som publicerar medianlönen.** Det är SCB, inte Migrationsverket. Migrationsverket uppdaterar beloppet på sin webbplats.
- **Figur 1** säger nu "lönekravet är 75 % av medianlönen" och lägger till "i Sverige", i överensstämmelse med källan och brödtexten.

**Bevarat.** De tre formuleringar som författaren ville behålla står kvar, och artikeln börjar och slutar fortfarande i Tasjkent.

**Engelska.** Den engelska versionen är genomläst för sig och har fått idiomatiska justeringar:
- "To an AI model"
- "without it being obvious"
- "a self-hosted server"
- "counselling is also about explaining and building trust"

Stavningen är brittisk. "Percent" behålls för att stämma med webbplatsens övriga engelska artiklar. "Unlicensed actors" är struket, så att den engelska versionen stämmer med den svenska. Begreppen översätts så här:
- verksamhetskunskap: organisational knowledge
- förvaltning: maintenance
- sakkunnig granskning: expert review
- rådighet: control

**Kontroller:**
- knowledge-kit v0.1.9 och knowledge-package-template v0.4.2 är fortfarande de senaste versionerna.
- validate ger 0 fel och pytest 304 passerade.
- Figur 1 är granskad i ljust och mörkt läge.
- Längden är 4 279 ord på svenska och 4 812 på engelska (brödtext).
