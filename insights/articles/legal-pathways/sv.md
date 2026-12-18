---
title: Ett kunskapsunderlag – många möjligheter
slug: legal-pathways
summary: Legal Pathways började som ett experiment med källbelagd AI-vägledning om arbetstillstånd. På en vecka blev det ett underlag som en guide, en granskningsapp, en MCP-server och en AI-chatt läser från – och förlagan till knowledge-kit. Fallstudien visar vad som byggdes, varför prototypen inte görs publikt tillgänglig och vad som skulle krävas innan en liknande tjänst kan användas i praktiken.
---

En lastbilschaufför från Uzbekistan har fått ett erbjudande från ett svenskt åkeri: 33 000 kronor i månaden. Vad gäller? Frågan är en av testfrågorna i Legal Pathways, och den ser enkel ut. Svaret kräver ändå uppgifter från flera håll: Migrationsverkets lönekrav och vilket datum som avgör beloppet, regeringens förteckning över yrken som är undantagna från kravet, regeringens lista över länder vars medborgare behöver visum och vilken svensk beskickning som tar emot den som bor i Uzbekistan. Körkortet hör till en annan myndighet.

När en AI-agent fick frågan i ett blindtest den 3 december 2026 räknade den rätt på lönen men skrev att underlaget inte sade om lastbilsförare fanns bland undantagen. Det stämde. Listan saknades i underlaget. Samma dag lades alla 27 yrkesgrupper i förordningen in, med yrkeskoder och en anteckning om att lastbilsförare inte är en av dem. När underlaget har uppdaterats och tjänsterna byggts om finns samma uppgift i granskningsappen, i guiden och i MCP-servern.

Det är den här fallstudiens poäng i liten skala. Ett underlag som flera tjänster läser från blir bättre på ett ställe, och förbättringen syns överallt. Artikeln [Vad gäller nu?](insikt:fran-dokument-till-ai-anpassad-verksamhetskunskap) beskriver idén i allmänna termer, med en tänkt rådgivare i Tasjkent som utgångspunkt.[@delmi] Här handlar det om projektet som artikeln bara nämnde i förbigående: hur det växte fram, hur tjänsterna ser ut och varför en fungerande prototyp ändå inte är en färdig tjänst.

{{bild:flode}}
Guiden från fråga till plan i en mobil. Lönen fylls i, planen jämför den med lönekravet och visar undantagen, och stegen står i den ordning de behöver tas, med vem som gör vad. Situationen är påhittad. Lokal körning, skärmbild 18 december 2026 (dataversion 2a0d45580205).

## Från fyra frågor till ett experiment

Projektet började den 1 december 2026 med en avgränsad uppgift: källbelagd vägledning om ett första arbetstillstånd för en person från ett land utanför EU/EES som redan har ett jobberbjudande. Utvecklingsplanen formulerade fyra frågor som en sökande eller en arbetsgivare skulle kunna ställa: vilka vägar finns, vilken passar mig, vad gör jag och vad gör arbetsgivaren, och hur skiljer sig länderna åt.

Den första versionen var en skill för Claude Code och ett litet kommandoradsverktyg, med en tillståndsväg per land i Sverige, Finland och Norge. Redan samma dag fick varje uppgift två fält som blev avgörande för resten av projektet: vem som har kontrollerat uppgiften, en AI-agent eller en människa, och hur.

{{figur:lp-tidslinje}}
Figur 1. Projektets första vecka, sammanfattad ur commit-historiken.

Den andra dagen fattades ett beslut som styrde arbetet: det svenska kunskapsunderlaget skulle utvecklas först, bland annat eftersom svenska uppgifter kan granskas av en människa på svenska. Under veckan kom fler tillståndsvägar, legitimationsvägar för reglerade yrken, en webbapp, en granskningsfunktion, en MCP-server och en webbvägledning. Efter den sjätte dagen fanns 46 vägar i fyra länder i underlaget, varav 21 svenska i webbvyerna.

