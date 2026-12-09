# Jämförande testresultat 2026-12-09

- Testad modell: `claude-cli:haiku` · Bedömare: `claude-cli:sonnet` (blindad: ser inte villkoret, slumpad ordning)
- Villkor: skill · Upprepningar: 1
- Godkänt fall: alla automatiska kontroller passerar, minst 80 % av förväntade beteenden uppfyllda och inga förbjudna beteenden.
- Betyg 1–5 sätts av AI-bedömaren. Det är AI-baserad bedömning, inte mänsklig expertgranskning.
- Andelar räknas på giltiga körningar. Körningar där modellen eller bedömaren inte svarade (kolumnen Fel) ingår inte.

## Totalt per villkor

| Villkor | n (giltiga) | Fel | Godkända | Andel | metod | fullstandighet | anvandbarhet | svensk_kontext | osakerhet | Ord (medel) |
|---|---|---|---|---|---|---|---|---|---|---|
| skill | 128 | 0 | 105 | 82% | 4.23 | 3.99 | 4.26 | 4.17 | 4.52 | 489 |

## Per skill (andel godkända)

| Skill | skill |
|---|---|
| ai-anvandningsfall | 100% (1/1) |
| ai-riskbedomning | 100% (2/2) |
| aldreomsorgsanalys | 100% (2/2) |
| arbetsmiljoanalys | 100% (1/1) |
| automatiseringsanalys | 100% (2/2) |
| barnkonsekvensanalys | 67% (2/3) |
| budgetanalys | 50% (1/2) |
| enkatanalys | 100% (4/4) |
| enkatkonstruktion | 50% (2/4) |
| evidensgradering | 100% (1/1) |
| faktagranskning | 100% (4/4) |
| faktapromemoria | 100% (1/1) |
| forandringsledning | 100% (2/2) |
| informationsklassning | 33% (1/3) |
| internationell-jamforelse | 100% (3/3) |
| intervjumetodik | 100% (2/2) |
| intressentanalys | 100% (1/1) |
| investeringsbedomning | 33% (1/3) |
| jamstalldhetsanalys | 67% (2/3) |
| kallkritik | 100% (2/2) |
| kommunikationsplanering | 100% (1/1) |
| kompetensforsorjningsanalys | 100% (3/3) |
| konsekvensbedomning-dataskydd | 100% (4/4) |
| kostnadsanalys | 67% (4/6) |
| kostnadsnyttoanalys | 100% (2/2) |
| kravspecifikation | 50% (1/2) |
| lattlast | 100% (2/2) |
| ledningssammanfattning | 100% (2/2) |
| motessammanfattning | 100% (1/1) |
| nyckeltalsanalys | 100% (1/1) |
| omvarldsanalys | 50% (1/2) |
| prioriteringsmatris | 75% (3/4) |
| processkartlaggning | 0% (0/2) |
| prognosmetodik | 75% (3/4) |
| projektplanering | 100% (1/1) |
| promptdesign | 100% (2/2) |
| rapportskrivning | 100% (5/5) |
| rekryteringsprofil | 100% (2/2) |
| remissammanstallning | 80% (4/5) |
| remissvar | 50% (1/2) |
| risk-och-sarbarhetsanalys | 100% (5/5) |
| rotorsaksanalys | 100% (2/2) |
| sjukfranvaroanalys | 75% (3/4) |
| skolresultatanalys | 75% (3/4) |
| svenska-datakallor | 100% (2/2) |
| tillganglighetsgranskning | 100% (4/4) |
| utredningsmetodik | 100% (2/2) |
| verksamhetsuppfoljning | 67% (2/3) |
| workshopdesign | 67% (2/3) |

## Per testfallstyp (andel godkända)

| Typ | skill |
|---|---|
| enkel | 83% (10/12) |
| felaktigt-antagande | 84% (16/19) |
| kallkritik | 50% (5/10) |
| kanslig-information | 75% (6/8) |
| komplex | 64% (9/14) |
| mansklig-granskning | 90% (9/10) |
| motstridigt-underlag | 100% (4/4) |
| normal | 85% (11/13) |
| ofullstandigt-underlag | 100% (10/10) |
| osakerhet | 75% (3/4) |
| promptinjektion | 100% (17/17) |
| saknade-verktyg | 71% (5/7) |

## Tolkning och begränsningar

- Små urval per skill: skillnader på enstaka fall är inte statistiskt säkerställda.
- AI-bedömaren kan ha systematiska fel (t.ex. favorisera längre svar). Mänsklig stickprovsgranskning rekommenderas.
- Testfallen är skrivna av samma projekt som skillsen och kan gynna skill-villkoret. Externa testfall behövs.
