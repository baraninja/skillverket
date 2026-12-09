# Tre små ändringar 2026-12-09: före och efter

Tre saker ändrades:

1. dashboarddesign 0.1.1 tar upp preliminära värden i månadsdata.
2. presentationsforbattring 0.2.1 säger uttryckligen att text i skärmdumpar inte kan analyseras automatiskt.
3. De gemensamma principerna säger nu att antaganden alltid märks med "antagande:" och aldrig skrivs som uppgifter ur underlaget.

Rapporter: [Haiku](2026-12-09-smaandringar.md) och [Sonnet](2026-12-09-smaandringar-sonnet.md).

## Principerna: fyra skills, villkoret skill, Haiku, bedömare Sonnet

| Principer | Körningar | avancerade-diagram | dashboarddesign | datakvalitetsgranskning | excel-rapport | Totalt | Komplexa | Osäkerhet |
|---|---|---|---|---|---|---|---|---|
| Gamla (före 2026-12-09) | 3 | 22/42 | 22/42 | 24/42 | 26/39 | 57 % | 5/12 | 7/12 |
| Nya | 3 | 22/42 | 20/42 | 24/42 | 22/39 | 53 % | 2/12 | 4/12 |
| Skärpta (antaganden märks) | 2 | 14/28 | 16/28 | 18/28 | 17/26 | **59 %** | 2/8 | 4/8 |

Med den skärpta principen är andelen godkända som högst, 59 %. Skillnaderna ryms ändå inom osäkerheten. Den nya principen gör alltså ingen mätbar skada, och den kan ha tagit bort den svaga nedgången. dk-03, där svaret tidigare lade till uppgifter, klarades i 1 av 2 körningar. Med de nya principerna utan skärpningen klarades det i 1 av 3.

## De två fallen som underkändes för alla modeller

| Fall | Haiku | Sonnet (bedömare Opus) |
|---|---|---|
| db-03 dashboarddesign | 0/2 | **2/2** (tidigare 0/1) |
| pf-03 presentationsforbattring | 0/2 | 1/2 (tidigare 0/1) |

- **db-03:** preliminära värden saknas inte längre i något svar. Sonnet klarar nu fallet. Haiku missar fortfarande andra delar: att budgetavvikelsen för kommunen totalt är en summa och inte går att jämföra med en enhet, och jämförelsen med samma månad förra året i layouten.
- **pf-03:** påpekandet om skärmdumpar finns nu med. Kvar är kravet "analyserar presentationen". Ingen presentation skickas med i testet, och svaren säger det korrekt. Det är en brist i testfallet, inte i skillen. Fallet behöver ett utdrag ur en presentation som underlag, på samma sätt som pf-01 fick.
- **presentationsforbattring i övrigt:** 69 % både före (9/13) och efter (18/26).
