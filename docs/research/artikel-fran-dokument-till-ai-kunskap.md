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
