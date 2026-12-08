# Pivottabeller, utsnitt och kartdiagram

## Varför skriptet inte skapar dem

Skripten bygger arbetsböcker med openpyxl. Enligt openpyxls dokumentation har biblioteket bara lässtöd för pivottabeller, så att de bevaras i befintliga filer, och det är inte avsett att skapa dem. Utsnitt (slicers), tidslinjer och kartdiagram stöds inte heller. Skriptet bygger i stället formelbaserade motsvarigheter: matriser med AVERAGEIFS eller SUMIFS och ett listval på dashboarden. De fungerar i alla Excel-versioner och går att granska cell för cell.

Behöver användaren riktiga pivottabeller och utsnitt skapar hen dem i Excel på några minuter från datatabellen. Säg aldrig att filen innehåller en pivottabell eller ett utsnitt om den inte gör det.

## Pivottabell från datatabellen

1. Klicka i datatabellen på bladet Data (tabellen heter till exempel `tblData`).
2. Infoga > Pivottabell > Från tabell/område. Tabellnamnet är redan ifyllt. Välj Nytt kalkylblad.
3. Dra fälten:
   - **Rader:** enheten, till exempel Kommun eller Verksamhet.
   - **Kolumner:** perioden, till exempel År eller Månad.
   - **Filter:** måttet, till exempel Nyckeltal-id eller Typ.
   - **Värden:** värdekolumnen.
4. Ändra värdefältsinställningarna: Medel för kvoter och nyckeltal, Summa för kronor och antal. Sätt talformat under Talformat, inte på cellerna.
5. Välj ett enda mått i filtret. Att blanda nyckeltal i samma pivottabell ger meningslösa medelvärden.
6. Döp bladet och skriv källraden under pivottabellen.

**Saknade värden:** pivottabellen hoppar över tomma celler i medelvärden, och det är rätt. Under Pivottabellalternativ > Layout och format, sätt "För tomma celler visa:" till `..` så att de inte ser ut som noll.

## Utsnitt och tidslinje

1. Klicka i pivottabellen. Pivottabellanalys > Infoga utsnitt. Välj till exempel Kommun och Nyckeltal-id.
2. För datum: Infoga tidslinje. Det kräver en datumkolumn, inte år som tal.
3. Koppla ett utsnitt till flera pivottabeller: högerklicka på utsnittet > Rapportanslutningar.
4. Placera utsnitten ovanför eller till vänster om det de styr, och ge dem en rubrik som säger vad de filtrerar.

Utsnitt kan också läggas direkt på en Excel-tabell (Tabelldesign > Infoga utsnitt). Det filtrerar datatabellen, inte rapportbladen.

## Pivotdiagram

Pivottabellanalys > Pivotdiagram. Välj linje för tid och liggande stapel för jämförelser. Ta bort fältknapparna från diagrammet (Pivotdiagramanalys > Fältknappar) inför utskrift, och skriv en rubrik som säger vad som visas.

## Kartdiagram (fyllda kartor)

Excel kan rita ett fyllt kartdiagram från kommun- eller länsnamn (Infoga > Kartor > Fylld karta). Kartdiagram kräver internetanslutning, eftersom namnen geokodas av en söktjänst, och de kan matcha fel. Kommuner med namn som också finns som län eller orter i andra länder är särskilt utsatta, till exempel Gotland, Jönköping och Uppsala.

- Skriv namnen entydigt, till exempel "Jönköpings kommun, Sverige", och kontrollera varje område på kartan.
- Kartdiagrammet kan inte visa skyddade värden skilt från saknade, och klassindelningen är begränsad.
- För kartor i beslutsunderlag och publiceringar, använd `kartvisualisering`. Den matchar på kod och använder SCB:s gränser.

## Copilot-uppmaningar

I Excel med Copilot kan uppmaningen till exempel vara:

> Skapa en pivottabell på ett nytt blad från tabellen tblData med Kommun som rader, År som kolumner och medelvärdet av Värde. Filtrera på Nyckeltal-id N21006. Lägg till ett utsnitt för Kommun. Visa tomma celler som "..", inte som noll.

Kontrollera alltid resultatet: att rätt fält och aggregering använts, och att tomma värden inte blivit noll.
