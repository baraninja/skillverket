# Arbetsanteckningar: "En skill behöver inte veta vilken färg din kommun har"

Artikel: `insights/articles/en-skill-behover-inte-veta-vilken-farg-din-kommun-har/`. Utkast, december 2026.

## Uppdrag

Artikel om varför metod, kunskap, visuell design och organisationsspecifik grafisk identitet bör hållas isär när Agent Skills utvecklas och används. Microsoft 365 Copilot som konkret exempel, men leverantörsoberoende. Koppling till Skillverkets skills och till artikeln om kunskapspaket. Designbibliotek som möjlig utvecklingsriktning. Försöksupplägg beskrivs men genomförs inte.

## Avvägningar

- **Byggstenarnas namn.** Uppdraget kallade den andra byggstenen "Knowledge Kit". I artikeln heter den *kunskapspaket*, eftersom knowledge-kit är verktyget och kunskapspaket begreppet som förra artikeln införde. Den fjärde byggstenen heter *grafisk profil* (*brand profile*); Brand Kit är Microsofts namn och nämns som exempel.
- **Underrubriken** i uppdraget innehöll "vi". Den har arbetats in i ingressen med "organisationer" i stället, enligt författarguidens regel om "vi".
- **Designbibliotek.** Skillverket har redan 19 skills i kategorin visuell kommunikation, bland annat `grafisk-profil`, `presentationsdesign`, `dokumentdesign`, `statistikvisualisering` och `visuell-granskning`. Artikeln beskriver därför ett designbibliotek som en samling och komplettering av dem, inte som något helt nytt.
- **Exemplet med tre kommuner** använder Kommun A, B och C för att undvika att likna verkliga kommuner.
- **Länk till utkast.** Artikeln länkar till artikeln om kunskapspaket, som ännu är ett utkast. Den måste publiceras först, annars stoppar valideringen publiceringen.

## Verifiering av uppgifter om Microsoft 365 Copilot (2026-12-16)

Kontrollerat mot Microsofts dokumentation i två omgångar, först en genomgång och sedan en separat faktakontroll av artikelns formuleringar.

| Uppgift | Status | Källa |
|---|---|---|
| Brand Kit kan innehålla logotyper, färgpaletter, typsnitt, bilder och mallar | Verifierad | Learn, brand kit governance (2026-11-04) |
| Brand Kit och skills i PowerPoint allmänt tillgängliga, licens för Microsoft 365 Copilot | Verifierad | Tech Community, 14 september 2026 |
| Varumärkesansvariga delar skills genom Brand Kit; Brand Kit och skills kan kombineras | Verifierad | Support, brand skill |
| Personliga och organisationsgemensamma skills | Verifierad (används inte i artikeln) | Support, PowerPoint skills; deploy organization skills |
| Strikt efterlevnad begränsar layouter; användare kan inte ändra | Verifierad | Support, manage Brand kit template settings (aug 2026) |
| Instruktioner i talaranteckningar läses vid varje ny presentation | Verifierad. Rättat 2026-12-16: Microsoft kallar funktionen *note steering* ("Note instructions (note steering)") på sidan om mallinställningar. Nämns nu i artikeln | Samma |
| Copilot utgår i första hand från exempelbilder, bildbakgrunder bara när de inte räcker | Verifierad | Support, keep your presentation on brand (nov 2026) |
| Record a skill | Verifierad (används inte i artikeln) | Support, record a skill |
| SKILL.md och agentskills.io-formatet i Copilot Chat och PowerPoint | Verifierad | Support, create and edit skills; PowerPoint skills |
| PowerPoint: inga bilder eller PDF bland skillens filer | Verifierad | Support, PowerPoint skills |
| Copilot Chat: fler filtyper, skript utan nätverksåtkomst utom vid webbläsaranvändning | Verifierad | Learn, Build Skills for Microsoft 365 Copilot Chat (2026-12-15) |
| Administratörer och varumärkesansvariga styr via policyer i Microsoft 365 Apps admin center | Verifierad (används inte i detalj) | Learn, brand kit governance |

## Öppna frågor om Copilot

1. Hur Copilot prioriterar mellan skill, Brand Kit, mall och talaranteckningar vid motstridiga instruktioner. Inte dokumenterat.
2. Om skript i skills för PowerPoint och Brand Kit körs.
3. Storleks- och antalsgränser för skills i PowerPoint och Brand Kit.
4. Officiellt stöd för skills i Word och för Brand Kit i Copilot Chat.
5. Särskilda villkor för EU, EU Data Boundary och språk för Brand Kit och skills. Inget hittat.
6. Uppgiften om högst 40 layouter i en mall finns bara i andrahandskällor.
7. Microsofts sidor anger olika plattformar (Windows, Mac, webb, iPad, iPhone, Android) för samma funktioner.
8. Sidan om att hålla presentationen enligt profilen råder att instruerande innehåll ska ligga utanför mallen och att platshållartext inte tolkas som instruktioner. Sidan om mallinställningar beskriver instruktioner i talaranteckningar (note steering). Det gäller olika delar av mallen (bildinnehåll respektive anteckningar), men sidorna hänvisar inte till varandra.

