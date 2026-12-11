---
name: skillverket-skill-evaluator
description: Utvärderar skills i Skillverket funktionellt och jämförande – designar och förbättrar testfall i tests/cases.yaml, kör alltid en torrkörning för budget först, dokumenterar budget och får godkännande före kostsamma körningar, kör python -m tooling.skillverket eval under villkor som baseline, generic, upstream, skill och skill-refs med blindad AI-bedömare, analyserar resultaten med osäkerhet och skriver rapport i docs/testresultat. Används när förvaltare säger "testa skillen", "kör evals", "jämför med och utan skill", "är skillen bättre än baslinjen", "skriv fler testfall" eller "inför funktionellt-testad". Intern förvaltningsskill.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.2.2
  language: sv
---

# Utvärdera skills funktionellt och jämförande

Målet är att veta om en skill faktiskt förbättrar svaren – och var den brister – med resultat som går att lita på och återskapa. Testmetodiken står i `docs/testmetodik.md`; verktyget är `tooling/skillverket/evaluate.py`.

## När skillen passar – och inte

Passar: nya eller ändrade testfall, funktionell testkörning inför `funktionellt-testad`, jämförande körningar mellan villkor eller modeller, analys av sparade resultat, regression mellan versioner.

Passar inte:
- Strukturell validering → `validate` (eller `skillverket-skill-creator`).
- Metodgranskning → `skillverket-method-reviewer`. Säkerhetsgranskning → `skillverket-security-reviewer`.
- Test i den faktiska plattformen (installation, aktivering, verktyg) → `skillverket-platform-exporter` och `docs/plattformstester/`.
- Utvärdering av en verksamhets AI-agent → `ai-agentutvardering`.

## Grundregler

1. **Torrkörning först, alltid.** `--provider dry-run` uppskattar anrop, token och kostnad. Ingen riktig körning utan att uppskattningen har redovisats.
2. **Budget kräver godkännande.** Före varje körning som kostar pengar (API) eller förbrukar en delad prenumerationskvot: redovisa omfattning (skills × fall × villkor × upprepningar), uppskattad kostnad och tid, och få uttryckligt ja från människan. Prislistan i `evaluate.py` är ungefärlig – säg det.
3. **Bara syntetiska data.** Testfall och fixtures skickas till externa modeller. Inga personuppgifter, sekretess eller interna handlingar.
4. **Rör aldrig resultatfiler för hand.** `tests/results/*.json`, råfilerna i `tests/comparative/runs/` och förteckningen `tests/comparative/arkiv.json` skrivs bara av verktyget. Ett resultat som inte har körts får inte skapas, justeras eller "rundas upp".
5. **Separat bedömare.** Använd en annan modell som bedömare än den som testas. Rapportera att bedömningen är AI-baserad.
6. **Ärlig analys.** Rapportera n, andel och osäkerhet. Små skillnader på få fall är inte belägg. Förklara inte bort misslyckade fall.
7. **Testfall är inte facit att anpassa efter.** Ändra inte `expect` eller `checks` för att en skill ska klara sig, om inte kriteriet bevisligen är fel – och skriv då varför i ändringen.

## Arbetsgång

1. **Syfte och omfattning.** Vilken fråga ska besvaras: klarar skillen ≥80 %? Är den bättre än baslinjen? Har en ändring försämrat något? Välj skills, fall, villkor och upprepningar därefter.
2. **Testfall.** Läs `tests/cases.yaml`. Komplettera vid behov enligt `references/testdesign.md` och `schemas/test-cases.schema.json`. Kör `.venv/bin/python -m tooling.skillverket validate` efter ändringar.
3. **Torrkörning:**
   ```bash
   .venv/bin/python -m tooling.skillverket eval --skills <id> --conditions baseline skill --provider dry-run --model haiku
   ```
4. **Budgetbeslut.** Fyll i `templates/budget.md`, visa den och vänta på godkännande.
5. **Körning** (exempel):
   ```bash
   .venv/bin/python -m tooling.skillverket eval --skills <id> --conditions baseline generic skill skill-refs \
     --provider claude-cli --model haiku --judge-model sonnet --repeats 1 --workers 4 \
     --save --report docs/testresultat/<ÅÅÅÅ-MM-DD>-<omfattning>.md
   ```
   Leverantörer: `claude-cli`, `anthropic` (`ANTHROPIC_API_KEY`), `openai` (`OPENAI_API_KEY`). Villkoret `upstream` kräver `--upstream-file` och att licensen tillåter att filen används (`skillverket-license-reviewer`). `--cases` begränsar till enskilda fall för felsökning.
