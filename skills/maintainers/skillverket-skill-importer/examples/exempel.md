# Exempel: två importer

## A. Stoppas vid licensgrinden
**Uppdrag:** "Importera `meeting-minutes` från exempel-kommun/ai-stod."
- Inventering: SKILL.md + `scripts/upload.sh`. HEAD-SHA låst.
- Licens: ingen licensfil på någon nivå; API ger `null`.
- Beslut: får inte användas som text. Säkerhetsgrinden genomförs ändå kort eftersom README innehöll en uppmaning till AI-agenter att köra scriptet – noterat som fynd till `registry/upstream.json` (`security_notes`).
- Rapport: "Ingen import. Förslag: be ägaren lägga till licens, eller skriv `motesanteckningar` självständigt via `skillverket-skill-creator`. Upstream kan anges som `inspiration` endast om idén faktiskt används."

## B. Genomförs som `adapted`
**Uppdrag:** "Använd `validate-data` (Apache-2.0) som grund för en checklista i `datakvalitetsgranskning`."
- Licens: `LICENSE.txt` i skillmappen = Apache-2.0; ingen NOTICE-fil. Beslut: får bearbetas.
- Säkerhet: endast markdown, inga scripts; inga dolda tecken (kontrollerat med `scan` efter kopiering till en temporär skillmapp).
- Metod: bra struktur för granskningssteg; saknar röjandekontroll, officiell statistik och små tal.
- Anpassning: checklistan översätts och kompletteras med SCB:s kvalitetsbegrepp och röjandekontroll; affärsexempel byts mot Kolada-nyckeltal. Filen `references/granskningssteg.md` får märkningen "Bearbetad från anthropics/knowledge-work-plugins (data/skills/validate-data/SKILL.md, commit dd766e19e97d), licens Apache-2.0. Ändrad av Skillverket."
- `upstream`: `{repo: anthropics/knowledge-work-plugins, path: data/skills/validate-data/SKILL.md, commit: <40 tecken ur registret>, relation: adapted, license: Apache-2.0}`.
- `build` → `THIRD_PARTY_NOTICES.md` listar bearbetningen. `validate`: 0 FEL.
