# Omskrivna beskrivningar för fyra skills, 2026-12-26

**De nya beskrivningarna gör att Haiku laddar rätt skill oftare, men fortfarande bara i 18 procent av fallen.** Bättre beskrivningar hjälper alltså, men räcker inte. Provet följer upp [Haiku-piloten](2026-12-26-aktivering-haiku.md), där fyra skills aldrig laddades på sina egna frågor.

## Upplägg

Nuvarande och nya beskrivningar prövades på samma 58 nya frågor i Claude Code, med Haiku 5.5, två upprepningar och två skillistor: berörda kategorier och alla 172 skills. Det blev 464 svar. De nya texterna börjar med när skillen ska användas och säger att den också gäller korta frågor och råd. Texterna, frågorna och beslutsregeln låstes före körningen i `tests/aktivering/omskrivning-2026-12-26.yaml`. Skillverkets publicerade beskrivningar är oförändrade.

## Resultat

| Lista | Mått | Nuvarande | Ny | Skillnad i procentenheter (95 %) |
|---|---|---|---|---|
| Berörda kategorier | Rätt skill, frågor för skillen | 9 % | 28 % | +19 (+9 till +30) |
| Alla 172 | Rätt skill, frågor för skillen | 6 % | 9 % | +2 (−5 till +10) |
| Båda | Rätt skill, frågor för skillen | 8 % | 18 % | +11 (+4 till +19) |
| Båda | Rätt skill, nära missar | 29 % | 38 % | +8 (−4 till +21) |
| Båda | Skill fast ingen behövdes | 0 % | 0 % | 0 |

| Skill, egna frågor | Kategorier: nuvarande | Kategorier: ny | Alla: nuvarande | Alla: ny |
|---|---|---|---|---|
| `budgetanalys` | 30 % | 45 % | 15 % | 15 % |
| `konsekvensanalys` | 0 % | 20 % | 10 % | 15 % |
| `consensus-building` | 0 % | 30 % | 0 % | 5 % |
| `incentive-analysis` | 5 % | 15 % | 0 % | 0 % |

Konfidensintervallen kommer från ett bootstrap över frågor inom varje skill. Kostnaden blev 1,64 USD. Uppskattningen före körningen var högst 1,44 USD. Inga svar var ogiltiga, och kontrollskillen valdes aldrig.

## Beslutsregeln

| Villkor | Utfall |
|---|---|
| Rätt skill ökar och hela intervallet ligger över noll | Uppfyllt för båda listorna tillsammans, men inte för alla 172 skills för sig |
| Nära missar sjunker med högst 10 procentenheter | Uppfyllt, ingen säkerställd skillnad |
| Skill laddas i onödan i högst 10 procent | Uppfyllt |

Regeln angav inte vilken skillista som skulle avgöra. Resultatet redovisas därför för båda.

## Tolkning

- Med alla 172 skills installerade är ingen förbättring säkerställd. Claude Code kortar där varje beskrivning till under 100 tecken.
- Haiku svarar ofta direkt på frågor om råd. Bland frågorna som ledde till att skillen laddades finns flera som ber om ett färdigt resultat, till exempel en uppföljning eller en genomgång. Mönstret är en iakttagelse och inte prövat för sig.
- Fel skill valdes i 6 av 464 svar. Det stora problemet är att ingen skill laddas.

## Begränsningar

- Fyra skills och en modell. Sonnet 5.6 laddade samma fyra skills redan med de nuvarande beskrivningarna, se [jämförelsen](2026-12-26-aktivering-sonnet.md).
- Skillsen valdes för att de gick sämst i piloten. Andelarna är därför inte representativa för hela Skillverket.
- Samma AI skrev frågorna, facit och de nya texterna. Ingen människa har granskat dem.
- Modellen hade en tur och bara verktyget Skill. Testet mäter inte om svaren blev sämre utan skill.

Rådata: `2026-12-26-204102-aktivering-jamforelse-claude-haiku-5-5.json` i releasen [`testdata-2026-12-27`](https://github.com/baraninja/skillverket/releases/tag/testdata-2026-12-27). Kontrollsummor finns i `tests/comparative/arkiv.json`.
