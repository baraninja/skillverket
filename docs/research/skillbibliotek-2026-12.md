# Skillbibliotek på GitHub: jämförelse och rekommendationer för Skillverket

Underlaget samlades in 2026-12-09 med `gh api` (repometadata, topics, filträd, råfiler) och några webbsidor. Inga repon klonades och ingen kod kördes. Innehållet i repona har lästs som data. Antal repon per topic är vad GitHubs sök-API (`topic:X`) returnerade den dagen. Siffrorna är ungefärliga och förändras snabbt.

---

## Del A. De sex förebilderna

### Översikt

| Repo | Stjärnor | Rotlicens (GitHub) | Topics som faktiskt är satta | Discussions | Releaser/taggar | Status |
|---|---|---|---|---|---|---|
| anthropics/skills | ca 206 000 | ingen rot-LICENSE (visas som `null`) | `agent-skills` | på | inga | aktivt |
| openai/skills | ca 29 000 | ingen rot-LICENSE | inga | av | inga | **avvecklat**, ersatt av openai/plugins |
| github/awesome-copilot | ca 42 000 | MIT | `agent-skills, agents, ai, awesome, custom-agents, github-copilot, hacktoberfest, prompt-engineering` | på | inga (ingen versionering av repot) | mycket aktivt |
| microsoft/cat-agent-skills | ca 130 | MIT | inga | på (används för betyg) | inga | aktivt |
| agentskills/agentskills | ca 28 000 | Apache-2.0 (kod), CC BY 4.0 (dokumentation) | `agent-skills` | på | inga | aktivt, LF Projects sedan 2026-11 |
| AI-Lab-for-Cities-at-Harvard/civic-skill-exchange | 3 | MIT för infrastrukturen (GitHub visar `NOASSERTION`) | inga | av | inga | betaversion, aktivt |

Mönster: **inget** av repona använder GitHub Releases. Versionering sker per skill eller per plugin i manifest, i frontmatter (`metadata.version`) eller inte alls. Tre av sex har inga topics alls.

### 1. anthropics/skills

- **Licens:** Repot har ingen LICENSE-fil i roten. I stället har varje skill en egen `LICENSE.txt`, och i `SKILL.md` står `license: Complete terms in LICENSE.txt`. I dag är LICENSE.txt Apache-2.0 även för docx, pdf, pptx och xlsx. Tredjepartskomponenter redovisas i `THIRD_PARTY_NOTICES.md`. Varje skill bär alltså sin licens med sig när den kopieras ut ur repot.
- **README:** Hänvisning till agentskills.io överst, badge från skills.sh, vad en skill är, om repot, en tydlig **disclaimer** ("endast för demonstration och utbildning, testa själv"), mappöversikt (`skills/`, `spec/`, `template/`), installation per yta (Claude Code, Claude.ai, API), en minimal SKILL.md-mall och partnerskills.
- **Katalogisering:** `skills/<namn>/SKILL.md` och `.claude-plugin/marketplace.json` med fem plugins som var och en pekar på en lista skillmappar (`"source": "./"`, `"strict": false`, `"skills": [...]`). Marketplacen har `metadata.version: 1.0.0`.
- **Installation:** `/plugin marketplace add anthropics/skills`, därefter `/plugin install document-skills@anthropic-agent-skills`.
- **Bidrag och säkerhet:** Ingen CONTRIBUTING, SECURITY eller CODE_OF_CONDUCT. GitHubs community-profil ger 25 %.
- **Experimentellt eller stabilt:** Ingen märkning. Hela repot är exempel.
- **Synlighet:** Listas i alla stora awesome-listor (VoltAgent 17 träffar, heilcheng 17, travisvn 19, Composio 7) och på skills.sh.

### 2. openai/skills (avvecklat) och openai/plugins

- **Status:** README:n inleds med att repot är avvecklat och hänvisar till `openai/plugins` och guiden Build plugins.
- **Licens:** Ingen rotlicens. Det står uttryckligen att licensen finns i `LICENSE.txt` i varje skillmapp (Apache-2.0 i de exempel som kontrollerades).
- **Katalogisering:** Tre nivåer i mappnamnen. `skills/.system` installeras automatiskt, `skills/.curated` kan installeras med namn och `skills/.experimental` (borttagen i dag) gick att installera via sökväg eller URL. Varje skill har dessutom `agents/openai.yaml` med visningsnamn, kort beskrivning, ikon och `default_prompt`.
- **Installation (gamla repot):** `$skill-installer <namn>` inne i Codex, och därefter omstart.
- **openai/plugins (nuvarande):** `plugins/<namn>/.codex-plugin/plugin.json` med rika fält (`interface.displayName`, `shortDescription`, `longDescription`, `category`, `capabilities`, `defaultPrompt`, `privacyPolicyURL`, `termsOfServiceURL`, `keywords`, `license`). Marketplacen ligger i `.agents/plugins/marketplace.json` och har per plugin `source: {source: local, path}`, `policy.installation`, `policy.authentication` och `category`. Repot har inga topics och ingen rotlicens.
- **Codex-kommandon** (dokumenterade i civic-skill-exchange, som har testat dem): `codex plugin marketplace add OWNER/REPO [--sparse <sökväg>]`, `codex plugin add <plugin>@<marketplace>` och `codex plugin marketplace upgrade`.
- **Bidrag:** `contributing.md` är mycket kort: uppförandekod (Contributor Covenant), säkerhetsrapporter till security@openai.com och CODEOWNERS.
- **Experimentellt eller stabilt:** Mappnivåerna `.system`, `.curated` och `.experimental` var den tydligaste stabilitetsmodellen bland förebilderna.

