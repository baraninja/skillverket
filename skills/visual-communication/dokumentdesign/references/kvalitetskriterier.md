# Kvalitetskriterier för dokumentdesign

Kör `scripts/granska_docx.py` först. Den kontrollerar det som går att mäta i filen. Gå sedan igenom listan manuellt. **[S]** betyder att skriptet kontrollerar punkten, **[M]** att den kräver manuell kontroll.

## Innehållets integritet

- [M] Alla siffror i nyckeltal, tabeller, diagram och text stämmer mot underlaget. Inga värden har lagts till, avrundats om eller "städats" utan att det framgår.
- [M] Beslutsrutans att-satser är ordagrant de som handläggaren angett.
- [M] Citat är verkliga och har källa. Fiktiva exempel är märkta som fiktiva på omslaget och i källraderna.
- [M] Varje tabell och diagram har en källrad med källa och, för hämtade data, datum.
- [M] Diagram och tabell som visar samma sak har samma värden.

## Struktur

- [S] Dokumentet har titel i dokumentegenskaperna.
- [S] Språket är satt (sv-SE).
- [S] Det finns rubriker, rubrikhierarkin hoppar inte över nivåer, och det finns högst en Titel.
- [S] Inga "falska rubriker", det vill säga fetstilta stycken i stället för rubrikformat.
- [S] Inga tomma stycken används som avstånd.
- [S] Direktformatering är sparsam – utseendet ligger i formatmallar.
- [S] Innehållsförteckning finns när dokumentet har fyra eller fler huvudrubriker (upplysning).
- [S] Sidnummer finns.

## Bilder och diagram

- [S] Alla bilder har alt-text eller är markerade som dekorativa.
- [M] Alt-texten säger budskapet och de viktigaste värdena, inte bara "diagram". Komplexa diagram har en datatabell eller en beskrivning i texten.
- [M] Färg är inte enda bäraren av information. Markeringar förklaras i text eller etikett.
- [M] Diagrammen är läsbara i utskrift i gråskala.

## Tabeller

- [S] Datatabeller har en upprepad rubrikrad.
- [S] Inga vertikalt sammanslagna celler.
- [S] Tabellen har en beskrivning (tblCaption) för skärmläsare.
- [M] Tabellrubriken säger vad, var, när och enhet. Saknade värden visas som ".." och förklaras.
- [M] Layouttabeller (nyckeltal) används bara för layout och läses i rimlig ordning.

## Läsbarhet

- [S] Meningar över 30 ord och stycken över 150 ord flaggas. Gränserna kan ändras med `--mening` och `--stycke`.
- [S] Text i färgade rutor har kontrast minst 4,5:1 mot bakgrunden.
- [M] Brödtext 10,5–11,5 punkter, radavstånd cirka 1,15–1,35, 60–75 tecken per rad, vänsterställd, inte marginaljusterad.
- [M] Rubrikerna kan läsas som en sammanfattning.
- [M] Klarspråk enligt `klarsprak`, om texten ska till allmänheten.

## Utskrift och PDF

- [M] Fälten är uppdaterade: innehållsförteckning, figurnummer och sidnummer. Öppna i Word och bekräfta frågan om att uppdatera fält, eller markera allt och tryck F9.
- [M] Rubriker hamnar inte ensamma sist på en sida, och tabeller bryts rimligt.
- [M] PDF exporteras med dokumentstrukturtaggar ("Spara som PDF" > Alternativ > "Dokumentstrukturtaggar för tillgänglighet"). Inför publicering kontrolleras PDF:en mot PDF/UA (ISO 14289) och WCAG 2.2 (via EN 301 549) med ett granskningsverktyg och manuellt (`tillganglighetsgranskning`).
- [M] Dokumentet är korrekturläst i sin slutliga form, inte bara som specifikation.

## Profil och mall

- [M] Organisationens mall eller grafiska profil används när den finns. Kontrollera färger och typsnitt med `profilkontroll.py` i `grafisk-profil`.
- [M] Ingen logotyp har lagts in av skillen. Organisationens egen logotyp placeras av användaren enligt manualen.
- [M] Dokumentet antyder inte att någon annan organisation står bakom det.