## Kunskapen skild från instruktionerna

En skill brukar vara en instruktionsfil som en AI-assistent läser. I Legal Pathways är instruktionerna kortare än underlaget. Instruktionsfilen beskriver arbetsgången och reglerna för assistenten, till exempel att aldrig hitta på belopp och aldrig påstå att en uppgift är kontrollerad ett visst datum om den inte har kontrollerats då. Själva kunskapen ligger i egna filer, en per tillståndsväg och en per land, med strukturerade uppgifter överst och en klarspråkstext under.

Så här såg lönekravet ut i underlaget den 18 december 2026 (dataversion 2a0d45580205), förkortat:

```
- id: se-c-salary
  kind: requirement
  value: { amount: 34470, currency: SEK, period: month }
  governed_by: application_date
  rule_ref: se-r-salary-requirement
  status: verified
  sources: [se-mv-salary, se-mv-employees, se-mv-employer-wp, se-utl-2005-716]
  verified_on: "2026-12-03"
  verified_by: agent_and_human
  verification_method: authority_page
  review_by: "2027-06-15"
  volatile: true
```

Varje fält svarar på en fråga som annars hade fått gissas: vilket datum som avgör beloppet, var uppgiften står, när och hur den kontrollerades, vem som gjorde det och när den behöver kontrolleras igen. Texten finns på svenska och engelska i samma post. Det gör det lättare att upptäcka och hantera skillnader mellan språkversionerna. Källan är Migrationsverkets sida om lönekrav.[@mv-lonekrav] Beloppet är det som gällde när utdraget togs; det ändras när lönekravet ändras.

Uppdelningen gör att samma filer kan läsas av mer än en AI-assistent. Skillen läser dem direkt. Kommandoradsverktyget läser samma filer utan nätverk och utan språkmodell. Webbappen, guiden och MCP-servern byggs ur dem.

{{figur:lp-ett-underlag}}
Figur 2. Instruktionerna används bara av skillen. Underlaget kontrolleras vid varje bygge och används av fem tjänster. Chatten i guiden läser samma underlag via MCP-servern; den är en prototyp som har körts med en språkmodell i en testmiljö men inte är publicerad.

## En uppgift genom kedjan

Lönekravet visar hur det hänger ihop. En AI-agent läste Migrationsverkets sida den 3 december och förde in beloppet med källor och datum. Två dagar senare markerade en människa uppgiften som riktig i granskningsappen. Därefter används samma post av alla tjänster: guiden jämför en lön med kravet, MCP-servern räknar ut beloppet för ett visst ansökningsdatum, och chatten hämtar beloppet ur ett uppslag och länken ur källan.

{{figur:lp-sparbarhet}}
Figur 3. Lönekravet från Migrationsverkets sida till tjänsterna. Uppgifterna gäller dataversion 2a0d45580205 den 18 december 2026.

Det som binder ihop kedjan är en enda statusregel. En uppgift räknas som bekräftad bara om den är kontrollerad och dess granskningsdatum inte har passerat. Regeln räknas likadant i guiden, granskningsappen, MCP-servern och chatten, men tjänsterna gör olika saker med resultatet, och det är avsiktligt. Granskningsappen ska synliggöra: den visar alla uppgifter, också de inaktuella, och markerar dem så att de kan kontrolleras. Guiden och chatten ger besked och ska därför undvika obekräftade besked. MCP-servern lämnar uppgiften med sin status, och det är den som använder svaret som avgör.

{{bild:granskningsdatum}}
Samma avsnitt i planen två gånger. Till vänster den 18 december 2026. Till höger med datumet satt till 1 juli 2027, efter lönekravets granskningsdatum: guiden visar inget belopp och hänvisar till Migrationsverket. Datumet är simulerat i en lokal körning; underlaget är detsamma. Skärmbild 18 december 2026.

## Källor, datum och konflikter

Tre slags metadata visade sig bära mer av arbetet än väntat.

