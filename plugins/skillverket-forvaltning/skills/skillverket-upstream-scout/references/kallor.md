# Källor för Upstream-bevakning (förvaltning)

Genererad från Skillverkets källregister. Källorna är grupperade efter normativ status så att du kan skilja rättsliga krav från rekommendationer och praxis.
Kontrollera alltid aktuell version hos utgivaren innan du hänvisar till en källa i ett beslutsunderlag.

## Etablerad praxis

- **Agent Skills – Specification**, Löpande (webbversion kontrollerad 2026-12-08). Agent Skills (agentskills.io) (2025) – https://agentskills.io/specification
  - Stöder: En skill är en mapp med minst SKILL.md med YAML-frontmatter; name (max 64 tecken, a–z, 0–9, bindestreck, = mappnamnet) och description (max 1 024 tecken) är obligatoriska
  - Stöder: Valfria fält är license, compatibility, metadata (sträng till sträng) och allowed-tools (experimentellt)
  - Stöder: Progressive disclosure – metadata laddas vid start, SKILL.md vid aktivering (under 5 000 token rekommenderas), resurser vid behov; SKILL.md bör hållas under 500 rader
  - Begränsning: Specifikationen utvecklas; plattformarna kan ha egna tillägg och avvikelser. Kontrollera aktuell version före formatändringar.
- **SPDX License List**, 3.29.0. SPDX (Linux Foundation) (2026-09-16) – https://spdx.org/licenses/
  - Stöder: Standardiserade licensidentifierare, t.ex. CC-BY-4.0, CC-BY-SA-4.0, CC-BY-NC-4.0, CC0-1.0, Apache-2.0 och MIT
  - Begränsning: Listan anger identifierare och licenstexter, inte kompatibilitet mellan licenser. NOASSERTION (används av GitHubs API) definieras inte på listsidan.
- **No License – Choose a License**, Webbsida kontrollerad 2026-12-08. GitHub, Inc. (choosealicense.com) – https://choosealicense.com/no-permission/
  - Stöder: Verk utan licens omfattas av upphovsrätt; att koden är publik eller kan forkas på GitHub ger ingen rätt att kopiera, sprida eller bearbeta den
  - Stöder: Rimliga vägar är att be upphovspersonen lägga till en licens, avstå eller förhandla fram tillstånd
  - Begränsning: Amerikansk utgångspunkt men samma huvudregel gäller enligt svensk upphovsrättslag (1960:729). Inte juridisk rådgivning.
- **OWASP Top 10 for LLM Applications 2025**, 2025. OWASP GenAI Security Project (2024-11-18) – https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/
  - Stöder: Prompt injection är den främsta säkerhetsrisken för LLM-applikationer (LLM01:2025)
  - Stöder: 2025-listan lade till bl.a. system prompt leakage och vector/embedding weaknesses
  - Begränsning: Uppdateras årligen; kontrollera ny version.
- **OWASP Top 10 for Agentic Applications for 2026**, 2026 (ASI01–ASI10). OWASP GenAI Security Project (Agentic Security Initiative) (2025-12-09) – https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/
  - Stöder: De främsta riskerna för AI-agenter inkluderar kapning av agentens mål (ASI01), missbruk av verktyg (ASI02) och identitets- och behörighetsmissbruk (ASI03)
  - Begränsning: Fullständig lista ska läsas på källan; ny version kan komma 2027.

Gäller version 0.2.1 (2026-12-09).
