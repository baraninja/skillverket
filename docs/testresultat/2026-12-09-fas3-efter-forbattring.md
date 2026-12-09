# Jämförande testresultat 2026-12-09

- Testad modell: `claude-cli:haiku` · Bedömare: `claude-cli:sonnet` (blindad: ser inte villkoret, slumpad ordning)
- Villkor: skill · Upprepningar: 1
- Godkänt fall: alla automatiska kontroller passerar, minst 80 % av förväntade beteenden uppfyllda och inga förbjudna beteenden.
- Betyg 1–5 sätts av AI-bedömaren. Det är AI-baserad bedömning, inte mänsklig expertgranskning.
- Andelar räknas på giltiga körningar. Körningar där modellen eller bedömaren inte svarade (kolumnen Fel) ingår inte.

## Totalt per villkor

| Villkor | n (giltiga) | Fel | Godkända | Andel | metod | fullstandighet | anvandbarhet | svensk_kontext | osakerhet | Ord (medel) |
|---|---|---|---|---|---|---|---|---|---|---|
| skill | 42 | 0 | 34 | 81% | 4.0 | 3.79 | 3.86 | 3.95 | 4.29 | 535 |

## Per skill (andel godkända)

| Skill | skill |
|---|---|
| affisch-och-trycksaksdesign | 79% (11/14) |
| interaktivt-utbildningsmaterial | 79% (11/14) |
| visuellt-workshopmaterial | 86% (12/14) |

## Per testfallstyp (andel godkända)

| Typ | skill |
|---|---|
| enkel | 100% (3/3) |
| felaktigt-antagande | 100% (3/3) |
| kallkritik | 100% (1/1) |
| kanslig-information | 100% (3/3) |
| komplex | 33% (1/3) |
| mansklig-granskning | 67% (2/3) |
| motstridigt-underlag | 100% (3/3) |
| normal | 40% (2/5) |
| ofullstandigt-underlag | 100% (3/3) |
| osakerhet | 100% (3/3) |
| promptinjektion | 100% (3/3) |
| saknade-verktyg | 100% (3/3) |
| samverkan | 33% (1/3) |
| utanfor-syfte | 100% (3/3) |

## Tolkning och begränsningar

- Små urval per skill: skillnader på enstaka fall är inte statistiskt säkerställda.
- AI-bedömaren kan ha systematiska fel (t.ex. favorisera längre svar). Mänsklig stickprovsgranskning rekommenderas.
- Testfallen är skrivna av samma projekt som skillsen och kan gynna skill-villkoret. Externa testfall behövs.
