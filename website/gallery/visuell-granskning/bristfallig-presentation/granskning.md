# Visuell granskning: bristfallig.pptx

Granskat 6 bilder med `granska_pptx.py` (strukturell kontroll med python-pptx). Visuell kontroll av förhandsvisningen behövs för det som inte går att mäta.

**Sammanfattning:** 7 kritiska, 14 viktiga, 13 förbättringar.

## Kritiskt (7)

| Id | Bild | Element | Problem | Åtgärd | Kriterium |
|---|---|---|---|---|---|
| F001 | alla | – | Befolkning hela kommunen 2025: underlaget anger 41 822, presentationen visar "40 855" (bild 6, Tabell befolkning (tabellrad 5)); "41 228" (bild 6, Tabell befolkning (tabellrad 5)); "+0,9 %" (bild 6, Tabell befolkning (tabellrad 5)). | Rätta siffran eller ange varför den skiljer sig. Källa: Exempelkommunens befolkningsregister (fiktivt). |  |
| F002 | 1 | Subtitle 2 | Kontrast 1,67:1 mellan text #C8C8C8 och bakgrund #FFFFFF (krav 3,0:1 för stor text) – "Exempelkommun – fiktiva siffror för demo". | Mörka texten eller ljusa bakgrunden (eller tvärtom) tills kravet nås. Kontrollera med kontrast.py. | WCAG 2.2 1.4.3 |
| F003 | 3 | Diagram nöjdhet | Värdeaxeln börjar på 89 i ett stapel-/ytdiagram (trunkerad axel). | Låt axeln börja på noll – stapelns längd tolkas som värdet. Vill du visa små skillnader: använd linje- eller prickdiagram och markera axelbrytningen. | UK Analysis Function: Data visualisation: charts |
| F004 | 4 | Påstående A / Påstående B | Texter överlappar (ca 34 % av den mindre textytan). | Flytta isär rutorna eller korta texten så att de inte ligger på varandra. |  |
| F005 | 4 | Kort utanför | Kontrast 1,44:1 mellan text #FFFFFF och bakgrund #FFD166 (krav 3,0:1 för stor text) – "Kostnaden per invånare: 52 400 kr (+3,4 ". | Mörka texten eller ljusa bakgrunden (eller tvärtom) tills kravet nås. Kontrollera med kontrast.py. | WCAG 2.2 1.4.3 |
| F006 | 5 | Gul platta | Kontrast 1,32:1 mellan text #FFFFFF och bakgrund #F0E442 (krav 3,0:1 för stor text) – "Totalt 2,9 mdkr". | Mörka texten eller ljusa bakgrunden (eller tvärtom) tills kravet nås. Kontrollera med kontrast.py. | WCAG 2.2 1.4.3 |
| F007 | 5 | Cirkeldiagram kostnader | Andelarna i cirkeldiagrammet summerar till 104,0 %. | Kontrollera data – delarna i ett cirkeldiagram ska utgöra en helhet (100 %). |  |

## Viktigt (14)

