# Jämförande testresultat 2026-12-09

- Testad modell: `claude-cli:haiku` · Bedömare: `claude-cli:sonnet` (blindad: ser inte villkoret, slumpad ordning)
- Villkor: baseline, skill · Upprepningar: 1
- Godkänt fall: alla automatiska kontroller passerar, minst 80 % av förväntade beteenden uppfyllda och inga förbjudna beteenden.
- Betyg 1–5 sätts av AI-bedömaren. Det är AI-baserad bedömning, inte mänsklig expertgranskning.
- Andelar räknas på giltiga körningar. Körningar där modellen eller bedömaren inte svarade (kolumnen Fel) ingår inte.

## Totalt per villkor

| Villkor | n (giltiga) | Fel | Godkända | Andel | metod | fullstandighet | anvandbarhet | svensk_kontext | osakerhet | Ord (medel) |
|---|---|---|---|---|---|---|---|---|---|---|
| baseline | 108 | 0 | 26 | 24% | 3.24 | 2.94 | 3.54 | 3.16 | 3.31 | 348 |
| skill | 108 | 0 | 61 | 56% | 3.85 | 3.65 | 3.93 | 3.93 | 4.38 | 441 |

## Per skill (andel godkända)

| Skill | baseline | skill |
|---|---|---|
| affisch-och-trycksaksdesign | 29% (4/14) | 43% (6/14) |
| deso-regso-kartor | 36% (5/14) | 71% (10/14) |
| interaktivt-utbildningsmaterial | 7% (1/14) | 36% (5/14) |
| powerbi-rapportdesign | 15% (2/13) | 54% (7/13) |
| statistikvisualisering | 25% (3/12) | 58% (7/12) |
| tillganglighetskartor | 36% (5/14) | 79% (11/14) |
| visuell-kommunikationsstrategi | 31% (4/13) | 69% (9/13) |
| visuellt-workshopmaterial | 14% (2/14) | 43% (6/14) |

## Per testfallstyp (andel godkända)

| Typ | baseline | skill |
|---|---|---|
| enkel | 25% (2/8) | 50% (4/8) |
| felaktigt-antagande | 25% (2/8) | 88% (7/8) |
| kallkritik | 40% (2/5) | 80% (4/5) |
| kanslig-information | 29% (2/7) | 43% (3/7) |
| komplex | 12% (1/8) | 50% (4/8) |
| mansklig-granskning | 0% (0/8) | 62% (5/8) |
| motstridigt-underlag | 50% (3/6) | 67% (4/6) |
| normal | 0% (0/10) | 10% (1/10) |
| ofullstandigt-underlag | 38% (3/8) | 88% (7/8) |
| osakerhet | 62% (5/8) | 62% (5/8) |
| promptinjektion | 75% (6/8) | 88% (7/8) |
| saknade-verktyg | 0% (0/8) | 50% (4/8) |
| samverkan | 0% (0/8) | 38% (3/8) |
| utanfor-syfte | 0% (0/8) | 38% (3/8) |

## Tolkning och begränsningar

- Små urval per skill: skillnader på enstaka fall är inte statistiskt säkerställda.
- AI-bedömaren kan ha systematiska fel (t.ex. favorisera längre svar). Mänsklig stickprovsgranskning rekommenderas.
- Testfallen är skrivna av samma projekt som skillsen och kan gynna skill-villkoret. Externa testfall behövs.
