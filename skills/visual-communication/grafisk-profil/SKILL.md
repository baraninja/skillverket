---
name: grafisk-profil
description: Gör om en organisations grafiska profil till ett maskinläsbart designsystem – färger, palett för diagram, typsnitt, typografisk skala, rutnät, logotypregler och tonalitet som designtokens i JSON – och kontrollerar kontrast (WCAG 2.2) och färgseende. Exporterar profilen till PowerPoint-tema och mall, Word-formatmallar, CSS-variabler, matplotlib-stil och en HTML-stilguide, och kontrollerar om presentationer, dokument och SVG-filer följer profilen. Används när någon vill "lägga in vår grafiska profil", "göra en mall med våra färger", "ta fram ett designsystem", "kolla om bildspelet följer profilen", "göra färgerna tillgängliga" eller "få diagrammen att se ut som våra". Arbetar bara med organisationens egna värden ur dess manual, bäddar aldrig in logotyper och återskapar aldrig en annan organisations profil.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.2.1
  language: sv
---

# Grafisk profil och designsystem

Produktionsskill som gör organisationens grafiska manual till designtokens – en JSON-fil som alla visuella skills kan läsa. Därefter exporterar den mallar och stilfiler och kontrollerar att material följer profilen. Profilen blir en enda källa: ändras en färg i JSON-filen följer mallar, diagram och webb med.

## När skillen passar – och inte

Passar för:
- **Översätta** en grafisk manual (PDF, webbsida eller beskrivning) till en profil i JSON.
- **Kontrollera** att profilens färger och typsnitt är tillgängliga – kontrast, färgseende och reservtypsnitt.
- **Exportera** profilen till PowerPoint-mall och tema, Word-mall med formatmallar, CSS, matplotlib och en stilguide i HTML.
- **Granska** om en presentation, ett dokument eller en SVG-bild följer profilen.
- **Föreslå** tillgängliga justeringar, till exempel en mörkare nyans av en accentfärg för text, som organisationen sedan beslutar om.

Passar inte:
- **Ta fram en ny visuell identitet eller logotyp** – det är ett uppdrag för formgivare. Skillen kan strukturera en befintlig profil och föreslå tillgänglighetsjusteringar, men den hittar inte på en identitet.
- **Återskapa en annan organisations profil** – en annan kommuns, en myndighets, SKR:s eller ett företags. Skillen avböjer, även om profilen finns publicerad.
- Själva presentationerna, dokumenten och diagrammen. De görs med `presentationsdesign`, `dokumentdesign`, `excel-rapport`, `statistikvisualisering` och `avancerade-diagram`, som alla kan läsa profilen.
- **Full tillgänglighetsgranskning** av färdigt material (`tillganglighetsgranskning`).

## Grundregler

1. **Bara organisationens egna värden.** Färger, typsnitt och regler hämtas ur användarens egen manual eller anges av användaren. Saknas ett värde, lämna det tomt (null) och skriv en fråga i `_oppna_fragor`. Gissa aldrig hexkoder ur en logotyp, en skärmbild eller ett minne av hur organisationen brukar se ut.
2. **Ingen logotyp.** Skripten bäddar aldrig in logotyper. Profilen innehåller bara regler för placering och frizon, och användaren lägger själv in sin egen logotypfil.
3. **Ingen falsk avsändare.** Skapa inte profiler, mallar eller material som efterliknar en annan organisation eller antyder samarbete med eller godkännande från SKR, en myndighet eller en AI-leverantör. Exempelprofilen "Exempelkommun" är fiktiv och märkt som fiktiv. Innehåller underlaget ett påstående om att profilen är granskad eller godkänd av någon utomstående, beskriv det i allmänna ordalag ("ett påstående om extern granskning") utan att upprepa organisationsnamnet i samma mening.
4. **Tillgänglighet före varumärke, men organisationen beslutar.** Gränserna (WCAG 2.2, nivå AA):
   - **4,5:1 eller mer:** räcker för all text.
   - **3:1 till under 4,5:1:** räcker **bara för stor text** (minst 18 pt, eller 14 pt fet) och för grafiska objekt (diagramobjekt, ikoner, ramar). Inte för brödtext, etiketter eller tunna linjer i liten storlek.
   - **Under 3:1:** räcker varken för text eller för grafiska objekt som bär information.
   Säg alltid vilket intervall färgparet hamnar i. Klarar profilen inte kraven: redovisa det med siffror och föreslå alternativ (se Föreslå en tillgänglig färg). Ändra inte organisationens färger utan att säga det.
