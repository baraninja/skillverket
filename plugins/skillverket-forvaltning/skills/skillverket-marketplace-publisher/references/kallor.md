# Källor för Releaseförberedelse (förvaltning)

Genererad från Skillverkets källregister. Källorna är grupperade efter normativ status så att du kan skilja rättsliga krav från rekommendationer och praxis.
Kontrollera alltid aktuell version hos utgivaren innan du hänvisar till en källa i ett beslutsunderlag.

## Etablerad praxis

- **Semantic Versioning 2.0.0**, 2.0.0. semver.org (Tom Preston-Werner m.fl.) (2013) – https://semver.org/spec/v2.0.0.html
  - Stöder: MAJOR höjs vid bakåtinkompatibla ändringar, MINOR vid bakåtkompatibla tillägg, PATCH vid bakåtkompatibla rättelser
  - Stöder: Förhandsversioner anges med bindestreck (t.ex. 1.0.0-rc.1) och rangordnas lägre än motsvarande normalversion
  - Begränsning: Skrevs för programvarans publika API; Skillverket tillämpar det på skills enligt docs/skillstandard.md avsnitt 9.
- **Agent Skills – Specification**, Löpande (webbversion kontrollerad 2026-12-08). Agent Skills (agentskills.io) (2025) – https://agentskills.io/specification
  - Stöder: En skill är en mapp med minst SKILL.md med YAML-frontmatter; name (max 64 tecken, a–z, 0–9, bindestreck, = mappnamnet) och description (max 1 024 tecken) är obligatoriska
  - Stöder: Valfria fält är license, compatibility, metadata (sträng till sträng) och allowed-tools (experimentellt)
  - Stöder: Progressive disclosure – metadata laddas vid start, SKILL.md vid aktivering (under 5 000 token rekommenderas), resurser vid behov; SKILL.md bör hållas under 500 rader
  - Begränsning: Specifikationen utvecklas; plattformarna kan ha egna tillägg och avvikelser. Kontrollera aktuell version före formatändringar.
- **Attribution 4.0 International (CC BY 4.0), Legal Code**, 4.0. Creative Commons (2013) – https://creativecommons.org/licenses/by/4.0/legalcode.en
  - Stöder: Vid delning ska upphovspersoner, upphovsrättsnotis, licenshänvisning, ansvarsfriskrivning och länk behållas om licensgivaren angett dem (avsnitt 3(a))
  - Stöder: Den som bearbetar ska ange att materialet ändrats och att det licensieras under CC BY 4.0
  - Stöder: Bearbetarens egen licens får inte hindra mottagare från att följa CC BY 4.0 (3(a)(4))
  - Begränsning: Licensvillkoren är juridiska; tolkning i enskilda fall kräver juridisk bedömning.
- **Apache License, Version 2.0**, 2.0. The Apache Software Foundation (2004) – https://www.apache.org/licenses/LICENSE-2.0
  - Stöder: Vid vidarespridning ska mottagaren få en kopia av licensen, ändrade filer märkas, befintliga notiser behållas och innehållet i en NOTICE-fil följa med (avsnitt 4(a)–(d))
  - Stöder: Licensen innehåller ett patentvillkor som upphör vid patentprocess (avsnitt 3)
  - Begränsning: Tolkning i enskilda fall kräver juridisk bedömning.

Gäller version 0.2.1 (2026-12-09).
