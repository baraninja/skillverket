# Källor för Importera extern skill (förvaltning)

Genererad från Skillverkets källregister. Källorna är grupperade efter normativ status så att du kan skilja rättsliga krav från rekommendationer och praxis.
Kontrollera alltid aktuell version hos utgivaren innan du hänvisar till en källa i ett beslutsunderlag.

## Rättsliga krav

- **Lag (1960:729) om upphovsrätt till litterära och konstnärliga verk**, SFS 1960:729 i senaste lydelse. Riksdagen (SFS 1960:729) (1960) – https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/lag-1960729-om-upphovsratt-till-litterara-och_sfs-1960-729/
  - Stöder: Författningar och myndighetsbeslut är inte upphovsrättsskyddade (1 kap. 9 §)
  - Stöder: Myndigheters vägledningar och handböcker kan vara upphovsrättsskyddade men får citeras i den omfattning som motiveras av ändamålet (2 kap. 22 §)
  - Begränsning: Grund för license_or_reuse-fälten i registret.

## Etablerad praxis

- **SPDX License List**, 3.29.0. SPDX (Linux Foundation) (2026-09-16) – https://spdx.org/licenses/
  - Stöder: Standardiserade licensidentifierare, t.ex. CC-BY-4.0, CC-BY-SA-4.0, CC-BY-NC-4.0, CC0-1.0, Apache-2.0 och MIT
  - Begränsning: Listan anger identifierare och licenstexter, inte kompatibilitet mellan licenser. NOASSERTION (används av GitHubs API) definieras inte på listsidan.
- **Attribution 4.0 International (CC BY 4.0), Legal Code**, 4.0. Creative Commons (2013) – https://creativecommons.org/licenses/by/4.0/legalcode.en
  - Stöder: Vid delning ska upphovspersoner, upphovsrättsnotis, licenshänvisning, ansvarsfriskrivning och länk behållas om licensgivaren angett dem (avsnitt 3(a))
  - Stöder: Den som bearbetar ska ange att materialet ändrats och att det licensieras under CC BY 4.0
  - Stöder: Bearbetarens egen licens får inte hindra mottagare från att följa CC BY 4.0 (3(a)(4))
  - Begränsning: Licensvillkoren är juridiska; tolkning i enskilda fall kräver juridisk bedömning.
- **Apache License, Version 2.0**, 2.0. The Apache Software Foundation (2004) – https://www.apache.org/licenses/LICENSE-2.0
  - Stöder: Vid vidarespridning ska mottagaren få en kopia av licensen, ändrade filer märkas, befintliga notiser behållas och innehållet i en NOTICE-fil följa med (avsnitt 4(a)–(d))
  - Stöder: Licensen innehåller ett patentvillkor som upphör vid patentprocess (avsnitt 3)
  - Begränsning: Tolkning i enskilda fall kräver juridisk bedömning.
- **No License – Choose a License**, Webbsida kontrollerad 2026-12-08. GitHub, Inc. (choosealicense.com) – https://choosealicense.com/no-permission/
  - Stöder: Verk utan licens omfattas av upphovsrätt; att koden är publik eller kan forkas på GitHub ger ingen rätt att kopiera, sprida eller bearbeta den
  - Stöder: Rimliga vägar är att be upphovspersonen lägga till en licens, avstå eller förhandla fram tillstånd
  - Begränsning: Amerikansk utgångspunkt men samma huvudregel gäller enligt svensk upphovsrättslag (1960:729). Inte juridisk rådgivning.
- **OWASP Top 10 for LLM Applications 2025**, 2025. OWASP GenAI Security Project (2024-11-18) – https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/
  - Stöder: Prompt injection är den främsta säkerhetsrisken för LLM-applikationer (LLM01:2025)
  - Stöder: 2025-listan lade till bl.a. system prompt leakage och vector/embedding weaknesses
  - Begränsning: Uppdateras årligen; kontrollera ny version.
- **Agentic AI – Threats and Mitigations**, 1.0. OWASP GenAI Security Project (Agentic Security Initiative) (2025-02) – https://genai.owasp.org/resource/agentic-ai-threats-and-mitigations/
  - Stöder: Agentiska system har särskilda hot som minnesförgiftning, verktygsmissbruk och privilegieeskalering
  - Begränsning: Publiceringsdatum bör bekräftas på sidan.
  - Verifieringsstatus: partially-verified – kontrollera uppgiften.

Gäller version 0.1.1 (2026-12-09).