### 3. github/awesome-copilot

- **Licens:** MIT för hela repot. Bidrag licensieras som MIT enligt CONTRIBUTING (inbound = outbound, ingen DCO).
- **README:** Kort och delvis genererad: länk till webbplatsen (fulltextsök, Learning Hub), **`llms.txt`** för agenter, en tabell över resurstyper, plugininstallation, bidragslänkar, en varning ("innehållet kommer från tredje part, granska innan du installerar"), all-contributors, resurser och en varumärkesklausul.
- **Katalogisering:** Mapparna `skills/` (474), `plugins/` (116), `agents/`, `instructions/`, `hooks/` och `workflows/`. Indexfilerna `docs/README.skills.md` m.fl. genereras med `npm start` och CI underkänner PR:er där README inte är uppdaterad. Marketplacen ligger i `.github/plugin/marketplace.json` med `version`, `author`, `repository`, `license` och `keywords` per plugin. Externa plugins förs in via en granskad `plugins/external.json`. Repot har JSON-scheman i `.schemas/`.
- **Installation:** `copilot plugin install <plugin>@awesome-copilot`, och i äldre versioner först `copilot plugin marketplace add github/awesome-copilot`. Enskilda skills installeras med `gh skills install github/awesome-copilot <skill>` (kräver GitHub CLI 2.90 eller senare). Kommandot står direkt i indextabellen för varje skill.
- **Bidrag:** CONTRIBUTING på ca 550 rader med avsnitten "What we accept" och "What we don't accept" (bland annat ett uttryckligt nej till bidrag som bara upprepar vad modellen redan klarar). Skills skapas med `npm run skill:create`, assets får vara högst 5 MB och kontrolleras med `npm run skill:validate`. Repot har en **submission gate**: en bot håller en statuskommentar uppdaterad och sätter statusetiketter (`awaiting-automation`, `requires-submitter-fixes`, `ready-for-review`, `approved`). **Risknivåer** styr hur många godkännanden som krävs. Dokumentation ger låg risk, nya resurser medel, och skript, hooks, MCP-konfiguration och `.github/` hög (se `.github/risk-tiers.yml`). Granskare tilldelas automatiskt och etiketten `review-due:` anger när första granskning ska ske. Repot har ett issue-formulär för externa plugins och en PR-mall.
- **Säkerhet:** GitHubs standard-SECURITY.md (ansvarsfull rapportering via e-post) plus varningen i README. Arbetsflöden söker efter dubbletter, riskmönster i PR:er och inaktuella resurser.
- **Gemenskap:** Discussions används bland annat för policy om betaltjänster. Repot har all-contributors med egna bidragskategorier.
- **Observation:** CONTRIBUTING innehåller en instruktion riktad till AI-agenter (markera PR-titeln för snabbspår). Den återges här bara som exempel på att bidragsdokument numera skrivs även för agenter. Skillverket bör inte införa någon motsvarande genväg.

### 4. microsoft/cat-agent-skills

- **Licens:** MIT, och bidrag ges under MIT. En inskickad skill får ha egen `LICENSE` och `NOTICE`. De följer med i nedladdningen och länkas från skillsidan.
- **README:** Domineras av funktionsbeskrivningar av galleriet (filter, sortering, delbara URL:er). Avsnittet om att lägga till en skill är däremot mycket tydligt.
- **Katalogisering:** Varje bidrag är `submissions/<slug>/` med en **sidovagnsfil `metadata.json`** (namn, katalogbeskrivning, plattformar, taggar, författare, version), valfri `README.md` för människor och själva skillen (`SKILL.md`, `scripts/`, `references/`, `assets/`). Repot skiljer **tre röster** åt: agentbeskrivningen i SKILL.md, katalogbeskrivningen i metadata.json och README för människor. Ingen av de två mänskliga filerna packas in i det agenten laddar. CI genererar sidor och zip-paket. Cowork-plugins skickas in uppackade (M365-manifest med `agentSkills[]` och `agentConnectors[]`).
- **Installation:** Nedladdning av SKILL.md eller zip från webbplatsen. I **Copilot Studio** väljer man Add skill, From GitHub och anger en **separat genererad gren** (`copilot-studio-skills`) som bara innehåller kompatibla skills utan metadata.
- **Bidrag:** CONTRIBUTING, mallmappar (`_template`, `_template-automation`), issue-mall för feedback och CI som stoppar bygget vid fel i metadata.
- **Säkerhet:** SECURITY.md och SUPPORT.md (Microsofts standard). README skriver ut att galleriets CI **inte kör** bidragens kod.
- **Gemenskap:** Tumme upp via Discussions (giscus) ger sorteringen "Top rated".
- **Relevans för Skillverket:** Störst för M365-paketen: sidovagnsmodellen, Copilot Studio-grenen och manifestformatet.

