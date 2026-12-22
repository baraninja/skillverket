# Teman och formatmallar i PowerPoint och Word

Office skiljer på **temat** – färgschema och teckensnitt som delas av hela filen – och **formatmallar och layouter** som använder temat. En mall som bygger på temat byter utseende när temat byts. En fil där färger och typsnitt är satta direkt på texten gör det inte.

## Temat

| Del i temat | Profilens fält | Var det syns |
|---|---|---|
| Text/bakgrund mörk 1 (dk1) | `colors.text` | Standardtextfärg |
| Text/bakgrund ljus 1 (lt1) | `colors.background` | Standardbakgrund |
| Text/bakgrund mörk 2 (dk2) | `colors.primary` | Rubriker i många layouter |
| Text/bakgrund ljus 2 (lt2) | `colors.panel` | Tonade ytor |
| Dekorfärg 1–6 (accent1–6) | `palette[0..5]` | Diagram, SmartArt, tabeller – i den ordningen |
| Hyperlänk / Besökt hyperlänk | `colors.link` / `colors.secondary` | Länkar |
| Rubrikteckensnitt (major) | `fonts.heading` | "+Rubriker" i teckensnittslistan |
| Brödtextteckensnitt (minor) | `fonts.body` | "+Brödtext" i teckensnittslistan |

Exporten skriver dessa värden direkt i temat (theme1.xml) i PowerPoint- och Word-mallen. Diagram som skapas i mallen får då profilens palett automatiskt.

## Manuellt i PowerPoint

1. Designfliken > Varianter > Färger > Anpassa färger. Ange hexkoderna enligt tabellen och spara med organisationens namn.
2. Designfliken > Varianter > Teckensnitt > Anpassa teckensnitt. Välj rubrik- och brödtextteckensnitt.
3. Visa > Bildbakgrund: kontrollera layouterna (rubrik, rubrik och innehåll, avsnittsrubrik, tom). Lägg in organisationens egen logotyp i bildbakgrunden enligt manualen.
4. Arkiv > Spara som > PowerPoint-mall (.potx).

## Manuellt i Word

1. Designfliken > Färger > Anpassa färger, och Teckensnitt > Anpassa teckensnitt, enligt tabellen ovan.
2. Startfliken > Format: högerklicka på Normal, Rubrik 1–3, Rubrik och Underrubrik > Ändra. Välj "+Rubriker" eller "+Brödtext" som teckensnitt och temafärger som färg, så att formatmallarna följer temat.
3. Skapa formatmallar för faktaruta och källrad om organisationen använder sådana.
4. Granska > Språk: svenska. Arkiv > Spara som > Word-mall (.dotx).

## Brand Kit i PowerPoint och Excel

Organisationer med Microsoft 365 Copilot kan ha ett Brand Kit (varumärkeskit) med logotyper, mallar, typsnitt, färger, bilder och varumärkesröst. Kitet kan också innehålla skills. Det skapas och publiceras av en administratör eller varumärkesansvarig, och användare väljer det i Copilot. Den här skillen konfigurerar inte Brand Kit, men den ger underlaget:

- färgerna med hexkoder och användning ur profilen (stilguiden har en färdig tabell);
- typsnitt och reservtypsnitt;
- PowerPoint-mallen från exporten;
- tonaliteten (`tone`) som underlag för varumärkesrösten;
- do och don't.

Logotypen läggs in av den som förvaltar kitet, från organisationens egna filer.

## Kontrollera att en fil följer profilen

`profilkontroll.py` läser temat, formatmallarna (i Word bara de som används) och färger och typsnitt i bilder, former och diagram. Färger inom toleransen (standard 6 i RGB-avstånd på skalan 0–255) räknas som nästan rätt. Logotyp, bildspråk och tonalitet kan inte kontrolleras automatiskt och listas som manuella punkter.
