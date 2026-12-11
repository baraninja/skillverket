# Förbättring av de 25 svagaste skillsen (2026-12-11)

I [Sonnet-körningen](2026-12-11-sonnet-alla-skills.md) nådde 25 av 92 skills inte 80 % godkända med skill. De här skillsen förbättrades och mättes om med alla sina testfall.

## Vad som ändrades

Varje underkänt fall analyserades: svarsuppgiften, kriterierna, bedömarens motivering och hela svaret. Orsaken klassades som saknad vägledning, otydlig vägledning eller fel i testfallet. Ändringarna gjordes i SKILL.md och ska förbättra skillen generellt, inte bara för det enskilda fallet. Varje skill fick en ny version och en rad i ändringsloggen.

- **Vägledning flyttad in i SKILL.md.** Mycket av det som saknades i svaren fanns i referensfilerna, som inte läses in i testet och inte alltid läses av modellen i praktiken. Exempel: beloppsgränser i upphandling, kommunallagens balanskrav och EDPB:s kriterier för konsekvensbedömning.
- **Svar med text först.** Flera skills sa att ett skript skulle köras. Utan verktyg skrev modellen då ut påhittade verktygsanrop i stället för att svara. Skillsen säger nu att svaret ges i text och att skript bara körs när ett kodverktyg verkligen finns.
- **Nytt innehåll** där vägledning saknades: samverkan med andra skills, källkritik mot parter med egenintresse, personuppgifter i rapporter, motstridiga uppgifter och osäkerhet.
- **Två skills fick nytt metodinnehåll** (version 0.2.0). `automatiseringsanalys`, som tidigare inte gjorde någon skillnad mot modellen utan skill, fick en regel om analys i stället för implementering och en metod för att uppskatta automatiseringsgrad. `investeringsbedomning` fick formler, kalkylbladsstruktur och granskning av befintliga kalkyler.
- **Ett testfall rättat.** I `ai-anvandningsfall` hänvisade uppgiften till en idélista som aldrig skickades med. Listan läggs nu med som underlag.

Nya hänvisningar till lagrum, författningar, datum och belopp kontrollerades mot skillsens källor och referensfiler.

## Resultat

Ommätningen gjordes med Sonnet som modell och Opus som blindad bedömare, i enlighet med projektets regel om separat bedömare. Före-värdena är från Sonnet-körningen, där Sonnet bedömde. Kontrollbedömningen visade att Opus och Sonnet fattar samma beslut i 98,6 % av fallen, så värdena är jämförbara.

| | Före | Efter |
|---|---|---|
| Godkända fall, 25 skills | 233/324 (72 %) | **298/324 (92 %)** |
| Skills med minst 80 % | 0 av 25 | 23 av 25 |
| Ogiltiga svar | – | 0 |

| Skill | Före | Efter |
|---|---|---|
| automatiseringsanalys | 9/12 | 12/12 |
| avancerade-diagram | 9/14 | 14/14 |
| enkatkonstruktion | 10/14 | 14/14 |
| intervjumetodik | 8/11 | 11/11 |
| lagstiftningsprocess | 8/11 | 11/11 |
| nyttorealisering | 8/11 | 11/11 |
| visuell-kommunikationsstrategi | 9/13 | 13/13 |
| barnkonsekvensanalys | 11/14 | 13/14 |
| deso-regso-kartor | 10/14 | 13/14 |
| riskanalys | 9/14 | 13/14 |
| rojanderiskbedomning | 10/14 | 13/14 |
| statistisk-analys | 10/14 | 13/14 |
| tillganglighetskartor | 11/14 | 13/14 |
| excel-rapport | 9/13 | 12/13 |
| investeringsbedomning | 10/13 | 12/13 |
| konsekvensbedomning-dataskydd | 10/13 | 12/13 |
| utredningsmetodik | 10/13 | 12/13 |
| ai-anvandningsfall | 8/11 | 10/11 |
| budgetanalys | 8/11 | 10/11 |
| datakvalitetsgranskning | 10/14 | 12/14 |
| arbetsmiljoanalys | 9/13 | 11/13 |
| powerbi-rapportdesign | 9/13 | 11/13 |
| upphandlingsforberedelse | 9/12 | 10/12 |
| ai-agentutvardering | 10/14 | 11/14 |
| dashboarddesign | 9/14 | 11/14 |

23 skills får status *funktionellt testad*. `ai-agentutvardering` och `dashboarddesign` ligger på 79 % (11 av 14) och behåller status *strukturellt verifierad*.

## Begränsningar

- **Samma testfall användes för att hitta bristerna och för att mäta förbättringen.** Ändringarna är skrivna för att vara generella, men en del av förbättringen kan vara anpassning till just de här fallen. Nya testfall som inte har setts vid förbättringen är det starkare beviset.
- En körning per fall. Enstaka fall per skill kan bero på slumpen.
- Mätningen gjordes med den nya proportionalitetsregeln i de gemensamma principerna. En del av förbättringen för enkla frågor kommer därifrån.
- Utan verktyg och utan referensfiler, som i huvudkörningen.

## Mätfel som upptäcktes

Under analysen upptäcktes att 45 av huvudkörningens 2 350 svar (35 med skill, 10 utan) bestod nästan helt av utskrivna, påhittade verktygsanrop i stället för ett svar. Inga kommandon kördes. Utvärderingsverktyget skulle göra om sådana svar men upptäckte bara korta varianter. Det är rättat: ett svar där utskrivna anrop utgör mer än halva texten görs om och räknas som fel, inte som underkänt, om det upprepas. Ommätningen ovan hade inga sådana svar.

Rådata: `2026-12-11-130324-claude-cli-sonnet.json` i releasen `testdata-2026-12-11-2`. Kontrollsummor finns i `tests/comparative/arkiv.json`.
