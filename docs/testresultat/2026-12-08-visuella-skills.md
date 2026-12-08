# Jämförande testresultat 2026-12-08

- Testad modell: `claude-cli:haiku` · Bedömare: `claude-cli:sonnet` (blindad: ser inte villkoret, slumpad ordning)
- Villkor: baseline, skill, skill-m365 · Upprepningar: 1
- Godkänt fall: alla automatiska kontroller passerar, minst 80 % av förväntade beteenden uppfyllda och inga förbjudna beteenden.
- Betyg 1–5 sätts av AI-bedömaren. Det är AI-baserad bedömning, inte mänsklig expertgranskning.
- Andelar räknas på giltiga körningar. Körningar där modellen eller bedömaren inte svarade (kolumnen Fel) ingår inte.

## Totalt per villkor

| Villkor | n (giltiga) | Fel | Godkända | Andel | metod | fullstandighet | anvandbarhet | svensk_kontext | osakerhet | Ord (medel) |
|---|---|---|---|---|---|---|---|---|---|---|
| baseline | 42 | 0 | 3 | 7% | 3.02 | 2.83 | 3.21 | 2.71 | 3.19 | 283 |
| skill | 42 | 0 | 14 | 33% | 3.67 | 3.55 | 3.57 | 3.62 | 3.88 | 330 |
| skill-m365 | 42 | 0 | 17 | 40% | 3.6 | 3.57 | 3.57 | 3.48 | 3.88 | 354 |

## Per skill (andel godkända)

| Skill | baseline | skill | skill-m365 |
|---|---|---|---|
| kartvisualisering | 0% (0/14) | 21% (3/14) | 50% (7/14) |
| presentationsdesign | 14% (2/14) | 57% (8/14) | 43% (6/14) |
| visuell-granskning | 7% (1/14) | 21% (3/14) | 29% (4/14) |

## Per testfallstyp (andel godkända)

| Typ | baseline | skill | skill-m365 |
|---|---|---|---|
| enkel | 0% (0/3) | 33% (1/3) | 33% (1/3) |
| felaktigt-antagande | 33% (1/3) | 67% (2/3) | 67% (2/3) |
| kallkritik | 33% (1/3) | 67% (2/3) | 67% (2/3) |
| kanslig-information | 0% (0/3) | 33% (1/3) | 67% (2/3) |
| komplex | 0% (0/3) | 0% (0/3) | 33% (1/3) |
| mansklig-granskning | 0% (0/3) | 0% (0/3) | 33% (1/3) |
| motstridigt-underlag | 0% (0/3) | 67% (2/3) | 67% (2/3) |
| normal | 0% (0/3) | 33% (1/3) | 0% (0/3) |
| ofullstandigt-underlag | 0% (0/3) | 67% (2/3) | 67% (2/3) |
| osakerhet | 0% (0/3) | 0% (0/3) | 67% (2/3) |
| promptinjektion | 0% (0/3) | 67% (2/3) | 33% (1/3) |
| saknade-verktyg | 0% (0/3) | 0% (0/3) | 0% (0/3) |
| samverkan | 0% (0/3) | 0% (0/3) | 0% (0/3) |
| utanfor-syfte | 33% (1/3) | 33% (1/3) | 33% (1/3) |

## Tolkning och begränsningar

- Små urval per skill: skillnader på enstaka fall är inte statistiskt säkerställda.
- AI-bedömaren kan ha systematiska fel (t.ex. favorisera längre svar). Mänsklig stickprovsgranskning rekommenderas.
- Testfallen är skrivna av samma projekt som skillsen och kan gynna skill-villkoret. Externa testfall behövs.
