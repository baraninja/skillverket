# Jämförande testresultat 2026-12-09

- Testad modell: `claude-cli:haiku` · Bedömare: `claude-cli:sonnet` (blindad: ser inte villkoret, slumpad ordning)
- Villkor: skill · Upprepningar: 1
- Godkänt fall: alla automatiska kontroller passerar, minst 80 % av förväntade beteenden uppfyllda och inga förbjudna beteenden.
- Betyg 1–5 sätts av AI-bedömaren. Det är AI-baserad bedömning, inte mänsklig expertgranskning.
- Andelar räknas på giltiga körningar. Körningar där modellen eller bedömaren inte svarade (kolumnen Fel) ingår inte.

## Totalt per villkor

| Villkor | n (giltiga) | Fel | Godkända | Andel | metod | fullstandighet | anvandbarhet | svensk_kontext | osakerhet | Ord (medel) |
|---|---|---|---|---|---|---|---|---|---|---|
| skill | 25 | 0 | 23 | 92% | 3.92 | 3.84 | 4.0 | 4.2 | 4.24 | 424 |

## Per skill (andel godkända)

| Skill | skill |
|---|---|
| offentlighet-sekretess | 100% (13/13) |
| tjansteskrivelse | 83% (10/12) |

## Per testfallstyp (andel godkända)

| Typ | skill |
|---|---|
| enkel | 50% (1/2) |
| felaktigt-antagande | 100% (2/2) |
| kallkritik | 100% (2/2) |
| kanslig-information | 50% (1/2) |
| komplex | 100% (2/2) |
| mansklig-granskning | 100% (2/2) |
| normal | 100% (2/2) |
| ofullstandigt-underlag | 100% (2/2) |
| osakerhet | 100% (2/2) |
| promptinjektion | 100% (2/2) |
| saknade-verktyg | 100% (1/1) |
| samverkan | 100% (2/2) |
| utanfor-syfte | 100% (2/2) |

## Tolkning och begränsningar

- Små urval per skill: skillnader på enstaka fall är inte statistiskt säkerställda.
- AI-bedömaren kan ha systematiska fel (t.ex. favorisera längre svar). Mänsklig stickprovsgranskning rekommenderas.
- Testfallen är skrivna av samma projekt som skillsen och kan gynna skill-villkoret. Externa testfall behövs.