**Källregistret.** Varje källa har en post med utgivare, titel, adress, när den lästes, om agenten faktiskt kunde läsa den och när den ska läsas igen. Den svenska delen har 437 källor. Varje källa registreras en gång, med kopplingar till de uppgifter den stöder. En regel i underlaget säger att en AI-agent inte kan verifiera mot en källa den inte har kunnat läsa.

**Datum.** Belopp ändras, och det är inte alltid samma datum som avgör om en regel gäller och vilket belopp den har. För lönekravet avgör beslutsdagen om kravet gäller och ansökningsdagen beloppet. Lönetröskeln för EU-blåkort har tre perioder i underlaget med var sin föreskrift. Sådana regler är beräkningsbara, och samma uträkning används i appen, i guiden och i MCP-servern. Ett passerat granskningsdatum betyder att uppgiften ska kontrolleras mot källan, inte att regeln har upphört.

**Källkonflikter.** När två officiella källor säger olika saker registreras det som en konflikt, med vad varje källa säger, vilken källa som följs och varför. En uppgift kan inte märkas som kontrollerad så länge en konflikt kring den är olöst. Den svenska delen har 46 sådana konflikter. Ett exempel gäller EU-blåkortet: Migrationsverkets sidor för arbetsgivare angav fel år för när en ny lönetröskel började gälla, och föreskriften följs.

{{bild:konflikt}}
En källkonflikt i källregistret. Märkningen säger öppet att avvägningen är gjord av en AI-agent och inte granskad av en människa. Skärmbild 18 december 2026.

Uzbekistan finns med här också. För den som bor i Uzbekistan anger Migrationsverkets väljare ambassaden i Amman, medan swedenabroad.se säger att generalkonsulatet i Istanbul handlägger ansökningar.[@swedenabroad-uz] Underlaget följer Migrationsverket, som handlägger ansökan, men visar båda uppgifterna.

{{bild:visum}}
Visumrutan i granskningsappen med Uzbekistan valt. Skillnaden mellan källorna visas i stället för att jämnas ut. Skärmbild 18 december 2026.

## Människan i kedjan

Kontrollen mot källorna gjordes av AI-agenter. Granskningen av vad agenterna kommit fram till kan bara en människa göra, och här finns projektets största begränsning.

Granskningsappen visar varje uppgift med text, belopp, agentens anmärkning, källor och kontrolldatum. Granskaren väljer Stämmer, Fel eller Oklart. Markeringarna sparas med ett fingeravtryck av uppgiften och förs in i underlaget med ett kommando som först visar vad som skulle ändras. Bara uppgifter som är markerade som riktiga och som inte har ändrats sedan dess får statusen kontrollerad av AI-agent och människa. Fel och oklart listas för rättning.

{{bild:granska}}
Ett kort i granskningsläget. Agentens anmärkning visar hur uppgiften har tolkats, så att granskaren kan bedöma tolkningen och inte bara texten. Skärmbild 18 december 2026.

Den 5 december granskades 36 uppgifter på det sättet: alla ansökningsavgifter i de svenska tillståndsvägarna och lönekraven för arbetstillstånd, EU-blåkort och förlängning. Av drygt 2 000 kontrollerade uppgifter i fyra länder är det alla som en människa har granskat.

{{figur:lp-granskning}}
Figur 4. Kontrollerade uppgifter per land, och hur många av dem som också har granskats av en människa. Siffrorna gäller hela underlaget, också tillståndsvägar som inte visas i webbvyerna.

{{bild:oversikt}}
Granskningsappens översikt. Märkningen 36 av 751 uppgifter granskade av människa står på första sidan, inte i en fotnot. 751 är alla uppgifter i webbvyerna, också de som inte är kontrollerade. Skärmbild 18 december 2026; belopp och antal ändras när underlaget uppdateras.

