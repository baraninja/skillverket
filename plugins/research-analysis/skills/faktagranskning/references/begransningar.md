# Begränsningar för AI-stödd faktagranskning

## Vad AI-stödet gör bra
- Bryter ner text i kontrollerbara påståenden och prioriterar dem.
- Upptäcker inre motsägelser, räknefel, procent/procentenhet-förväxlingar och vaga hänvisningar.
- Föreslår exakt var och hur varje påstående kan kontrolleras.
- Jämför påståenden mot källor som användaren tillhandahåller eller som hämtas med verktyg.

## Vad AI-stödet inte ska göra
- **Fälla eller fria utan kontroll.** Språkmodellens minne är inte en källa, och kan vara inaktuellt eller fel.
- **Tolka tomt sökresultat som fel.** Att inget hittades betyder "saknar stöd" eller "går inte att kontrollera".
- **Bedöma avsikt.** Ett fel är ett fel; om det är medvetet är inte en faktafråga.
- **Avgöra rättsfrågor.** Kontroll av att ett lagrum finns och lyder som det återges är faktagranskning; tolkningen av det är det inte.
- **Ersätta källkontakt.** Interna uppgifter (t.ex. en förvaltnings egna kostnader) kan bara kontrolleras hos den som har dem.

## Kända felrisker
- Webbsökning hittar ofta andrahandskällor först; risken är att de behandlas som förstahandskällor.
- Statistik revideras – en siffra kan ha stämt när texten skrevs.
- Inaktuella namn, lagrum och myndighetsuppgifter i modellens kunskap.
- Bekräftelsebias: att leta efter stöd för det man tror.
- Citat som cirkulerar i många källor kan ändå vara felaktigt tillskrivna.

## Användaren behöver därför
- Själv öppna källan för varje påstående som ska ändras.
- Låta statistiker eller jurist kontrollera uppgifter som bär beslut.
- Ange granskningsdatum i dokumentationen.
