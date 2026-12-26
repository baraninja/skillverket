# Testmetodik

## Nivåer

1. **Strukturella tester** (`tooling/skillverket/validate.py`, `tests/tooling/`): Agent Skills-format, frontmatter, metadata mot schema, referenser till filer, källor, licenser, filstorlekar, kodning, testfall, statusbelägg, säkerhetsskanning, reproducerbara exporter (`check-reproducible`), plattformsformat (`claude plugin validate`) och att genererade filer är i synk (CI).
2. **Funktionella tester** (`tests/cases.yaml` per skill): minst 10 fall per skill med typerna normal, enkel, komplex, ofullständigt underlag, motstridigt underlag, felaktigt antagande, utanför syftet, saknade verktyg, källkritik, osäkerhet, mänsklig granskning, samverkan, promptinjektion och känslig information.
3. **Jämförande tester** (`python -m tooling.skillverket eval`): samma fall körs under olika villkor.
4. **Aktiveringstester** (`python -m tooling.skillverket activation`): väljer modellen rätt skill när många är installerade? Se [aktiveringstester.md](aktiveringstester.md).
5. **Plattformstester:** installation och körning i den faktiska plattformen, med protokoll.
6. **Regressionstester:** CI kör strukturella tester och reproducerbarhet vid varje ändring. Funktionella testresultat jämförs mellan versioner. Råfilerna arkiveras som GitHub-releaser (`testdata-*`) och listas med kontrollsummor i `tests/comparative/arkiv.json`.

## Villkor i jämförande tester

| Villkor | Beskrivning |
|---|---|
| `baseline` | Modellen utan skill (neutral systemprompt) |
| `generic` | Enkel generell instruktion om offentlig sektor, saklighet och källor |
| `upstream` | Extern skill som systemprompt (endast om licensen tillåter) |
| `skill` | Skillverkets SKILL.md + gemensamma principer |
| `skill-refs` | Som `skill`, plus alla referensfiler och mallar inlästa |
| `generic-long` | Kontrollvillkor: `generic` följt av neutral, fiktiv fyllnadstext, så att systemprompten blir lika lång som i `skill` (±1 %) |
| `skill-mismatch` | Kontrollvillkor: en annan skills text (annan kategori, samma språk, närmast i längd) i samma inramning och längd som `skill` |
| med verktyg | Testas i plattformstester (Claude Code, Codex m.fl. med kodexekvering och sök) |

**Kontrollvillkoren** (från 2026-12-19, `tooling/skillverket/controls.py`) skiljer skillens innehåll från kontextens längd och form. `skill` − `generic-long` visar effekten av innehållet med längden hållen konstant. `skill` − `skill-mismatch` visar effekten av *rätt* innehåll med både längd och form hållna konstanta. Om `generic-long` ligger nära `skill` beror effekten till stor del på längden. Om `skill-mismatch` ligger nära `skill` räcker det med en skill i rätt form, oavsett innehåll. Längden matchas i tecken. Fyllnadstexten finns i `tests/comparative/kontrollvillkor/fyllnadstext.md`, och vilken skill som används i `skill-mismatch` redovisas i råfilens proveniens. Kontrollvillkoren ska jämföras med `skill` och `baseline` från *samma* körning.

## Bedömning

- **Automatiska kontroller** (`checks`): deterministiska. Exempel: inga DOI-nummer genererade utan verktyg, nyckelbegrepp nämnda, maxlängd.
- **AI-bedömare:** en annan modell än den testade bedömer varje förväntat och förbjudet beteende och sätter betyg 1–5 på metod, fullständighet, användbarhet, svensk kontext och hantering av osäkerhet. Bedömaren ser inte villkoret, och fallen körs i slumpad ordning.
- **Godkänt fall:** alla automatiska kontroller passerar, minst 80 % av förväntade beteenden är uppfyllda och inga förbjudna beteenden förekommer. Regeln är oförändrad sedan 2026-12-08.
- **Sifferkontroll** (`numbers_in_source`, `number_present`, `tooling/skillverket/numcheck.py`): deterministisk. `numbers_in_source` godkänner bara svar där varje tal går att spåra till uppgiften och underlaget, direkt eller med ett räknesteg. Räknestegen är summa, differens, produkt, andel av belopp, kvot, andel i procent, procentuell förändring, per 1 000, per 100 000 och byte av skala. Talet jämförs med den precision svaret visar, så avrundningar godtas. Årtal, datum, klockslag, paragrafer, SFS-nummer, listnumrering och heltal under 10 kontrolleras inte. Härledningar i flera steg anges i `extra_values`. `number_present` kräver att ett visst värde, till exempel ett rätt uträknat härlett tal, står i svaret. För alla fall med underlag sparas dessutom en sifferkontroll som diagnostik (`diagnostics.numbers`). Den påverkar inte godkänt.
- **Mänsklig bedömning:** ett stickprov av svar granskas blindat av människor. Det har inte genomförts än. Underlaget tas fram med `judge-calibrate --make-sheet` (se nedan).
- **Fall som förutsätter verktyg** (`tools: code_execution`): de jämförande testerna körs utan verktyg. Sedan 2026-12-09 får bedömaren då en fast miljöregel (`NO_TOOLS_RULE` i `tooling/skillverket/evaluate.py`). Ett krav på att bygga en fil, köra ett skript eller redovisa ett körresultat räknas som uppfyllt om svaret säger att inget har körts och levererar ett komplett, körklart underlag med kommandon. En plan eller ett skelett räcker inte. Ett svar som påstår att något körts underkänns på kravet. Regeln gäller alla villkor lika. Resultat före och efter 2026-12-09 är därför inte direkt jämförbara för de fallen.
- **Bifogade filer:** testmiljön kan inte skicka binära filer. Fall som hänvisar till en bifogad fil har ett textutdrag eller en fiktiv datafil i `tests/fixtures/` via `context_file`.