## Användarerfarenheter

- Microsofts egen dokumentation säger att Copilot utgår från exempelbilderna. Det är förenligt med erfarenheten att ifyllda presentationer fungerar bättre än tomma mallar, men ingen oberoende jämförelse har hittats.
- Ett blogginlägg från en mallleverantör (Pitch Department, oktober 2026) rekommenderar 20–25 ifyllda exempelbilder utifrån egen erfarenhet. Kommersiell källa utan data; används inte i artikeln.
- Kommentarer till Microsofts blogginlägg: två användare rapporterar att knappen för Brand Kit försvunnit. Självrapporterat.
- Inga belägg har hittats för att kombinationen av en kapabel modell, Brand Kit och egna skills ger goda resultat, eller för att strikt styrning försämrar den visuella kvaliteten. Artikeln presenterar inte dessa som resultat.

## Andra AI-miljöer (2026-12-16)

- **Claude:** skills kan kombineras (Anthropics blogg); Team- och Enterpriseägare kan göra skills tillgängliga för alla. Exempelsamlingen anthropics/skills har `brand-guidelines` (bara Anthropics färger och typsnitt) och generiska designskills.
- **Claude Code:** företag, användare och projekt; namnkollision avgörs i ordningen företag, användare, projekt; flera skills i samma meddelande (högst första plus fem). CLAUDE.md: Claude kan välja godtyckligt vid motstridiga instruktioner.
- **Codex och ChatGPT:** skills bygger på den öppna standarden; ChatGPT kan använda en eller flera skills. Codex slår inte ihop skills med samma namn.
- **Gemini:** skills i Gemini-appen och Workspace med SKILL.md, annonserade 30 september 2026, utrullning oktober–november 2026. Flera skills i samma fråga. Gemini CLI ersattes av Antigravity CLI i juni 2026 (inte med i artikeln).
- **Agent Skills-specifikationen** reglerar inte kombination av skills eller konflikter mellan dem.
- **W3C Design Tokens Format Module 2025.10:** gemenskapsgruppsrapport, inte W3C-standard.

## Genomgång av Skillverkets skills

- Skillstandarden §11 skiljer metodskills från produktionsskills och anger att en grafisk profil i JSON ersätter färger och typsnitt.
- `grafisk-profil` samlar profilen; `skillverket_design.theme()` lägger profilen över ett neutralt designuttryck.
- `dokumentdesign`: "Organisationens mall eller profil går före skillens egna designuttryck."
- `presentationsdesign`: ber användaren öppna mallen eller välja Brand Kit innan något skapas i PowerPoint.
- Möjliga förbättringar vid genomgången: kontrast- och färgråd upprepas i flera skills; `rapportskrivning` frågar efter grafisk profil utan att hänvisa till `grafisk-profil`; `statistikvisualisering` saknar `grafisk-profil` i `related`; flera skills hänvisar till `visuell-kommunikation`, som bara finns i färdplanen; två versioner av `designuttryck.md` skiljer sig åt. Hänvisningarna rättades 2026-12-16, se nedan.

## Redigering efter extern granskning (2026-12-16)

Riktad redigeringsomgång på samma branch. Ändringar i artikeln:

- Kombinerbarhet lyfts fram efter de fyra byggstenarna och som första fördel ("Stöd efter uppgift").
- Nytt stycke i inledningen om att generisk inte betyder enkel. Meningen "Att en skill är generisk betyder inte att resultatet behöver vara det" används i det nya avsnittet *Anpassa utan att bygga om* och i avslutningen.
- Kommunexemplet: gemensamt kunskapspaket om nationell reglering plus lokalt reglemente, verksamhetsdata och ekonomi. Stycke om att gemensamma metoder inte ger standardiserade slutsatser. Figur 2 visar nu lokala underlag och olika staplar per kommun.
- "påverkas bara en byggsten" ersatt med en nyanserad formulering. Testpunkten säger att modularitet förenklar men inte ersätter kvalitetssäkring. Två överlappande fördelspunkter slogs ihop.
- Prioritering vid motstridiga instruktioner: garanterar inte efterlevnad, behöver prövas i den AI-miljö där kombinationen används. Rekommenderad prioriteringsprincip i tre punkter.
- Tillgänglighet: preciserat mot Diggs rättsliga vägledning och lagen (2018:1937). Lagen gäller digital service via webbplatser och mobilappar, inklusive dokument som publiceras där och intranät utformade som informationswebbplatser; interna ärendehanteringssystem räknas inte som intranät. Kravnivån är EN 301 549 (WCAG 2.1 AA). Artikeln säger att en kontrastkontroll inte gör ett material tillgängligt eller uppfyller alla rättsliga krav.
- Skillverket: konkret flöde från grafisk manual till JSON-profil som läses av flera visuella skills (11 visuella skills hänvisar till profilen). Status: profilformat, kontroller och exporter finns; `grafisk-profil` testad på egen hand (2026-12-11, 12 av 13 testfall med Sonnet); kombinationer med andra skills och i Copilot inte testade. JSON-profilen och Brand Kit beskrivs som olika implementationer.
- Designbibliotek: "behöver inte börja från noll". Förslaget om visuellt berättande togs bort eftersom det täcks av `presentationsdesign` (storyline), `webbpresentation` (scrollytelling) och `visuell-kommunikationsstrategi`. Förslaget om AI-anpassning av grafiska manualer togs bort eftersom `grafisk-profil` redan gör det. Kvar: granskning av PowerPoint-mallar inför AI-användning (exempelbilder, platshållare, talaranteckningar), som inte täcks av `presentationsforbattring` eller `visuell-granskning` (de granskar presentationer, inte mallar), och en samlad beskrivning av hur visuella skills kombineras.
- Avslutningen omskriven enligt granskningens förslag.