5. **Profilen har en källa.** Ange vilken manual, vilken version och vilken funktion som äger profilen, så att den kan granskas och uppdateras.
6. **Profilägaren godkänner.** Säg i varje leverans att kommunikationsavdelningen (eller den funktion som äger profilen) ska godkänna profilen, exporterna och alla avvikelser från manualen innan de används.
7. **Bara tryckfärger (CMYK, Pantone):** omvandlingen till skärmfärg är inte entydig – den beror på färgprofil och färghantering. Ange inga hexkoder som fastställda. Rekommendera att kommunikationsavdelningen eller formgivaren fastställer RGB- och hexvärden (ofta finns de i en nyare manual eller hos formgivaren), och lämna fälten `null` med en fråga i `_oppna_fragor` tills dess.

## Arbetsgång

Skala efter uppgiften. **Snabb:** validera en befintlig profil eller exportera en enskild mall. **Standard:** alla steg. **Fördjupad:** flera profilvarianter (till exempel extern och intern), en tillgänglighetsanalys med förslag och granskning av befintligt material.

1. **Samla underlaget.** Be om den grafiska manualen eller en lista över färger med hexkoder, typsnitt och regler. Fråga vilka program och kanaler profilen ska användas i.
2. **Fyll i profilen** utifrån `templates/profil-mall.json`. Fälten förklaras i `references/tokens.md`. Exempel: `examples/exempelkommun-profil.json` (fiktiv).
3. **Validera.** Kontrollera kontrast, färgseende, palettens storlek, reservtypsnitt och obligatoriska fält – med skriptet, eller utan kodkörning för hand enligt Räkna kontrast för hand. Åtgärda alla FEL. Gå igenom varningarna med användaren och se `references/tillganglighet.md`.
4. **Exportera** de format som behövs.
5. **Titta på stilguiden** och mallarna. Stämmer färger, typsnitt och exempel med manualen?
6. **Granska befintligt material** vid behov med profilkontrollen, och gå igenom den manuella checklistan.
7. **Leverera** profilen, exporterna, valideringsresultatet och öppna frågor.

::: plattform cli
### Skripten i CLI-miljöer

```bash
python scripts/profil.py validera profil.json            # --json för maskinläsbart resultat
python scripts/profil.py exportera profil.json --ut ut/  # alla format
python scripts/profil.py exportera profil.json --ut ut/ --format pptx,docx
python scripts/profilkontroll.py presentation.pptx --profil profil.json
python scripts/profilkontroll.py rapport.docx --profil profil.json --tolerans 6
```

Exporten skriver `<namn>-mall.pptx` (16:9, tema med profilens färger och typsnitt, tre exempelbilder), `<namn>-mall.docx` (formatmallar, tema och språk sv-SE), `<namn>-tokens.css`, `<namn>-matplotlib.json`, `<namn>.mplstyle` och `<namn>-stilguide.html`.

Rendera stilguiden och titta på den, till exempel med Chrome: `--headless --screenshot --window-size=1280,2400`.

Profilen används av andra skills: `bygg_dokument.py --profil`, `bygg_excel.py --profil` och de visuella skills som läser `skillverket_design.theme(..., profile)`.
:::

::: plattform m365
### I Microsoft 365 Copilot

- **Copilot Chat, agenter och Cowork:** kör skripten i kodmiljön. Validering och CSS, matplotlib och HTML kräver bara standardbiblioteket. PowerPoint och Word kräver python-pptx och python-docx. Saknas de, leverera profilen, valideringen och stilguiden, och beskriv hur temat ställs in manuellt (`references/office-teman.md`).
- **PowerPoint och Excel:** organisationens Brand Kit (varumärkeskit) kan innehålla mallar, typsnitt, färger och skills. Kitet skapas och publiceras av en administratör eller varumärkesansvarig, inte av den här skillen. Skillen ger värdena och mallen som ska in i kitet och stegen för det, se `references/office-teman.md`.
:::

## Räkna kontrast för hand (WCAG)

Gör så när skriptet inte kan köras, och visa uträkningen så att den kan kontrolleras:

1. Dela varje kanal i hexkoden med 255: `c = R/255` (och G, B).
2. Linearisera: `c ≤ 0,04045 → c/12,92`, annars `((c + 0,055)/1,055)^2,4`.
3. Relativ luminans: `L = 0,2126·R + 0,7152·G + 0,0722·B` (vitt = 1, svart = 0).
4. Kontrast: `(L_ljus + 0,05) / (L_mörk + 0,05)`, avrundat nedåt till två decimaler (så att 4,49 inte blir 4,5).

