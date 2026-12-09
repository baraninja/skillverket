---
name: skillverket-skill-creator
description: Skapar en ny skill för Skillverket enligt projektets skillstandard – från metodresearch och källregister till SKILL.md, referensfiler, mallar, exempel, testfall och metadata.yaml – och validerar den med projektets verktyg. Används av förvaltare och bidragsgivare när de säger "skapa en ny skill", "skriv en skill för …", "implementera roadmap-posten …", "gör en skill av den här metoden" eller "bygg ut skillen till full standard". Intern förvaltningsskill för Skillverkets eget repository, inte för verksamhetsfrågor.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.2.1
  language: sv
---

# Skapa en ny skill i Skillverket

Syftet är en skill som tillför verklig metodkunskap för svensk offentlig sektor, passerar `validate` och är ärligt märkt. Arbeta i repositoryts egna konventioner, inte i en generisk skill-mall.

## När skillen passar – och inte

Passar: ny skill från `registry/roadmap.yaml`, en idé från ärendemallen (`docs/mallar/ny-skill.md`) eller en befintlig skill som ska lyftas till full standard.

Passar inte:
- En extern skill ska tas in → `skillverket-skill-importer` (licens och säkerhet först).
- Metodgranskning av en färdig skill → `skillverket-method-reviewer`.
- Anpassning av en metod till svensk förvaltning som eget steg → `skillverket-public-sector-adapter`.
- Funktionella eller jämförande tester → `skillverket-skill-evaluator`.
- Plattformspaket och release → `skillverket-platform-exporter`, `skillverket-marketplace-publisher`.

## Grundregler

1. **Status kräver belägg.** Sätt `strukturellt-verifierad` bara när `validate` passerar utan FEL för skillen, annars `under-utveckling`. Sätt aldrig `review.human_review`, `review.ai_method_review` eller någon status från `funktionellt-testad` och uppåt – de kräver testresultat respektive granskning som du inte har gjort.
2. **Inga påhittade källor.** Skapa `sources/<id>.yaml` bara för källor du faktiskt har öppnat i sessionen. `verification_status: verified` betyder att titel, utgivare och URL är kontrollerade i dag. Saknas webbverktyg: använd befintliga källor eller markera `unverified` och säg det.
3. **Ingen kopierad text.** Skriv eget innehåll. Text från externa repositories får bara användas efter licensgranskning (se `skillverket-license-reviewer`) och ska anges i `upstream`. Återge aldrig standardtext (ISO m.fl.) eller CC BY-SA/NC-material.
4. **Rör bara det du skapar.** Ändra inte `tooling/`, `schemas/`, `registry/`, `docs/`, `shared/`, `plugins/` eller andra skills utan uttryckligt uppdrag. Du får lägga till skillens id i `supports_skills` i en befintlig källa.
5. **Inga injektionslika fraser** i skillfiler (utanför `tests/`). Säkerhetsskanningen stoppar dem, och de är en risk i exporterade paket.
6. **Publicera inte.** Committa, pusha eller öppna pull request bara när människan ber om det.

## Arbetsgång

Skala efter uppdraget: en snabb förbättring av en befintlig skill kräver inte full research.

1. **Läs kontraktet.** `docs/skillstandard.md`, `docs/forfattarguide.md`, `shared/policies/skillverket-principer.md`, referensexemplet `skills/research-analysis/forskningsoversikt/`, `registry/taxonomy.yaml` och posten i `registry/roadmap.yaml`. Kontrollera att id:t inte redan finns (`ls skills/*/`).
2. **Metodresearch.** Vad är etablerad metod, vad säger forskning, vad gäller rättsligt i Sverige? Läs primärkällor. Kontrollera aktuella SFS-nummer, organisationsnamn och versioner mot `docs/research/metodkallor.md` (t.ex. MCF i stället för MSB, Statskontoret i stället för ESV, förordning 2024:183). Sök i `registry/upstream.json` och `docs/research/upstream-inventering.md` efter överlappande externa skills.
3. **Källor.** Sök först: `grep -il "<nyckelord>" sources/*.yaml`. Återanvänd befintliga id:n. Nya källor följer `schemas/source.schema.json`, med rätt `normative_status`.
4. **SKILL.md.** Frontmatter enligt avsnitt 2 i skillstandarden (endast specifikationens fält). Skriv description på svenska med användarnas egna ord. Brödtext helst under 250 rader med disposition: syfte, passar/passar inte, grundregler, arbetsgång, metodval, leverans, kvalitetskontroll, mänsklig granskning, referensfiler.
5. **Referenser, mallar, exempel.** Bara det som tillför värde. Exempel med fiktiva organisationer (Norrby kommun, Region Västmark) och syntetiska data. Filer över 100 rader får innehållsförteckning.
6. **Testfall.** `tests/cases.yaml` enligt `schemas/test-cases.schema.json`: minst 10 fall (12 och `kanslig-information` vid risk `hog`), med `utanfor-syfte`, `ofullstandigt-underlag` och `promptinjektion` med fixture i `tests/fixtures/`. Se `references/testfall.md`.
7. **metadata.yaml.** Se `templates/metadata-mall.md`. Plattformar `paketerad`, `review`-fälten `null`, `version` lika i frontmatter och metadata, en rad i `changelog`.
8. **Validera och rätta.** Kör från repo-roten:
   ```bash
   .venv/bin/python -m tooling.skillverket validate
   .venv/bin/python -m tooling.skillverket scan
   ```
   Åtgärda alla FEL för skillen. Varningar om planerade relaterade skills är godtagbara; varningar om onämnda referensfiler är det inte.
