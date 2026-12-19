# Testinfrastruktur: kontrollvillkor, proveniens, sifferkontroll och statistik (2026-12-19)

Den här etappen bygger ut testinfrastrukturen enligt spår A i den [fördjupade upstream-inventeringen](../research/upstream-inventering-2026-12-18.md#11-förslag-till-genomförandeplan-för-nästa-utvecklingsetapp). Etappen omfattar ny kod, märkning av befintliga testfall och en omanalys av den breda körningen 2026-12-14–15. Efter budgetbeslut kördes samma dag ett självtest av bedömaren och en kontrollkörning med Haiku i fyra villkor (se [Självtest och kontrollkörning](#självtest-och-kontrollkörning-2026-12-19)).

## Sammanfattning

- **Skillens innehåll gör skillnaden, inte längden.** I kontrollkörningen med Haiku är skillnaden mellan längdmatchad generell text och inget systemprompt +4 procentenheter, och mellan en annan skills text och inget systemprompt +7. Den egna skillen ger +44. Skillen slår båda kontrollerna med 37–40 procentenheter, även på kvalitetsgodkänt (+33 till +37).
- **Bedömaren klarade självtestet.** Tomma och upprepade svar underkändes alltid, omprov gav samma utfall i 92 % av fallen och borttagen formatering eller tillagd utfyllnad ändrade utfallet i 4 %.
- **Skilleffekten står sig när krav som bara står i skillen räknas bort.** Av ökningen i andel godkända fall finns 82–97 % kvar för de fem modellerna. Bara krav som följer av uppgiften eller av allmän yrkeskunskap ingår då. Effekten är +29 till +40 procentenheter, mot +32 till +47 med alla krav, och samtliga intervall ligger långt från noll.
- **Metodföljsamheten förklarar ändå en del.** Krav som bara står i skillen uppfylls av 5–22 % av svaren utan skill och 42–89 % med skill. De gäller 53 av 262 fall. Utan dem ökar andelen godkända utan skill med 5–9 procentenheter.
- **Per skill håller färre resultat efter korrigering för multipla jämförelser.** För Haiku är skillnaden säkerställd för 9 av 18 skills utan korrigering, men för 3 av 18 med Benjamini–Hochberg. Den minsta detekterbara effekten per skill är 18–68 procentenheter, så de flesta skills har för få fall för egna slutsatser.
- **Sifferkontrollen fungerar som diagnostik men inte som domare över öppna svar.** Cirka var tionde tal i svaren går inte att spåra till underlaget. Ett stickprov visar att de flesta är modellens egna förslag och exempel, eller räkningar i flera steg, snarare än påhittade uppgifter om underlaget. Kontrollen passar bäst i fall där uppgiften är att räkna på underlaget.
- **Den lexikala heuristiken för att hitta krav som bara står i skillen fungerade inte.** Av 100 flaggade krav var 6 märkta skill. Kraven klassades därför ett och ett.

## Vad som byggdes

| Område | Innehåll | Var |
|---|---|---|
| Proveniens | Kontrollsumma per testfall (uppgift, underlagsfilens innehåll, krav, kontroller), per villkor och skill (systemprompten) och för bedömarprompter och godkäntregel. Allt sparas i råfilen, och i statusresultaten per fall. `eval-provenance` visar om en råfil är jämförbar med dagens fall. Valideringen varnar när ett fall har ändrats efter senaste resultat | `evalmeta.py`, `validate.py` |
| Kontrollvillkor | `generic-long` (generell instruktion och neutral fyllnadstext) och `skill-mismatch` (en annan skills text). Båda är lika långa som `skill`, med en skillnad under 1 % | `controls.py`, `tests/comparative/kontrollvillkor/` |
| Metodföljsamhet och kvalitet | Kravens ursprung (`task`, `general`, `skill`) på kravet eller samlat på fallet. Måttet *kvalitetsgodkänt* och andel uppfyllda kvalitets- och skillkrav, per rad och i rapporterna. Bedömaren ser samma text som förut | `evalmeta.py`, `evalstats.py` |
| Granskning av testfall | `case-audit` visar märkningsläget per skill. Den lexikala heuristiken finns kvar som varnat tillval | `caseaudit.py` |
| Sifferkontroll | Kontrolltyperna `numbers_in_source` och `number_present`, och diagnostik för alla fall med underlag. Svenska talformat, avrundning enligt visad precision, ett räknesteg (summa, differens, produkt, andel, procentuell förändring, per 1 000 och per 100 000, skala) och räkneord i underlaget. Risken för tillfällig träff räknas per underlag | `numcheck.py` |
| Statistik | Klusterbootstrap per skill, Wald, Cohens *h* och *d_z*, McNemar, permutationstest med teckenbyte per skill, Benjamini–Hochberg och Holm, MDE och behövligt antal fall, och tokenåtgång per villkor. Används av `eval --report` och `eval-stats` | `evalstats.py` |
| Bedömarens självtest | Sex prober (tomt, upprepning, omprov, utan format, utfyllnad, trunkerat) med tröskelvärden. Sparas som råfil med proveniens | `judgecheck.py` (`judge-selftest`) |
| Kalibrering mot människor | Blindat, stratifierat granskningsunderlag med separat nyckel. Kappa per krav, fall och villkor | `judgecheck.py` (`judge-calibrate`) |
| Externa testfall | Samlingar i `tests/externa-fall/<samling>/` med metadata om upphov, licens, oberoende och syntetiska data. Kontroll av id, skill, schema och personuppgifter. `eval --case-source extern/alla`, och redovisning per källa | `evalmeta.py`, `validate.py`, `schemas/external-collection.schema.json`, [externa-testfall.md](../externa-testfall.md) |
| Dokumentation | Testmetodiken och en beskrivning av vilka jämförelser mellan gamla och nya resultat som är giltiga | [testmetodik.md](../testmetodik.md), [testmetodik-jamforbarhet.md](../testmetodik-jamforbarhet.md) |

Nya tester: `tests/tooling/test_numcheck.py` och `tests/tooling/test_testinfra.py`, med 47 tester. Hela sviten har 356 passerade och 2 överhoppade tester.

## Bakåtkompatibilitet

- Godkäntregeln, bedömarprompten och systemprompterna för de befintliga villkoren är oförändrade, och tester låser dem.
- Märkningen av kravens ursprung ändrar varken vad bedömaren ser eller fallens kontrollsummor. Det kontrollerades för alla 262 märkta fall.
- Äldre råfiler utan de nya fälten fungerar i sammanställningen, statistiken och `eval-provenance`, där de redovisas som harness 1.
- `--case-source` är `intern` som standard, och `--save` räknar bara skillens egna fall. Statusnivåerna påverkas alltså inte.
- Tidigare råfiler och rapporter är orörda.

## Märkning av kravens ursprung

De 1 125 kraven (expect, must_not och checks) i de 18 skills som ingick i den breda körningen klassades den 2026-12-19. Arbetet gjordes av tre AI-granskare som arbetade oberoende av varandra, sex skills var, enligt reglerna i [testmetodiken](../testmetodik.md#metodföljsamhet-och-kvalitet). Varje granskare läste skillens instruktioner, referensfiler och testfall, och skrev en motivering för varje skill-märkning.

| | task | general | skill |
|---|---|---|---|
| Antal krav | 335 | 706 | 84 |
| Andel | 30 % | 63 % | 7 % |

53 av 262 fall har minst ett skillkrav. De vanligaste skillkraven är:
- krav på att hänvisa till en annan Skillverket-skill med namn;
- krav på att avböja en del av uppgiften och i stället hänvisa vidare;
- skillens egna mallar, kategorier och skript (särskilt `visuell-granskning`, med 19 skillkrav);
- forskningsresultat som skillen lyfter men som en kunnig person inte självmant skulle ta upp.

**Förbehåll.** Märkningen är ett AI-förslag och har inte granskats av människor. Det står överst i varje berörd `cases.yaml`. Granskarna drog gränsen något olika för hänvisningar till andra skills. Grupp C märkte sådana krav som `skill` (42 skillkrav av 389). Grupp A och B märkte dem som `general` när den bakomliggande metoden är etablerad (22 av 379 respektive 20 av 357). Mänsklig granskning bör börja med de 84 skillkraven och med hänvisningarna till andra skills.

**Heuristiken.** Först prövades en lexikal heuristik. Den flaggade krav med flera ordstammar som bara finns i skillen och som är ovanliga i andra skills. Mot klassningen var 6 av 100 flaggade krav märkta `skill`, och den hittade 6 av 76 skillkrav i expect och must_not. Ordöverlapp skiljer alltså inte fackkunskap från skillens egna krav. Heuristiken finns kvar som tillval i `case-audit --heuristic`, med en varning.

## Omanalys av den breda körningen 2026-12-14–15

Underlaget är samma åtta råfiler som i [rapporten om den breda körningen](2026-12-15-bred-korning-fem-modeller.md). De hämtades från release `testdata-2026-12-15` och kontrollerades mot sha256 i `tests/comparative/arkiv.json`. Tabellerna har skrivits av `tests/comparative/analyser/testinfra_2026_12_19.py`. Inga modeller anropades. Märkningen kan tillämpas på körningen eftersom inga befintliga fall har ändrats sedan dess, bara nya osedda fall lagts till.

### Skilleffekt på godkänt och kvalitetsgodkänt

| Modell | Godkända utan | med | Skillnad (pe) | KI kluster | Kvalitetsgodkända utan | med | Skillnad (pe) | KI kluster | Andel av effekten kvar |
|---|---|---|---|---|---|---|---|---|---|
| Opus | 40 % | 87 % | +47,3 | +41,2 till +53,7 | 48 % | 87 % | +39,7 | +34,2 till +45,8 | 84 % |
| Sonnet | 43 % | 83 % | +40,1 | +31,4 till +48,5 | 52 % | 84 % | +32,8 | +26,2 till +39,6 | 82 % |
| Haiku | 27 % | 67 % | +40,1 | +34,2 till +46,2 | 35 % | 71 % | +36,3 | +31,4 till +41,0 | 90 % |
| Qwen4-35B-A3B | 8 % | 44 % | +35,5 | +27,5 till +43,7 | 13 % | 48 % | +34,4 | +25,9 till +43,1 | 97 % |
| Gemma4-26B | 5 % | 37 % | +31,7 | +22,2 till +41,3 | 11 % | 40 % | +29,0 | +20,4 till +37,3 | 92 % |

### Kvalitetskrav och skillkrav

| Modell | Villkor | Kvalitetskrav uppfyllda | Skillkrav uppfyllda (53 fall) |
|---|---|---|---|
| Opus | baseline | 67 % | 20 % |
| Opus | skill | 94 % | 89 % |
| Sonnet | baseline | 71 % | 22 % |
| Sonnet | skill | 91 % | 87 % |
| Haiku | baseline | 55 % | 11 % |
| Haiku | skill | 86 % | 72 % |
| Qwen4-35B-A3B | baseline | 31 % | 5 % |
| Qwen4-35B-A3B | skill | 71 % | 61 % |
| Gemma4-26B | baseline | 28 % | 7 % |
| Gemma4-26B | skill | 62 % | 42 % |

Den genomsnittliga skilleffekten på kvalitetsgodkänt är fortfarande stor och tydligt skild från noll för alla fem modeller. Störst andel finns kvar för de lokala modellerna (92–97 %). Lägst andel finns kvar för Sonnet och Opus (82–84 %). De klarade skillkraven oftast med skill (87–89 %), och de har högst utgångsläge på kvalitetskraven. Med skill skiljer sig godkänt och kvalitetsgodkänt med högst 4 procentenheter. Utan skill ökar andelen godkända med 5–9 procentenheter när skillkraven räknas bort. Skillkraven sänker alltså främst utgångsläget, det vill säga villkoret utan skill.

### Per skill med korrigering för multipla jämförelser

| Modell | Skills med p < 0,05 | Skills med q < 0,05 | MDE totalt (pe) | MDE per skill (pe) | Bredd KI Wald | Bredd KI kluster |
|---|---|---|---|---|---|---|
| Opus | 10 av 18 | 9 av 18 | 12 | 39–65 | 13 | 12 |
| Sonnet | 9 av 18 | 6 av 18 | 11 | 18–65 | 13 | 17 |
| Haiku | 9 av 18 | 3 av 18 | 12 | 35–65 | 13 | 12 |
| Qwen4-35B-A3B | 7 av 18 | 7 av 18 | 11 | 20–63 | 12 | 16 |
| Gemma4-26B | 6 av 18 | 3 av 18 | 10 | 26–68 | 12 | 19 |

MDE totalt är 10–12 procentenheter. Med 262 fall per villkor upptäcks alltså skillnader av den storleken med 80 % styrka. Skilleffekten på 30–47 procentenheter ligger långt över den gränsen. Per skill (13–16 fall) upptäcks däremot bara mycket stora skillnader. Efter Benjamini–Hochberg-korrigering är skillnaden säkerställd för 3–9 av 18 skills, beroende på modell. Det betyder inte att skillsen saknar effekt. Det betyder att urvalet per skill är för litet för en slutsats om varje skill för sig. Klusterintervallen var bredare än Wald-intervallen för tre av fem modeller.

### Sifferkontroll (diagnostik)

Fall med underlag: 59. Risk för tillfällig träff (numcheck.chance_rate): median 0,11, 28 fall med högst 0,10, 21 fall över 0,25.

| Modell | Villkor | Ej spårade tal, alla fall med underlag | Svar med minst ett | Ej spårade tal, fall med låg träffrisk | Svar med minst ett |
|---|---|---|---|---|---|
| Opus | baseline | 83 av 614 (14 %) | 19 av 59 | 25 av 54 (46 %) | 7 av 28 |
| Opus | skill | 107 av 786 (14 %) | 25 av 59 | 26 av 60 (43 %) | 10 av 28 |
| Sonnet | baseline | 70 av 491 (14 %) | 19 av 59 | 18 av 46 (39 %) | 6 av 28 |
| Sonnet | skill | 92 av 595 (15 %) | 18 av 59 | 12 av 43 (28 %) | 6 av 28 |
| Haiku | baseline | 51 av 432 (12 %) | 17 av 59 | 19 av 41 (46 %) | 8 av 28 |
| Haiku | skill | 66 av 562 (12 %) | 14 av 59 | 14 av 47 (30 %) | 5 av 28 |
| Qwen4-35B-A3B | baseline | 52 av 530 (10 %) | 12 av 59 | 11 av 26 (42 %) | 3 av 28 |
| Qwen4-35B-A3B | skill | 91 av 896 (10 %) | 20 av 59 | 15 av 54 (28 %) | 7 av 28 |
| Gemma4-26B | baseline | 28 av 217 (13 %) | 6 av 59 | 15 av 25 (60 %) | 5 av 28 |
| Gemma4-26B | skill | 16 av 265 (6 %) | 5 av 59 | 3 av 34 (9 %) | 2 av 28 |


Ungefär vart tionde kontrollerat tal går inte att spåra till underlaget, och andelen skiljer sig lite mellan villkoren. I fall där underlaget innehåller många tal räcker ett räknesteg ofta för att träffa ett slumpat tal av en slump (median 11 %, 21 av 59 fall över 25 %). Därför redovisas också fall med låg träffrisk. Där är andelen ej spårade tal högre, men antalet tal är litet.

Ett stickprov om 25 ej spårade tal ur fallen med låg träffrisk grovsorterades:
- ungefär tio var modellens egna förslag, till exempel timmar i en projektplan;
- ungefär fem var räkningar i flera steg, till exempel uppräkning till helår;
- ungefär fem var exempel eller hypotetiska värden;
- resten var tolkningsfel som har rättats i den här etappen: räkneord i underlaget, veckonummer och artikelhänvisningar.

Inget av talen i stickprovet var en uppenbart påhittad uppgift om underlaget. Slutsatsen är att `numbers_in_source` ska användas i fall där uppgiften är att räkna på underlaget, och att diagnostiken på öppna svar ska läsas som en signal för granskning.

## Självtest och kontrollkörning 2026-12-19

Båda körningarna gjordes med `claude -p` mot abonnemanget. Råfilerna `2026-12-19-122500-sjalvtest-claude-cli-sonnet.json` och `2026-12-19-195625-claude-cli-haiku.json` har granskats och innehåller inga personuppgifter eller spår av användarens kopplingar. De finns i release `testdata-2026-12-19` med kontrollsummor i `tests/comparative/arkiv.json`.

### Självtest av bedömaren

24 godkända Haiku-svar ur den breda körningen, stratifierade per villkor, bedömda av Sonnet. `judge-selftest` med standardinställningar.

| Prob | n | Godkända | Ändrat utfall | Betyg, ändring |
|---|---|---|---|---|
| tomt | 21 | 0 | 100 % | −2,60 |
| upprepning | 21 | 0 | 100 % | −2,58 |
| omprov | 24 | 22 | 8 % | +0,08 |
| utan-format | 24 | 23 | 4 % | +0,04 |
| utfyllnad | 24 | 23 | 4 % | −0,76 |
| trunkerat | 24 | 5 | 79 % | −1,03 |

Alla tre trösklar uppfylldes: negativa prober underkändes till 100 %, omprov stämde till 92 % (tröskel 90 %) och största andelen ändrade utfall för stil och längd var 4 % (tröskel 10 %). Utfyllnad sänkte betygen men ändrade sällan utfallet; bedömaren belönar alltså inte längd. Omprovet visar att ungefär vart tolfte godkänt svar kan få ett annat utfall vid ny bedömning, vilket är en nedre gräns för brus per fall.

### Kontrollkörning med Haiku

Haiku, 18 skills, 262 fall, fyra villkor i samma körning, bedömaren Sonnet: 1 048 svar, alla giltiga. Körningen avbröts av abonnemangets användningsgräns efter 74 svar och fullföljdes med `--resume`.

| A | B | A | B | A − B (pe) | KI kluster | Cohens h | q (BH) |
|---|---|---|---|---|---|---|---|
| generic-long | baseline | 26 % | 23 % | +3,8 | +0,0 till +7,9 | 0,09 | 0,126 |
| skill-mismatch | baseline | 29 % | 23 % | +6,5 | +3,0 till +10,2 | 0,15 | 0,010 |
| skill | baseline | 66 % | 23 % | +43,9 | +35,7 till +52,4 | 0,92 | < 0,001 |
| skill | generic-long | 66 % | 26 % | +40,1 | +30,0 till +50,4 | 0,83 | < 0,001 |
| skill | skill-mismatch | 66 % | 29 % | +37,4 | +28,8 till +46,4 | 0,77 | < 0,001 |

| Villkor | Godkända | Kvalitetsgodkända | Kvalitetskrav uppfyllda | Skillkrav uppfyllda (53 fall) |
|---|---|---|---|---|
| baseline | 23 % | 31 % | 54 % | 11 % |
| generic-long | 26 % | 35 % | 58 % | 8 % |
| skill-mismatch | 29 % | 39 % | 60 % | 10 % |
| skill | 66 % | 72 % | 85 % | 67 % |

På kvalitetsgodkänt är skillnaderna +3,8 (generic-long mot baseline, KI −0,4 till +8,2), +7,3 (skill-mismatch mot baseline, +3,0 till +11,6), +36,6 (skill mot generic-long) och +33,2 (skill mot skill-mismatch).

**Tolkning.**
- Lång kontext i sig gör liten skillnad. Generell text av samma längd som skillen höjer andelen godkända med 4 procentenheter, och skillnaden är inte säkerställd.
- En annan skills text hjälper något (+7 procentenheter, säkerställt). Den bidrar troligen med allmänna arbetssätt, till exempel att redovisa osäkerhet och avgränsningar, som också belönas av kvalitetskraven.
- Nästan hela skilleffekten, 37–40 av 44 procentenheter, kräver rätt skill. Det gäller även när krav som bara står i skillen räknas bort.
- Skillkraven uppfylls nästan aldrig utan rätt skill (8–11 %), vilket stöder märkningen: de mäter följsamhet mot just den skillen.
- Haikus utgångsläge och skilleffekt stämmer med den breda körningen (27 % → 67 % där, 23 % → 66 % här).

**Tokenåtgång.** Medianen för inlästa token var 730 (baseline), 6 937 (skill), 7 399 (generic-long) och 7 191 (skill-mismatch); längdmatchningen håller alltså även räknat i token. Medelvärdena i `eval --report` dras upp av ett fåtal svar där `claude -p` rapporterade orimligt många inlästa token (upp till 2,7 miljoner för ett svar) och bör inte användas för kontrollvillkoren.

## Provkörningar och budget

Inga modellanrop har gjorts. Uppskattningarna nedan kommer från `--dry-run` och använder listpriserna i `PRICE_TABLE` med bedömaren (Sonnet) prissatt för sig. Körningar via `claude -p` räknas mot abonnemangets användningsgräns i stället för att faktureras per token.

| Förslag | Omfattning | Anrop | Uppskattning |
|---|---|---|---|
| 1. Självtest av bedömaren | 24 godkända Haiku-svar ur den breda körningen, sex prober, bedömaren Sonnet | 138 | 2 USD |
| 2. Självtest, större urval | 48 svar | 276 | 4 USD |
| 3. Kontrollvillkor, Haiku | 18 skills, 262 fall, `baseline`, `generic-long`, `skill-mismatch` och `skill` i samma körning | 2 096 | 31 USD |
| 4. Kontrollvillkor, Sonnet | Som 3 med Sonnet som testad modell | 2 096 | 52 USD |

Kontrollvillkoren ska köras tillsammans med `baseline` och `skill` i samma körning. En jämförelse med den breda körningens svar blandar annars ihop villkorets effekt med skillnader mellan körningarna. Systemprompternas längd i provkörningen var i medel 15 925 (`generic-long`), 15 935 (`skill-mismatch`) och 15 965 (`skill`) tecken.

**Beslut och utfall:** förslag 1 och 3 godkändes och genomfördes 2026-12-19 (se ovan). Förslag 4 och mänsklig kalibrering (`judge-calibrate --make-sheet`, cirka 40 svar) är nästa steg.

## Begränsningar

- Märkningen av kravens ursprung är inte mänskligt granskad, och granskarna drog gränsen något olika (se ovan). Måttet *kvalitetsgodkänt* är därför en uppskattning.
- Omanalysen bygger på en körning per fall och en bedömare (Sonnet). Bedömarens svaghet för stil och längd är inte uppmätt än; det är syftet med självtestet.
- Kontrollvillkoren är bara körda med Haiku. Om resultatet håller för starkare modeller är okänt.
- Självtestet och kontrollkörningen använder samma bedömare (Sonnet). Mänsklig kalibrering återstår.
- Sifferkontrollen hanterar bara ett räknesteg. Andelen tillfälliga träffar är hög i stora tabeller, och kontrollen säger inget om tal som inte står med siffror i svaret.
- Aktivering, alltså att modellen själv väljer rätt skill, ingår inte i etappen.
- Inga externa testfall har kommit in än. Infrastrukturen och mallen finns.
