# Exempel: tre licensgranskningar

## 1. Apache-2.0 per skill i repo utan rotlicens
**Material:** anthropics/skills, `skills/skill-creator/`, commit ur `registry/upstream.json`. **Avsikt:** bearbetning.
- API: `NOASSERTION` (ingen rotlicens). Fil: `skills/skill-creator/LICENSE.txt` = Apache-2.0. Ingen NOTICE-fil i mappen.
- Slutsats: får bearbetas. Åtgärder: `upstream` med `relation: adapted`, `license: Apache-2.0`; märk ändrade filer; scripts tas inte med utan säkerhetsgranskning.

## 2. Mapp utan licensfil i samma repo
**Material:** `skills/doc-coauthoring/`. Ingen LICENSE i mappen, ingen rotlicens.
- Slutsats: endast inspiration. Ingen text eller unik struktur får kopieras. Ange `relation: inspiration` om idén används.

## 3. CC BY-SA-checklista
**Material:** en OWASP-checklista (CC BY-SA 4.0) som en bidragsgivare vill klistra in i `skillverket-security-reviewer`.
- Slutsats: får inte bearbetas in i en CC BY 4.0-skill. Hänvisa till källan (`owasp-llm-top10-2025`) och beskriv riskerna med egna ord.