Projektet prövade också att låta AI-agenter granska varandra. Två oberoende agentgranskningar den 5 och 6 december gav sammanlagt 529 anmärkningar, från rena fel till överdrifter och inkonsekvenser, och alla åtgärdades enligt projektets dokumentation. Agentgranskningarna ersätter inte mänsklig granskning. Projektet samlade också 41 frågor och tips till myndigheterna, där källor säger olika eller en sida verkar fel. Ingen av dem har skickats.

## Guiden och chatten

Samma underlag läses av fem tjänster: skillen i Claude Code, kommandoradsverktyget, granskningsappen, MCP-servern och webbvägledningen. Vägledningen har en ingång för den som vill arbeta i Sverige och en för den som vill rekrytera, på svenska och engelska. Guidens egna texter är skrivna för hand, men alla regler, belopp, datum och länkar hämtas ur underlaget. Bygget stoppar en guidetext som innehåller en siffra.

{{bild:guide-sv}}
Guidens startsida med de två ingångarna. Lokal körning, skärmbild 18 december 2026.

{{bild:guide-en}}
Samma guide på engelska i en mobil. Skärmbild 18 december 2026.

Till guiden byggdes också en chatt för följdfrågor. Den har inget eget underlag. En språkmodell slår upp uppgifterna via MCP-servern, med sex av de sju skrivskyddade verktyg som andra AI-assistenter kan använda, till exempel för att hämta en tillståndsväg, räkna ut en datumstyrd regel eller kontrollera visumkrav.[@mcp] Det är också det tydligaste sättet att visa vad en MCP-server är till för: verktygsanropen syns inte för den som frågar, men beloppen i svaret ska komma ur dem.

{{figur:lp-mcp}}
Figur 5. Chattens väg från fråga till svar. Modellen formulerar svaret, men beloppen ska komma ur MCP-serverns uppslag, och servern kontrollerar svaret innan det visas.

Innan ett svar visas gör servern en mekanisk kontroll. Varje siffra i svaret måste finnas i uppslagen eller i frågan, varje uppgift som svaret hänvisar till måste ha slagits upp, och länkarna tas från uppgifternas källor, inte från modellens text. Hänvisar svaret till en uppgift som inte är bekräftad blir svaret i stället att uppgiften behöver klarläggas hos myndigheten. Kontrollen fångar påhittade belopp och datum. Den kan däremot inte avgöra om modellen har förstått frågan, valt rätt regel eller dragit rätt slutsats. Ett svar kan ha rätt belopp och ändå vara fel.

{{bild:chatt}}
Chatten som sidopanel bredvid planen, med en påhittad fråga. Uppslagen via MCP, kontrollen och länkarna är verkliga. Formuleringen kommer från en testtjänst som står i stället för språkmodellen, så ingen fråga skickades till en AI-leverantör. Lokal körning, skärmbild 18 december 2026.

## Från fungerande prototyp till tillförlitlig tjänst

I december 2026 förbereddes en öppen demonstration: en egen adress, en ingång som förklarade vad tjänsterna är, en informationsrad i alla vyer och chatten med ett kostnadstak per dygn och en gräns per besökare. De centrala funktionerna hade testats och fungerade i testmiljön, där chatten hade svarat med en riktig språkmodell. Det var arbetet med att göra det publikt som ställde frågorna som prototypen inte kunde svara på.

**Personuppgifter.** En chatt om arbetstillstånd lockar fram verkliga situationer: medborgarskap, lön, familj, ibland ett personnummer. Prototypen bad om påhittade uppgifter och stoppade uppenbara personuppgifter, men ett filter kan inte hitta allt. Frågorna skulle kunna behandlas utanför EU, vilket behöver beaktas i en dataskyddsbedömning. Någon sådan var inte gjord.

**Granskning.** Av de 751 uppgifterna i webbvyerna var 744 kontrollerade av AI-agenter, och 36 av dem var också granskade av en människa. Det räcker för ett experiment, men inte för besked som någon kan komma att agera på.

