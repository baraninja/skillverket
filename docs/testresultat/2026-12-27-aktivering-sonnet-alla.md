# Aktiveringstest med Sonnet 5.6 och alla 172 skills, 2026-12-27

**Sonnet 5.6 laddade rätt skill i 94 procent av fallen med alla 172 skills installerade, räknat på två omgångar (96 och 93 procent).** Med bara [berörda kategorier](2026-12-26-aktivering-sonnet.md) installerade blev det 96 procent. Skillnaden ryms inom slumpen, trots att Claude Code kortar beskrivningarna till ungefär 70–100 tecken när allt är installerat.

## Resultat

De 60 frågorna från pilotens Claude Code-del, med oförändrade frågor, facit och beskrivningar. 95 procents konfidensintervall inom parentes. Siffrorna för Haiku kommer från [piloten](2026-12-26-aktivering-haiku.md).

| Mått | Haiku 5.5, alla | Sonnet 5.6, kategorier | Sonnet 5.6, alla |
|---|---|---|---|
| Omgångar | 3 | 1 | 2 |
| Rätt skill | 43 % (31–56) | 96 % (89–100) | 94 % (88–99) |
| – frågor för skillen | 44 % (31–58) | 94 % (83–100) | 93 % (83–100) |
| – nära missar | 41 % (20–63) | 100 % | 97 % (92–100) |
| Fel skill | 2 % (0–5) | 0 % | 0 % |
| Ingen skill fast en behövdes | 55 % (42–67) | 4 % (0–11) | 6 % (1–12) |
| Skill fast ingen behövdes | 0 % | 0 % | 0 % |

Skillnaden mellan alla skills och berörda kategorier är −2 procentenheter (−6 till +2) för Sonnet, räknat per fråga med bootstrap över skills. Mot Haiku med alla skills är skillnaden 51 procentenheter (39–64). Målen, minst 80 procent rätt och högst 10 procent onödig aktivering, nås i båda omgångarna.

Den andra omgången kördes för att se hur mycket svaren varierar. Sonnet laddade aldrig fel skill. Alla sex missar av 108 var att ingen skill laddades:

| Fråga | Kategorier | Alla, omgång 1 | Alla, omgång 2 |
|---|---|---|---|
| `motessammanfattning-p4` | miss | miss | miss |
| `motessammanfattning-p1` | miss | rätt | miss |
| `konsekvensanalys-p1` | rätt | miss | rätt |
| `budgetanalys-p4` | rätt | rätt | miss |
| `competing-hypotheses-analyst-g1` | rätt | rätt | miss |

Bara `motessammanfattning-p4` missades varje gång. Båda frågorna om mötessammanfattning hänvisar till ett underlag som inte följde med. De tre övriga missades en gång av två.

## Kostnad

Omgångarna kostade 3,66 och 3,65 USD. Den första gick 0,16 över sitt tak på 3,50, eftersom de sista anropen redan pågick när taket nåddes. Alla 60 frågor är besvarade. Råfilen är ändå märkt som stoppad, eftersom verktyget då inte skilde på de två fallen. Det är rättat.

Skillistan återanvändes inte ur cachen mellan anropen. Räkna därför med den högre siffran i torrkörningens uppskattning för delen `claude-code`.

## Slutsatser

- För Sonnet 5.6 finns inget i resultatet som talar för att skriva om beskrivningarna, inte heller för den som installerar allt.
- Rådet att bara installera det man behöver är viktigast för mindre modeller.

## Begränsningar

- Med alla skills ställdes varje fråga två gånger till Sonnet, med berörda kategorier en gång. En försämring på upp till ungefär sex procentenheter med alla skills kan inte uteslutas.
- Bara sex frågor prövar onödig aktivering, och de är enkla.
- Användarens egna skills och kopplingar var avstängda. Med fler skills kortas beskrivningarna ytterligare.
- Resultatet gäller Claude Code 2.1.358 och en version av varje modell.
- Modellen hade en tur och bara verktyget Skill.

Rådata: `2026-12-27-025635-aktivering-claude-code-claude-sonnet-5-6.json`, `2026-12-27-030156-aktivering-claude-code-claude-sonnet-5-6.json` i releasen [`testdata-2026-12-27`](https://github.com/baraninja/skillverket/releases/tag/testdata-2026-12-27). Kontrollsummor finns i `tests/comparative/arkiv.json`.
