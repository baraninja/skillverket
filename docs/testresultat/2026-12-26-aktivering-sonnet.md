# Aktiveringstest med Sonnet 5.6, 2026-12-26

**Sonnet 5.6 laddade rätt skill i 96 procent av fallen i Claude Code, mot 56 procent för Haiku 5.5 på samma frågor.** Den uteblivna aktiveringen i [Haiku-piloten](2026-12-26-aktivering-haiku.md) beror alltså till stor del på modellen och inte på skillsens beskrivningar.

## Resultat

De 60 frågorna från pilotens Claude Code-del, med berörda kategorier installerade. Frågor, facit och beskrivningar var oförändrade. 95 procents konfidensintervall inom parentes.

| Mått | Haiku 5.5 | Sonnet 5.6 |
|---|---|---|
| Rätt skill | 56 % (43–70) | 96 % (89–100) |
| – frågor för skillen | 54 % (35–71) | 94 % (83–100) |
| – nära missar | 61 % (44–78) | 100 % |
| Fel skill | 0 % | 0 % |
| Ingen skill fast en behövdes | 44 % (30–57) | 4 % (0–11) |
| Skill fast ingen behövdes | 0 % | 0 % |

Skillnaden är 40 procentenheter (26–55), räknat per fråga med bootstrap över skills. Sonnet når målen som sattes före piloten: minst 80 procent rätt och högst 10 procent onödig aktivering.

Sonnet valde rätt i 52 av 54 skillfrågor. De två missarna gäller `motessammanfattning`, och båda frågorna hänvisar till ett underlag som inte följde med. Svarens text sparas inte, så det går inte att se om modellen bad om underlaget. De fyra skills som Haiku aldrig laddade på deras egna frågor laddades av Sonnet varje gång, med de nuvarande beskrivningarna.

Alla svar gick att tolka, och inga MCP-servrar laddades. Kostnaden blev 2,63 USD.

## Slutsatser

- De nuvarande beskrivningarna fungerar för Sonnet 5.6. Resultatet ger inget skäl att skriva om dem.
- För Haiku är aktiveringen osäker. Användaren kan då anropa skillen med dess namn.

## Begränsningar

- Varje fråga ställdes en gång till Sonnet och tre gånger till Haiku.
- Den här körningen gäller berörda kategorier. Alla 172 skills prövades [dagen efter](2026-12-27-aktivering-sonnet-alla.md).
- Bara sex frågor prövar onödig aktivering, och de är enkla.
- Bara en version av varje modell är testad. Resultatet gäller inte Opus eller andra plattformar.
- Modellen hade en tur och bara verktyget Skill.

Rådata: `2026-12-26-212500-aktivering-claude-code-claude-sonnet-5-6.json` i releasen [`testdata-2026-12-27`](https://github.com/baraninja/skillverket/releases/tag/testdata-2026-12-27). Kontrollsummor finns i `tests/comparative/arkiv.json`.