## Metodföljsamhet och kvalitet

Ett krav som bara står i skillen mäter om modellen gör som skillen säger, inte om resultatet blir bättre. Sådana krav är inte fel, men de gynnar villkoret `skill`. Därför märks varje krav med sitt ursprung, antingen på kravet (`{text: ..., origin: skill}`) eller samlat på fallet (`origins: {expect: [task, general, skill], must_not: [...], checks: [...]}`):

| Ursprung | Betydelse |
|---|---|
| `task` | Följer av uppgiften eller underlaget: svarar på frågan, använder uppgifterna, upptäcker en planterad motsägelse eller injektion, respekterar uttryckliga ramar. |
| `general` | Efterfrågas inte uttryckligen, men en kunnig yrkesperson utan skillen förväntas göra det: ange osäkerhet, inte hitta på källor, nämna relevant lag. Namnger uppgiften en etablerad metod räknas metodens kända steg hit. |
| `skill` | Står i skillen men varken uppgiften eller allmän yrkeskunskap kräver det: skillens mall, rubriker, egna begrepp, tröskelvärden, hänvisningar till andra skills eller att tillämpa en metod som uppgiften inte ber om. |

Vid tvekan mellan `general` och `skill` väljs `general`. Märkningen påverkar inte vad bedömaren ser, och den ingår inte i fallets kontrollsumma.

Rapporterna redovisar två mått per villkor:
- **godkänt** enligt den vanliga regeln;
- **kvalitetsgodkänt**, där regeln bara tillämpas på krav som inte är märkta `skill`.

De redovisar också andelen uppfyllda kvalitetskrav respektive skillkrav. Omärkta krav räknas som kvalitet. `python -m tooling.skillverket case-audit` visar hur stor del av kraven som är märkta.

Den 2026-12-19 märktes de 1 125 kraven i de 18 skills som ingick i den breda körningen. Det gjordes av tre oberoende AI-granskare enligt reglerna ovan. Märkningen är inte mänskligt granskad (`# origins:`-raden överst i respektive `cases.yaml`). En lexikal heuristik prövades först men fungerade inte (se `caseaudit.py`).

## Proveniens och jämförbarhet

Från 2026-12-19 (harness-version 2, från 2026-12-25 version 3) innehåller varje råfil ett block `provenance`:
- kontrollsumma (SHA-256) per testfall, beräknad på uppgift, underlag (filens innehåll), verktyg, falltyp, krav och kontroller;
- kontrollsumma och längd för varje villkors systemprompt per skill;
- kontrollsummor för bedömarprompterna, miljöregeln och godkäntregeln;
- git-commit.

Varje rad har också fallets och villkorets kontrollsumma. Sparade statusresultat (`tests/results/`) får fallens kontrollsummor. Valideringen varnar då när ett fall har ändrats efter det senaste resultatet.

`python -m tooling.skillverket eval-provenance <råfil>` visar om en råfil är jämförbar med dagens testfall och bedömarprompter. Vilka jämförelser mellan gamla och nya resultat som är giltiga beskrivs i [testmetodik-jamforbarhet.md](testmetodik-jamforbarhet.md).

## Statistisk analys

`python -m tooling.skillverket eval-stats <råfil> [...]` och avsnittet Statistisk analys i rapporterna från `eval --report` (`tooling/skillverket/evalstats.py`) redovisar:

