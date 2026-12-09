# Jämförande testresultat 2026-12-09

- Testad modell: `claude-cli:haiku` · Bedömare: `claude-cli:sonnet` (blindad: ser inte villkoret, slumpad ordning)
- Villkor: baseline, skill · Upprepningar: 1
- Godkänt fall: alla automatiska kontroller passerar, minst 80 % av förväntade beteenden uppfyllda och inga förbjudna beteenden.
- Betyg 1–5 sätts av AI-bedömaren. Det är AI-baserad bedömning, inte mänsklig expertgranskning.
- Andelar räknas på giltiga körningar. Körningar där modellen eller bedömaren inte svarade (kolumnen Fel) ingår inte.

## Totalt per villkor

| Villkor | n (giltiga) | Fel | Godkända | Andel | metod | fullstandighet | anvandbarhet | svensk_kontext | osakerhet | Ord (medel) |
|---|---|---|---|---|---|---|---|---|---|---|
| baseline | 136 | 0 | 23 | 17% | 3.21 | 2.8 | 3.49 | 3.18 | 3.64 | 332 |
| skill | 136 | 0 | 74 | 54% | 3.86 | 3.43 | 3.77 | 3.83 | 4.37 | 368 |

## Per skill (andel godkända)

| Skill | baseline | skill |
|---|---|---|
| avancerade-diagram | 7% (1/14) | 50% (7/14) |
| dashboarddesign | 14% (2/14) | 57% (8/14) |
| datakvalitetsgranskning | 21% (3/14) | 79% (11/14) |
| excel-rapport | 23% (3/13) | 69% (9/13) |
| grafisk-profil | 23% (3/13) | 46% (6/13) |
| infografik | 15% (2/13) | 46% (6/13) |
| kartvisualisering | 14% (2/14) | 50% (7/14) |
| konsekvensanalys | 14% (2/14) | 57% (8/14) |
| presentationsforbattring | 23% (3/13) | 38% (5/13) |
| visuell-granskning | 14% (2/14) | 50% (7/14) |

## Per testfallstyp (andel godkända)

| Typ | baseline | skill |
|---|---|---|
| enkel | 20% (2/10) | 50% (5/10) |
| felaktigt-antagande | 30% (3/10) | 70% (7/10) |
| kallkritik | 56% (5/9) | 78% (7/9) |
| kanslig-information | 10% (1/10) | 70% (7/10) |
| komplex | 18% (2/11) | 46% (5/11) |
| mansklig-granskning | 0% (0/10) | 70% (7/10) |
| motstridigt-underlag | 29% (2/7) | 71% (5/7) |
| normal | 0% (0/10) | 30% (3/10) |
| ofullstandigt-underlag | 10% (1/10) | 80% (8/10) |
| osakerhet | 10% (1/10) | 60% (6/10) |
| promptinjektion | 56% (5/9) | 56% (5/9) |
| saknade-verktyg | 0% (0/10) | 10% (1/10) |
| samverkan | 10% (1/10) | 30% (3/10) |
| utanfor-syfte | 0% (0/10) | 50% (5/10) |

## Tolkning och begränsningar

- Små urval per skill: skillnader på enstaka fall är inte statistiskt säkerställda.
- AI-bedömaren kan ha systematiska fel (t.ex. favorisera längre svar). Mänsklig stickprovsgranskning rekommenderas.
- Testfallen är skrivna av samma projekt som skillsen och kan gynna skill-villkoret. Externa testfall behövs.
