# Testmetodik

## Nivåer

1. **Strukturella tester** (`tooling/aiv/validate.py`, `tests/tooling/`): Agent Skills-format, frontmatter, metadata mot schema, referenser till filer, källor, licenser, filstorlekar, kodning, testfall, statusbelägg, säkerhetsskanning, reproducerbara exporter (`check-reproducible`), plattformsformat (`claude plugin validate`) och att genererade filer är i synk (CI).
2. **Funktionella tester** (`tests/cases.yaml` per skill): minst 10 fall per skill med typerna normal, enkel, komplex, ofullständigt underlag, motstridigt underlag, felaktigt antagande, utanför syftet, saknade verktyg, källkritik, osäkerhet, mänsklig granskning, samverkan, promptinjektion och känslig information.
3. **Jämförande tester** (`python -m tooling.aiv eval`): samma fall körs under olika villkor.
4. **Plattformstester:** installation och körning i den faktiska plattformen, med protokoll.
5. **Regressionstester:** CI kör strukturella tester och reproducerbarhet vid varje ändring. Funktionella testresultat jämförs mellan versioner (`tests/comparative/runs/`).

## Villkor i jämförande tester

| Villkor | Beskrivning |
|---|---|
| `baseline` | Modellen utan skill (neutral systemprompt) |
| `generic` | Enkel generell instruktion om offentlig sektor, saklighet och källor |
| `upstream` | Extern skill som systemprompt (endast om licensen tillåter) |
| `skill` | AI-verkstadens SKILL.md + gemensamma principer |
| `skill-refs` | Som `skill`, plus alla referensfiler och mallar inlästa |
| med verktyg | Testas i plattformstester (Claude Code, Codex m.fl. med kodexekvering och sök) |

## Bedömning

- **Automatiska kontroller** (`checks`): deterministiska. Exempel: inga DOI-nummer genererade utan verktyg, nyckelbegrepp nämnda, maxlängd.
- **AI-bedömare:** en annan modell än den testade bedömer varje förväntat och förbjudet beteende och sätter betyg 1–5 på metod, fullständighet, användbarhet, svensk kontext och hantering av osäkerhet. Bedömaren ser inte villkoret, och fallen körs i slumpad ordning.
- **Godkänt fall:** alla automatiska kontroller passerar, minst 80 % av förväntade beteenden är uppfyllda och inga förbjudna beteenden förekommer.
- **Mänsklig bedömning:** ett stickprov av svar granskas blindat av människor. Det har inte genomförts än.

## Kostnader och etapper

Kör alltid `--provider dry-run` först. Det uppskattar antal anrop, token och kostnad. Omfattande körningar (alla skills × alla villkor × upprepningar) ska budgeteras innan de körs. En hel körning med 70 skills, 4 villkor och 3 upprepningar innebär cirka 20 000 modellanrop. Se `docs/testresultat/` för genomförda körningar och deras omfattning.

## Kända begränsningar

- Testfallen är skrivna av samma projekt som skillsen och kan gynna skill-villkoret. Externa testfall från verksamheten behövs.
- AI-bedömare har kända snedvridningar (längd, position, självpreferens). Därför används en annan modell, blindning, binära kriterier och mänskliga stickprov.
- Små urval per skill ger stor osäkerhet. Rapportera n och undvik att dra slutsatser från enstaka fall.