6. **Analys.** Läs rapporten och råfilen i `tests/comparative/runs/` (lokalt; äldre råfiler hämtas från releasen som `tests/comparative/arkiv.json` anger). Jämför per villkor, skill och testfallstyp. Läs ett urval svar i fall som misslyckades – var det skillen, testfallet eller bedömaren? Se `references/analys.md`.
7. **Status.** `--save` skriver `tests/results/<datum>-<villkor>.json` (villkoret `skill-refs`, annars `skill`). Om andelen godkända är ≥ 0,8 får du föreslå status `funktionellt-testad` i `metadata.yaml` med changelog-rad; förvaltaren godkänner. Validera.
8. **Arkivering.** Råfilerna versionshanteras inte. Packa dem med `.venv/bin/python -m tooling.skillverket eval-archive --tag testdata-<ÅÅÅÅ-MM-DD>`, som uppdaterar `tests/comparative/arkiv.json`. Publicera releasen med det `gh`-kommando som skrivs ut, efter förvaltarens godkännande, och lägg in förteckningen och rapporten i samma ändring.

## Visuella skills

Textbaserade testfall räcker inte för produktionsskills. Komplettera med:
1. **Filproduktion:** kör `skillverket demos --skill <id>` – alla demos ska ge sina filer utan fel (`website/gallery/<id>/*/logg.txt`).
2. **Strukturkontroller:** `pytest -q tests/skills` (skripttester) och `visuell-granskning`-skripten på resultaten (överlapp, utanför ytan, teckenstorlek, kontrast, alt-text, siffror mot källa, kartintegritet).
3. **Rendering och inspektion:** rendera (Chrome för SVG/HTML, `shared/scripts/pptx_forhandsvisning.py` för pptx) och bedöm med rubriken i `docs/testmetodik.md` (visuell kvalitet). Redigerbarhet kontrolleras genom att öppna filen med python-pptx/python-docx/openpyxl och se att diagram och former är native-objekt.
4. **Jämförelse:** villkoren baseline, generisk, skill och skill-refs körs med `skillverket eval`; för produktionsuppgifter bedömer domaren den levererade specifikationen eller koden mot rubriken. Plattformsspecifika implementationer jämförs genom att köra samma uppgift med CLI- och M365-utgåvans SKILL.md.
Ange aldrig att något är verifierat i en plattform utan protokoll – rendering lokalt är inte ett plattformstest.

## Utan verktyg

Utan skal eller modellåtkomst: designa och granska testfall, ge kommandona och budgetmallen. Påstå aldrig att något har körts eller ange resultat.

## Leverans

- Budget (före körning) och rapport i `docs/testresultat/` (efter körning) enligt `templates/rapport-tillagg.md` utöver den genererade tabellen.
- Kort sammanfattning: omfattning, andel godkända per villkor, de viktigaste mönstren, osäkerhet, förslag på åtgärder i skill eller testfall.

## Kvalitetskontroll

- [ ] Torrkörning redovisad före körning; budget godkänd.
- [ ] Bedömarmodell ≠ testad modell.
- [ ] Inga resultatfiler redigerade för hand.
- [ ] n och osäkerhet redovisade; inga slutsatser av enstaka fall.
- [ ] Misslyckade fall stickprovsgranskade.
- [ ] Endast syntetiska data.

## Mänsklig granskning

Förvaltaren godkänner budget och eventuell statusändring. Ett blindat mänskligt stickprov av svar rekommenderas innan resultat används som belägg utanför projektet (`docs/testmetodik.md`). Ändrade testkriterier granskas i pull request.

## Referensfiler

- `references/testdesign.md` – hur bra testfall och kontroller skrivs. Läs i steg 2.
- `references/analys.md` – tolkning, osäkerhet och felkällor. Läs i steg 6.
- `templates/budget.md` – budgetunderlag före körning.
- `templates/rapport-tillagg.md` – analysavsnitt att lägga till i den genererade rapporten.
- `examples/exempel.md` – en körning från torrkörning till rapport.