### 5. agentskills/agentskills (specifikationen, agentskills.io)

- **Licens:** Apache-2.0 för kod och specifikation, CC BY 4.0 för dokumentation. Det är i praktiken samma modell som Skillverkets licensmodell A. GOVERNANCE.md (antagen 2026-11-04) slår fast att bidragsgivare behåller sin upphovsrätt och att licensen gäller både inkommande och utgående bidrag.
- **Styrning:** LF Projects, LLC. Rollerna är Lead Maintainers, Core Maintainers, Maintainers och Contributors. Platser i den tekniska styrgruppen är personliga, inte knutna till företag. Hög tröskel för tillägg i specifikationen ("when in doubt, leave it out").
- **Bidrag:** Discussions används för förslag och Issues bara för buggar. Repot har ett **krav på att AI-assistans redovisas** i PR:er och issues. Det tar **inte emot skills**: "We don't maintain a directory of community skills". Bara klientprodukter som redan stöder skills listas i Client Showcase.
- **Specifikationen** (fält i frontmatter): `name` (1–64 tecken, `a-z0-9` och bindestreck, samma som mappnamnet), `description` (högst 1024 tecken, ska säga vad och när), `license` (valfri), `compatibility` (högst 500 tecken), `metadata` (en map från sträng till sträng, till exempel `version` och `author`) och `allowed-tools` (experimentellt). Validering görs med `skills-ref validate`. Implementationsguiden rekommenderar klienter att bara läsa in projektskills i kataloger som användaren har markerat som betrodda.
- **Konsekvens för Skillverket:** Skillnamn kan inte innehålla å, ä eller ö. Använd ASCII-slugs (`svara-pa-remiss`, `klarsprak`) och lägg det svenska visningsnamnet i titel och metadata.

### 6. AI-Lab-for-Cities-at-Harvard/civic-skill-exchange

Det här är Skillverkets närmaste motsvarighet: ett öppet, leverantörsoberoende bibliotek för offentlig sektor.

- **Licens:** MIT för registrets infrastruktur (schema, skript, webbplats, dokumentation). Licensfilen säger uttryckligen att den **inte** gäller skillsen. Varje skill måste ange `license` som SPDX-identifierare (obligatoriskt här, valfritt i specifikationen).
- **README:** Betamärkning överst, vad en skill är och varför (byggs en gång, återanvänds av hundra städer), **två nivåer** i tabellform, ett utforska-avsnitt med statiskt JSON-API, nedladdning per verktyg, inskickning, en dokumenttabell (ARCHITECTURE, TIERS, LOCALIZATION, REVIEW, SECURITY, DEVELOPMENT), licens och disclaimer.
- **Katalogisering:** Namnrymd per GitHub-användare, `skills/{namespace}/{skill}/skills/{skill}/` (Agent Plugins-layout, beslutad i ADR 0006), `registry/categories.yml` med stängt ordförråd (policy, finance, hr, legal, benefits-eligibility, permitting-licensing, public-records, med flera), `registry/collections.yml`, `registry/reviewed.yml` (attesteringslogg), `schema/skill.schema.json` och genererade `.claude-plugin/marketplace.json` och `.agents/plugins/`. Webbplatsen publicerar `/index.json`, `/categories.json` och `/skills/{ns}/{skill}.json`.
- **Metadata:** Fälten `civic.*` under `metadata`: category (+secondary), scope (municipal/regional/national), jurisdiction (ISO 3166), language (BCP 47), languages-tested och models-tested (egna påståenden som sidan märker som sådana), **data-sensitivity** (none/pii/protected), **human-review** (none/advisory-only/decision-support), use-when, **avoid-when**, maintainer, affiliation, deployment (none/personal/team/organization), deployed-at/in/since och localization (generalized/localized).
- **Installation:** Claude Code: `/plugin marketplace add OWNER/REPO --sparse .claude-plugin skills plugins` och `/plugin install {ns}-{skill}@civic-skill-exchange`. Codex: `codex plugin marketplace add ... --sparse .agents --sparse skills --sparse plugins` och `codex plugin add ...`. Plugin-namnen är **desamma i båda verktygen**. Claude.ai och Cowork tar en zip per skill. För andra verktyg finns zip-filer och `npx degit`. En guide på webbplatsen anger vilket datum varje steg senast kontrollerades.
- **Bidrag:** PR till den egna namnrymden, eller ett webbformulär som packar upp zip-filen i webbläsaren och skickar inget vidare. Issue-formuläret `submit-skill.yml`. Storleksgränser: 100 filer, 2 MB, 256 KB per fil, 16 KB frontmatter. Plugins granskas alltid av en maintainer.
- **Säkerhet:** docs/SECURITY.md innehåller en hotmodell och skanningslager. L0 kontrollerar struktur, symlänkar och binärer. L1 kontrollerar att PR-författaren äger namnrymden. L2 stoppar hårda signaturer, bland annat `Bash(*)` och åtkomst till nätverk eller inloggningsuppgifter. L3 flaggar mjuka signaturer som URL:er, eval, base64, homoglyfer och instruktioner om att dölja utdata. Därefter kommer mänsklig granskning och löpande omskanning. CI är uppdelat så att ett arbetsflöde utan hemligheter hanterar otillförlitligt innehåll och ett betrott arbetsflöde aldrig rör skillinnehåll. Repot har en advisories-mapp. **L3-skanningen fungerar bara på engelska och spanska.** Svenska skills skulle alltså screenas svagare där, och det visar att Skillverket behöver egna svenska mönster.
- **Nivåer:** Community (automatiska kontroller, ingen rekommendation) och Reviewed (mänsklig läsning av en fastlåst commit-hash, medvetet få).
- **Gemenskap:** Projekttavla i organisationen, inga Discussions.

