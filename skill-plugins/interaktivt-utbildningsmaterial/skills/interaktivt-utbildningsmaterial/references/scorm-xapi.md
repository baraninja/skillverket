# SCORM och xAPI – när modulen ska in i en lärplattform

Läs när beställaren vill lägga modulen i en lärplattform (LMS) och få resultat registrerade.

## Kort om formaten

- **SCORM** är ett äldre paketformat från ADL (Advanced Distributed Learning). Innehållet läggs i en zip-fil med en manifestfil, och lärplattformen visar innehållet och tar emot resultat via ett JavaScript-gränssnitt som plattformen tillhandahåller.
- **xAPI** (Experience API) är ADL:s nyare specifikation. Innehållet skickar lärandehändelser ("statements") över nätverket till en Learning Record Store. Specifikationen finns öppet i ADL:s GitHub-arkiv (version 2.0).

## Varför skillen inte bygger sådana paket

1. **Spårning är själva syftet.** Båda formaten finns för att registrera vem som gjort vad. Skillens moduler är byggda för att inte spåra och inte göra nätverksanrop.
2. **Går inte att verifiera här.** Ett paket fungerar först när det har provats i organisationens egen lärplattform. Plattformarna stöder olika versioner och tolkar dem olika.
3. **Personuppgifter.** Resultat kopplade till namngivna medarbetare är personuppgifter. Behandlingen kräver rättslig grund, information till medarbetarna och ett beslut om lagring och gallring – det avgör organisationen, inte en mall.

## Vad du kan göra i stället

- **Utan spårning:** lägg HTML-filen på intranätet eller som en sida i lärplattformen (många plattformar kan visa en webbsida eller en fil).
- **Med registrering av genomförande:** låt lärplattformen registrera att deltagaren öppnat eller markerat modulen som klar, med plattformens egna funktioner.
- **Med paket:** be lärplattformens förvaltare om plattformens verktyg eller mall för SCORM eller xAPI, och använd modulens HTML och textversion som innehåll. Testa paketet i plattformen innan det används skarpt, och dokumentera hur resultaten behandlas.

Påstå aldrig att en modul är SCORM- eller xAPI-kompatibel utan att den har testats i den aktuella plattformen.