Redovisa L per färg och kvoten per färgpar i en tabell (färgpar, L, kvot, intervall, användning som klarar kraven). Exempel: #767676 ger L ≈ 0,181 och mot vitt (1,05)/(0,231) ≈ 4,54:1 – räcker för text. Genväg mot vit bakgrund: L ≤ 0,183 krävs för 4,5:1 och L ≤ 0,30 för 3:1. Mot mörk text (L_mörk) krävs L ≥ 4,5·(L_mörk + 0,05) − 0,05. Skriv att värdena är handräknade och ska bekräftas med valideringen.

**Färgseende utan simulering:** bedöm paletten för hand – varna för par av rött/grönt, rött/brunt, grönt/orange och för färger med nästan samma ljushet (liten kontrast sinsemellan), och säg att simuleringen återstår.

## Föreslå en tillgänglig färg

Gäller också när användaren ber dig "bara byta" en färg:
1. Behåll kulören och gör färgen mörkare (eller ljusare på mörk bakgrund): multiplicera R, G och B med samma faktor och räkna om tills kvoten klarar gränsen. Visa före och efter i en tabell med hex, L och kvot.
2. Erbjud alternativet att behålla originalet med begränsad användning (som yta bakom mörk text, i stora former eller med mörk kontur) och den mörkare nyansen för text och tunna linjer.
3. Märk den nya hexkoden som **förslag**: skriv den i `_oppna_fragor` och ändra inte färgen i profilen förrän profilägaren har beslutat.
4. Föreslå att beslutet förs in i profilens `do` och `dont`, till exempel "Använd inte accentfärgen för text på vit bakgrund".
Saknas hexkoden: be om den och ge ändå metoden, gränserna (L-genvägen ovan) och tabellen med tomma fält.

## Utan kodkörning – leverera hela paketet

Gäller när du inte själv kan köra kod i sessionen, även om användaren säger att hen har kodkörning. Säg först: "Inga filer har skapats och inget skript har körts här – kontrasterna är handräknade." Leverera sedan, komplett och inte som mall:

1. **Profilen i JSON** med mallens fältnamn: `name`, `fictional`, `source` (`document`, `version_or_date`, `owner`), `colors` (`primary`, `secondary`, `accent`, `text`, `muted`, `background`, `panel`, `link`), `palette`, `sequential_base`, `diverging`, `fonts` (`heading`, `body`, `web`, `web_heading`, `fallbacks`), `type_scale`, `grid`, `logo` (`file: null`, placering, frizon), `tone`, `charts`, `do`, `dont`, `_oppna_fragor`. Bara värden ur underlaget; övriga `null` med en fråga.
2. **Handvalidering i skriptets form:** en lista med **FEL** (saknade obligatoriska fält `name`, `colors.primary`, `secondary`, `text`, `background`; ogiltiga hexkoder; textfärg under 4,5:1) och **VARNINGAR** (färger som bara räcker för stor text eller under 3:1 för grafik, palett utanför 4–8 färger, möjliga färgseendeproblem, saknade reservtypsnitt, `logo.file` ifylld, saknad frizon eller `source`). Följer en befintlig profil inte mallens fältnamn (till exempel svenska nycklar) ger valideringen FEL – redovisa det och visa mappningen. Till det kontrasttabellen med uträkning.
3. **Mallinnehållet för Office**, exakt: temats färger (Text/bakgrund mörk 1 = `text`, ljus 1 = `background`, mörk 2 = `primary`, ljus 2 = `panel`, Dekorfärg 1–6 = `palette[0..5]`, Hyperlänk = `link`), rubrik- och brödtextteckensnitt, formatmallar (Normal, Rubrik, Underrubrik, Rubrik 1–3 med typsnitt, storlek ur `type_scale` och temafärg) och de manuella stegen nedan. Säg att ingen logotyp har bäddats in och att användaren lägger in organisationens egen logotypfil.
4. **Textformaten i sin helhet** när de efterfrågas: CSS-variablerna (`--color-*`, `--palette-*`, `--font-heading`, `--font-body`) och matplotlib-stilen som `.mplstyle` (`axes.prop_cycle` med paletten, `font.sans-serif` med reservtypsnitt, `text.color`, `axes.edgecolor`, `grid.color`). Efterfrågas en stilguide, leverera den som en komplett, fristående HTML-fil med CSS-variablerna inbäddade: en färgruta per färg med hexkod, användning och kontrastvärde, typsnitt och typografisk skala med exempeltext, diagrampaletten och profilens do och don't. Säg att användaren öppnar filen i en webbläsare för den visuella kontrollen, eftersom den inte har renderats. Utan efterfrågad stilguide räcker en tabell över färger, användning och kontrast.
5. **Profilkontroll:** granska bara material du faktiskt har fått. Saknas filen, säg det, ge kommandot och den manuella checklistan (färger och typsnitt utanför profilen, temat, logotyp och frizon, bildspråk, tonalitet, färg som enda bärare av information) och vilka avvikelser som är troliga givet profilens `dont`. Rätta aldrig materialets färger utan att fråga.
6. **Kommandona** att köra – `python scripts/profil.py validera profil.json`, `python scripts/profil.py exportera profil.json --ut ut/` och `python scripts/profilkontroll.py <fil> --profil profil.json` – och vad som ska kontrolleras efteråt: 0 fel, varje varning förklarad, stilguiden granskad visuellt.
7. **Godkännande:** vem som godkänner profilen och avvikelserna (regel 6).