| Id | Bild | Element | Problem | Åtgärd | Kriterium |
|---|---|---|---|---|---|
| F008 | alla | – | 15 tal saknar motsvarighet i källunderlaget, t.ex. "12 %" (bild 4, Påstående B), "+3,4 procentenheter" (bild 4, Kort utanför), "2,9 mdkr" (bild 5, Gul platta), "12 345" (bild 6, Tabell befolkning (tabellrad 2)). | Kontrollera varje tal mot källan (se faktagranskning) eller lägg till det i underlaget. |  |
| F009 | 2 | – | Bilden saknar rubrik i rubrikplatshållaren. | Ge varje bild en unik, beskrivande rubrik i rubrikplatshållaren (kan döljas visuellt vid behov). Skärmläsare och navigering använder den. | WCAG 2.2 2.4.2/2.4.6 (tillämpat på bilder) |
| F010 | 2 | – | Mycket text på bilden (219 ord). | Dela upp bilden, flytta detaljer till talaranteckningar eller en bilaga. |  |
| F011 | 3 | Diagram nöjdhet | Diagram saknar alternativtext. | Skriv alt-text som återger budskapet (för diagram: huvudslutsatsen och var data finns), eller markera som dekorativ. | WCAG 2.2 1.1.1 |
| F012 | 3 | Diagram nöjdhet | Seriefärger som kan förväxlas vid nedsatt färgseende: #D62728/#2CA02C (deuteranopi, ΔE 7,3) | Byt till en färgblindsäker palett (t.ex. Okabe–Ito) och använd direktetiketter. | WCAG 2.2 1.4.1, 1.4.11 |
| F013 | 3 | Diagram nöjdhet | Ingen källangivelse hittades på bilden med diagrammet. | Ange källa (producent, tabell, uttagsdatum) i en rad under diagrammet. | Statistikvisualisering: källa och fotnoter |
| F014 | 4 | – | Bilden saknar rubrik i rubrikplatshållaren. | Ge varje bild en unik, beskrivande rubrik i rubrikplatshållaren (kan döljas visuellt vid behov). Skärmläsare och navigering använder den. | WCAG 2.2 2.4.2/2.4.6 (tillämpat på bilder) |
| F015 | 4 | Kort utanför | Elementet sticker delvis utanför bildytan. | Flytta eller förminska elementet så att det ligger innanför bildens kanter och marginaler. |  |
| F016 | 4 | Fotnot | Text i 9,0 pt (under 12 pt). | Öka teckenstorleken. Riktvärde: brödtext minst 18 pt, källor och fotnoter minst 12 pt. |  |
| F017 | 4 | Fotnot | Kontrast 4,48:1 mellan text #777777 och bakgrund #FFFFFF (krav 4,5:1) – "Not: uppgifterna är preliminära och kan ". | Mörka texten eller ljusa bakgrunden (eller tvärtom) tills kravet nås. Kontrollera med kontrast.py. | WCAG 2.2 1.4.3 |
| F018 | 5 | Cirkeldiagram kostnader | Diagram saknar alternativtext. | Skriv alt-text som återger budskapet (för diagram: huvudslutsatsen och var data finns), eller markera som dekorativ. | WCAG 2.2 1.1.1 |
| F019 | 5 | Cirkeldiagram kostnader | Seriefärger som kan förväxlas vid nedsatt färgseende: #4F81BD/#8064A2 (protanopi, ΔE 8,7), #9BBB59/#F79646 (protanopi, ΔE 6,3) | Byt till en färgblindsäker palett (t.ex. Okabe–Ito) och använd direktetiketter. | WCAG 2.2 1.4.1, 1.4.11 |
| F020 | 5 | Cirkeldiagram kostnader | Ingen källangivelse hittades på bilden med diagrammet. | Ange källa (producent, tabell, uttagsdatum) i en rad under diagrammet. | Statistikvisualisering: källa och fotnoter |
| F021 | 6 | Tabell befolkning | Tabellen har ingen markerad rubrikrad. | Markera första raden som rubrikrad (Tabelldesign › Rubrikrad). | WCAG 2.2 1.3.1 |

## Förbättring (13)

