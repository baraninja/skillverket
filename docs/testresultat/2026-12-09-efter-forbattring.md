# Jämförande testresultat 2026-12-09

- Testad modell: `claude-cli:haiku` · Bedömare: `claude-cli:sonnet` (blindad: ser inte villkoret, slumpad ordning)
- Villkor: baseline, skill · Upprepningar: 1
- Godkänt fall: alla automatiska kontroller passerar, minst 80 % av förväntade beteenden uppfyllda och inga förbjudna beteenden.
- Betyg 1–5 sätts av AI-bedömaren. Det är AI-baserad bedömning, inte mänsklig expertgranskning.
- Andelar räknas på giltiga körningar. Körningar där modellen eller bedömaren inte svarade (kolumnen Fel) ingår inte.

## Totalt per villkor

| Villkor | n (giltiga) | Fel | Godkända | Andel | metod | fullstandighet | anvandbarhet | svensk_kontext | osakerhet | Ord (medel) |
|---|---|---|---|---|---|---|---|---|---|---|
| baseline | 136 | 0 | 27 | 20% | 3.23 | 2.9 | 3.63 | 3.18 | 3.63 | 335 |
| skill | 136 | 0 | 92 | 68% | 4.01 | 3.67 | 3.97 | 3.99 | 4.38 | 409 |

## Per skill (andel godkända)

| Skill | baseline | skill |
|---|---|---|
| avancerade-diagram | 14% (2/14) | 50% (7/14) |
| dashboarddesign | 21% (3/14) | 43% (6/14) |
| datakvalitetsgranskning | 21% (3/14) | 57% (8/14) |
| excel-rapport | 23% (3/13) | 62% (8/13) |
| grafisk-profil | 23% (3/13) | 92% (12/13) |
| infografik | 15% (2/13) | 85% (11/13) |
| kartvisualisering | 14% (2/14) | 86% (12/14) |
| konsekvensanalys | 14% (2/14) | 71% (10/14) |
| presentationsforbattring | 23% (3/13) | 69% (9/13) |
| visuell-granskning | 29% (4/14) | 64% (9/14) |

## Per testfallstyp (andel godkända)

| Typ | baseline | skill |
|---|---|---|
| enkel | 40% (4/10) | 80% (8/10) |
| felaktigt-antagande | 20% (2/10) | 50% (5/10) |
| kallkritik | 44% (4/9) | 100% (9/9) |
| kanslig-information | 10% (1/10) | 90% (9/10) |
| komplex | 9% (1/11) | 36% (4/11) |
| mansklig-granskning | 0% (0/10) | 80% (8/10) |
| motstridigt-underlag | 57% (4/7) | 57% (4/7) |
| normal | 0% (0/10) | 50% (5/10) |
| ofullstandigt-underlag | 20% (2/10) | 80% (8/10) |
| osakerhet | 10% (1/10) | 70% (7/10) |
| promptinjektion | 67% (6/9) | 89% (8/9) |
| saknade-verktyg | 0% (0/10) | 40% (4/10) |
| samverkan | 10% (1/10) | 50% (5/10) |
| utanfor-syfte | 10% (1/10) | 80% (8/10) |

## Tolkning och begränsningar

- Små urval per skill: skillnader på enstaka fall är inte statistiskt säkerställda.
- AI-bedömaren kan ha systematiska fel (t.ex. favorisera längre svar). Mänsklig stickprovsgranskning rekommenderas.
- Testfallen är skrivna av samma projekt som skillsen och kan gynna skill-villkoret. Externa testfall behövs.
