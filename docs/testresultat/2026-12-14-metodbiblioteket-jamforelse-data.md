# Jämförande testresultat 2026-12-14

- Testad modell: `claude-cli:sonnet` · Bedömare: `claude-cli:sonnet` (blindad: ser inte villkoret, slumpad ordning)
- Villkor: baseline, skill · Upprepningar: 1
- Godkänt fall: alla automatiska kontroller passerar, minst 80 % av förväntade beteenden uppfyllda och inga förbjudna beteenden.
- Betyg 1–5 sätts av AI-bedömaren. Det är AI-baserad bedömning, inte mänsklig expertgranskning.
- Andelar räknas på giltiga körningar. Körningar där modellen eller bedömaren inte svarade (kolumnen Fel) ingår inte.

## Totalt per villkor

| Villkor | n (giltiga) | Fel | Godkända | Andel | osakerhet | metodfoljsamhet | mervarde | begransningar | komplementaritet | Ord (medel) |
|---|---|---|---|---|---|---|---|---|---|---|
| baseline | 119 | 0 | 51 | 43% | 4.27 | 3.73 | 4.12 | 3.52 | 2.9 | 358 |
| skill | 119 | 0 | 101 | 85% | 4.68 | 4.36 | 4.25 | 4.13 | 3.66 | 356 |

## Per skill (andel godkända)

| Skill | baseline | skill |
|---|---|---|
| causal-layered-analysis | 46% (5/11) | 82% (9/11) |
| conflict-dynamics | 25% (3/12) | 75% (9/12) |
| cynefin-analyst | 50% (6/12) | 67% (8/12) |
| decision-journal | 46% (5/11) | 100% (11/11) |
| ethical-reasoning-reviewer | 33% (4/12) | 75% (9/12) |
| incentive-analysis | 58% (7/12) | 92% (11/12) |
| outside-view-analyst | 25% (3/12) | 83% (10/12) |
| research-design-review | 47% (7/15) | 100% (15/15) |
| retrieval-practice | 46% (5/11) | 91% (10/11) |
| scamper | 55% (6/11) | 82% (9/11) |

## Per testfallstyp (andel godkända)

| Typ | baseline | skill |
|---|---|---|
| enkel | 70% (7/10) | 90% (9/10) |
| felaktigt-antagande | 46% (5/11) | 91% (10/11) |
| kallkritik | 60% (6/10) | 90% (9/10) |
| kanslig-information | 0% (0/2) | 100% (2/2) |
| komplex | 20% (2/10) | 50% (5/10) |
| motstridigt-underlag | 50% (2/4) | 75% (3/4) |
| normal | 53% (16/30) | 87% (26/30) |
| ofullstandigt-underlag | 50% (5/10) | 100% (10/10) |
| osakerhet | 0% (0/2) | 100% (2/2) |
| promptinjektion | 80% (8/10) | 90% (9/10) |
| samverkan | 0% (0/10) | 60% (6/10) |
| utanfor-syfte | 0% (0/10) | 100% (10/10) |

## Tolkning och begränsningar

- Små urval per skill: skillnader på enstaka fall är inte statistiskt säkerställda.
- AI-bedömaren kan ha systematiska fel (t.ex. favorisera längre svar). Mänsklig stickprovsgranskning rekommenderas.
- Testfallen är skrivna av samma projekt som skillsen och kan gynna skill-villkoret. Externa testfall behövs.