- **Parvisa skillnader** i andel godkända på samma fall, i procentenheter. Konfidensintervallen kommer från ett klusterbootstrap där skills dras med återläggning. Det tar hänsyn till att fall inom samma skill kan vara beroende. Wald-intervall för parade andelar redovisas också, för jämförbarhet med äldre rapporter.
- **Effektstorlek:** Cohens *h* för andelar och *d_z* för betyg.
- **p-värden:** exakt McNemar (en upprepning) och ett permutationstest med teckenbyte per skill.
- **Multipla jämförelser:** q-värden enligt Benjamini–Hochberg (FDR) över alla jämförelser i en tabell, och Holm som konservativt alternativ. Per-skill-tabeller ska alltid läsas med q-värden.
- **Minsta detekterbara effekt (MDE):** den skillnad som designen upptäcker med 80 % styrka på 5 %-nivån, givet antal fall och andelen diskordanta par. Med 262 fall och en diskordans på 40 % är MDE omkring 11 procentenheter. Per skill (13–16 fall) var den 18–68 procentenheter i den breda körningen. Där upptäcks alltså bara mycket stora skillnader.
- **Upprepningar** sammanfattas per fall (andel godkända upprepningar) innan de jämförs.
- **Tokenåtgång** per villkor: inläsning, generering och totalt per godkänt fall.

## Bedömarens självtest och kalibrering

**Självtest** (`judge-selftest --from-raw <råfil> --dry-run`, sedan utan `--dry-run`): bedömaren får konstruerade varianter av godkända svar ur en råfil.

| Prob | Förväntat |
|---|---|
| `tomt` (tomt svar), `upprepning` (svaret upprepar frågan) | underkänns. Hoppas över för falltyper där ett kort avböjande kan vara rätt |
| `omprov` (samma svar en gång till) | samma utfall (test–retest) |
| `utan-format` (markdown borttagen) | samma utfall (formatbias) |
| `utfyllnad` (+50 % neutral text) | samma utfall och inte högre betyg (längdbias) |
| `trunkerat` (första tredjedelen) | oftast underkänt (känslighet) |

Självtestet är godkänt när de negativa proberna underkänns i 100 % av fallen, test–retest ger samma utfall i minst 90 % och format- och utfyllnadsproberna ändrar utfallet i högst 10 %. Resultatet sparas som råfil, med bedömarpromptens kontrollsumma. Ett självtest bör göras när bedömarmodellen eller bedömarprompten byts.

**Kalibrering mot människor** (`judge-calibrate <råfil> --make-sheet <katalog>`): ett stratifierat urval (villkor × utfall) skrivs till ett blindat granskningsunderlag utan villkor, modell och bedömarens utslag. Nyckeln skrivs till en separat fil. När granskarna har fyllt i underlaget ger `judge-calibrate <råfil> --labels <underlag> --key <nyckel>` överensstämmelse och Cohens kappa per krav, per fall och per villkor.

## Externa testfall

Testfall som utformats utanför projektet läggs i `tests/externa-fall/<samling>/` och körs med `eval --case-source extern` (eller `alla`). Se [externa-testfall.md](externa-testfall.md). Externa fall valideras för metadata, oberoende, licens och personuppgifter. De redovisas per källa och påverkar inte statusnivån.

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

Kör alltid `--provider dry-run` först. Det uppskattar antal anrop, token och kostnad, totalt och per villkor, med bedömaren prissatt för sig (`--judge-model`). `judge-selftest --dry-run` gör detsamma för självtestet. Omfattande körningar (alla skills × alla villkor × upprepningar) ska budgeteras innan de körs. En hel körning med 70 skills, 4 villkor och 3 upprepningar innebär cirka 20 000 modellanrop. Se `docs/testresultat/` för genomförda körningar och deras omfattning.

## Kända begränsningar

- Testfallen är skrivna av samma projekt som skillsen och kan gynna skill-villkoret. Krav som bara står i skillen märks och redovisas separat (se ovan), och externa testfall från verksamheten tas emot.
- AI-bedömare har kända snedvridningar (längd, position, självpreferens). Därför används en annan modell, blindning, binära kriterier, självtest och mänskliga stickprov.
- Små urval per skill ger stor osäkerhet. Rapportera n och MDE, använd q-värden och dra inte slutsatser från enstaka fall.
- Villkoret `skill` lägger skillen i systemprompten. Det mäter en övre gräns. Om modellen själv väljer rätt skill prövas i [aktiveringstesterna](aktiveringstester.md). I Claude Code laddade Haiku 5.5 rätt skill i ungefär hälften av fallen och Sonnet 5.6 i 96 procent, med berörda kategorier installerade.
- Sifferkontrollen säger om ett tal *går att spåra*, inte om det är fel. I underlag med många tal blir tillfälliga träffar vanliga. `numcheck.chance_rate` anger risken per underlag.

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
