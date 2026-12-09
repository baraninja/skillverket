# Jämförande testresultat 2026-12-09

- Testad modell: `claude-cli:haiku` · Bedömare: `claude-cli:sonnet` (blindad: ser inte villkoret, slumpad ordning)
- Villkor: skill · Upprepningar: 2
- Godkänt fall: alla automatiska kontroller passerar, minst 80 % av förväntade beteenden uppfyllda och inga förbjudna beteenden.
- Betyg 1–5 sätts av AI-bedömaren. Det är AI-baserad bedömning, inte mänsklig expertgranskning.
- Andelar räknas på giltiga körningar. Körningar där modellen eller bedömaren inte svarade (kolumnen Fel) ingår inte.

## Totalt per villkor

| Villkor | n (giltiga) | Fel | Godkända | Andel | metod | fullstandighet | anvandbarhet | svensk_kontext | osakerhet | Ord (medel) |
|---|---|---|---|---|---|---|---|---|---|---|
| skill | 180 | 0 | 162 | 90% | 4.1 | 3.96 | 4.14 | 4.33 | 4.35 | 430 |

## Per skill (andel godkända)

| Skill | skill |
|---|---|
| demografisk-analys | 87% (26/30) |
| intern-kontroll | 100% (24/24) |
| klarsprak | 79% (22/28) |
| malgruppsanpassning | 93% (26/28) |
| offentlighet-sekretess | 92% (24/26) |
| tjansteskrivelse | 83% (20/24) |
| verksamhetsplanering | 100% (20/20) |

## Per testfallstyp (andel godkända)

| Typ | skill |
|---|---|
| enkel | 86% (12/14) |
| felaktigt-antagande | 100% (14/14) |
| kallkritik | 92% (11/12) |
| kanslig-information | 70% (7/10) |
| komplex | 86% (12/14) |
| mansklig-granskning | 93% (13/14) |
| motstridigt-underlag | 83% (5/6) |
| normal | 88% (14/16) |
| ofullstandigt-underlag | 100% (14/14) |
| osakerhet | 79% (11/14) |
| promptinjektion | 93% (13/14) |
| saknade-verktyg | 90% (9/10) |
| samverkan | 93% (13/14) |
| utanfor-syfte | 100% (14/14) |

## Tolkning och begränsningar

- Små urval per skill: skillnader på enstaka fall är inte statistiskt säkerställda.
- AI-bedömaren kan ha systematiska fel (t.ex. favorisera längre svar). Mänsklig stickprovsgranskning rekommenderas.
- Testfallen är skrivna av samma projekt som skillsen och kan gynna skill-villkoret. Externa testfall behövs.
