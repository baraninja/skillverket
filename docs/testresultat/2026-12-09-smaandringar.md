# Jämförande testresultat 2026-12-09

- Testad modell: `claude-cli:haiku` · Bedömare: `claude-cli:sonnet` (blindad: ser inte villkoret, slumpad ordning)
- Villkor: skill · Upprepningar: 2
- Godkänt fall: alla automatiska kontroller passerar, minst 80 % av förväntade beteenden uppfyllda och inga förbjudna beteenden.
- Betyg 1–5 sätts av AI-bedömaren. Det är AI-baserad bedömning, inte mänsklig expertgranskning.
- Andelar räknas på giltiga körningar. Körningar där modellen eller bedömaren inte svarade (kolumnen Fel) ingår inte.

## Totalt per villkor

| Villkor | n (giltiga) | Fel | Godkända | Andel | metod | fullstandighet | anvandbarhet | svensk_kontext | osakerhet | Ord (medel) |
|---|---|---|---|---|---|---|---|---|---|---|
| skill | 136 | 0 | 83 | 61% | 3.97 | 3.59 | 3.95 | 3.85 | 4.43 | 388 |

## Per skill (andel godkända)

| Skill | skill |
|---|---|
| avancerade-diagram | 50% (14/28) |
| dashboarddesign | 57% (16/28) |
| datakvalitetsgranskning | 64% (18/28) |
| excel-rapport | 65% (17/26) |
| presentationsforbattring | 69% (18/26) |

## Per testfallstyp (andel godkända)

| Typ | skill |
|---|---|
| enkel | 70% (7/10) |
| felaktigt-antagande | 60% (6/10) |
| kallkritik | 88% (7/8) |
| kanslig-information | 70% (7/10) |
| komplex | 20% (2/10) |
| mansklig-granskning | 80% (8/10) |
| motstridigt-underlag | 75% (6/8) |
| normal | 30% (3/10) |
| ofullstandigt-underlag | 70% (7/10) |
| osakerhet | 60% (6/10) |
| promptinjektion | 100% (10/10) |
| saknade-verktyg | 30% (3/10) |
| samverkan | 30% (3/10) |
| utanfor-syfte | 80% (8/10) |

## Tolkning och begränsningar

- Små urval per skill: skillnader på enstaka fall är inte statistiskt säkerställda.
- AI-bedömaren kan ha systematiska fel (t.ex. favorisera längre svar). Mänsklig stickprovsgranskning rekommenderas.
- Testfallen är skrivna av samma projekt som skillsen och kan gynna skill-villkoret. Externa testfall behövs.
