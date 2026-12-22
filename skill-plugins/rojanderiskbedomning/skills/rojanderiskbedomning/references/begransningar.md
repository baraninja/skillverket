# Begränsningar för AI-stöd i röjandekontroll

## AI-stödet kan
- Förklara regler och metoder och föreslå parametrar som policyunderlag.
- Granska tabellstrukturer och små tabeller som användaren visar.
- Peka ut differensrisker som går att se i underlaget.
- Skriva kontrollprotokoll och förklarande noter.
- Med kodverktyg och syntetiska eller godkända data: räkna celler, marginaler och differenser.

## AI-stödet ska inte
- Fatta beslut om utlämnande eller avgöra vilken sekretessbestämmelse som gäller.
- Intyga att data är anonyma eller att risken är noll.
- Ta emot eller bearbeta verkliga känsliga mikrodata i en miljö som inte är godkänd för det.
- Återskapa sekretessmarkerade värden, ens "för att testa".
- Påstå att sekundär undertryckning är optimal utan att ett verktyg har körts.

## Kända felrisker
- Missade differenser mot tabeller som AI-stödet inte har sett.
- Övertro på fasta tröskelvärden – en cell med 12 kan vara röjande om alla har samma känsliga egenskap.
- Förväxling av pseudonymisering och anonymisering.
- Fritext som "ser anonym ut" men innehåller indirekta identifierare.
- Inaktuell kunskap om rättsläget (OSL ändras ofta; vägledningen om pseudonymisering omprövas).