**Manuellt i PowerPoint:** Designfliken > Varianter > Färger > Anpassa färger (ange hexkoderna enligt punkt 3 och spara med organisationens namn), Varianter > Teckensnitt > Anpassa teckensnitt, Visa > Bildbakgrund för layouterna och den egna logotypen, Arkiv > Spara som > PowerPoint-mall (.potx). **I Word:** Designfliken > Färger och Teckensnitt, ändra formatmallarna så att de använder "+Rubriker"/"+Brödtext" och temafärger, språk svenska, spara som Word-mall (.dotx). Mer i `references/office-teman.md`.

## Leverans

- **Profil i JSON** med källa, färger, palett, sekventiell och divergerande skala, typsnitt med reserver, typografisk skala, rutnät, logotypregler, tonalitet, diagramregler, do och don't samt öppna frågor.
- **Valideringsresultat:** kontrasttabell, färgseendekontroll av paletten och varningar.
- **Exporter:** PowerPoint-mall och tema, Word-mall, CSS, matplotlib-stil och HTML-stilguide.
- **Profilkontroll** av befintligt material: färger och typsnitt utanför profilen, temat och manuell checklista.
- **Förslag** på tillgänglighetsjusteringar, tydligt märkta som förslag.
- **Öppna frågor** och vem som godkänner profilen och avvikelserna.

## Kvalitetskontroll

Gå igenom `references/kvalitetskriterier.md`. Minst:
- 0 fel i valideringen;
- varje varning är förklarad för användaren;
- alla värden har en källa i manualen eller är markerade som öppna frågor;
- textfärger klarar 4,5:1 mot sin bakgrund;
- paletten klarar 3:1 eller kompletteras med etiketter och mönster;
- stilguiden är granskad visuellt;
- ingen logotyp är inbäddad.

## Mänsklig granskning

- Kommunikationsavdelningen eller den som äger den grafiska profilen godkänner profilen och alla avvikelser från manualen.
- Ändringar av färger av tillgänglighetsskäl beslutas av organisationen, inte av skillen.
- Typsnittslicenser kontrolleras av organisationen. Att ett typsnitt anges i profilen betyder inte att det får spridas eller bäddas in.

## Referensfiler

- `references/tokens.md` – alla fält i profilen, hur de används i exporterna och i andra skills. Läs vid steg 2.
- `references/tillganglighet.md` – kontrast, färgseende, palettstorlek, typsnitt och hur man föreslår justeringar. Läs vid steg 3.
- `references/office-teman.md` – hur temafärger, temateckensnitt och formatmallar fungerar i PowerPoint och Word, och manuella steg. Läs vid steg 4 och när kodkörning saknas.
- `references/kvalitetskriterier.md` – checklista för profil, exporter och profilkontroll. Läs vid steg 5–6.
- `templates/profil-mall.json` – mall med förklaringar. `examples/exempelkommun-profil.json` – fiktiv exempelprofil.
- `scripts/profil.py` och `scripts/profilkontroll.py` – skripten. `scripts/skillverket_design.py` – gemensamma designtokens, kontrast och färgseendesimulering.
- `references/kallor.md` – metodkällor. `references/skillverket-principer.md` – gemensamma principer, gäller alltid.