9. **Bygg vid behov.** `.venv/bin/python -m tooling.skillverket build` regenererar `plugins/`, kataloger och `THIRD_PARTY_NOTICES.md`. Redigera aldrig genererade filer för hand.

## Metodval för innehållet

| Situation | Gör så här |
|---|---|
| Metoden har rättsligt stöd | Skilj krav (lag) från rekommendation (myndighet) och egen rekommendation i texten |
| Metoden kan kräva verktyg | Beskriv båda lägena: med verktyg och utan (nivå 1–2), och förbjud låtsade körningar |
| Personuppgifter, sekretess, juridik, vård | Risk `hog`, uttrycklig avgränsning, ≥12 testfall inkl. `kanslig-information` |
| Överlappande extern skill finns | Läs den bara om licensen är MIT/Apache-2.0/CC BY/CC0; ange i `upstream` med commit-SHA |
| Osäkert om en uppgift stämmer | Skriv inte in den, eller markera den som overifierad |

## Visuella och plattformsspecifika skills

Följ `docs/skillstandard.md` avsnitt 10–11. Kort:
- Skilj metodskill (hur man arbetar) från produktionsskill (producerar filen) och länka dem med `related`.
- Skriv det gemensamma först; lägg plattformsskillnader i `::: plattform cli` / `::: plattform m365`-block eller i `platforms/<grupp>/`. M365-utgåvan får bara `.md .txt .csv .json .xml .html .py .js`.
- Använd delade resurser via `shared_files` (t.ex. `shared/scripts/skillverket_design.py` och `shared/assets/geodata/kommuner.json`) i stället för kopior.
- Ange ärliga funktionsnivåer i `environments` och utdataformat i `output_formats`. Instruktioner för Copilot i PowerPoint/Excel bygger på `docs/research/office-copilot.md`.
- Lägg `tests/demo.yaml` med offentliga eller fiktiva data och kör `skillverket demos --skill <id>`; rendera och titta på resultatet.

## Vanliga fel som valideringen eller granskningen fångar

| Fel | Rätta så här |
|---|---|
| `SKILL.md refererar till templates/x.md som inte finns` | Skapa filen eller ta bort hänvisningen |
| `references/y.md nämns inte i SKILL.md` | Lägg till i listan över referensfiler med *när* den ska läsas |
| `källan 'z' finns inte i sources/` | Sök på titel med grep; skapa källfil bara om du verifierat källan |
| Versionskonflikt mellan frontmatter och metadata | Samma `version` på båda ställena |
| `möjlig promptinjektion` i skillfil | Omformulera; citat av angrepp hör hemma i `tests/fixtures/` |
| Description som bara säger *vad* | Lägg till *när*, med användarnas ord och avgränsning |
| Generisk metod utan svensk förankring | Lägg till lagstöd, myndigheter, datakällor och begrepp via `skillverket-public-sector-adapter` |
| Testfall som bara prövar lyckade fall | Lägg till fall där skillen ska säga nej, fråga eller reservera sig |

## Leverans

Rapportera kort: skapade filer, nya källor (och vilka som är verifierade), använd upstream, valideringsresultat (antal FEL/varningar för skillen) och uppgifter du inte kunde verifiera. Redovisa vad som återstår innan nästa statusnivå.

## Kvalitetskontroll

Gå igenom `references/kvalitetskriterier.md` innan du rapporterar.

## Mänsklig granskning

- Ämnesexpert gör metodgranskning (`docs/mallar/metodgranskning.md`) innan skillen används skarpt.
- Förvaltare granskar pull requesten: källor, licens, att status stämmer med belägg.
- Högriskskills kräver även säkerhetsgranskning (`docs/mallar/sakerhetsgranskning.md`).

## Referensfiler

- `references/kvalitetskriterier.md` – checklista före leverans. Läs alltid i slutet.
- `references/testfall.md` – hur bra testfall för skillen skrivs. Läs i steg 6.
- `templates/metadata-mall.md` – utgångspunkt för metadata.yaml.
- `examples/exempel.md` – ett genomarbetat exempel på uppdrag och rapport.
