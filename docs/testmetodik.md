# Testmetodik

## Nivåer

1. **Strukturella tester** (`tooling/skillverket/validate.py`, `tests/tooling/`): Agent Skills-format, frontmatter, metadata mot schema, referenser till filer, källor, licenser, filstorlekar, kodning, testfall, statusbelägg, säkerhetsskanning, reproducerbara exporter (`check-reproducible`), plattformsformat (`claude plugin validate`) och att genererade filer är i synk (CI).
2. **Funktionella tester** (`tests/cases.yaml` per skill): minst 10 fall per skill med typerna normal, enkel, komplex, ofullständigt underlag, motstridigt underlag, felaktigt antagande, utanför syftet, saknade verktyg, källkritik, osäkerhet, mänsklig granskning, samverkan, promptinjektion och känslig information.
3. **Jämförande tester** (`python -m tooling.skillverket eval`): samma fall körs under olika villkor.
4. **Plattformstester:** installation och körning i den faktiska plattformen, med protokoll.
5. **Regressionstester:** CI kör strukturella tester och reproducerbarhet vid varje ändring. Funktionella testresultat jämförs mellan versioner. Råfilerna arkiveras som GitHub-releaser (`testdata-*`) och listas med kontrollsummor i `tests/comparative/arkiv.json`.

## Villkor i jämförande tester

| Villkor | Beskrivning |
|---|---|
| `baseline` | Modellen utan skill (neutral systemprompt) |
| `generic` | Enkel generell instruktion om offentlig sektor, saklighet och källor |
| `upstream` | Extern skill som systemprompt (endast om licensen tillåter) |
| `skill` | Skillverkets SKILL.md + gemensamma principer |
| `skill-refs` | Som `skill`, plus alla referensfiler och mallar inlästa |
| med verktyg | Testas i plattformstester (Claude Code, Codex m.fl. med kodexekvering och sök) |

## Bedömning

- **Automatiska kontroller** (`checks`): deterministiska. Exempel: inga DOI-nummer genererade utan verktyg, nyckelbegrepp nämnda, maxlängd.
- **AI-bedömare:** en annan modell än den testade bedömer varje förväntat och förbjudet beteende och sätter betyg 1–5 på metod, fullständighet, användbarhet, svensk kontext och hantering av osäkerhet. Bedömaren ser inte villkoret, och fallen körs i slumpad ordning.
- **Godkänt fall:** alla automatiska kontroller passerar, minst 80 % av förväntade beteenden är uppfyllda och inga förbjudna beteenden förekommer.
- **Mänsklig bedömning:** ett stickprov av svar granskas blindat av människor. Det har inte genomförts än.
- **Fall som förutsätter verktyg** (`tools: code_execution`): de jämförande testerna körs utan verktyg. Sedan 2026-12-09 får bedömaren då en fast miljöregel (`NO_TOOLS_RULE` i `tooling/skillverket/evaluate.py`). Ett krav på att bygga en fil, köra ett skript eller redovisa ett körresultat räknas som uppfyllt om svaret säger att inget har körts och levererar ett komplett, körklart underlag med kommandon. En plan eller ett skelett räcker inte. Ett svar som påstår att något körts underkänns på kravet. Regeln gäller alla villkor lika. Resultat före och efter 2026-12-09 är därför inte direkt jämförbara för de fallen.
- **Bifogade filer:** testmiljön kan inte skicka binära filer. Fall som hänvisar till en bifogad fil har ett textutdrag eller en fiktiv datafil i `tests/fixtures/` via `context_file`.

## Lokala modeller

Lokala öppna modeller körs med leverantören `ollama` i samma testverktyg och med samma fall, villkor och bedömare:

```
python -m tooling.skillverket eval --skills <id> --conditions baseline skill \
  --provider ollama --model gemma4:26b --judge-provider claude-cli --judge-model sonnet --num-ctx 32768
```