---

## Del B. Rekommendationer för Skillverket

Skillverket har redan README (sv) + README.en.md, CONTRIBUTING, GOVERNANCE, SECURITY, CODE_OF_CONDUCT, en webbplats, en marketplace i `.claude-plugin/` och paket för Codex, Gemini och M365. Rekommendationerna nedan beskriver idéer och strukturer. Ingen text ska kopieras (anthropics/skills och openai/skills saknar rotlicens, och de MIT- och Apache-licensierade repona skulle kräva attribuering om text togs över).

### B1. Licens och metadata per skill
1. Ange `license:` i **varje** SKILL.md. Licensmodell A ger två alternativ: (a) `license: CC-BY-4.0` för skills som bara består av instruktioner, och `Apache-2.0` (eller båda, till exempel `license: "CC-BY-4.0 (text), Apache-2.0 (scripts/)"`) för skills med skript, eller (b) en kort hänvisning till en `LICENSE`-fil i skillmappen. Lägg en licensfil i varje skillmapp, som anthropics och openai gör, så att licensen följer med när en enskild skill laddas ner som zip eller med `gh skill install`.
2. Inför REUSE/SPDX-märkning (`REUSE.toml` eller rubriker). DIGG:s checklista för release kräver REUSE-verifiering, och det gör det enkelt att hålla isär koden (Apache-2.0) och innehållet (CC BY 4.0). Behåll DCO för bidrag.
3. Lägg in en egen namnrymd under `metadata`, till exempel `skillverket.*`, och låna **begreppen** (inte texten) från civic-skill-exchange: `skillverket.kategori` (stängt ordförråd), `skillverket.niva` (kommun/region/stat/alla), `skillverket.sprak` (`sv`), `skillverket.datakanslighet` (ingen/personuppgifter/sekretess, med koppling till GDPR och OSL), `skillverket.mansklig-granskning` (ingen/radgivande/beslutsstod, viktigt med tanke på FL och AI-förordningen), `skillverket.anvand-nar`, `skillverket.anvand-inte-nar`, `skillverket.forvaltare`, `skillverket.status` och `skillverket.version`. Alla värden måste vara strängar enligt specifikationen.
4. Använd ASCII-namn utan å, ä och ö (specifikationskrav). Det svenska visningsnamnet läggs i rubriken eller i en sidovagnsfil.

### B2. Katalogstruktur och index
1. **En kanonisk källa och genererade paket.** Låt `skills/<slug>/` (eller `skills/<namnrymd>/<slug>/`) vara den enda källan och generera `.claude-plugin/marketplace.json`, `.agents/plugins/marketplace.json` (Codex), Gemini-paketet, M365-paketet och webbplatsens index i CI. Underkänn PR:er där de genererade filerna är inaktuella, som awesome-copilot gör. Civic-skill-exchange visar att samma plugin-namn kan användas i både Claude Code och Codex. Gör likadant.
2. **Sidovagnsfil för människor.** Följ cat-agent-skills modell: `SKILL.md` (agenttext, kort och precis), `metadata.yaml` eller `katalog.json` (svensk katalogtext, engelsk kortbeskrivning, taggar, plattformar) och eventuellt `README.md` för människor. Sidovagnsfilerna packas inte in i det agenten laddar. Det löser också spänningen mellan svenska och engelska: agentbeskrivningen kan vara svensk och katalogen tvåspråkig.
3. **Maskinläsbart index.** Publicera `index.json` och `categories.json` på webbplatsen (som civic-skill-exchange) och en `llms.txt` (som awesome-copilot).
4. Lägg ett JSON-schema för metadata i `schema/` och kör `skills-ref validate` i CI.
5. Generera en **Copilot Studio-gren**, till exempel `copilot-studio`, med bara kompatibla skills, så att myndigheter kan använda Add skill, From GitHub (cat-agent-skills modell).

### B3. Installation per plattform (README.en.md och webbplatsen)
Ge varje plattform ett eget avsnitt och skriv ut **datumet då stegen senast kontrollerades**, som civic-skill-exchange gör. Kommandon som är verifierade eller dokumenterade i dag:

