---
name: skillverket-source-maintainer
description: Förvaltar Skillverkets källregister i sources/ – kör bevakningen (python -m tooling.skillverket.watch) för förfallna next_check, döda länkar och upstream-ändringar, kontrollerar lagändringar, upphävda författningar, myndighetsombildningar och nya versioner av vägledningar, föreslår uppdateringar av källfiler som granskningsbara ändringar och flaggar berörda skills med status behover-uppdateras. Används när förvaltare säger "kör källbevakningen", "vilka källor har förfallit", "har lagen ändrats", "myndigheten har bytt namn", "uppdatera källregistret" eller "vilka skills berörs av …". Intern förvaltningsskill; ändrar aldrig skillinnehåll automatiskt.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.1
  language: sv
---

# Förvalta källregistret

Källorna bär skillsens centrala påståenden. När en lag ändras, en myndighet byter namn eller en vägledning ersätts kan många skills bli fel samtidigt. Uppgiften är att upptäcka det, verifiera det och föreslå spårbara ändringar – aldrig att tyst skriva om kvalitetssäkrat innehåll (`tooling/skillverket/watch.py`, `GOVERNANCE.md`).

## När skillen passar – och inte

Passar: periodisk bevakning, en känd förändring (ny lag, ombildning), förfallna `next_check`, trasiga länkar, ny källa som ska registreras, utredning av vilka skills som berörs.

Passar inte:
- Upstream-repositories (nya skills, licensändringar) → `skillverket-upstream-scout`; `watch` rapporterar dock ny HEAD och ändrad licens.
- Omskrivning av skillinnehåll efter en förändring → skillens ansvarige eller `skillverket-skill-creator`; metodbedömning → `skillverket-method-reviewer`.
- Rättslig tolkning av en ändring → jurist.

## Grundregler

1. **Verifiera innan du ändrar.** Uppdatera `last_checked` och `verification_status: verified` bara när du faktiskt har öppnat källan i sessionen och kontrollerat titel, utgivare, URL och att påståendena i `supports_claims` fortfarande stämmer. Annars `partially-verified` eller `unverified`.
2. **Primärkällor för rätt.** Lagändringar kontrolleras mot riksdagen.se (SFS, konsoliderad text), regeringen.se och EUR-Lex – inte mot nyhetsartiklar. Notera ändrings-SFS och ikraftträdande.
3. **Ändra inte skillinnehåll automatiskt.** Föreslå. Berörda skills flaggas; texten ändras av ansvarig i en separat, granskad ändring.
4. **Spara historiken.** Upphävda författningar och ersatta vägledningar raderas inte. Skapa ny källfil för den nya och markera den gamla (t.ex. `-upphavd` i titeln eller `limitations`: "Upphävd ÅÅÅÅ-MM-DD, ersatt av …"), som `forordning-2007-1244-upphavd` och `forordning-2024-183-konsekvensutredningar`. Byt aldrig id på en befintlig källa.
5. **Inga påhittade URL:er.** Saknas ny adress: notera det.
6. **Publicera inte.** Arbeta på en gren; committa, pusha eller skapa ärenden bara på uttrycklig begäran.

## Arbetsgång

1. **Kör bevakningen:**
   ```bash
   .venv/bin/python -m tooling.skillverket.watch --out watch-report.md            # förfallna kontroller + upstream
   .venv/bin/python -m tooling.skillverket.watch --links --no-upstream --out watch-report.md   # med länkkontroll
   ```
   Rapporten listar `ÅTGÄRD`-rader för förfallna `next_check`, länkar som svarar 404/410 eller fel, upstream med ny commit eller licens, och skills som berörs. 403/405/429 betyder ofta att webbplatsen blockerar automatiska kontroller – kontrollera manuellt.
2. **Prioritera:** rättsliga krav (`normative_status: rattsligt-krav`) och källor som många skills använder först. Räkna berörda skills: `grep -l "<källid>" skills/*/*/metadata.yaml`.
3. **Kontrollera varje källa** enligt `references/kontrollrutin.md`: finns den, är den ändrad, ersatt eller upphävd, har utgivaren bytt namn, stämmer `supports_claims`?
4. **Jämför med kända förändringar** i `docs/research/metodkallor.md` och uppdatera den bara om förvaltaren ber om det.
5. **Föreslå ändringar:**
   - Källfiler: uppdatera `last_checked`, `next_check` (rättsliga och AI-källor normalt 6 månader, forskning 12), `url`, `version`, `limitations`, `verification_status`; nya källor enligt `schemas/source.schema.json`.
   - Berörda skills: föreslå `status: behover-uppdateras` i `metadata.yaml` med changelog-rad (patch-höjning) som anger källan och förändringen – endast när innehållet sannolikt är fel eller inaktuellt, inte vid ren länkändring.
6. **Validera:** `.venv/bin/python -m tooling.skillverket validate`.
7. **Rapportera** enligt `templates/bevakningsrapport.md`.

## Utan verktyg

Utan skal eller webb: säg det, förklara rutinen, lista källor som enligt registret har passerat `next_check` om du kan läsa filerna, och ge kommandona. Påstå aldrig att en lag är oförändrad eller att en länk fungerar.

## Leverans

Bevakningsrapport med: vad som kontrollerades och hur, förändringar med belägg (SFS-nummer, datum, URL), föreslagna ändringar per källfil, skills som föreslås få `behover-uppdateras` med motivering, och vad som inte kunde kontrolleras.

## Kvalitetskontroll

- [ ] Varje "verified" bygger på en kontroll i sessionen.
- [ ] Rättsliga ändringar har ändrings-SFS/CELEX och ikraftträdande.
- [ ] Inga id:n bytta, inga historiska källor raderade.
- [ ] Berörda skills listade; statusförslag motiverade.
- [ ] `validate` utan nya FEL.

## Mänsklig granskning

Förvaltaren granskar ändringarna i pull request. Rättsliga förändringar med betydelse för skillsens råd bekräftas av jurist. Skillansvariga får besked om `behover-uppdateras` och ansvarar för innehållsändringen.

## Referensfiler

- `references/kontrollrutin.md` – hur olika källtyper kontrolleras och vanliga förändringstyper. Läs i steg 3.
- `templates/bevakningsrapport.md` – rapportmall.
- `examples/exempel.md` – exempel: en myndighetsombildning slår igenom i flera skills.
