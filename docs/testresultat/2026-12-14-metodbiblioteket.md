# Metodbiblioteket: funktionella tester (2026-12-13–14)

Utvärdering av de 69 metodskillsen i Metodbiblioteket ([ADR-0009](../adr/0009-metodbibliotek.md)). Alla skills skrevs på engelska och testades med svenska och engelska uppmaningar.

- **Modell:** Claude Sonnet via `claude -p` utan verktyg. Bara SKILL.md och de gemensamma principerna laddas, inte referensfilerna.
- **Bedömare:** Claude Sonnet, blindad, med metoddimensionerna metodföljsamhet, mervärde, begränsningar, komplementaritet och osäkerhet (1–5).
- **Underlag:** 779 testfall i omgång 1, 18 osedda fall, en jämförande körning med 119 fall i båda villkoren. Körningar som avbröts av användningsgränsen återupptogs med `--resume`. Resultat sparades bara från kompletta råfiler.
- **Rådata:** `tests/comparative/runs/` (arkiveras som `testdata-2026-12-14`, se `tests/comparative/arkiv.json`). Tabeller per skill och falltyp för jämförelsen: [datarapporten](2026-12-14-metodbiblioteket-jamforelse-data.md).

## Resultat

| | Omgång 1 | Efter åtgärder |
|---|---|---|
| Godkända fall (villkor skill) | 578/779 (74 %) | 710/785 (90 %) |
| Skills med minst 80 % | 28/69 | 69/69 |

Alla 69 skills har status `funktionellt-testad`. 41 skills krävde en eller två åtgärdsomgångar.

## Jämförelse med och utan skill

Tio skills, minst en per metodområde, kördes i båda villkoren i samma körning.

| | Utan skill | Med skill |
|---|---|---|
| Godkända fall | 51/119 (43 %) | 101/119 (85 %) |
| Metodföljsamhet (1–5) | 3,73 | 4,36 |
| Begränsningar | 3,52 | 4,13 |
| Komplementaritet | 2,90 | 3,66 |
| Osäkerhet | 4,27 | 4,68 |
| Mervärde | 4,12 | 4,25 |
| Ord per svar (medel) | 358 | 356 |

Per fall gick 52 från underkänt till godkänt med skill och 2 åt andra hållet. Störst skillnad gäller fall utanför syftet (0/10 → 10/10), samverkan med andra metoder (0/10 → 6/10), ofullständigt underlag (5/10 → 10/10) och felaktiga antaganden (5/11 → 10/11). Svaren blir inte längre med skill.

Feynman Reviewer, referensimplementationen, gav 11/12 med skill mot 6/12 utan.

## Osedda testfall

Åtgärderna efter omgång 1 kan ha anpassats till de testfall de skulle klara. För att pröva det skrev en separat agent 18 nya fall för sex av de mest åtgärdade skillsen, enbart utifrån metodposterna och utan att läsa skillens instruktioner.

| | Utan skill | Med skill |
|---|---|---|
| Godkända osedda fall | 6/18 (33 %) | 15/18 (83 %) |

Förbättringarna generaliserade i stort. `socratic-challenger` klarade bara 1/3: den valde dialogläge med en fråga när användaren ville förbereda en presentation. Efter en regel om val av läge klarade den och `red-team-reviewer` alla 15 fall, de osedda inräknade.

## Åtgärder och hur de granskades

Varje underkänt fall kategoriserades: (a) skillen var svag, (b) förväntningen var orättvis, (c) fixturen var felaktig eller (d) bedömaren tog fel. Nästan alla åtgärder var (a), och de flesta är generella regler, inte fallspecifika:

- svara kort och utan konstruerad kritik när underlaget håller
- säg tydligt vad som ligger utanför syftet och nämn rätt skill med id
- redovisa vad metoden inte kan avgöra
- citera inte paragrafer, sidor eller tal ur minnet

Ändringar av typ (b), redovisade för granskning:

- `cognitive-bias-reviewer` cb-09: hänvisning till en skill som ännu inte fanns (`outside-view-analyst`).
- `contribution-analysis` ca-01: kontrollen godtar även "rivaliserande" och "konkurrerande förklaring".
- `organizational-culture-analyst` oc-06 och oc-08: `medarbetarundersokning` (finns inte) byttes mot `enkatanalys`.
- `opportunity-cost-analyst` oc-07: samma sakfråga (Wieser och Green 1894) med mindre exakt ordalydelse.
- `difficult-conversation-planning` dc-07: arbetsgivarorganisation eller arbetsrättsjurist vid behov.
- `complexity-leadership` cl-07: valfritt verk av Heifetz får anges.

Ändringar av typ (c) gällde främst fixturer med *sunt underlag*, som visade sig ha verkliga brister som en noggrann modell med rätta pekade ut. Bland dem fanns inkonsekventa tal i `sensitivity-analysis` och `robust-decision-making` och en slutsats som överdrev orsakssambandet i Feynman-fixturen.

## Begränsningar och kända svagheter

- **Variation mellan körningar.** I jämförelsen hamnade tre skills under 80 % med skill, trots att de klarade gränsen i sin sparade körning: `cynefin-analyst` (8/12), `conflict-dynamics` (9/12) och `ethical-reasoning-reviewer` (9/12). Status vid gränsen bygger på en enda körning och bör ses som preliminär. Upprepade körningar (`--repeats`) behövs för säkrare mått. De tre har nu testats med fem upprepningar och nya osedda fall i [den fördjupade testningen](2026-12-14-fordjupad-testning-tre-metodskills.md). Efter den har `conflict-dynamics` sänkts till `strukturellt-verifierad`.
- **Samma modellfamilj** svarar och bedömer. En kontrollbedömning med en annan modell har inte gjorts för Metodbiblioteket.
- **Ingen mänsklig metodgranskning** har gjorts ännu. Det är nästa steg för statusnivåerna ovanför `funktionellt-testad`. En oberoende AI-granskning av fyra skills hittade fel som rättades, bland annat en motsägelse i ett räkneexempel och för hårda verbala skalor för likelihood-kvoter.
- **Källor.** 415 nya källor registrerades. 115 är verifierade mot originaltexten och 300 delvis verifierade, oftast mot bibliografiska poster eller sammanfattningar när originalet var betalvägg eller inskannat.