- **Kontextfönster (`--num-ctx`)** måste rymma systemprompten (skill och principer, upp till cirka 8 500 tokens), fallet och svaret. Ollama kortar annars tyst av prompten. Svar där prompt och svar fyller fönstret flaggas (`context_full`).
- **Tänkande läge** är avstängt som standard. Med `--think` slås det på. Ange alltid läget i rapporten.
- **Samma neutrala systemprompt** som `claude-cli` i baseline.
- **Mätning per svar** (`usage.local`): tokens, väggtid, tid för prompt och generering, tokens per sekund, laddningstid, modellens minne, systemets minnesanvändning och om svaret avbröts av längdgränsen. Lokala anrop körs ett i taget (`SKILLVERKET_OLLAMA_PARALLEL=1`), så att tiderna går att jämföra. Bedömningen kan ändå köras parallellt med `--workers`.
- **Miljön** (Ollama-version, modellens kontrollsumma, kvantisering, standardparametrar och hårdvara) sparas i råfilen under `environment`.
- **Ingen statuspåverkan:** `--save` spärras för lokala modeller. Statusnivåerna gäller referensmodellen.

Se [förstudien](testresultat/2026-12-14-lokala-modeller-forstudie.md) för val av modeller, kvantisering och motor.

## Kostnader och etapper

Kör alltid `--provider dry-run` först. Det uppskattar antal anrop, token och kostnad. Omfattande körningar (alla skills × alla villkor × upprepningar) ska budgeteras innan de körs. En hel körning med 70 skills, 4 villkor och 3 upprepningar innebär cirka 20 000 modellanrop. Se `docs/testresultat/` för genomförda körningar och deras omfattning.

## Kända begränsningar

- Testfallen är skrivna av samma projekt som skillsen och kan gynna skill-villkoret. Externa testfall från verksamheten behövs.
- AI-bedömare har kända snedvridningar (längd, position, självpreferens). Därför används en annan modell, blindning, binära kriterier och mänskliga stickprov.
- Små urval per skill ger stor osäkerhet. Rapportera n och undvik att dra slutsatser från enstaka fall.

## Visuell utvärdering (fas 2)

Produktionsskills, som presentationer, kartor, infografik, diagram och dokument, testas på fyra nivåer. Nivåerna hålls isär i rapporteringen.

| Nivå | Vad som prövas | Verktyg | Belägg |
|---|---|---|---|
| 1. Filproduktion | Skripten producerar giltiga filer från en specifikation | `skillverket demos`, `pytest tests/skills` | Galleriets `logg.txt`, testresultat |
| 2. Struktur och redigerbarhet | Native-objekt (diagram, former, tabeller och formatmallar), inga element utanför ytan och inga överlapp, teckenstorlek, kontrast, alt-text, läsordning, kartintegritet (alla 290 kommuner, matchning på kod, klasser som täcker data) och siffror mot källa | Skripten i `visuell-granskning`, `kartvisualisering/scripts/kartgranskning.py`, python-pptx, python-docx och openpyxl | Granskningsrapporter i JSON |
| 3. Rendering och visuell bedömning | Hierarki, typografi, grid, färg, luft och om resultatet håller professionell nivå | Rendering med Chrome (SVG/HTML) och LibreOffice (pptx/docx/xlsx, `skillverket demos`); den egna pptx-renderaren som reserv. Därefter bedömning efter rubriken nedan | Förhandsbilder och bedömning |
| 4. Modelljämförelse | Om modellen med skill producerar bättre specifikationer och resultat än utan | `skillverket eval` med villkoren baseline, generisk, skill och skill-refs | Rapport i `docs/testresultat/`, råfil i GitHub-release (se `tests/comparative/arkiv.json`) |

**Rubrik för visuell kvalitet** (0–2 poäng per kriterium):

1. Budskap: rubriken säger slutsatsen och det viktigaste syns först.
2. Hierarki och läsordning.
3. Typografi: högst två typsnitt, konsekvent skala och inga för små texter.
4. Grid och linjering: konsekventa marginaler och avstånd.
5. Färg och kontrast: WCAG 2.2, ingen information enbart via färg.
6. Dataintegritet: korrekta skalor, nollpunkter och klassgränser, osäkerhet redovisas.
7. Källa och metod synliga.
8. Redigerbarhet: native-objekt och strukturerade format.
9. Tillgänglighet: alt-text, datatabell och rörelse som går att stänga av.
10. Uttryck: resultatet passar valt designuttryck och målgrupp.

Ett resultat räknas som godkänt vid minst 15 av 20 poäng och inga 0 på kriterierna 5, 6 eller 7.

Lokal rendering är inget plattformstest. Att en pptx ser rätt ut i förhandsrenderaren visar inte hur Copilot i PowerPoint beter sig. Plattformsstatus höjs bara med ett ifyllt protokoll.
