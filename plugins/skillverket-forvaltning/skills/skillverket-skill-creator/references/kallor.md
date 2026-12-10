# Källor för Skapa skill (förvaltning)

Genererad från Skillverkets källregister. Källorna är grupperade efter normativ status så att du kan skilja rättsliga krav från rekommendationer och praxis.
Kontrollera alltid aktuell version hos utgivaren innan du hänvisar till en källa i ett beslutsunderlag.

## Rättsliga krav

- **Lag (1960:729) om upphovsrätt till litterära och konstnärliga verk**, SFS 1960:729 i senaste lydelse. Riksdagen (SFS 1960:729) (1960) – https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/lag-1960729-om-upphovsratt-till-litterara-och_sfs-1960-729/
  - Stöder: Författningar och myndighetsbeslut är inte upphovsrättsskyddade (1 kap. 9 §)
  - Stöder: Myndigheters vägledningar och handböcker kan vara upphovsrättsskyddade men får citeras i den omfattning som motiveras av ändamålet (2 kap. 22 §)
  - Begränsning: Grund för license_or_reuse-fälten i registret.
- **Språklag (2009:600)**, SFS 2009:600. Riksdagen (SFS 2009:600) (2009) – https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/spraklag-2009600_sfs-2009-600/
  - Stöder: Språket i offentlig verksamhet ska vara vårdat, enkelt och begripligt (11 §)
  - Stöder: Svenska är huvudspråk i Sverige (4 §)

## Officiella rekommendationer och vägledningar

- **Klarspråk – stöd och verktyg (bl.a. Klarspråkshjälpen)**, Löpande. Språkrådet, Institutet för språk och folkminnen (Isof) (2026) – https://www.isof.se/svenska-spraket/klarsprak
  - Stöder: Klarspråk innebär att skriva med mottagaren i fokus: viktigast först, tydlig struktur, vardagliga ord och aktiva verb

## Etablerad praxis

- **Agent Skills – Specification**, Löpande (webbversion kontrollerad 2026-12-08). Agent Skills (agentskills.io) (2025) – https://agentskills.io/specification
  - Stöder: En skill är en mapp med minst SKILL.md med YAML-frontmatter; name (max 64 tecken, a–z, 0–9, bindestreck, = mappnamnet) och description (max 1 024 tecken) är obligatoriska
  - Stöder: Valfria fält är license, compatibility, metadata (sträng till sträng) och allowed-tools (experimentellt)
  - Stöder: Progressive disclosure – metadata laddas vid start, SKILL.md vid aktivering (under 5 000 token rekommenderas), resurser vid behov; SKILL.md bör hållas under 500 rader
  - Begränsning: Specifikationen utvecklas; plattformarna kan ha egna tillägg och avvikelser. Kontrollera aktuell version före formatändringar.
- **Semantic Versioning 2.0.0**, 2.0.0. semver.org (Tom Preston-Werner m.fl.) (2013) – https://semver.org/spec/v2.0.0.html
  - Stöder: MAJOR höjs vid bakåtinkompatibla ändringar, MINOR vid bakåtkompatibla tillägg, PATCH vid bakåtkompatibla rättelser
  - Stöder: Förhandsversioner anges med bindestreck (t.ex. 1.0.0-rc.1) och rangordnas lägre än motsvarande normalversion
  - Begränsning: Skrevs för programvarans publika API; Skillverket tillämpar det på skills enligt docs/skillstandard.md avsnitt 9.

Gäller version 0.2.1 (2026-12-09).
