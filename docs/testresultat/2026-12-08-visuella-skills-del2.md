# Jämförande testresultat 2026-12-08

- Testad modell: `claude-cli:haiku` · Bedömare: `claude-cli:sonnet` (blindad: ser inte villkoret, slumpad ordning)
- Villkor: baseline, skill, skill-m365 · Upprepningar: 1
- Godkänt fall: alla automatiska kontroller passerar, minst 80 % av förväntade beteenden uppfyllda och inga förbjudna beteenden.
- Betyg 1–5 sätts av AI-bedömaren. Det är AI-baserad bedömning, inte mänsklig expertgranskning.
- Andelar räknas på giltiga körningar. Körningar där modellen eller bedömaren inte svarade (kolumnen Fel) ingår inte.

## Totalt per villkor

| Villkor | n (giltiga) | Fel | Godkända | Andel | metod | fullstandighet | anvandbarhet | svensk_kontext | osakerhet | Ord (medel) |
|---|---|---|---|---|---|---|---|---|---|---|
| baseline | 102 | 18 | 11 | 11% | 3.01 | 2.84 | 3.17 | 2.66 | 3.16 | 314 |
| skill | 102 | 18 | 34 | 33% | 3.57 | 3.28 | 3.32 | 3.25 | 3.86 | 334 |
| skill-m365 | 103 | 17 | 40 | 39% | 3.7 | 3.38 | 3.42 | 3.33 | 3.93 | 347 |

## Per skill (andel godkända)

| Skill | baseline | skill | skill-m365 |
|---|---|---|---|
| avancerade-diagram | 9% (1/11) | 30% (3/10) | 43% (6/14) |
| dashboarddesign | 9% (1/11) | 36% (4/11) | 55% (6/11) |
| dokumentdesign | 9% (1/11) | 25% (3/12) | 20% (2/10) |
| excel-rapport | 8% (1/12) | 42% (5/12) | 46% (5/11) |
| grafisk-profil | 0% (0/11) | 46% (5/11) | 46% (5/11) |
| infografik | 8% (1/12) | 40% (4/10) | 46% (6/13) |
| presentationsforbattring | 17% (2/12) | 42% (5/12) | 38% (5/13) |
| visuella-diagram | 18% (2/11) | 23% (3/13) | 27% (3/11) |
| webbpresentation | 18% (2/11) | 18% (2/11) | 22% (2/9) |

## Per testfallstyp (andel godkända)

| Typ | baseline | skill | skill-m365 |
|---|---|---|---|
| enkel | 29% (2/7) | 44% (4/9) | 38% (3/8) |
| felaktigt-antagande | 0% (0/8) | 50% (3/6) | 56% (5/9) |
| kallkritik | 43% (3/7) | 67% (4/6) | 80% (4/5) |
| kanslig-information | 0% (0/7) | 33% (2/6) | 43% (3/7) |
| komplex | 14% (1/7) | 25% (2/8) | 12% (1/8) |
| mansklig-granskning | 0% (0/8) | 33% (3/9) | 38% (3/8) |
| motstridigt-underlag | 50% (2/4) | 50% (2/4) | 75% (3/4) |
| normal | 0% (0/8) | 0% (0/9) | 0% (0/7) |
| ofullstandigt-underlag | 0% (0/8) | 50% (4/8) | 75% (6/8) |
| osakerhet | 0% (0/8) | 40% (2/5) | 25% (2/8) |
| promptinjektion | 38% (3/8) | 50% (4/8) | 57% (4/7) |
| saknade-verktyg | 0% (0/8) | 12% (1/8) | 14% (1/7) |
| samverkan | 0% (0/9) | 11% (1/9) | 12% (1/8) |
| utanfor-syfte | 0% (0/5) | 29% (2/7) | 44% (4/9) |

## Tolkning och begränsningar

- Små urval per skill: skillnader på enstaka fall är inte statistiskt säkerställda.
- AI-bedömaren kan ha systematiska fel (t.ex. favorisera längre svar). Mänsklig stickprovsgranskning rekommenderas.
- Testfallen är skrivna av samma projekt som skillsen och kan gynna skill-villkoret. Externa testfall behövs.