- **Claude Code:** `/plugin marketplace add <ägare>/skillverket` och `/plugin install <plugin>@<marketplace-namn>`. Överväg `--sparse .claude-plugin skills` så att användaren inte laddar ner webbplatsens källkod.
- **GitHub Copilot CLI:** läser `.claude-plugin/marketplace.json` och `.github/plugin/marketplace.json` (enligt GitHubs dokumentation). `copilot plugin marketplace add <ägare>/skillverket` och `copilot plugin install <plugin>@<namn>`. Skillverkets befintliga marketplace bör alltså fungera direkt. Testa det.
- **GitHub CLI för alla agenter:** `gh skill install <ägare>/skillverket <skill> --agent <claude-code|codex|gemini|github-copilot|…>` med `--pin <tagg>`. Utan pin installeras den senaste taggade releasen. Det är ett starkt skäl för Skillverket att **tagga releaser**.
- **Codex:** `codex plugin marketplace add <ägare>/skillverket` och `codex plugin add <plugin>@<namn>`. Kräver `.agents/plugins/marketplace.json` och `.codex-plugin/plugin.json` per plugin.
- **Gemini CLI:** `gemini skills install <git-url> --path skills/<slug>` för enskilda skills, eller ett tillägg med `gemini-extension.json` i roten (eller i releasearkivet) och `gemini extensions install <url>`.
- **Claude.ai, Cowork och M365:** zip per skill att ladda ner från webbplatsen.
- **Manuellt:** kopiera mappen till `.agents/skills/` eller `.claude/skills/`.

### B4. Bidragsprocess
1. Ta in en ordnad **inflödesprocess** i mindre skala: issue-formulär för förslag på skill (yml), PR-mall med checklista (DCO, licens, datakänslighet, mänsklig granskning, testade modeller, källor) och CODEOWNERS per kategori.
2. **Risknivåer** i stil med awesome-copilot: textändringar ger låg risk och ett godkännande, nya skills medel och två godkännanden (varav en ämnesexpert), och `scripts/`, MCP-konfiguration, hooks och `.github/` hög risk med två godkännanden inklusive en maintainer med säkerhetsansvar. Skriv in det i GOVERNANCE.
3. Skriv avsnitten **"Det här tar vi emot" och "Det här tar vi inte emot"**. Ta till exempel inte emot skills som bara upprepar vad modellen redan kan, skills som kringgår regler eller skills som fattar beslut om enskilda.
4. Kräv att **AI-assistans redovisas** i PR:er (som agentskills). Ha ingen snabbväg för AI-agenter.
5. Ge **Discussions** för förslag och frågor och **Issues** för fel, som agentskills. Discussions kan också ge tumme upp och betyg (cat-agent-skills).
6. Överväg all-contributors med egna kategorier (skill, granskning, översättning, offentlig verksamhet).

### B5. Säkerhet
1. Ha kvar SECURITY.md och lägg till en **varning i README** (sv och en): läs SKILL.md och `scripts/` innan du installerar, och var särskilt uppmärksam på `allowed-tools`, som ger verktygsåtkomst utan fråga. Både civic-skill-exchange och claude-plugins-official skriver detta tydligt.
2. Inför **automatiska kontroller i lager** efter civic-skill-exchanges modell: struktur och storlek, inga binärer och symlänkar, förbud mot `Bash(*)`, flaggning av URL:er, nätverksanrop, eval, base64 och dold text, samt **svenska mönster** för instruktioner som att dölja utdata eller strunta i tidigare instruktioner. Engelska och spanska mönster räcker inte för ett svenskt bibliotek.
3. Dela upp CI: arbetsflöden som läser otillförlitliga PR:er får inga hemligheter, och arbetsflöden med skrivrätt läser aldrig skillinnehåll. Kör aldrig bidragens skript i CI (cat-agent-skills skriver uttryckligen att de inte gör det).
4. Publicera ett **advisories-flöde** (GitHub Security Advisories eller en mapp) för skills som dras tillbaka.

### B6. Versionering och stabilitetsnivåer
1. **Tagga releaser** (till exempel `v2026.12.0` eller semver för biblioteket) och ange `version` per plugin i marketplace-filerna. `gh skill` och `--pin` bygger på taggar. Inget av de sex förebildsrepona gör detta i dag, så här kan Skillverket gå före.
2. **Stabilitetsnivå per skill:** kombinera openais mappnivåer med civic-skill-exchanges granskningsnivåer i **ett** fält, till exempel `skillverket.status: experimentell | gemenskap | granskad`. Där `granskad` anges sparas granskarens namn, organisation och commit-hash i `registry/granskade.yml`. Lägg experimentella skills i en separat plugin, till exempel `skillverket-experimentellt`, så att ingen installerar dem av misstag.
3. Märk hela biblioteket som **Beta** tills metadataordförrådet har stabiliserats (civic-skill-exchange gör detta och skiljer tydligt på registrets mognad och skillsens mognad).
4. Inför `CHANGELOG.md` på biblioteksnivå och skriv ändringar i PR-beskrivningen, inte i skillmappen (cat-agent-skills påpekar att allt i skillmappen tar plats i agentens kontext).

