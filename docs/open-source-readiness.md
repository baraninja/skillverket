# Open source readiness – Skillverket

**Datum:** 2026-12-09 · **Gren:** `cloudflare-och-oppen-kallkod` · **Repo:** `baraninja/skillverket` (privat)

## Samlad bedömning

**Lanserat 2026-12-10.** Repot är publikt, skillverket.se är i drift och v0.1.0 är publicerad. Rapporten nedan beskriver läget inför lanseringen; avsnittet *Lansering 2026-12-10* sist redovisar genomförandet.

Säkerhet och licens, som var de högsta prioriteringarna, är åtgärdade:

- **Inga hemligheter.** Gitleaks har skannat hela historiken och arbetsträdet utan fynd.
- **Ingen privat e-post.** Ägarens personliga adress finns inte längre i commit-metadata.
- **Licensfelen är rättade.** Bara ett verkligt fel hittades, en MIT-notis som saknades, och det är åtgärdat.
- **Positioneringen beskriver ett öppet exempelbibliotek** med tydliga förbehåll om mognad och ansvar.
- **Utvecklingsmiljön är driftsatt och skyddad.**

`publish-check` visar **0 blockerare**.

Fyra saker återstår innan repot görs publikt, och alla kräver ditt beslut eller en åtgärd i ett GitHub-gränssnitt (se [Beslut](#beslut-som-kräver-ditt-godkännande) och [Exakta steg](#exakta-steg-för-att-göra-repot-publikt)):

1. Merga arbetsgrenen till `main`.
2. ~~Ta ställning till licensfrågorna~~ (klart: modell A, och materialet är framtaget på fritiden).
3. Göra repot publikt och direkt därefter slå på de skydd som bara finns för publika repon.
4. Godkänna produktionslanseringen av skillverket.se.

## Genomförda åtgärder

| Område | Åtgärd |
|---|---|
| Git-historik | Omskriven med `git filter-repo`: ägarens e-post är ersatt av GitHub-noreply i författare, committer och Signed-off-by. Det gamla repot heter nu `skillverket-arkiv` och är privat. Ett nytt repo med den rensade historiken är skapat, eftersom GitHubs `refs/pull/*` inte kan raderas och hade exponerat adressen. Säkerhetskopian finns lokalt utanför repot. Global git-identitet är satt till noreply. |
| Hemligheter | Gitleaks över alla referenser och arbetsträdet: inga fynd. Cloudflare-tokenen ligger bara som GitHub Secret och har tagits bort ur arkivrepot. |
| Lokala sökvägar | Temporära sökvägar är borttagna ur 70 demologgar, 8 eval-körningar och research-anteckningar. `demos.py` ersätter dem framöver. |
| `.gitignore` | Täcker `.wrangler/` (som innehåller konto-id och plats), `.dev.vars`, `.env.*`, nycklar, `node_modules`, loggar och editorkataloger. |
| Licens | QR-modulen är bearbetad från Project Nayukis QR Code generator (MIT). Den har nu MIT-notis, SPDX `Apache-2.0 AND MIT`, `LICENSES/MIT.txt` och en upstream-post som gör att källan och MIT-texten följer med paketet. Ett 40-tal kodfiler som angav CC BY i texten men Apache-2.0 i SPDX-huvudet är rättade, och `validate` stoppar sådana fall framöver. Licensrader som skripten skrev in i användarnas egna filer är borttagna. |
| Licens | GOVERNANCE, förvaltningsskills, licensunderlaget och sidfoten anger att licensmodell A är beslutad. Jämförelsen med anthropics/skills är rättad: de använder Apache-2.0 för hela skillmappen. Paketens LICENSE.txt har repo-URL och föreslagen attribution. |
| Data | NOTICE omfattar Kolada i `tests/demo`, SKR:s kommungruppsindelning och Koladas namn i `omradeskoder.csv`. `shared/assets/geodata/README.md` anger källor och villkor. Två galleriobjekt med egna beräkningar (rang och median) anger nu "Egen bearbetning av data från Kolada", enligt Koladas villkor. |
| Positionering | Ny huvudbeskrivning på svenska och engelska i `registry/project.yaml`. Den är enda källan för marketplace-manifest och webbplats. Formuleringar som framställde hela biblioteket som kvalitetssäkrat är borttagna. README (sv, en), startsidan och kvalitetssidan har förbehåll om mognad, plattformsstöd, risk, professionellt ansvar och självständighet. |
| Kvalitetskommunikation | Mognadsnivåerna Experimentell, Exempel, Testad, Granskad och Rekommenderad grupperar de befintliga statusarna utan att ändra kriterierna. De visas på skillsidor och kort. Kvalitetssidan skiljer på fyra frågor: får skillen spridas, hur mogen är den, var fungerar den och passar den för verksamhetskritiskt arbete. |
| Bidrag | Sex guider i `docs/bidra/`, ärendemallen *Plattformstest*, konfiguration för ärendemallar med länk till privat säkerhetsrapportering, och en DCO-kontroll i CI för pull requests. |
| Publiceringskontroll | Nytt kommando: `python -m tooling.skillverket publish-check`. Checklistan finns i [publiceringskontroll.md](publiceringskontroll.md). |
| Drift | Cloudflare Workers Static Assets: `dev.skillverket.se` är driftsatt bakom Cloudflare Access. Produktionen är förberedd utan domän och www-omdirigeringen är förberedd. Säkerhetsheaders, cache, robots.txt per miljö, sitemap, kanoniska länkar, Open Graph och 404 är på plats, och `deploy-prepare` gör exponerings- och länkkontroll. Detaljer i [drift-cloudflare.md](drift-cloudflare.md). |
| GitHub | Grenskydd på `main` med krav på PR och CI, utan force-push eller radering. Actions är begränsade till GitHubs egna och har läsbehörighet som standard. Dependabot-varningar och säkerhetsuppdateringar är påslagna. Miljöerna dev och production finns, och production får bara driftsättas från main. 20 topics är satta och Wiki är avstängd. |
| Lansering | Strategi, releasebeskrivning, presentation på svenska och engelska, introduktion till Agent Skills, utvalda skills, LinkedIn-utkast, externa kataloger med krav och en plan för communitybyggande finns i [lansering/](lansering/). |

## Genomförda säkerhetskontroller

| Kontroll | Resultat |
|---|---|
| Gitleaks, hela historiken (alla referenser) och arbetsträdet | Inga fynd |
| Onåbara git-objekt (lokalt) | Inga fynd. De pushas inte, och det nya repot har bara den omskrivna historiken. |
| Personuppgifter i filer och historik (e-post, personnummer, telefon) | Inga verkliga personuppgifter. Testdata är syntetiska. |
| Privata URL:er, hostnamn och MCP-ändpunkter | Inga i spårade filer |
| Bildmetadata (PNG, PDF, Office) | Ingen GPS och inga författaruppgifter |
| Skript som följer med skills (48 st) | Inga nätverksanrop, ingen eval/exec. Ett subprocess-anrop (headless Chrome för förhandsvisning) är dokumenterat. |
| GitHub Actions | Ingen `pull_request_target`. Inga hemligheter i jobb som startas av pull requests. Explicita behörigheter. Actions-loggarna är granskade utan fynd. |
| Webbplatsen (byggd) | Inga otillåtna filer, hemligheter, lokala sökvägar eller trasiga interna länkar |
| Driftsatt utvecklingsmiljö | HTTPS (Let's Encrypt, TLS 1.2 och högre), http omdirigeras med 301, Access stoppar anonyma besökare. Headers och cache är verifierade lokalt med samma konfiguration. |

## Licensbedömning

Licensmodell A (Apache-2.0 för kod, CC BY 4.0 för innehåll, DCO) är genomförd och fungerar i bygget. Den motsvarar Agent Skills-specifikationens egen modell.

- Alla 91 Python-filer har SPDX-huvud.
- Alla 359 källor har villkor för återanvändning.
- Geodata från SCB är CC0.
- Inget NC-, SA- eller GPL-material och inga varumärkeslogotyper har hittats.
- De 392 referensfilerna är stickprovsgranskade, inte lästa i sin helhet.

Licensgranskningen rekommenderade att behålla modell A, och ägaren beslutade det 2026-12-09. Alternativen är att erbjuda skillinnehållet under "CC-BY-4.0 OR Apache-2.0", eller att använda Apache-2.0 för hela skillmappen som anthropics/skills gör. Ett eventuellt byte bör beslutas **innan externa bidrag tas emot**.

## Verifierade distributionspaket

| Paket | Verifiering |
|---|---|
| Skills (zip) | 103 st. Byggs reproducerbart (363 filer med identiska kontrollsummor) och har LICENSE.txt med attribution och upstream-licenser. |
| Claude Code-marketplace | `claude plugin validate` godkänner marknadsplatsen och alla 24 plugins. Alla 24 installerade med Claude Code 2.1.340 från en lokal klon i en isolerad konfiguration (2026-12-09); Claude Code listar 192 skills (skills i flera verktygslådor räknas flera gånger). Aktivering i en session är inte testad. |
| Codex-marketplace | Alla 24 plugins installerade med codex-cli 0.167.0 från en lokal klon i en isolerad `CODEX_HOME` (2026-12-09); 192 SKILL.md på plats. Aktivering i en session är inte testad. |
| Gemini CLI-extensions | Alla 24 paket har ett giltigt `gemini-extension.json` med namn och version (kontrollerat 2026-12-09). Installation är inte testad eftersom Gemini CLI inte finns i testmiljön. |
| Microsoft 365 (skills, Agent Builder, app-paket) | Validerade mot Microsofts scheman i CI (`m365-check`) |
| Webbplatsens nedladdningar | Paket och `SHA256SUMS` serveras från dev.skillverket.se |

Installation från ett konto utan tidigare åtkomst kan bara testas när repot är publikt. Det ingår i stegen nedan. Funktionella tester i plattformarna redovisas i `docs/plattformar.md` och `docs/testresultat/`.

## Testresultat

Uppdaterat vid slutgranskningen av designlyftet 2026-12-09 (gren `feature/design-system-and-ux-redesign`, körd från en ren klon utan byggfiler):

- **Validering:** 103 skills och 359 källor, 0 fel, 2 varningar. Varningarna gäller `tjansteskrivelse` och `offentlighet-sekretess`, vars SKILL.md är cirka 470 tecken över Microsofts rekommendation på 20 000 tecken för M365. De utesluts därför ur M365-organisationspaketen men kan fortfarande laddas upp en och en.
- **Säkerhetsskanning:** 0 fel.
- **pytest:** 270 godkända, 2 överhoppade (kräver lokala kopior av Microsofts Power BI-scheman). Testerna går igenom före första bygget, alltså utan `dist/`.
- **Reproducerbart bygge:** 363 filer med identiska kontrollsummor.
- **`deploy-prepare --env dev`:** 802 filer, inga exponerings- eller länkproblem.
- **`publish-check`:** 0 blockerare, 0 väsentliga, 4 fortsatt utveckling (actions som inte är låsta till SHA).

## Kvarstående punkter

### Blockerare

Inga i repots innehåll. Det som återstår före publicering är ägarbeslut och inställningar som kräver ett publikt repo (se nedan).

### Väsentliga förbättringar (behöver inte hindra lansering)

1. **Licensfil på toppnivå i paket som samlar flera skills.** Det gäller Agent Builder-, Gemini- och verktygslådepaketen. Varje inre skill har sin LICENSE.txt, men den yttre zip-filen saknar LICENSE och NOTICE.
2. **REUSE-märkning.** Det saknas `REUSE.toml` för filer utan SPDX-huvud (markdown, yaml, binärer, data), `LICENSES/CC0-1.0.txt` och SPDX-huvuden i `.github/*.yml`.
3. **Fullständigare THIRD_PARTY_NOTICES.** Den bör även lista körberoenden för skripten (python-pptx, matplotlib med flera, som inte distribueras) och att uppförandekoden är bearbetad från Contributor Covenant.
4. **Rotfilen `LICENSE`** är en förklarande text som GitHub inte känner igen som licens. Överväg att lägga Apache-2.0 som `LICENSE` och förklaringen i README.
5. **Skyddad produktionsmiljö.** GitHub-miljön production saknar krav på godkännare (det kräver ett publikt repo eller Enterprise), och Cloudflare-tokenen ligger som repo-hemlighet i stället för miljöhemlighet.

### Fortsatt utveckling

- Lås actions till commit-SHA. Ta bort `|| true` vid nedladdningen av scheman i `ci.yml`.
- Blockera nätåtkomst för headless Chrome i `shared/scripts/pptx_forhandsvisning.py`.
- Svenska mönster i säkerhetsskanningen för prompt injection, eftersom civic-skill-exchange visar att engelska mönster missar svensk text.
- Metadata för räckvidd (generell, offentlig sektor eller Sverigespecifik). Förslag: ett valfritt fält `applicability` i `metadata.yaml` som visas i katalogen. Klassningen av 92 skills kräver bedömning och bör göras skill för skill.
- `publiccode.yml` för EU OSS Catalogue. `llms.txt` och `index.json` för agenter.
- Flytta råfilerna i `tests/comparative/runs/` (cirka 20 MB) till release-artefakter.
- Länkar från skillsidor till förifyllda GitHub-ärenden.
- Metodgranskning av sakkunniga, med högriskskills först. Omkörning av funktionella tester för att uppdatera statusar där belägg finns.

## Beslut som kräver ditt godkännande

1. ~~Merga arbetsgrenen~~ **Genomfört** (PR 1–3).
2. ~~Licensmodell~~ **Beslutat 2026-12-09:** modell A behålls (Apache-2.0 för kod, CC BY 4.0 för innehåll, DCO).
3. ~~Arbetsgivarfrågan~~ **Klarlagt 2026-12-09:** ägaren har tagit fram allt material på fritiden och med egna AI-verktyg. Det finns inget arbetsgivarmaterial och ingen rättighet som tillfaller en arbetsgivare.
4. ~~Göra repot publikt~~ **Genomfört 2026-12-10** efter ägarens godkännande.
5. ~~Produktionslansering av skillverket.se~~ **Genomfört 2026-12-10**, med sökmotorindexering.
6. ~~Versionsnummer~~ **v0.1.0**, publicerad 2026-12-10.
7. **Externa anmälningar** till kataloger och lanseringsinlägg (se [lansering/](lansering/)).
8. **Arkivrepot** `skillverket-arkiv`: behåll det privat (rekommenderas) eller radera det. Det får aldrig göras publikt.

## Exakta steg för att göra repot publikt

1. Merga `cloudflare-och-oppen-kallkod` till `main` via pull request och vänta in grön CI.
2. Kör lokalt på uppdaterad `main`:
   ```bash
   python -m tooling.skillverket build
   python -m tooling.skillverket publish-check --full
   ```
   Fortsätt bara om resultatet är 0 blockerare.
3. Kontrollera att arkivrepot är privat: `gh repo view baraninja/skillverket-arkiv --json visibility`.
4. Gör repot publikt: `gh repo edit baraninja/skillverket --visibility public --accept-visibility-change-consequences`.
5. Slå direkt på de skydd som kräver publikt repo:
   ```bash
   gh api -X PATCH repos/baraninja/skillverket --input - <<'EOF'
   {"security_and_analysis":{"secret_scanning":{"status":"enabled"},"secret_scanning_push_protection":{"status":"enabled"}}}
   EOF
   gh api -X PUT repos/baraninja/skillverket/private-vulnerability-reporting
   ```
   Lägg till dig som godkännare för miljön `production`, och flytta `CLOUDFLARE_API_TOKEN` till miljöerna dev och production.
6. Uppdatera SECURITY.md: privata sårbarhetsrapporter är nu den kanal som gäller.
7. Testa snabbstarten i README från ett konto eller en maskin utan tidigare åtkomst, och redovisa resultatet i `docs/plattformar.md`.
8. Tagga den första releasen (`vX.Y.Z`), granska utkastet som `release.yml` skapar och publicera det.
9. Produktionslansering, efter separat godkännande. Följ stegen i [drift-cloudflare.md](drift-cloudflare.md#publik-lansering-kräver-godkännande).

## Rekommenderade första steg efter lansering

1. Slå på GitHub Discussions och märk 5–10 ärenden med `good first issue`.
2. Be 2–3 sakkunniga metodgranska högriskskills: offentlighet och sekretess, tjänsteskrivelse och konsekvensbedömning för dataskydd.
3. Anmäl projektet till civic-skill-exchange och awesome-copilot efter test, och publicera lanseringsinlägget.
4. Samla plattformstester via ärendemallen.
5. Åtgärda de väsentliga förbättringarna 1–3 ovan i nästa release.

## Underlag

- Säkerhets- och licensgranskning (2026-12-09), utförda med projektets checklistor (`docs/mallar/`). Sammanfattningen finns i denna rapport.
- Jämförelse med andra skillbibliotek: [research/skillbibliotek-2026-12.md](research/skillbibliotek-2026-12.md).
- Drift: [drift-cloudflare.md](drift-cloudflare.md). Checklista: [publiceringskontroll.md](publiceringskontroll.md).

## Lansering 2026-12-10

Genomfört efter ägarens uttryckliga godkännande:

| Moment | Resultat |
|---|---|
| Slutkontroll | validate 0 fel (2 kända M365-varningar), scan 0, pytest 270 godkända och 2 överhoppade, 363 filer reproducerbara, publish-check 0 blockerare, gitleaks inga fynd i hela historiken |
| Publikt repo | `baraninja/skillverket` publikt; `skillverket-arkiv` privat |
| GitHub-skydd | Grenskydd på main med obligatorisk CI och DCO, privata sårbarhetsrapporter, secret scanning, push protection, Dependabot, ägaren som godkännare för `production` |
| Release | [v0.1.0](https://github.com/baraninja/skillverket/releases/tag/v0.1.0) med 340 filer, `SHA256SUMS` och `SHA256SUMS-release.txt`; hela releasen nedladdad och kontrollerad |
| Produktion | skillverket.se driftsatt med indexering, www.skillverket.se 301-omdirigerad, dev skyddad av Access |
| Extern verifiering | DNS (IPv4 och IPv6), TLS-certifikat för båda värdnamnen, HTTP→HTTPS och www→apex med sökväg och query, säkerhetsheaders och CSP, robots.txt och sitemap (142 adresser), 363 nedladdningar mot `SHA256SUMS`, 812 interna adresser utan trasiga länkar, 143 sidor på mobil och dator utan fynd, axe 0 fel |
| Installation från publikt repo utan inloggning | Claude Code och Codex: marknadsplats och plugin installerade. Gemini CLI inte testat (finns inte i testmiljön). M365 Copilot: ägaren har laddat upp, installerat och använt en skill |

Kvarstående efter lanseringen:

- **Externa länkar:** fyra källänkar ger 404 (två PDF-filer på skr.se, en på mpf.se och en bibliotekspost på upd.edu.ph). De behöver nya adresser i källregistret efter kontroll. 48 länkar svarar 403 eller 429 på automatiska anrop, främst doi.org och förlag. De är inte trasiga.
- **`CLOUDFLARE_API_TOKEN`** ligger fortfarande som repo-hemlighet. Att flytta den till miljöerna kräver att ägaren lägger in den på nytt.
- **Release-arkiven** `skillverket-site.zip` och `skillverket-registry.zip` skapas med vanlig `zip` och är inte byte-reproducerbara.

