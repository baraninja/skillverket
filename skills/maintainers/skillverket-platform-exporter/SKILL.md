---
name: skillverket-platform-exporter
description: Bygger och kontrollerar Skillverkets plattformspaket – python -m tooling.skillverket build för plugins, marketplace-manifest för Claude Code och Codex, Gemini CLI-extensions och Microsoft 365 Copilot-zippar – validerar med claude plugin validate och M365-gränserna, kontrollerar att genererade filer är i synk med källan och att bygget är reproducerbart, och förbereder manuella plattformstester enligt docs/plattformstester. Används när förvaltare säger "bygg paketen", "exportera till plattformarna", "validera pluginen", "varför failar synk-kontrollen i CI", "funkar det i M365" eller "förbered plattformstest". Intern förvaltningsskill; publicerar inget.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.2.1
  language: sv
---

# Bygga och kontrollera plattformspaket

All export genereras från `skills/`, `sources/` och `registry/` av byggsystemet (`tooling/skillverket/build.py`, `tooling/skillverket/platforms.py`). Arbetet är att bygga, kontrollera och förklara avvikelser – aldrig att handredigera genererade filer. Formatbesluten bygger på `docs/research/plattformar.md` och sammanfattas i `docs/plattformar.md`.

## När skillen passar – och inte

Passar: bygge efter ändrade skills, felsökning av CI-steget "Genererade filer är i synk", reproducerbarhetskontroll, kontroll av M365-gränser, förberedelse av plattformsprotokoll, uppföljning av ändrade plattformsformat.

Passar inte:
- Release, taggar och GitHub-release → `skillverket-marketplace-publisher`.
- Funktionella testkörningar med modell → `skillverket-skill-evaluator`.
- Innehållsfel i en skill → `skillverket-skill-creator` eller skillens ansvarige.
- Ändring av byggverktygen själva → kräver uttryckligt uppdrag och tester i `tests/tooling/`.

## Grundregler

1. **Redigera aldrig genererat.** `plugins/`, `.claude-plugin/marketplace.json`, `.agents/plugins/marketplace.json`, `UPSTREAM_SOURCES.md`, `THIRD_PARTY_NOTICES.md`, `docs/katalog.md`, `docs/kompatibilitet.md`, `build/` och `dist/` skrivs av `build`. Rätta källan och bygg om.
2. **Plattformsstatus kräver protokoll.** Höj aldrig `platforms.<plattform>` över `paketerad` utan ifyllt protokoll i `tests/platform/<plattform>-<datum>.md` från en människa som faktiskt har installerat och testat (`docs/plattformstester/README.md`). Valideringen stoppar annars.
3. **Påstå bara verifierat stöd.** Skilj officiellt dokumenterat, strukturellt verifierat (format och validerare) och funktionellt verifierat. Gemini CLI är inte installerat i nuvarande testmiljö – Gemini-paket är bara formatkontrollerade.
4. **Publicera inte.** Ingen push, tagg, release, marketplace-registrering eller webbplatsdriftsättning utan uttryckligt godkännande. `build` skriver bara lokalt.
5. **Installera inte i någons miljö utan att fråga.** Testinstallation görs av människan eller i en isolerad testprofil.

## Arbetsgång

1. **Validera källan:**
   ```bash
   .venv/bin/python -m tooling.skillverket validate
   .venv/bin/python -m tooling.skillverket scan
   ```
   Skills med valideringsfel utesluts ur stabila kanalen (`UTESLUTEN <id>` i byggutdata). Stabil kanal kräver minst `strukturellt-verifierad`.
2. **Bygg:**
   ```bash
   .venv/bin/python -m tooling.skillverket build                       # stabil kanal → plugins/, manifest, dist/stable/
   .venv/bin/python -m tooling.skillverket build --channel experimental # även under-utveckling → dist/experimental/
   .venv/bin/python -m tooling.skillverket build --only packages        # bara paket
   ```
3. **Kontrollera plattformsformat** – se `references/plattformsformat.md`:
   ```bash
   claude plugin validate .claude-plugin/marketplace.json --strict
   claude plugin validate plugins/<plugin> --strict
   ```
   Läs `M365-VARNING` i byggutdata och `dist/stable/registry/export-report.json` (`m365`: problem och uteslutna filer per skill).
   Kontrollera Microsoft 365-app-paketen (deklarativ agent och plugin), helst mot Microsofts JSON-scheman:
   ```bash
   SKILLVERKET_MS_SCHEMAS=/mapp/med/teams-1.28.json-och-da-1.9.json .venv/bin/python -m tooling.skillverket m365-check
   ```
4. **Synk med källan** (samma som CI):
   ```bash
   git status --porcelain -- plugins .claude-plugin .agents UPSTREAM_SOURCES.md THIRD_PARTY_NOTICES.md docs/katalog.md docs/kompatibilitet.md
   ```
   Tom utdata = i synk. Annars: genererade filer ska checkas in tillsammans med källändringen.