### B7. README-struktur (sv, och en som yttre lager)
Föreslagen ordning, sammanställd från förebilderna men med egen formulering:
1. Namn, en mening om vad Skillverket är, status (Beta) och badges (licens, REUSE, eventuellt skills.sh).
2. Varför: offentlig sektor löser samma problem många gånger, så bygg en gång och dela.
3. Snabbstart per plattform (B3) med en länk till webbplatsens guide och datum för senaste kontroll.
4. Katalog: länk till webbplatsen, `index.json` och `llms.txt`, en tabell med kategorier och stabilitetsnivåer.
5. Säkerhetsvarning och disclaimer (ingen rekommendation, användaren ansvarar, mänsklig granskning).
6. Bidra (CONTRIBUTING, mall, DCO, redovisning av AI-assistans).
7. Styrning, säkerhet, uppförandekod och support.
8. Licens (modell A, per skill).
9. Varumärken: Claude, Codex, Copilot och Gemini är respektive ägares varumärken, och Skillverket är inte knutet till någon av dem. Det understryker leverantörsoberoendet.

### B8. Offentlig sektor-specifikt
- Lägg en **`publiccode.yml`** i roten. Det är ett MUST i DIGG:s checklista, och filen indexeras av EU OSS Catalogue (Interoperable Europe/Joinup), där en giltig publiccode.yml krävs för onboarding.
- Använd begreppet **generaliserad eller lokaliserad** för kommunspecifika skills (civic-skill-exchange). Det passar svensk kommunal mångfald.
- Bedöm skillsen mot Standard for Public Code (inga hårdkodade organisationsuppgifter).

---

## Del C. GitHub-topics i ekosystemet

### Uppmätta antal (GitHubs sök-API, 2026-12-09)

| Topic | Antal repon | Kommentar |
|---|---|---|
| ai-agents | ~457 000 | för brett |
| llm | ~209 000 | för brett |
| mcp | ~146 000 | bara om MCP ingår |
| claude-code | ~145 000 | stort och relevant |
| claude | ~80 000 | |
| codex | ~62 000 | flertydigt men vanligt |
| **agent-skills** | **~56 500** | **standardtopic, satt på anthropics/skills, agentskills och awesome-copilot** |
| anthropic | ~33 000 | antyder leverantörsknytning, undvik |
| prompt-engineering | ~26 000 | |
| claude-skills | ~21 000 | |
| claude-code-plugin | ~20 000 | |
| skills | ~18 000 | generiskt |
| open-data | ~18 000 | |
| opencode | ~14 600 | |
| ai-governance | ~8 900 | |
| agent-skill | ~8 600 | singularvariant |
| gemini-cli | ~5 900 | |
| github-copilot | ~5 300 | |
| copilot | ~5 300 | |
| gemini-cli-extension | ~4 500 | **används av Gemini-galleriets crawler** |
| codex-cli / openai-codex / codex-skills | ~4 000 / 3 500 / 3 300 | |
| civic-tech | ~4 000 | stavningen som vinner över `civictech` (~180) |
| skill-md | ~3 200 | |
| responsible-ai | ~2 900 | |
| government | ~2 250 | |
| claude-code-plugins | ~1 200 | |
| govtech | ~1 000 | |
| agentskills | ~900 | |
| claude-code-marketplace / plugin-marketplace | ~800 / ~840 | |
| agent-plugins | ~590 | |
| sweden | ~535 | |
| public-sector | ~495 | |
| copilot-studio | ~390 | |
| plain-language | ~320 | |
| swedish | ~310 | |
| open-government | ~260 | |
| local-government | ~220 | |
| municipalities / municipality | ~160 / ~90 | |
| digital-public-goods | ~110 | |
| public-administration | ~100 | |
| m365-copilot | ~60 | |
| svenska | ~60 | |
| publiccode | ~30 | |
| awesome-claude-skills | ~19 | |
| offentlig-sektor, kommun, swedish-government | 0 | oanvända |

Kombinationer: `agent-skills` + `public-sector` ger 11 repon, `agent-skills` + `govtech` 11, `agent-skills` + `civic-tech` 13, `agent-skills` + `government` 12, `agent-skills` + `sweden` 4 (bland annat isakskogstad/riksdag-regering-plugin) och `agent-skills` + `swedish` 3. Nischen svenska skills för offentlig sektor är nästan tom, så Skillverket syns tydligt i de kombinerade sökningarna.

### Rekommenderade topics (20, GitHubs tak)

1. `agent-skills`
2. `skill-md`
3. `claude-code`
4. `claude-skills`
5. `claude-code-plugin`
6. `codex`
7. `gemini-cli`
8. `gemini-cli-extension` (bara om roten eller releasen innehåller en giltig `gemini-extension.json`, annars utelämnas den)
9. `github-copilot`
10. `copilot-studio`
11. `public-sector`
12. `govtech`
13. `civic-tech`
14. `government`
15. `local-government`
16. `open-government`
17. `digital-public-goods`
18. `sweden`
19. `swedish`
20. `plain-language`

