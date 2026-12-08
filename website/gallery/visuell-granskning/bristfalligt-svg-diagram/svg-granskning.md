# Visuell granskning: bristfalligt-diagram.svg

**Sammanfattning:** 5 kritiska, 10 viktiga, 1 förbättringar. Textmått är uppskattade – kontrollera mot en rendering.

| Id | Prioritet | Kategori | Problem | Åtgärd | Kriterium |
|---|---|---|---|---|---|
| S001 | kritiskt | kontrast | Kontrast 1,32:1 för text #FFFFFF på #F0E442 (krav 4,5:1) – 1 textelement, t.ex. "93,5". | Mörka texten (t.ex. #595959 eller mörkare på vitt) eller byt bakgrund. | WCAG 2.2 1.4.3 |
| S002 | kritiskt | kontrast | Kontrast 1,74:1 för text #C4C4C4 på #FFFFFF (krav 4,5:1) – 4 textelement, t.ex. "85 %". | Mörka texten (t.ex. #595959 eller mörkare på vitt) eller byt bakgrund. | WCAG 2.2 1.4.3 |
| S003 | kritiskt | kontrast | Kontrast 1,92:1 för text #BBBBBB på #FFFFFF (krav 4,5:1) – 1 textelement, t.ex. "Andel nöjda brukare, procent. ". | Mörka texten (t.ex. #595959 eller mörkare på vitt) eller byt bakgrund. | WCAG 2.2 1.4.3 |
| S004 | kritiskt | kontrast | Kontrast 2,17:1 för text #B0B0B0 på #FFFFFF (krav 4,5:1) – 6 textelement, t.ex. "Norra stadsdelen". | Mörka texten (t.ex. #595959 eller mörkare på vitt) eller byt bakgrund. | WCAG 2.2 1.4.3 |
| S005 | kritiskt | diagram | Staplarna utgår från axelvärdet 85 i stället för 0 (trunkerad värdeaxel). | Börja värdeaxeln på noll i stapeldiagram, eller byt till punkt-/linjediagram med tydligt markerad axelbrytning. | UK Analysis Function: Data visualisation: charts |
| S006 | viktigt | tillgänglighet | SVG:n saknar <title> (och aria-label). | Lägg till <title> som första barn med en kort beskrivning, och role="img" + aria-labelledby. | WCAG 2.2 1.1.1 |
| S007 | viktigt | geometri | Texterna "Norra stadsdelen" och "Östra stadsdelen" överlappar (ca 8 %). | Flytta etiketterna, förkorta dem, rotera kategorietiketter eller byt till liggande staplar. |  |
| S008 | viktigt | geometri | Texterna "Östra stadsdelen" och "Södra stadsdelen" överlappar (ca 8 %). | Flytta etiketterna, förkorta dem, rotera kategorietiketter eller byt till liggande staplar. |  |
| S009 | viktigt | geometri | Texterna "Södra stadsdelen" och "Västra stadsdelen" överlappar (ca 12 %). | Flytta etiketterna, förkorta dem, rotera kategorietiketter eller byt till liggande staplar. |  |
| S010 | viktigt | geometri | Texterna "Västra stadsdelen" och "Centrala staden" överlappar (ca 9 %). | Flytta etiketterna, förkorta dem, rotera kategorietiketter eller byt till liggande staplar. |  |
| S011 | viktigt | typografi | 5 textelement är mindre än 12 px vid avsedd storlek (minst 9,0 px), t.ex. "85 %". | Öka teckenstorleken; diagramtext bör vara minst 12 px (gärna 14 px) vid publicerad storlek. |  |
| S012 | viktigt | kontrast | Kontrast 3,40:1 för text #FFFFFF på #2CA02C (krav 4,5:1) – 2 textelement, t.ex. "91,2". | Mörka texten (t.ex. #595959 eller mörkare på vitt) eller byt bakgrund. | WCAG 2.2 1.4.3 |
| S013 | viktigt | tillgänglighet | Färger som kan förväxlas vid nedsatt färgseende: #D62728/#2CA02C (deuteranopi, ΔE 7,3) | Byt till en färgblindsäker palett (t.ex. Okabe–Ito) och komplettera med direktetiketter. | WCAG 2.2 1.4.1 |
| S014 | viktigt | kontrast | Grafiska objekt med låg kontrast mot bakgrunden: #F0E442 (1,32:1) | Grafiska objekt som bär information behöver minst 3:1 mot bakgrunden, eller en mörkare kontur. | WCAG 2.2 1.4.11 |
| S015 | viktigt | statistik | Ingen källangivelse hittades i grafiken. | Lägg till en källrad (producent, tabell, år/uttagsdatum) nederst. |  |
| S016 | förbättring | tillgänglighet | SVG:n saknar <desc>. | Lägg till <desc> med diagrammets huvudbudskap och var data finns (eller en datatabell bredvid). | WCAG 2.2 1.1.1 |

## Siffror (10)

- 85 % (text "85 %")
- 90 % (text "90 %")
- 95 % (text "95 %")
- 100 % (text "100 %")
- 88,4 (text "88,4")
- 91,2 (text "91,2")
- 86,9 (text "86,9")
- 93,5 (text "93,5")
- 90,1 (text "90,1")
- 89,0 (text "89,0")