Möjlig förbättring av skills, inte genomförd: `grafisk-profil` och övriga visuella skills saknar testfall där flera skills kombineras.

## Slutredigering efter andra externa granskningen (2026-12-16)

- Ingressen (summary) kortad till tre meningar på båda språken. Leverantörsoberoendet behålls i sista meningen.
- Kommunexemplet: mening om att samma regeländring kan få olika ekonomiska och praktiska konsekvenser i en glesbygdskommun och en tätortskommun.
- Testresultatet för `grafisk-profil` redovisas med länk till datarapporten `docs/testresultat/2026-12-11-sonnet-alla-skills-data.md`. Verifierat: körning 2026-12-11, modell `claude-cli:sonnet` (Claude Sonnet via `claude -p` utan verktyg; exakt modellversion registreras inte i rapporten och anges därför inte), bedömare Claude Sonnet blindad, 12 av 13 testfall godkända med skill (4 av 13 utan). Godkänt fall: alla automatiska kontroller passerar, minst 80 % av förväntade beteenden uppfyllda och inga förbjudna beteenden. Bara SKILL.md och gemensamma principer laddades; skript och referensfiler användes inte. SKILL.md och testfallen är oförändrade sedan 2026-12-09, så resultatet gäller nuvarande version. Artikeln säger uttryckligen att resultatet inte belägger kombinationer eller funktion i Copilot.
- Tidsberoende hänvisningar ("Förra artikeln") ersatta med namngivna artiklar. Stycket efter figur 1 beskriver nu sambandet mellan de tre artiklarna: arbetsmetoder oberoende av AI-modell, kunskap oberoende av AI-applikation, gemensamma metoder kombinerade med lokala förutsättningar och grafisk identitet.
- Engelska: grammatikfel i inledningen rättat ("developments … illustrate"), "ensure the quality of", "validated again", "Agent Skills make it possible …". "Council" finns bara kvar i rubriken och sluggen, som brittiskt idiom; brödtexten använder "municipality".

### Länkning efter publicering (förslag, inte genomfört)

- `docs/bidra/anpassa-skill.md` nämner "egna mallar, grafisk profil och terminologi" som skäl att göra en lokal variant av en skill. Artikeln argumenterar för att grafisk profil och mallar i stället tillförs separat med `grafisk-profil`. Guiden bör efter publicering hänvisa till artikeln och till `grafisk-profil`, så att en lokal kopia av skillen inte blir förstahandsvalet för visuell anpassning.
- `docs/skillstandard.md` §11 (Visuella skills) kan länka till artikeln som bakgrund till uppdelningen mellan metodskills, produktionsskills och grafisk profil.
- Båda ändringarna kräver att artikeln är publicerad, och att artikeln om kunskapspaket är publicerad före den.

## Småfix i skills efter genomgången (2026-12-16)

Med författarens godkännande rättades hänvisningarna som genomgången hittade, och artikelns stycke om förbättringsbehov uppdaterades:

- `statistikvisualisering` 0.1.2: `related` pekar på `grafisk-profil` i stället för den planerade `visuell-kommunikation`.
- `tillganglighetsgranskning` 0.1.2, `lattlast` 0.1.1 och `kommunikationsplanering` 0.1.1: `visuell-kommunikation` ersatt med `visuell-kommunikationsstrategi` (i `kommunikationsplanering` även i SKILL.md; i referensfilen för tillgänglighetsgranskning togs hänvisningen bort eftersom den gällde diagramval).
- `rapportskrivning` 0.1.2: hänvisar till `grafisk-profil` i arbetsgången och i `related`.
- Inte åtgärdat: de upprepade råden om kontrast och färgval, och de två versionerna av `designuttryck.md`. De två filerna har olika syften (val av uttryck i strategin respektive presentationsdesign) och säger samma sak om att profilen ersätter färger och typsnitt, så skillnaden är avsiktlig snarare än en motsägelse.
