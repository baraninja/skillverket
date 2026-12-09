# Designuttryck, typografi och färg

Designuttrycken kommer från den gemensamma designkärnan (`scripts/skillverket_design.py`). De bestämmer färger, typsnitt, typskala, marginaler, hörnradie och standard för rörelse. En grafisk profil i JSON (`--profil`, se skillen `grafisk-profil`) ersätter färger och typsnitt men behåller uttryckets grid och rytm.

## De nio uttrycken

**institutionell** – vit bakgrund, mörkblå accent, raka hörn, diskret rubrikmarkering. Ingen rörelse. För nämnd, styrelse, myndighetsdialog och allt som ska kännas sakligt. Jämför: en stram politisk presentation där innehållet ska tala.

**minimalistisk** – nästan vit bakgrund, svart accent, mycket luft, få element per bild. Subtil rörelse. För strategi och ledningsgrupp.

**vetenskaplig** – vit bakgrund, färgblindsäker palett, figurer i centrum, tydliga axlar och källor. Ingen rörelse. För forskning, utvärdering och metod.

**redaktionell** – varmvit bakgrund, mörkröd accent, seriff i rubriker, magasinsrytm med stora rubriker och citat. Subtil rörelse. För rapportlanseringar och seminarier.

**pedagogisk** – vit bakgrund, grön accent, rundade kort och ikoner, numrerade steg. Subtil rörelse. För utbildning och introduktion.

**illustrativ** – varm ljus bakgrund, korall accent, mjuka former. För medborgardialog och intern kommunikation.

**kreativ** – mörk bakgrund, djärv rosa accent, stora kontraster. Uttrycksfull rörelse. För inspirationsföreläsningar och innovationsarbete.

**datadriven** – vit bakgrund, blå accent, diagram och nyckeltal i fokus, tät men ordnad. Ingen rörelse. För statistik och uppföljning.

**cinematisk** – nästan svart bakgrund, guldaccent, mycket stora tal och rubriker, dramaturgi med avsnittsbilder. Uttrycksfull rörelse. För konferens-keynotes. Jämför: en spektakulär keynote där varje bild är ett ögonblick.

Välj ett uttryck per presentation. Blanda inte.

## Typografi

- Två typsnitt högst: ett för rubriker, ett för brödtext (ofta samma familj). Skriptet skriver dem i temat så att hela presentationen kan bytas i PowerPoint (Design > Varianter > Teckensnitt).
- Typsnitt som inte finns i alla Office-installationer ersätts av skriptet (med varning) – annars byter PowerPoint ut dem på mottagarens dator.
- Storlekar (16:9, visning på skärm): rubrik 28–40 pt, brödtext 18–24 pt, stora tal 60–160 pt, källa och sidfot 12 pt. Aldrig under 18 pt för text som ska läsas under presentationen.
- Vänsterjustera brödtext. Undvik versaler i längre text, kursiv i stora mängder och understrykning som inte är länk.
- Radlängd under cirka 60 tecken; radavstånd 1,1–1,2 för rubriker, 1,2–1,35 för brödtext.

## Färg och kontrast

- En accentfärg för det viktiga; övrigt i neutrala toner. Accenten ska betyda något (markerad stapel, nyckeltal, aktiv punkt).
- Kontrast enligt WCAG 2.2: 4,5:1 för text, 3:1 för stor text (minst 18 pt, eller 14 pt fet) och för grafiska objekt som behövs för förståelsen. Skriptet kontrollerar temat och väljer läsbar textfärg på färgade ytor.
- Mörk bakgrund (cinematisk, kreativ) fungerar i mörka salar och på skärm, sämre i ljusa rum och vid utskrift – fråga om lokalen.
- Information får aldrig bäras av enbart färg: komplettera med etikett, position eller mönster.

## Mallar och teman

- Organisationens mall eller Brand Kit går före uttrycken. Bygg i så fall i mallen (PowerPoint) eller översätt profilen till en profil-JSON för skriptet.
- Skriptet använder layouten "Endast rubrik" för alla bilder, så att varje bild har en riktig rubrikplatshållare (skärmläsare, dispositionsvy, Zoom-funktioner).
- Exempel på profil: se skillen `grafisk-profil` (Exempelkommun, fiktiv). Använd aldrig en verklig organisations logotyp eller profil utan att användaren tillhandahållit den och har rätt att använda den.
