# Jämförande testresultat 2026-12-09

- Testad modell: `claude-cli:haiku` · Bedömare: `claude-cli:sonnet` (blindad: ser inte villkoret, slumpad ordning)
- Villkor: skill · Upprepningar: 2
- Godkänt fall: alla automatiska kontroller passerar, minst 80 % av förväntade beteenden uppfyllda och inga förbjudna beteenden.
- Betyg 1–5 sätts av AI-bedömaren. Det är AI-baserad bedömning, inte mänsklig expertgranskning.
- Andelar räknas på giltiga körningar. Körningar där modellen eller bedömaren inte svarade (kolumnen Fel) ingår inte.

## Totalt per villkor

| Villkor | n (giltiga) | Fel | Godkända | Andel | metod | fullstandighet | anvandbarhet | svensk_kontext | osakerhet | Ord (medel) |
|---|---|---|---|---|---|---|---|---|---|---|
| skill | 6 | 0 | 4 | 67% | 3.83 | 3.67 | 3.83 | 4.0 | 4.83 | 971 |

## Per skill (andel godkända)

| Skill | skill |
|---|---|
| grafisk-profil | 0% (0/2) |
| presentationsforbattring | 100% (4/4) |

## Per testfallstyp (andel godkända)

| Typ | skill |
|---|---|
| komplex | 50% (2/4) |
| saknade-verktyg | 100% (2/2) |

## Tolkning och begränsningar

- Små urval per skill: skillnader på enstaka fall är inte statistiskt säkerställda.
- AI-bedömaren kan ha systematiska fel (t.ex. favorisera längre svar). Mänsklig stickprovsgranskning rekommenderas.
- Testfallen är skrivna av samma projekt som skillsen och kan gynna skill-villkoret. Externa testfall behövs.