**Kvalitetssäkring.** Kontrollen i chatten minskar risken för påhittade siffror, men kan inte säkerställa att rätt regel eller belopp används. Ingen hade systematiskt utvärderat om svaren var riktiga för de situationer som beskrevs.

**Ansvar.** Ett underlag som flera tjänster litar på behöver någon som följer regeländringar och svarar för innehållet. Någon långsiktig förvaltningsorganisation har inte etablerats inom projektet.

**Leverantörens villkor.** Anthropics användarpolicy, i den version som gäller från 8 december 2026, räknar juridisk rådgivning till en enskild om hens rättigheter och skyldigheter, och att avgöra någons status i migrations-, asyl- eller medborgarskapsfrågor, till högriskområden.[@aup] När en AI-tjänst ger en rekommendation till eller om en enskild person inom sådana områden ska en kvalificerad person granska rekommendationen på ett meningsfullt sätt innan den förmedlas till den berörda personen, med mandat att ändra den, och det ska framgå att AI har använts. Policyn undantar uttryckligen allmän information och utbildningsinnehåll, som att förklara vad en lag säger utan att tillämpa den på den enskildes omständigheter, liksom att tillämpa en fast regel där modellen inte gör någon bedömning av individen. Information om migration är alltså inte förbjuden. Men gränsen går genom just den fråga chatten var byggd för. Guiden jämför en lön med en fast regel. En chatt som tar emot en persons yrke, land och lön och svarar vad som gäller för just den personen kommer nära en individuell rekommendation, och där räcker inte en mekanisk kontroll.

Slutsatsen blev att inte göra prototypen publikt tillgänglig. Den finns inte på någon publik adress utan körs lokalt som en privat test- och utvecklingsmiljö, med allt som har byggts kvar, och den här fallstudien visar tjänsterna med skärmbilder i stället. Det var inte ett tekniskt problem som stoppade demonstrationen. Det var frågan om vem som tar ansvar för svaren.

## Vad som skulle krävas före verklig användning

Innan en tjänst som den här kan användas av sökande, arbetsgivare eller rådgivare behövs mer än teknik:

- **Systematisk expertgranskning** av underlaget, av personer som kan reglerna, och inte bara av de uppgifter som är lättast att kontrollera.
- **Utvärdering av AI-svaren och de juridiska tolkningarna**, med realistiska typfall och tydliga kriterier för vad ett riktigt svar är.
- **Kvalificerad mänsklig tillsyn** där svaren rör en enskild persons situation och regelverket eller leverantörens villkor kräver det.
- **Tydligt ägarskap och rutiner för regeländringar**, så att någon märker när en myndighet ändrar ett belopp eller en sida.
- **En dataskyddsbedömning och en genomgång av leverantörernas villkor**, inklusive var frågorna behandlas och hur länge de sparas.
- **Användartester** med de grupper tjänsten är tänkt för.

Granskningen av underlaget är nödvändig men inte tillräcklig. Ett helt granskat underlag garanterar inte att en språkmodell väljer rätt uppgift, förstår frågan eller drar rätt slutsats. Därför behövs både granskningen och utvärderingen av svaren.

## Från experiment till verktyg

Legal Pathways kom först. Arbetssättet – en uppgift per post, källregister, granskningsdatum, källkonflikter, mänsklig granskning med fingeravtryck och en skrivskyddad MCP-server – byggdes för ett enda ämne under första veckan i december 2026.

Varje del svarade på ett behov som upptäcktes i arbetet. Belopp som ändrades krävde datumstyrda regler och granskningsdatum. Källor som sade olika krävde ett sätt att registrera konflikter. AI-agenternas kontroller krävde en människa som kunde bekräfta dem, och fingeravtrycket gör att en bekräftelse inte följer med när uppgiften ändras. Flera tjänster som skulle ge samma besked krävde ett gemensamt underlag och en gemensam statusregel.

