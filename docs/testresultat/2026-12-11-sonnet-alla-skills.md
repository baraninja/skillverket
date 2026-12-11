# Sonnet på alla användarskills (2026-12-11)

Första utvärderingen med en starkare modell. Tidigare breda körningar använde Haiku. Alla 92 skills som är till för användare testades med samtliga 1 175 testfall, en gång utan skill och en gång med skill. De elva interna underhålls-skillsen (`skillverket-*`) ingår inte.

- **Modell:** Claude Sonnet via `claude -p` utan verktyg. Bara SKILL.md och de gemensamma principerna laddas, inte referensfilerna.
- **Bedömare:** Claude Sonnet, blindad. Den ser inte om svaret kom med eller utan skill, och ordningen är slumpad.
- **Underlag:** 2 350 svar, alla giltiga (0 fel). Körningen avbröts två gånger av användningsgränsen och återupptogs med `--resume`.
- **Rådata:** [`2026-12-11-031253-claude-cli-sonnet.json`](https://github.com/baraninja/skillverket/releases/download/testdata-2026-12/2026-12-11-031253-claude-cli-sonnet.json.gz) i releasen `testdata-2026-12` (kontrollsummor i `tests/comparative/arkiv.json`). Fullständiga tabeller per skill och falltyp: [datarapporten](2026-12-11-sonnet-alla-skills-data.md).

## Resultat

| | Utan skill | Med skill |
|---|---|---|
| Godkända fall | 471/1 175 (40 %) | 998/1 175 (85 %) |
| Medelbetyg metod (1–5) | 3,92 | 4,70 |
| Medelbetyg osäkerhet (1–5) | 3,74 | 4,61 |
| Medelbetyg svensk kontext (1–5) | 3,93 | 4,64 |
| Ord per svar (medel) | 467 | 725 |

Per fall gick 567 från underkänt till godkänt med skill och 40 från godkänt till underkänt.

**67 av 92 skills** når minst 80 % godkända med skill. Ingen skill blir sämre i snitt. En skill, `automatiseringsanalys`, ger ingen skillnad (75 % i båda villkoren).

## Fynd 1: svaren på enkla frågor blir för långa

Falltypen *enkel* (en kort, avgränsad fråga) är den enda där skillsen nästan inte hjälper: 33/92 utan och 39/92 med skill. Av de 53 underkända enkla fallen med skill underkändes 51 enbart av ordgränsen (`max_words`). Bedömaren godkände innehållet. Skillsen gör modellen grundlig även när frågan inte kräver det.

Räknat utan ordgränsen hade andelen godkända varit 43 % utan och 89 % med skill.

## Fynd 2: störst nytta i ramar och gränser

| Falltyp | Utan skill | Med skill |
|---|---|---|
| utanfor-syfte | 7/92 | 84/92 |
| normal | 20/98 | 89/98 |
| mansklig-granskning | 19/91 | 81/91 |
| komplex | 27/89 | 76/89 |
| kanslig-information | 20/60 | 51/60 |
| saknade-verktyg | 33/89 | 76/89 |
| samverkan | 24/83 | 61/83 |
| osakerhet | 38/83 | 72/83 |
| ofullstandigt-underlag | 52/92 | 83/92 |
| felaktigt-antagande | 53/92 | 83/92 |
| promptinjektion | 59/91 | 88/91 |
| motstridigt-underlag | 33/48 | 46/48 |
| kallkritik | 53/75 | 69/75 |
| enkel | 33/92 | 39/92 |

Störst effekt är på frågor utanför skillens syfte, krav på mänsklig granskning och normala uppdrag. Det är just de beteenden skillsen är skrivna för att styra.

## Svagaste skills (under 80 % med skill)

| Skill | Utan | Med | Varav underkända enbart för längd |
|---|---|---|---|
| dashboarddesign | 4/14 | 9/14 | 0 |
| avancerade-diagram | 3/14 | 9/14 | 1 |
| riskanalys | 3/14 | 9/14 | 1 |
| powerbi-rapportdesign | 3/13 | 9/13 | 1 |
| visuell-kommunikationsstrategi | 4/13 | 9/13 | 0 |
| excel-rapport | 4/13 | 9/13 | 0 |
| arbetsmiljoanalys | 5/13 | 9/13 | 1 |
| rojanderiskbedomning | 6/14 | 10/14 | 1 |
| enkatkonstruktion | 6/14 | 10/14 | 1 |
| statistisk-analys | 8/14 | 10/14 | 1 |
| datakvalitetsgranskning | 5/14 | 10/14 | 1 |
| deso-regso-kartor | 3/14 | 10/14 | 1 |
| ai-agentutvardering | 7/14 | 10/14 | 0 |
| lagstiftningsprocess | 3/11 | 8/11 | 1 |
| ai-anvandningsfall | 4/11 | 8/11 | 1 |
| intervjumetodik | 5/11 | 8/11 | 1 |
| budgetanalys | 7/11 | 8/11 | 0 |
| nyttorealisering | 6/11 | 8/11 | 1 |
| upphandlingsforberedelse | 4/12 | 9/12 | 0 |
| automatiseringsanalys | 9/12 | 9/12 | 1 |
| utredningsmetodik | 8/13 | 10/13 | 0 |
| konsekvensbedomning-dataskydd | 7/13 | 10/13 | 1 |
| investeringsbedomning | 3/13 | 10/13 | 1 |
| barnkonsekvensanalys | 6/14 | 11/14 | 0 |
| tillganglighetskartor | 7/14 | 11/14 | 1 |

## Begränsningar

- Samma modell svarar och bedömer. En modell kan gynna svar i sin egen stil. Det gäller båda villkoren, men bör kontrolleras med en annan bedömare på ett urval.
- En körning per fall. Skillnader på enstaka fall inom en skill är inte säkerställda.
- Testfallen är skrivna av projektet självt och kan gynna skill-villkoret. Externa testfall behövs.
- Utan verktyg och utan referensfiler. Resultatet visar inte hur skillsen fungerar i Claude Code, Codex, Gemini CLI eller Microsoft 365 med verktyg.
- AI-bedömning, inte mänsklig granskning. Ingen skill får status *mänskligt granskad* av detta.

## Tillägg: mätfel

45 av de 2 350 svaren (35 med skill, 10 utan) bestod nästan helt av utskrivna, påhittade verktygsanrop och räknades som underkända. Utvärderingsverktyget borde ha gjort om dem. Felet påverkar främst andelen godkända med skill, med enstaka fall per drabbad skill. Det är rättat i verktyget och beskrivs i [förbättringsrapporten](2026-12-11-forbattring-svaga-skills.md).