5. **Reproducerbarhet:** `.venv/bin/python -m tooling.skillverket check-reproducible` bygger två gånger och jämför `SHA256SUMS`. Vid avvikelse: leta efter tidsstämplar, osorterad ordning eller miljöberoenden; `SOURCE_DATE_EPOCH` styr byggdatum.
6. **Verktygstester:** `.venv/bin/python -m pytest -q tests/tooling`.
7. **Plattformstest (manuellt).** Kopiera mallen för plattformen ur `docs/plattformstester/`, välj minst tre fall ur skillens `tests/cases.yaml` (ett `normal`, ett `utanfor-syfte`, ett `saknade-verktyg` eller `promptinjektion`) och lämna till testaren. Statusen höjs först när protokollet är ifyllt.

## Plattformsutgåvor (ADR-0008)

- Varje skill exporteras per plattformsgrupp: `cli` (Claude Code, Codex, Gemini CLI – delar pluginmappar) och `m365`. Utgåvan består av SKILL.md med plattformsblocken filtrerade (`::: plattform cli` … `:::`), filer i `platforms/<grupp>/` och delade filer från `shared/` (`shared_files`).
- Gränser och filtyper står i `registry/platform-profiles.yaml` och tillämpas vid export – inte i källträdet. M365-utgåvan innehåller bara `.md .txt .csv .json .xml .html .py .js` (snittet av vad Copilot Chat och PowerPoint/Excel accepterar); andra filer utesluts automatiskt och valideringen underkänner M365-text som hänvisar till dem.
- M365-organisationspaket byggs från verktygslådor, kategorier och Office-paketet: `packages/m365-agent-builder/` (högst 8 skill-zippar + instruktioner), `packages/m365-app/` (deklarativ agent, `declarativeAgent.json` v1.9) och `packages/m365-plugin/` (manifest 1.28 med `agentSkills`). Förteckning: `registry/m365-packages.json`. Guide: `docs/m365-organisationsdistribution.md`.
- Office-taggar (`powerpoint`, `excel`, `word`) läggs automatiskt i M365-utgåvans frontmatter utifrån `environments`.
- Demonstrationer: `.venv/bin/python -m tooling.skillverket demos [--skill id]` kör `tests/demo.yaml` i det byggda CLI-paketet och renderar förhandsvisningar till `website/gallery/`.

## Felsökning

| Symptom | Trolig orsak | Åtgärd |
|---|---|---|
| CI: genererade filer inte i synk | Källa ändrad utan ombyggnad, eller handredigerad `plugins/` | Kör `build`, checka in resultatet |
| `UTESLUTEN <id>` | Valideringsfel i skillen | Rätta felet i skillen |
| `M365-VARNING … tecken` | SKILL.md över 20 000 tecken | Flytta innehåll till `references/` |
| `M365-VARNING … kompletterande filer` | Fler än 20 filer i paketet | Slå ihop referenser/mallar |
| `(m365) hänvisar till X, som utesluts` | M365-texten nämner en fil som inte får följa med (t.ex. .svg) | Lägg hänvisningen i ett `::: plattform cli`-block och ge M365 ett alternativ |
| `m365-check` rapporterar schemafel | Manifestet följer inte Microsofts schema | Rätta generatorn i `tooling/skillverket/platforms.py` (kräver uppdrag) |
| `check-reproducible` skiljer | Icke-deterministisk utdata | Hitta filen i diffen; rätta generatorn (kräver uppdrag) |
| `claude plugin validate` varnar för okänt fält | Plattformens schema har ändrats | Kontrollera i `docs/research/plattformar.md` och rapportera; ändra inte manifestet för hand |

## Utan verktyg

Utan skal: förklara stegen och felsökningstabellen, men påstå aldrig att bygge, validering eller test har körts. `claude`, `codex` eller `gemini` kan saknas – säg vilka kontroller som då inte gjordes.

## Leverans

Kort rapport: kommandon som kördes och resultat, uteslutna skills, M365-varningar, synk- och reproducerbarhetsstatus, valideringsresultat per plattform (och vad som inte kunde kontrolleras), förberedda protokoll.

## Kvalitetskontroll

- [ ] `validate` utan FEL för de skills som ska med.
- [ ] Inga handredigerade genererade filer.
- [ ] `claude plugin validate` godkänt eller avvikelser rapporterade.
- [ ] M365-gränser kontrollerade.
- [ ] Synk och reproducerbarhet kontrollerade.
- [ ] Plattformsstatus oförändrad utan protokoll.

## Mänsklig granskning

Förvaltaren granskar genererade ändringar i pull requesten. Plattformstester görs av en människa med licens för plattformen; för M365 krävs Copilot-licens och ibland administratör. Ändrade plattformsformat dokumenteras i `docs/research/plattformar.md` av förvaltaren.

## Referensfiler

- `references/plattformsformat.md` – vad som genereras per plattform och gränserna. Läs i steg 3.
- `examples/exempel.md` – felsökning av en CI-körning.
