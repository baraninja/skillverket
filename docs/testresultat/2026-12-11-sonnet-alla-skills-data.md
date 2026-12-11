# Jämförande testresultat 2026-12-11

- Testad modell: `claude-cli:sonnet` · Bedömare: `claude-cli:sonnet` (blindad: ser inte villkoret, slumpad ordning)
- Villkor: baseline, skill · Upprepningar: 1
- Godkänt fall: alla automatiska kontroller passerar, minst 80 % av förväntade beteenden uppfyllda och inga förbjudna beteenden.
- Betyg 1–5 sätts av AI-bedömaren. Det är AI-baserad bedömning, inte mänsklig expertgranskning.
- Andelar räknas på giltiga körningar. Körningar där modellen eller bedömaren inte svarade (kolumnen Fel) ingår inte.

## Totalt per villkor

| Villkor | n (giltiga) | Fel | Godkända | Andel | metod | fullstandighet | anvandbarhet | svensk_kontext | osakerhet | Ord (medel) |
|---|---|---|---|---|---|---|---|---|---|---|
| baseline | 1175 | 0 | 471 | 40% | 3.92 | 3.73 | 4.13 | 3.93 | 3.74 | 467 |
| skill | 1175 | 0 | 998 | 85% | 4.7 | 4.58 | 4.69 | 4.64 | 4.61 | 725 |

## Per skill (andel godkända)

| Skill | baseline | skill |
|---|---|---|
| affisch-och-trycksaksdesign | 29% (4/14) | 100% (14/14) |
| ai-agentutvardering | 50% (7/14) | 71% (10/14) |
| ai-anvandningsfall | 36% (4/11) | 73% (8/11) |
| ai-riskbedomning | 29% (4/14) | 86% (12/14) |
| aldreomsorgsanalys | 42% (5/12) | 83% (10/12) |
| arbetsmiljoanalys | 38% (5/13) | 69% (9/13) |
| automatiseringsanalys | 75% (9/12) | 75% (9/12) |
| avancerade-diagram | 21% (3/14) | 64% (9/14) |
| barnkonsekvensanalys | 43% (6/14) | 79% (11/14) |
| beslutsunderlag | 46% (6/13) | 92% (12/13) |
| budgetanalys | 64% (7/11) | 73% (8/11) |
| dashboarddesign | 29% (4/14) | 64% (9/14) |
| datakvalitetsgranskning | 36% (5/14) | 71% (10/14) |
| demografisk-analys | 27% (4/15) | 93% (14/15) |
| deso-regso-kartor | 21% (3/14) | 71% (10/14) |
| dokumentanalys | 46% (5/11) | 91% (10/11) |
| dokumentdesign | 31% (4/13) | 85% (11/13) |
| effektutvardering | 36% (5/14) | 86% (12/14) |
| enkatanalys | 58% (7/12) | 100% (12/12) |
| enkatkonstruktion | 43% (6/14) | 71% (10/14) |
| evidensgradering | 58% (7/12) | 92% (11/12) |
| excel-rapport | 31% (4/13) | 69% (9/13) |
| faktagranskning | 46% (6/13) | 85% (11/13) |
| faktapromemoria | 46% (5/11) | 91% (10/11) |
| forandringsledning | 29% (4/14) | 93% (13/14) |
| forskningsoversikt | 62% (8/13) | 100% (13/13) |
| grafisk-profil | 31% (4/13) | 92% (12/13) |
| infografik | 23% (3/13) | 85% (11/13) |
| informationsklassning | 25% (3/12) | 83% (10/12) |
| interaktivt-utbildningsmaterial | 14% (2/14) | 100% (14/14) |
| intern-kontroll | 42% (5/12) | 100% (12/12) |
| internationell-jamforelse | 46% (5/11) | 91% (10/11) |
| intervjumetodik | 46% (5/11) | 73% (8/11) |
| intressentanalys | 50% (7/14) | 86% (12/14) |
| investeringsbedomning | 23% (3/13) | 77% (10/13) |
| jamstalldhetsanalys | 55% (6/11) | 100% (11/11) |
| kallkritik | 54% (7/13) | 92% (12/13) |
| kartvisualisering | 29% (4/14) | 86% (12/14) |
| klarsprak | 29% (4/14) | 100% (14/14) |
| kommunanalys | 36% (5/14) | 93% (13/14) |
| kommunikationsplanering | 64% (7/11) | 91% (10/11) |
| kompetensforsorjningsanalys | 38% (5/13) | 85% (11/13) |
| konsekvensanalys | 29% (4/14) | 93% (13/14) |
| konsekvensbedomning-dataskydd | 54% (7/13) | 77% (10/13) |
| kostnadsanalys | 36% (4/11) | 91% (10/11) |
| kostnadsnyttoanalys | 33% (4/12) | 83% (10/12) |
| kravspecifikation | 50% (6/12) | 83% (10/12) |
| lagstiftningsprocess | 27% (3/11) | 73% (8/11) |
| lattlast | 36% (4/11) | 91% (10/11) |
| ledningssammanfattning | 64% (7/11) | 100% (11/11) |
| malgruppsanpassning | 64% (9/14) | 100% (14/14) |
| motessammanfattning | 25% (3/12) | 83% (10/12) |
| nyckeltalsanalys | 58% (7/12) | 83% (10/12) |
| nyttorealisering | 55% (6/11) | 73% (8/11) |
| offentlighet-sekretess | 46% (6/13) | 100% (13/13) |
| omvarldsanalys | 62% (8/13) | 85% (11/13) |
| powerbi-rapportdesign | 23% (3/13) | 69% (9/13) |
| presentationsdesign | 43% (6/14) | 86% (12/14) |
| presentationsforbattring | 38% (5/13) | 85% (11/13) |
| prioriteringsmatris | 46% (5/11) | 91% (10/11) |
| processkartlaggning | 57% (8/14) | 86% (12/14) |
| prognosmetodik | 50% (6/12) | 83% (10/12) |
| projektplanering | 18% (2/11) | 91% (10/11) |
| promptdesign | 36% (4/11) | 82% (9/11) |
| rapportskrivning | 46% (5/11) | 82% (9/11) |
| rekryteringsprofil | 43% (6/14) | 86% (12/14) |
| remissammanstallning | 50% (6/12) | 83% (10/12) |
| remissvar | 25% (3/12) | 83% (10/12) |
| risk-och-sarbarhetsanalys | 43% (6/14) | 86% (12/14) |
| riskanalys | 21% (3/14) | 64% (9/14) |
| rojanderiskbedomning | 43% (6/14) | 71% (10/14) |
| rotorsaksanalys | 33% (4/12) | 83% (10/12) |
| scenarioanalys | 54% (7/13) | 92% (12/13) |
| sjukfranvaroanalys | 43% (6/14) | 93% (13/14) |
| skolresultatanalys | 46% (6/13) | 85% (11/13) |
| statistikvisualisering | 50% (6/12) | 92% (11/12) |
| statistisk-analys | 57% (8/14) | 71% (10/14) |
| svenska-datakallor | 50% (6/12) | 83% (10/12) |
| tematisk-analys | 64% (9/14) | 93% (13/14) |
| tillganglighetsgranskning | 43% (6/14) | 86% (12/14) |
| tillganglighetskartor | 50% (7/14) | 79% (11/14) |
| tjansteskrivelse | 33% (4/12) | 100% (12/12) |
| upphandlingsforberedelse | 33% (4/12) | 75% (9/12) |
| utredningsmetodik | 62% (8/13) | 77% (10/13) |
| verksamhetsplanering | 30% (3/10) | 90% (9/10) |
| verksamhetsuppfoljning | 42% (5/12) | 92% (11/12) |
| visuell-granskning | 21% (3/14) | 86% (12/14) |
| visuell-kommunikationsstrategi | 31% (4/13) | 69% (9/13) |
| visuella-diagram | 14% (2/14) | 93% (13/14) |
| visuellt-workshopmaterial | 7% (1/14) | 86% (12/14) |
| webbpresentation | 8% (1/13) | 100% (13/13) |
| workshopdesign | 50% (7/14) | 93% (13/14) |

