# Exempel: Digitaliseringsmyndigheten 2027-01-01

**Uppdrag (februari 2027):** "Kör källbevakningen, Digg-länkarna skulle kontrolleras."

1. `watch --links --no-upstream`: `ÅTGÄRD digg-imy-riktlinjer-generativ-ai: kontroll förfallen (2027-02-08)`, `ÅTGÄRD digg-digital-tillganglighet: länken svarar 404`.
2. Kontroll på regeringen.se och den nya myndighetens webbplats: riktlinjerna finns kvar under ny adress med ny utgivare; tillgänglighetsvägledningen har flyttats (exempel – i ett verkligt fall anges faktisk URL som öppnats).
3. Förslag:
   - `digg-imy-riktlinjer-generativ-ai.yaml`: ny `url`, `author_org` "Digitaliseringsmyndigheten (f.d. Digg) och IMY", `last_checked`, `next_check` +6 mån.
   - `digg-digital-tillganglighet.yaml`: ny `url`, notering i `limitations`.
4. Berörda skills (`grep`): `ai-agentutvardering`, `tillganglighetsgranskning`, `malgruppsanpassning`. Innehållet hänvisar till "Digg" som tillsynsmyndighet → föreslår `behover-uppdateras` för `tillganglighetsgranskning` (tillsynsansvaret påverkar råden), bara informera för de två andra.
5. `validate`: 0 nya FEL. Rapport enligt mallen; inget pushat.