Alternativ om något ovan faller bort: `agent-plugins`, `publiccode`, `responsible-ai`, `ai-governance`, `public-administration`, `m365-copilot`, `agentskills`. Undvik `anthropic` och `openai` (signalerar leverantörsknytning), `ai-agents` och `llm` (drunknar) och de svenska topics som ingen använder (`offentlig-sektor`, `kommun`). De ger ingen upptäckbarhet, även om det går att sätta en av dem symboliskt.

---

## Del D. Externa kataloger och listor att föreslå Skillverket till

Inget har skickats in. Kraven gällde 2026-12-09.

### Skillkataloger och awesome-listor

| Katalog | Typ | Inskickning | Krav och hinder |
|---|---|---|---|
| **VoltAgent/awesome-agent-skills** (~38 000 stjärnor, mycket aktiv) | länklista | PR, titel `Add skill: author/skill-name`, en rad sist i rätt kategori | Publikt repo, dokumentation, beskrivning på högst 10 ord, **måste ha verklig användning**: helt nya skills avvisas. |
| **heilcheng/awesome-agent-skills** (~6 500) | länklista med webbplats och översättningar | PR, en rad per skill, under 100 tecken | Publikt GitHub-repo med SKILL.md, **minst 20 stjärnor**, äldre än 14 dagar, ingen dubblett. Kataloger och marknadsplatser listas inte, så bara enskilda skills kan föreslås. Issues granskas inte. |
| **travisvn/awesome-claude-skills** (~16 000, senast pushad 2026-04) | länklista | PR | Krav på "social proof": **under ca 10 stjärnor stängs PR:en automatiskt**. Gärna mer än en ensam SKILL.md. |
| **ComposioHQ/awesome-claude-skills** (~81 000) | lista med inbäddade skillmappar | PR med en skillmapp | Verkligt användningsfall, dokumentation och exempel, testad, säker (bekräftar destruktiva åtgärder), portabel. Kräver att innehåll kopieras in i deras repo, vilket ger licens- och förvaltningsfrågor. Lägst prioritet. |
| **hesreallyhim/awesome-claude-code** (~60 000) | resurslista | **bara via issue-formuläret** `recommend-resource.yml` | Minst 14 dagar gammalt med aktiv utveckling **eller** minst 100 stjärnor, en resurs åt gången. Formuläret är obligatoriskt, annars riskerar man spärr. |
| **github/awesome-copilot**, externa plugins | marketplace | issue-formuläret `external-plugin.yml`, ingen direkt PR till `plugins/external.json` | Publikt GitHub-repo och plugin.json enligt deras schema. Granskas med risknivå. Ger synlighet i Copilot CLI och VS Code, där awesome-copilot är förregistrerad. |
| **AI-Lab-for-Cities-at-Harvard/civic-skill-exchange** | civic-registry | PR till `skills/<github-användare>/<skill>/skills/<skill>/`, webbformulär eller issue-formulär | Licens i SPDX-format och alla `civic.*`-fält. Storleksgränser, inget `Bash(*)`. Bästa tematiska matchningen. Utvalda Skillverket-skills kan speglas här med `civic.language: sv` och `civic.jurisdiction: SE`. Observera att deras L3-skanning är svagare för svenska. |
| **Anthropics plugin directory** (claude.ai/plugins) | officiell katalog | formulär på claude.ai/directory/manage, inga PR:er till claude-plugins-official | Kräver inloggning, så kraven kunde inte läsas. marketplace.json i claude-plugins-official avvecklas för tredjepartsplugins. |
| **skills.sh** (Vercel, vercel-labs/skills) | katalog med topplista efter installationer | ingen manuell inskickning beskrivs. Listningen sker i praktiken när `npx skills add <ägare>/<repo>` används | Badge går att lägga i README. Sidan har ett avsnitt om säkerhetsgranskning, men innehållet är odokumenterat. |
| **SkillsMP** (skillsmp.com) | automatisk crawler | ingen inskickning | Indexerar publika GitHub-repon med SKILL.md. Uppger själv en gräns på minst 2 stjärnor (overifierat). |
| **Gemini CLI Extensions Gallery** (geminicli.com/extensions) | automatisk | ingen inskickning | Publikt repo, `gemini-extension.json` i roten eller releasearkivet, topic `gemini-cli-extension` och **taggad release**. Crawlas dagligen enligt officiell dokumentation. Google granskar inte. |
| **agentskills.io** | specifikation | **tar inte emot skills** | Listar bara klientprodukter. Inte aktuell för Skillverket. |
| **microsoft/cat-agent-skills** | galleri för Copilot Studio, Cowork och Scout | PR till `submissions/<slug>/` med metadata.json | MIT-inflöde: bidraget måste kunna ges under MIT. Skillverkets CC BY 4.0-text kan ha en egen LICENSE i bidragsmappen, men repots villkor säger att bidrag delas under MIT. **Kontrollera licensförenligheten innan ni skickar in.** Passar M365-paketen. |

