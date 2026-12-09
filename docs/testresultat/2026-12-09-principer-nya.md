# Jämförande testresultat 2026-12-09

- Testad modell: `claude-cli:haiku` · Bedömare: `claude-cli:sonnet` (blindad: ser inte villkoret, slumpad ordning)
- Villkor: skill · Upprepningar: 2
- Godkänt fall: alla automatiska kontroller passerar, minst 80 % av förväntade beteenden uppfyllda och inga förbjudna beteenden.
- Betyg 1–5 sätts av AI-bedömaren. Det är AI-baserad bedömning, inte mänsklig expertgranskning.
- Andelar räknas på giltiga körningar. Körningar där modellen eller bedömaren inte svarade (kolumnen Fel) ingår inte.

## Totalt per villkor

| Villkor | n (giltiga) | Fel | Godkända | Andel | metod | fullstandighet | anvandbarhet | svensk_kontext | osakerhet | Ord (medel) |
|---|---|---|---|---|---|---|---|---|---|---|
| skill | 110 | 0 | 59 | 54% | 3.98 | 3.67 | 4.01 | 3.94 | 4.34 | 419 |

## Per skill (andel godkända)

| Skill | skill |
|---|---|
| avancerade-diagram | 54% (15/28) |
| dashboarddesign | 50% (14/28) |
| datakvalitetsgranskning | 57% (16/28) |
| excel-rapport | 54% (14/26) |

## Per testfallstyp (andel godkända)

| Typ | skill |
|---|---|
| enkel | 62% (5/8) |
| felaktigt-antagande | 62% (5/8) |
| kallkritik | 75% (6/8) |
| kanslig-information | 62% (5/8) |
| komplex | 25% (2/8) |
| mansklig-granskning | 50% (4/8) |
| motstridigt-underlag | 50% (3/6) |
| normal | 38% (3/8) |
| ofullstandigt-underlag | 62% (5/8) |
| osakerhet | 38% (3/8) |
| promptinjektion | 75% (6/8) |
| saknade-verktyg | 50% (4/8) |
| samverkan | 25% (2/8) |
| utanfor-syfte | 75% (6/8) |

## Tolkning och begränsningar

- Små urval per skill: skillnader på enstaka fall är inte statistiskt säkerställda.
- AI-bedömaren kan ha systematiska fel (t.ex. favorisera längre svar). Mänsklig stickprovsgranskning rekommenderas.
- Testfallen är skrivna av samma projekt som skillsen och kan gynna skill-villkoret. Externa testfall behövs.
