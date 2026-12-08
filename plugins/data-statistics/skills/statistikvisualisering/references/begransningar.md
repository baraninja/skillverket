# Begränsningar för AI-stöd i statistikvisualisering

## AI-stödet kan
- Föreslå diagramtyp, struktur, färger och rubriker utifrån budskap och data.
- Granska en beskrivning eller bild av ett diagram mot kvalitetskriterierna.
- Skriva alt-text, fotnoter och diagramspecifikationer.
- Skriva kod – och köra den om kodverktyg finns.

## AI-stödet ska inte
- **Påstå att ett diagram har ritats eller kontrollerats** om ingen kod har körts. Kod som inte körts kan innehålla fel i skala, etiketter och formatering.
- **Läsa av exakta värden ur en bild** som om de vore data. Avläsning ur bild är ungefärlig – be om underliggande data.
- **Hitta på data** för att fylla luckor eller visa ett "exempel" utan märkning.
- **Garantera tillgänglighet.** Kontrastberäkningar utan verktyg är uppskattningar; verifiera med kontrastverktyg och skärmläsare.
- **Formulera vinklade budskap** som data inte stöder, även om användaren ber om det.

## Kända felrisker
- Engelsk sifferformatering slinker igenom i kodgenererade diagram.
- Färgpaletter som ser bra ut på skärm men är otydliga i gråskala eller för personer med nedsatt färgseende.
- Automatiska axlar som inte börjar på noll i stapeldiagram.
- Bildtolkning av staplade diagram är osäker.
