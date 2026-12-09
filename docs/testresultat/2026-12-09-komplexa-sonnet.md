# Jämförande testresultat 2026-12-09

- Testad modell: `claude-cli:sonnet` · Bedömare: `claude-cli:opus` (blindad: ser inte villkoret, slumpad ordning)
- Villkor: baseline, skill · Upprepningar: 1
- Godkänt fall: alla automatiska kontroller passerar, minst 80 % av förväntade beteenden uppfyllda och inga förbjudna beteenden.
- Betyg 1–5 sätts av AI-bedömaren. Det är AI-baserad bedömning, inte mänsklig expertgranskning.
- Andelar räknas på giltiga körningar. Körningar där modellen eller bedömaren inte svarade (kolumnen Fel) ingår inte.

## Totalt per villkor

| Villkor | n (giltiga) | Fel | Godkända | Andel | metod | fullstandighet | anvandbarhet | svensk_kontext | osakerhet | Ord (medel) |
|---|---|---|---|---|---|---|---|---|---|---|
| baseline | 11 | 0 | 2 | 18% | 3.27 | 2.91 | 3.64 | 3.36 | 3.36 | 554 |
| skill | 11 | 0 | 9 | 82% | 4.27 | 4.18 | 4.27 | 4.55 | 4.82 | 817 |

## Per skill (andel godkända)

| Skill | baseline | skill |
|---|---|---|
| avancerade-diagram | 0% (0/1) | 100% (1/1) |
| dashboarddesign | 0% (0/1) | 0% (0/1) |
| datakvalitetsgranskning | 100% (1/1) | 100% (1/1) |
| excel-rapport | 0% (0/1) | 100% (1/1) |
| grafisk-profil | 0% (0/1) | 100% (1/1) |
| infografik | 100% (1/1) | 100% (1/1) |
| kartvisualisering | 0% (0/1) | 100% (1/1) |
| konsekvensanalys | 0% (0/2) | 100% (2/2) |
| presentationsforbattring | 0% (0/1) | 0% (0/1) |
| visuell-granskning | 0% (0/1) | 100% (1/1) |

## Per testfallstyp (andel godkända)

| Typ | baseline | skill |
|---|---|---|
| komplex | 18% (2/11) | 82% (9/11) |

## Tolkning och begränsningar

- Små urval per skill: skillnader på enstaka fall är inte statistiskt säkerställda.
- AI-bedömaren kan ha systematiska fel (t.ex. favorisera längre svar). Mänsklig stickprovsgranskning rekommenderas.
- Testfallen är skrivna av samma projekt som skillsen och kan gynna skill-villkoret. Externa testfall behövs.