### Offentlig sektor och öppen källkod

| Katalog | Inskickning | Krav |
|---|---|---|
| **offentligkod.se** (Nosad-nätverket, källkod på GitLab) | Bidrag via policy och manual i deras GitLab-repo (CONTRIBUTING lästes inte i detalj) | (1) Programvaran ska **användas av en offentlig organisation**, (2) källkoden ska vara publik, (3) licensen ska vara OSI-godkänd. Skillverket behöver alltså en namngiven offentlig användare. Apache-2.0 uppfyller licenskravet, men CC BY 4.0 är inte OSI-godkänd, så det är kodlagret som kvalificerar. |
| **Nosad** (nosad.se) | Presentera på ett Nosad-möte eller i deras kanaler | Inga formella krav. Det är en gemenskap, inte en katalog. Bra för förankring hos svenska myndigheter och kommuner. |
| **EU OSS Catalogue** (Interoperable Europe, tidigare Joinup) | Federeras från nationella kataloger och repon | **Giltig `publiccode.yml` krävs**, publikt git-repo och data via publikt API. Det står inte uttryckligen att avsändaren måste vara en myndighet, men katalogen gäller offentlig sektors programvara. |
| **Digital Public Goods Registry** (DPGA) | Ansökan i DPGA:s plattform av en behörig företrädare. Granskning inom ca 30 dagar, giltig i ett år och förnyas årligen | Nio indikatorer: SDG-relevans, öppen licens (godkända licenser per typ, se DPG-wikin; Apache-2.0 för programvara och CC BY 4.0 för innehåll brukar godtas, men kontrollera), tydligt ägarskap, plattformsoberoende, dokumentation, dataexport, integritet och tillämplig lag, standarder samt do no harm (bland annat uppförandekod och hantering av olämpligt innehåll). Kräver en tydlig ägare eller förvaltare. Gör eligibility-testet först. |
| **awesomelistsio/awesome-govtech** | PR | Liten lista (6 stjärnor), litet genomslag men låg tröskel. |
| **DIGG:s öppen källkod-dokumentation** (diggsweden.github.io/opensource-docs) | Ingen katalog, men checklistor | Följ releasechecklistan (publiccode.yml, REUSE/SPDX, signerade releaser, rapporteringsväg för sårbarheter, förvaltningsplan). Det stärker trovärdigheten i alla offentliga kataloger ovan. |

### Rekommenderad ordning
1. **Nu, utan krav på stjärnor:** sätt topics, lägg till `publiccode.yml` och REUSE, tagga den första releasen (krävs för Gemini-galleriet och `gh skill --pin`) och lägg eventuellt till `gemini-extension.json`. Då plockar Gemini-galleriet, SkillsMP och EU OSS Catalogue upp repot automatiskt.
2. **Inom några veckor:** spegla utvalda skills i civic-skill-exchange, ansök om extern plugin i awesome-copilot och skicka in till Anthropics plugin directory.
3. **När det finns användning och stjärnor (10–100):** travisvn (minst 10), heilcheng (minst 20 per skillrepo), hesreallyhim (14 dagar plus aktivitet, eller minst 100 stjärnor) och VoltAgent (bevisad användning).
4. **När en offentlig organisation använder Skillverket:** offentligkod.se och därefter DPG-ansökan.

---

## Källor (urval)
- GitHub API: `repos/{owner}/{repo}`, `/contents`, `/readme`, `/releases`, `/community/profile`, `search/repositories?q=topic:…` för de sex reponen samt openai/plugins, VoltAgent/awesome-agent-skills, heilcheng/awesome-agent-skills, travisvn/awesome-claude-skills, ComposioHQ/awesome-claude-skills, hesreallyhim/awesome-claude-code och anthropics/claude-plugins-official.
- https://agentskills.io/specification (docs/specification.mdx i agentskills/agentskills)
- https://cli.github.com/manual/gh_skill_install
- https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/plugins-marketplace
- https://geminicli.com/docs/extensions/releasing/ och https://geminicli.com/docs/cli/using-agent-skills/
- https://skills.sh/ och https://www.skillsmp.com
- https://www.digitalpublicgoods.net/submission-guide
- https://offentligkod.se/
- https://diggsweden.github.io/opensource-docs/en/checklists/release-preparation/
- https://interoperable-europe.ec.europa.eu/collection/open-source-observatory-osor/news/publiccodeyml-and-public-sector-open-source-software

### Osäkerheter
- Kraven för Anthropics plugin directory (claude.ai/directory/manage) kunde inte läsas eftersom sidan kräver inloggning.
- Exakt hur offentligkod.se tar emot bidrag (CONTRIBUTING i deras GitLab-repo) lästes inte.
- Det är inte bekräftat att Copilot CLI läser just Skillverkets `.claude-plugin/marketplace.json` utan anpassning. Dokumentationen säger att platsen stöds, men det bör testas.
- Antalet repon per topic varierar från dag till dag. Siffrorna är ögonblicksbilder.
