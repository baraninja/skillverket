# Aktiveringstest med Sonnet 5.6 och alla 172 skills, 2026-12-27

**Sonnet 5.6 laddade rätt skill i 96 procent av fallen även med alla 172 skills installerade.** Det är samma andel som med bara [berörda kategorier](2026-12-26-aktivering-sonnet.md) installerade, trots att Claude Code då kortar beskrivningarna till ungefär 70–100 tecken.

## Resultat

De 60 frågorna från pilotens Claude Code-del, med oförändrade frågor, facit och beskrivningar. 95 procents konfidensintervall inom parentes. Siffrorna för Haiku kommer från [piloten](2026-12-26-aktivering-haiku.md).

| Mått | Haiku 5.5, alla | Sonnet 5.6, kategorier | Sonnet 5.6, alla |
|---|---|---|---|
| Rätt skill | 43 % (31–56) | 96 % (89–100) | 96 % (91–100) |
| – frågor för skillen | 44 % (31–58) | 94 % (83–100) | 94 % (86–100) |
| – nära missar | 41 % (20–63) | 100 % | 100 % |
| Fel skill | 2 % (0–5) | 0 % | 0 % |
| Ingen skill fast en behövdes | 55 % (42–67) | 4 % (0–11) | 4 % (0–9) |
| Skill fast ingen behövdes | 0 % | 0 % | 0 % |

Skillnaden mellan Sonnets två körningar är 0 procentenheter (−6 till +6), räknat per fråga med bootstrap över skills. Mot Haiku med alla skills är skillnaden 53 procentenheter (41–66). Målen, minst 80 procent rätt och högst 10 procent onödig aktivering, nås.

Sonnet valde rätt i 52 av 54 skillfrågor. De två missarna:

- `motessammanfattning-p4` missades även med berörda kategorier installerade. Frågan hänvisar till ett underlag som inte följde med.
- `konsekvensanalys-p1` besvarades rätt med berörda kategorier installerade. Med en körning per fråga går det inte att skilja en effekt av de kortade beskrivningarna från slump.

`motessammanfattning-p1`, som missades förra gången, blev rätt den här gången.

## Kostnad

Kostnaden blev 3,66 USD, 0,16 över taket på 3,50. Taket nåddes av de sista anropen, som redan pågick. Alla 60 frågor är besvarade. Råfilen är ändå märkt som stoppad, eftersom verktyget då inte skilde på de två fallen. Det är rättat.

Skillistan återanvändes inte ur cachen mellan anropen. Räkna därför med den högre siffran i torrkörningens uppskattning för delen `claude-code`.

## Slutsatser

- För Sonnet 5.6 finns inget i resultatet som talar för att skriva om beskrivningarna, inte heller för den som installerar allt.
- Rådet att bara installera det man behöver är viktigast för mindre modeller.

## Begränsningar

- Varje fråga ställdes en gång till Sonnet och tre gånger till Haiku. En skillnad på upp till ungefär sex procentenheter mellan Sonnets körningar kan inte uteslutas.
- Bara sex frågor prövar onödig aktivering, och de är enkla.
- Användarens egna skills och kopplingar var avstängda. Med fler skills kortas beskrivningarna ytterligare.
- Resultatet gäller Claude Code 2.1.358 och en version av varje modell.
- Modellen hade en tur och bara verktyget Skill.
