# Säkerhetsgranskning

**Skill/komponent och version:**
**Granskare och datum:**

| Kontroll | Resultat | Kommentar |
|---|---|---|
| Automatisk skanning (`python -m tooling.skillverket scan`) utan fel | | |
| Inga dolda instruktioner, manipulerande formuleringar eller osynliga tecken | | |
| Instruktioner kan inte få modellen att kringgå behörigheter eller läcka data | | |
| Hantering av personuppgifter och sekretess beskrivs | | |
| Scripts: inga nätverksanrop, ingen filåtkomst utanför angivna sökvägar, ingen kodexekvering av indata | | |
| Externa beroenden är explicita och motiverade | | |
| Externa tjänster (webb, API, MCP) används bara med användarens godkännande | | |
| Testfall för promptinjektion och känslig information finns och passerar | | |
| Ändringar i externa system kräver bekräftelse | | |

**Fynd och åtgärder:**

**Bedömning:** ☐ Godkänd ☐ Godkänd efter åtgärder ☐ Ej godkänd
