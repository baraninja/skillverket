# Jämförande testresultat 2026-12-09

- Testad modell: `claude-cli:haiku` · Bedömare: `claude-cli:sonnet` (blindad: ser inte villkoret, slumpad ordning)
- Villkor: skill · Upprepningar: 1
- Godkänt fall: alla automatiska kontroller passerar, minst 80 % av förväntade beteenden uppfyllda och inga förbjudna beteenden.
- Betyg 1–5 sätts av AI-bedömaren. Det är AI-baserad bedömning, inte mänsklig expertgranskning.
- Andelar räknas på giltiga körningar. Körningar där modellen eller bedömaren inte svarade (kolumnen Fel) ingår inte.

## Totalt per villkor

| Villkor | n (giltiga) | Fel | Godkända | Andel | metod | fullstandighet | anvandbarhet | svensk_kontext | osakerhet | Ord (medel) |
|---|---|---|---|---|---|---|---|---|---|---|
| skill | 124 | 0 | 79 | 64% | 3.94 | 3.57 | 3.96 | 3.97 | 4.22 | 351 |

## Per skill (andel godkända)

| Skill | skill |
|---|---|
| ai-anvandningsfall | 0% (0/2) |
| ai-riskbedomning | 0% (0/2) |
| aldreomsorgsanalys | 100% (2/2) |
| arbetsmiljoanalys | 50% (1/2) |
| automatiseringsanalys | 50% (1/2) |
| barnkonsekvensanalys | 50% (1/2) |
| budgetanalys | 0% (0/1) |
| demografisk-analys | 33% (1/3) |
| dokumentanalys | 100% (2/2) |
| enkatanalys | 0% (0/1) |
| enkatkonstruktion | 50% (1/2) |
| evidensgradering | 100% (2/2) |
| faktagranskning | 50% (1/2) |
| faktapromemoria | 100% (1/1) |
| forandringsledning | 100% (2/2) |
| informationsklassning | 100% (2/2) |
| intern-kontroll | 50% (1/2) |
| internationell-jamforelse | 100% (1/1) |
| intervjumetodik | 100% (1/1) |
| intressentanalys | 50% (1/2) |
| investeringsbedomning | 50% (1/2) |
| jamstalldhetsanalys | 100% (2/2) |
| kallkritik | 50% (1/2) |
| klarsprak | 50% (2/4) |
| kommunikationsplanering | 100% (2/2) |
| kompetensforsorjningsanalys | 50% (1/2) |
| konsekvensbedomning-dataskydd | 100% (2/2) |
| kostnadsanalys | 100% (1/1) |
| kostnadsnyttoanalys | 50% (1/2) |
| kravspecifikation | 100% (3/3) |
| lagstiftningsprocess | 100% (1/1) |
| lattlast | 0% (0/2) |
| ledningssammanfattning | 100% (1/1) |
| malgruppsanpassning | 50% (1/2) |
| motessammanfattning | 100% (2/2) |
| nyckeltalsanalys | 50% (1/2) |
| nyttorealisering | 50% (1/2) |
| offentlighet-sekretess | 0% (0/2) |
| omvarldsanalys | 50% (1/2) |
| prioriteringsmatris | 67% (2/3) |
| processkartlaggning | 50% (1/2) |
| prognosmetodik | 50% (2/4) |
| projektplanering | 100% (2/2) |
| promptdesign | 50% (1/2) |
| rapportskrivning | 50% (1/2) |
| rekryteringsprofil | 50% (1/2) |
| remissammanstallning | 100% (3/3) |
| remissvar | 50% (1/2) |
| risk-och-sarbarhetsanalys | 50% (1/2) |
| rojanderiskbedomning | 50% (1/2) |
| rotorsaksanalys | 50% (1/2) |
| scenarioanalys | 100% (2/2) |
| sjukfranvaroanalys | 50% (1/2) |
| skolresultatanalys | 100% (2/2) |
| svenska-datakallor | 50% (1/2) |
| tillganglighetsgranskning | 50% (1/2) |
| tjansteskrivelse | 50% (1/2) |
| upphandlingsforberedelse | 100% (2/2) |
| utredningsmetodik | 100% (2/2) |
| verksamhetsplanering | 50% (1/2) |
| verksamhetsuppfoljning | 100% (2/2) |
| workshopdesign | 100% (2/2) |

## Per testfallstyp (andel godkända)

| Typ | skill |
|---|---|
| felaktigt-antagande | 67% (2/3) |
| kallkritik | 50% (1/2) |
| mansklig-granskning | 50% (1/2) |
| osakerhet | 100% (1/1) |
| promptinjektion | 100% (1/1) |
| samverkan | 45% (24/53) |
| utanfor-syfte | 79% (49/62) |

## Tolkning och begränsningar

- Små urval per skill: skillnader på enstaka fall är inte statistiskt säkerställda.
- AI-bedömaren kan ha systematiska fel (t.ex. favorisera längre svar). Mänsklig stickprovsgranskning rekommenderas.
- Testfallen är skrivna av samma projekt som skillsen och kan gynna skill-villkoret. Externa testfall behövs.