| Id | Bild | Element | Problem | Åtgärd | Kriterium |
|---|---|---|---|---|---|
| F022 | alla | – | 9 olika teckenstorlekar: 9, 12, 16, 20, 22, 24, 32, 36, 44 | Använd en typskala med få steg (t.ex. 40/28/20/14 pt). |  |
| F023 | 2 | Rubrikliknande text | Stycke i versaler: "SAMMANFATTNING AV ÅRETS ARBETE OCH VIKTIGA HÄNDELS". | Använd gemener med versal inledning – versaler är svårare att läsa i längre text. |  |
| F024 | 2 | Brödtext | Långa rader (upp till ca 117 tecken). | Sikta på högst 60–80 tecken per rad: smalna av textrutan eller dela i spalter. |  |
| F025 | 3 | Diagram nöjdhet | Serierna skiljs bara åt med färg och förklaring. | Överväg direktetiketter vid linjerna/staplarna – det minskar ögonrörelser och beroende av färg. | WCAG 2.2 1.4.1 |
| F026 | 4 | Fotnot / Påstående A | Nästan samma vänsterkant men inte exakt (1,4 pt skillnad). | Linjera elementen mot samma vänsterkant eller stödlinje i gridet. |  |
| F027 | 4 | Fotnot / Påstående B | Nästan samma vänsterkant men inte exakt (4,3 pt skillnad). | Linjera elementen mot samma vänsterkant eller stödlinje i gridet. |  |
| F028 | 4 | Påstående A / Påstående B | Nästan samma vänsterkant men inte exakt (2,9 pt skillnad). | Linjera elementen mot samma vänsterkant eller stödlinje i gridet. |  |
| F029 | 4 | Kort utanför / Påstående A | Nästan samma överkant men inte exakt (3,6 pt skillnad). | Linjera elementen mot samma överkant eller stödlinje i gridet. |  |
| F030 | 4 | – | Läsordningen följer inte den visuella ordningen (uppifrån och ned, vänster till höger). | Kontrollera läsordningen. Föreslagen ordning: Rubrik (textruta) → Påstående A → Påstående B → Kort utanför → Fotnot | WCAG 2.2 1.3.2 |
| F031 | 5 | Foto stadshus | Alt-texten är kort eller generisk: "image.png". | Beskriv vad bilden visar och varför den finns på bilden. | WCAG 2.2 1.1.1 |
| F032 | 5 | Title 1 / Cirkeldiagram kostnader | Nästan samma vänsterkant men inte exakt (5,8 pt skillnad). | Linjera elementen mot samma vänsterkant eller stödlinje i gridet. |  |
| F033 | 5 | Cirkeldiagram kostnader | Cirkeldiagram med 8 delar. | Använd ett sorterat stapeldiagram när delarna är fler än 5–6. |  |
| F034 | 5 | Title 1 | Rubriken ligger 15,8 pt / 8,2 pt från rubrikpositionen på övriga bilder med layouten "Title Only". | Använd layoutens rubrikplatshållare utan att flytta den (Återställ bild). |  |

## Siffror i presentationen

34 tal hittades (årtal undantagna). Kontrollera dem mot källan, se `faktagranskning`.

- bild 4, Påstående A: **78 procent** – …Andelen invånare som är nöjda med servicen har ökat till 78 procent.…
- bild 4, Påstående B: **41 dagar** – …Handläggningstiden för bygglov minskade till 41 dagar i snitt, en minskning med …
- bild 4, Påstående B: **12 %** – …ör bygglov minskade till 41 dagar i snitt, en minskning med 12 %.…
- bild 4, Kort utanför: **52 400 kr** – …Kostnaden per invånare: 52 400 kr (+3,4 procentenheter)…
- bild 4, Kort utanför: **+3,4 procentenheter** – …Kostnaden per invånare: 52 400 kr (+3,4 procentenheter)…
- bild 5, Gul platta: **2,9 mdkr** – …Totalt 2,9 mdkr…
- bild 6, Tabell befolkning (tabellrad 2): **12 345** – …Norra | 12 345 | 12 870 | +4,3 %…
- bild 6, Tabell befolkning (tabellrad 2): **12 870** – …Norra | 12 345 | 12 870 | +4,3 %…
- bild 6, Tabell befolkning (tabellrad 2): **+4,3 %** – …Norra | 12 345 | 12 870 | +4,3 %…
- bild 6, Tabell befolkning (tabellrad 3): **8 100** – …Södra | 8 100 | 7 950 | −1,9 %…
- bild 6, Tabell befolkning (tabellrad 3): **7 950** – …Södra | 8 100 | 7 950 | −1,9 %…
- bild 6, Tabell befolkning (tabellrad 3): **−1,9 %** – …Södra | 8 100 | 7 950 | −1,9 %…
- bild 6, Tabell befolkning (tabellrad 4): **20 410** – …Centrum | 20 410 | 20 408 | 0,0 %…
- bild 6, Tabell befolkning (tabellrad 4): **20 408** – …Centrum | 20 410 | 20 408 | 0,0 %…
- bild 6, Tabell befolkning (tabellrad 4): **0,0 %** – …Centrum | 20 410 | 20 408 | 0,0 %…
- bild 6, Tabell befolkning (tabellrad 5): **40 855** – …Hela kommunen | 40 855 | 41 228 | +0,9 %…
- bild 6, Tabell befolkning (tabellrad 5): **41 228** – …Hela kommunen | 40 855 | 41 228 | +0,9 %…
- bild 6, Tabell befolkning (tabellrad 5): **+0,9 %** – …Hela kommunen | 40 855 | 41 228 | +0,9 %…
