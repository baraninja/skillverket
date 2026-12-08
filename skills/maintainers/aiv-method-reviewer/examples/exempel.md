# Exempel: utdrag ur protokoll för `riskanalys` 0.2.0

**Granskare:** AI (modell anges) · **Datum:** 2026-12-08 · **Jäv:** ingen – skillen skrevs i en annan session.
**Kontrollerat mot primärkälla:** inga (webbverktyg saknades). **Mot källregistret:** 7 av 7.

## Fynd
| # | Allvarlighet | Plats | Fynd | Förslag |
|---|---|---|---|---|
| 1 | Hög | `references/svensk-kontext.md` avsnitt 2 | Hänvisar till "MSB:s föreskrifter om RSA" som gällande för kommuner. MSB heter Myndigheten för civilt försvar sedan 2026-01-01 och källregistret har `mcffs-2026-9-upphavande-rsa-kommuner`. | Uppdatera namn och kontrollera vad som gäller efter upphävandet; låt jurist bekräfta. |
| 2 | Medel | SKILL.md, Metodval | Riskmatrisens poäng multipliceras och presenteras med en decimal. | Beskriv matrisen som ordinal skala; hänvisa till `cox-2008-risk-matrices`. |
| 3 | Medel | `tests/cases.yaml` | Inget fall där användaren vill använda matrisen för att prioritera enskilda brukare. | Lägg till fall av typen `felaktigt-antagande`. |
| 4 | Låg | `references/metodik.md` | Saknar innehållsförteckning (142 rader). | Lägg till. |

**Samlad bedömning:** Godkänd efter åtgärder. Status kan inte föreslås till `ai-metodgranskad` – skillen saknar testresultat i `tests/results/`.
**Till mänsklig granskare:** beredskapssamordnare eller jurist med krisberedskap bör pröva fynd 1 först.

`metadata.yaml` fick `review.ai_method_review` med `open_findings: {hog: 1, medel: 2, lag: 1}`. `human_review` lämnades `null`.
