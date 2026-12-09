---
name: grafisk-profil
description: Gör om en organisations grafiska profil till ett maskinläsbart designsystem – färger, palett för diagram, typsnitt, typografisk skala, rutnät, logotypregler och tonalitet som designtokens i JSON – och kontrollerar kontrast (WCAG 2.2) och färgseende. Exporterar profilen till PowerPoint-tema och mall, Word-formatmallar, CSS-variabler, matplotlib-stil och en HTML-stilguide, och kontrollerar om presentationer, dokument och SVG-filer följer profilen. Används när någon vill "lägga in vår grafiska profil", "göra en mall med våra färger", "ta fram ett designsystem", "kolla om bildspelet följer profilen", "göra färgerna tillgängliga" eller "få diagrammen att se ut som våra". Arbetar bara med organisationens egna värden ur dess manual, bäddar aldrig in logotyper och återskapar aldrig en annan organisations profil.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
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
3. **Ingen falsk avsändare.** Skapa inte profiler, mallar eller material som efterliknar en annan organisation eller antyder samarbete med eller godkännande från SKR, en myndighet eller en AI-leverantör. Exempelprofilen "Exempelkommun" är fiktiv och märkt som fiktiv.
4. **Tillgänglighet före varumärke, men organisationen beslutar.** Text ska ha kontrast minst 4,5:1 (stor text 3:1) och grafiska objekt minst 3:1. Om profilen inte klarar det, redovisa det och föreslå alternativ (en mörkare nyans, en annan användning). Ändra inte organisationens färger utan att säga det.
5. **Profilen har en källa.** Ange vilken manual, vilken version och vilken funktion som äger profilen, så att den kan granskas och uppdateras.

## Arbetsgång

Skala efter uppgiften. **Snabb:** validera en befintlig profil eller exportera en enskild mall. **Standard:** alla steg. **Fördjupad:** flera profilvarianter (till exempel extern och intern), en tillgänglighetsanalys med förslag och granskning av befintligt material.

1. **Samla underlaget.** Be om den grafiska manualen eller en lista över färger med hexkoder, typsnitt och regler. Fråga vilka program och kanaler profilen ska användas i.
2. **Fyll i profilen** utifrån `templates/profil-mall.json`. Fälten förklaras i `references/tokens.md`. Exempel: `examples/exempelkommun-profil.json` (fiktiv).
3. **Validera.** Kontrollera kontrast, färgseende, palettens storlek, reservtypsnitt och obligatoriska fält. Åtgärda alla FEL. Gå igenom varningarna med användaren och se `references/tillganglighet.md`.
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

**Utan kodkörning:** validera profilen genom att räkna kontrast för varje färgpar och visa räkningen (relativ luminans enligt WCAG). Leverera profilen som JSON, en tabell över färger med användning och kontrast, och manuella steg för att skapa tema i PowerPoint och formatmallar i Word. Säg tydligt att inga filer har skapats och att kontrasterna är handräknade.

## Leverans

- **Profil i JSON** med källa, färger, palett, sekventiell och divergerande skala, typsnitt med reserver, typografisk skala, rutnät, logotypregler, tonalitet, diagramregler, do och don't samt öppna frågor.
- **Valideringsresultat:** kontrasttabell, färgseendekontroll av paletten och varningar.
- **Exporter:** PowerPoint-mall och tema, Word-mall, CSS, matplotlib-stil och HTML-stilguide.
- **Profilkontroll** av befintligt material: färger och typsnitt utanför profilen, temat och manuell checklista.
- **Förslag** på tillgänglighetsjusteringar, tydligt märkta som förslag.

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
