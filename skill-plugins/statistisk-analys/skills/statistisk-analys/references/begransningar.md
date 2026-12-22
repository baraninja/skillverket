# Begränsningar för AI-stöd i statistisk analys

## Vad AI-stödet kan göra bra
- Föreslå och motivera metod utifrån fråga och datatyp.
- Skriva och köra analyskod (när kodexekvering finns) och förklara utdata.
- Tolka tabeller, test och regressionsresultat och hitta vanliga tolkningsfel.
- Formulera resultat i klarspråk med rätt förbehåll.
- Ta fram analysplaner och kod som användaren kan köra själv.

## Vad AI-stödet inte ska göra på egen hand
- **Räkna i huvudet.** Språkmodeller räknar inte tillförlitligt. Statistiska resultat utan verktyg blir gissningar som ser exakta ut.
- **Hitta på resultat** – medelvärden, p-värden, KI eller koefficienter som inte finns i underlaget eller har beräknats.
- **Dra kausala slutsatser** från observationsdata utan design.
- **Ersätta statistisk granskning** inför viktiga beslut.
- **Avgöra röjanderisk** inför publicering.

## Kända felrisker
- **Påhittad precision:** rimliga men felaktiga siffror med många decimaler.
- **Fel test för datatypen** (t.ex. t-test på andelar med små antal, oberoende test på parade data).
- **Övertolkning av p-värden** och signifikans som "bevis".
- **Glömda multipla jämförelser** vid många kommuner, nyckeltal eller undergrupper.
- **Fel tolkning av oddskvoter** som relativa risker.
- **Inferens på totalundersökningar** utan förklaring av perspektivet.
- **Missade tidsseriebrott** och definitionsändringar.
- **Inläsningsfel i kod** – decimalkomma, semikolon, teckenkodning, saknade värden som läses som tal.
- **Tyst borttagna observationer** vid saknade värden i regressionsmodeller (redovisa n).

## Användaren behöver därför
- Kontrollera att koden kördes på rätt data och att antalet observationer stämmer.
- Låta en statistikkunnig granska metod och tolkning inför beslut.
- Pröva resultatens rimlighet mot verksamhetskunskap.
