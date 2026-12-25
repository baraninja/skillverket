# Publiceringskontroll

Checklista inför varje publik release. Den automatiska delen körs med

```bash
python -m tooling.skillverket build
python -m tooling.skillverket publish-check --full --json publish-check.json
```

`publish-check` klassar varje fynd som **blockerare** (måste åtgärdas före release), **väsentlig förbättring** (bör åtgärdas) eller **fortsatt utveckling**. Kommandot avslutas med felkod när det finns blockerare.

Bristande metodisk mognad i en enskild skill är aldrig en blockerare för hela projektet. Det visas i stället genom skillens mognadsnivå. Licensproblem, säkerhetsproblem, känslig information och vilseledande statusangivelser i det som distribueras är blockerare.

## 1. Automatiska kontroller (publish-check)

| Område | Kontroll | Klass vid fynd |
|---|---|---|
| Hemligheter | gitleaks över hela Git-historiken (alla referenser) och arbetsträdet | Blockerare; betrakta fynd som röjda och rotera |
| Hemligheter | Mönster för Cloudflare-, GitHub-, Anthropic- och AWS-nycklar och privata nycklar i spårade filer | Blockerare |
| Privata filer | `.env`, nycklar, `.git`, `__pycache__`, `.claude/settings.local.json` m.fl. bland spårade filer | Blockerare |
| Personuppgifter | E-postadresser som inte är noreply i commit-metadata och Signed-off-by | Blockerare |
| Lokala sökvägar | `/Users/`, `/Volumes/`, temporära kataloger i spårade filer | Väsentlig |
| Projektfiler | README (sv, en), LICENSE, LICENSES/, NOTICE, THIRD_PARTY_NOTICES, SECURITY, CODE_OF_CONDUCT, CONTRIBUTING, GOVERNANCE | Blockerare |
| Licens | Varje paket (skill, M365, Gemini, verktygslåda, Agent Builder) innehåller licensfil | Blockerare |
| Licens | Licensen anges som "föreslagen" | Väsentlig |
| Statuskommunikation | Formuleringar som framställer hela biblioteket som kvalitetssäkrat eller certifierat | Blockerare |
| GitHub Actions | `pull_request_target`, otillförlitlig indata i steg, saknade `permissions`, hemligheter i PR-workflows | Blockerare / väsentlig |
| GitHub Actions | Actions som inte är låsta till commit-SHA | Fortsatt |
| Validering | `validate` (Agent Skills-format, metadata, källor, statusbelägg, SPDX, licensrader, changelog) | Blockerare |
| Säkerhet | `scan` (promptinjektion, osynliga tecken, nätverksanrop, kodexekvering i skills) | Blockerare |
| Webbplats | Exponeringskontroll och interna länkar i den byggda webbplatsen | Blockerare |
| Reproducerbarhet | Två byggen ger identiska kontrollsummor (`--full`) | Blockerare |

## 2. Manuella kontroller

- [ ] **Licenser:** nytt externt material är licensgranskat (`docs/mallar/licensgranskning.md`) och redovisat i `upstream` med relationen `adapted` när något är bearbetat. THIRD_PARTY_NOTICES är genererad och stämmer.
- [ ] **Säkerhet:** nya eller ändrade skript är granskade (`docs/mallar/sakerhetsgranskning.md`), och externa bidrag har gått igenom `skillverket-security-reviewer`.
- [ ] **Status:** inga statusar har höjts utan belägg. Högriskskills (juridik, sekretess, dataskydd, personal, beslutsstöd) har sina begränsningar kvar.
- [ ] **Installation:** snabbstarten i README fungerar från ett konto utan tidigare åtkomst. Ange vad som faktiskt är installationstestat i `docs/plattformar.md`.
- [ ] **Dokumentation:** ändringslogg och releasebeskrivning (`python -m tooling.skillverket.release_notes`) är granskade.
- [ ] **Webbplats:** dev.skillverket.se är granskad före produktion: katalog, skillsidor, galleri, nedladdningar, SHA256SUMS och 404.
- [ ] **Cloudflare:** `wrangler.jsonc` har inga oavsiktliga routes. workers.dev och förhandsadresser är avstängda. Headers och cache är kontrollerade mot den driftsatta miljön (`curl -I`).
- [ ] **GitHub:** grenskydd, Actions-begränsningar, Dependabot, secret scanning, push protection och privat sårbarhetsrapportering är påslagna.
- [ ] **Beslut:** ägaren har godkänt releasen och eventuella kvarstående beslut i `docs/open-source-readiness.md`.

## 3. Release

1. Höj `version` i `registry/project.yaml`, bygg om och skriv en inledning till versionsanteckningarna i `docs/releaser/vX.Y.Z.md`. Skillistan läggs till automatiskt.
2. Tagga `vX.Y.Z` på `main`. Workflowet `release.yml` bygger, validerar, kontrollerar reproducerbarheten och skapar ett **utkast** till GitHub-release med paket, `SHA256SUMS` (sökvägar på webbplatsen) och `SHA256SUMS-release.txt` (filerna som de heter i releasen; M365-paketen per skill har suffixet `-m365`). Releasen har drygt 550 filer, som laddas upp i omgångar för att klara GitHubs hastighetsgräns. Räkna med minst en halvtimme. Avbryts uppladdningen ändå, ladda upp resterande filer med `gh release upload` från ett lokalt bygge, och bara efter att varje fil har kontrollerats mot `SHA256SUMS-release.txt`.
3. Granska utkastet och publicera det manuellt som senaste release (*Set as the latest release*). Testdatareleaser skapas med `--latest=false`.
4. Driftsätt webbplatsen via workflowet *Driftsättning (Cloudflare)* med `environment: production` och `index`, efter godkännande i GitHub-miljön.

Se även [drift-cloudflare.md](drift-cloudflare.md) och [open-source-readiness.md](open-source-readiness.md).