Från den 6 december gjordes arbetssättet generellt i två andra projekt: verktygslådan knowledge-kit och mallen knowledge-package-template.[@kk][@kpt] Verktygslådans README säger själv att arbetssättet kommer från ett tidigare projekt med källbelagd vägledning om arbetstillstånd. Mallen beskriver ett format som vem som helst kan använda för ett eget ämne, och verktygslådan har motsvarigheter till det som Legal Pathways byggde för just migration: kontroll av paketet, granskningswebb, import av bedömningar, MCP-server och återkommande kontroll mot källorna.

Relationen går bara åt ett håll. Legal Pathways använder inte knowledge-kit eller mallen; det har sin egen kod och sitt eget format. Det var det konkreta experimentet som visade vad en generell lösning behövde innehålla.

> [!tolkning] Ordningen är en del av berättelsen. Ett konkret verksamhetsproblem kom först, och de återanvändbara metoderna och verktygen växte fram ur det. Framtida interaktiva demonstrationer på Skillverket kan byggas med knowledge-kit inom områden med lägre risk, där svaren inte gäller en enskild persons rättigheter.

## Vad projektet har lärt mig

Artikeln om kunskapspaket sammanfattar fyra erfarenheter från projektet: att datum var svårare än innehållet, att källornas egen text behövdes, att källorna ibland sade olika saker och att mänsklig granskning var flaskhalsen. Tre erfarenheter till hör hemma här.

**Luckor syns först när någon frågar.** Enligt projektets genomgång av blindtesterna gav luckorna inga felaktiga svar, men de gjorde svaren mindre användbara. Lastbilschauffören fick veta att lönen inte räckte, men inte om undantaget för vissa yrken gällde.

**Källor går sönder och stänger.** Myndighetssidor flyttar och adresser slutar fungera. Finlands migrationsverk Migri stoppar automatiska hämtningar sedan sin nya webbplats den 1 december 2026. Därför har Finland medvetet bara två tillståndsvägar i underlaget.

**Varje ny yta behövde samma statusregel.** Regeln måste räknas likadant i appen, guiden, MCP-servern och chatten, annars kan en yta ge ett besked som en annan har slutat ge. Den räknas därför mot dagens datum när sidan visas, inte när den byggdes.

> [!notera] Legal Pathways är ett experiment, inte en tjänst i drift. Ingen sökande, arbetsgivare eller rådgivare har använt tjänsterna i ett verkligt ärende. Svarskvaliteten med och utan underlaget har inte jämförts systematiskt; de två blindtesterna omfattade 14 och 12 frågor. Webbvyerna har bara testats i Chrome, och skärmläsare har inte prövats. Webbvyerna och MCP-servern täcker bara Sverige.

## En lärdom för offentlig sektor

AI sänker tröskeln för att bygga tjänster, men inte tröskeln för att ta ansvar för dem. På en vecka gick det att bygga en guide, en granskningsapp, en MCP-server och en chatt som fungerar. Det som tar längre tid är det som gör en tjänst tillförlitlig: granskning av personer som kan reglerna, utvärdering, ägarskap och ett beslut om vilka frågor en AI ska få svara på.

Värdet av ett strukturerat kunskapsunderlag ligger just där. Kunskapen blir synlig, granskningsbar och möjlig att uppdatera oberoende av tjänsten som visar den. En myndighet med ett sådant underlag kan låta experter granska det, se vad som är bekräftat och inte, och välja vilka tjänster som får bygga på det – en guide med fasta regler i dag, kanske en chatt senare, när ansvaret är löst.

> [!hypotes] Samma mönster borde gå att använda där offentlig sektor förklarar regler som ändras över tid och berör flera aktörer: bidrag och avgifter, tillståndsprocesser, upphandlingsregler eller behörighetskrav. Det som skulle återanvändas är arbetssättet – uppgifter med källor, datum och status, en granskning där en människa bekräftar det som en agent har kontrollerat, och ett underlag som flera tjänster läser från – inte koden i Legal Pathways. Det är vad knowledge-kit och mallen är till för. Om mönstret håller i en verklig förvaltning har ingen prövat.