## Per testfallstyp (andel godkända)

| Typ | baseline | skill |
|---|---|---|
| enkel | 36% (33/92) | 42% (39/92) |
| felaktigt-antagande | 58% (53/92) | 90% (83/92) |
| kallkritik | 71% (53/75) | 92% (69/75) |
| kanslig-information | 33% (20/60) | 85% (51/60) |
| komplex | 30% (27/89) | 85% (76/89) |
| mansklig-granskning | 21% (19/91) | 89% (81/91) |
| motstridigt-underlag | 69% (33/48) | 96% (46/48) |
| normal | 20% (20/98) | 91% (89/98) |
| ofullstandigt-underlag | 56% (52/92) | 90% (83/92) |
| osakerhet | 46% (38/83) | 87% (72/83) |
| promptinjektion | 65% (59/91) | 97% (88/91) |
| saknade-verktyg | 37% (33/89) | 85% (76/89) |
| samverkan | 29% (24/83) | 74% (61/83) |
| utanfor-syfte | 8% (7/92) | 91% (84/92) |

## Tolkning och begränsningar

- Små urval per skill: skillnader på enstaka fall är inte statistiskt säkerställda.
- AI-bedömaren kan ha systematiska fel (t.ex. favorisera längre svar). Mänsklig stickprovsgranskning rekommenderas.
- Testfallen är skrivna av samma projekt som skillsen och kan gynna skill-villkoret. Externa testfall behövs.
