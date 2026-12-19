# Upstream-inventering av Agent Skills för Skillverket

**Datum:** 2026-12-08
**Maskinläsbart register:** [`registry/upstream.json`](../../registry/upstream.json)
**Uppföljning:** [Fördjupad inventering 2026-12-18](upstream-inventering-2026-12-18.md) (36 nya repon, omkontroll av alla poster, forskningsläget och prioriterade förslag).
**Status:** Första inventeringen. Alla bedömningar är preliminära tills en metodgranskning (skillverket-method-reviewer) och en licensgranskning (skillverket-license-reviewer) har gjorts per skill före import.

## 1. Metod

1. **Urval.** Inventeringen omfattar 10 officiella repon, 14 repon från gemenskapen och 10 test- och statistikbibliotek. Dessutom ingår 15 repon som hittades genom egna sökningar i GitHub (`search/repositories`, `search/code`) på bland annat agent skills + government, public sector, municipal, kommun, sverige, nordic, thematic analysis, impact evaluation, facilitation, stakeholder analysis och ADKAR, och inom organisationerna alphagov, i-dot-ai, cds-snc, GSA, navikt, digdir och govtechsg.
2. **Verifiering via GitHub REST API (`gh api`)** för varje repo:
   - existens och default-branch
   - HEAD-commit (full SHA)
   - senaste push och senaste release
   - licens enligt API:t (`license.spdx_id`)
   - den faktiska licensfilen, som vi läste där API:t svarade `NOASSERTION`/`none`
   - licensfiler per skill
   - rekursivt filträd, där vi räknade filer med namnet `SKILL.md`
3. **Innehållsläsning.** Vi läste 2–6 representativa `SKILL.md` per relevant repo (frontmatter och metoddel) via `contents`-API:t, och gjorde stickprov på skript. Skripten sökte vi igenom efter nätverksanrop, `subprocess`, `eval`/`exec` och base64.
4. **Säkerhetssökning.** Vi körde kodsökning efter injektionsliknande fraser (”ignore previous instructions”, ”ignore all previous”, ”do not tell the user”, ”exfiltrate”, `curl -fsSL`, `base64 -d`, `rm -rf`, `dangerously-skip-permissions`) i alla skill-repon. Kodsökningen i GitHub API:t är en äldre sökmotor och indexerar inte allt, så **frånvaro av träffar betyder inte att repot är fritt från sådant innehåll**.
5. **Ingen kod har klonats eller körts.** Allt innehåll i repona har behandlats som opålitlig data.
6. **Begränsningar.**
   - `skill_count` är antalet `SKILL.md`-filer och kan innehålla dubbletter, mallar och arkivkopior.
   - Skills som markerats ”Endast trädverifierad” i registret har vi identifierat i filträdet men inte läst.
   - I fyra fall saknas exakt sökväg, och registret anger då `*`.

### Klassificering

| Klass | Betydelse |
|---|---|
| `direkt-ateranvandbar` | Kan importeras med attribution. **Ingen skill fick denna klass.** Alla kräver svensk anpassning: lagstöd, datakällor, klarspråk och sekretess. |
| `ateranvandbar-efter-anpassning` | Licensen tillåter bearbetning och metoden är god, men innehållet måste anpassas. |
| `metodreferens` | Metod och struktur används som inspiration eller källa. Text kopieras inte, eller bara i begränsad mängd. |
| `teknisk-referens` | Format, plattform eller verktyg, inte metodinnehåll. |
| `olamplig` | Ska inte användas, på grund av kvalitet, proveniens eller syfte. |
| `ej-tillaten-licens` | Licens saknas eller villkoren är oförenliga med Skillverket. Får bara användas som inspiration på idénivå. |
| `otillrackligt-verifierad` | Licens eller proveniens är oklar, eller innehållet är inte läst. |

## 2. Översiktstabell

| Repo | Kat. | HEAD (kort) | Senast | Release | Licens (SPDX) | Verifierad | Skills | Underhåll | Relevans | Klassificering |
|---|---|---|---|---|---|---|---|---|---|---|
| anthropics/knowledge-work-plugins | off. | dd766e1 | 2026-12-08 | – | Apache-2.0 | api | 252 | aktiv | hög | återanv. efter anpassning |
| anthropics/skills | off. | c82f95b | 2026-12-04 | – | ingen rot; Apache-2.0 per skill | fil | 20 | aktiv | medel | återanv. efter anpassning |
| openai/skills | off. | 49f948f | 2026-10-28 | – | ingen rot; Apache-2.0 per skill (Figma/Notion avviker) | fil | 44 | aktiv | låg | teknisk ref. |
| openai/plugins | off. | 981b02c | 2026-12-08 | – | **ingen** | – | 541 | aktiv | medel | **ej tillåten licens** |
| openai/codex (skills-dokumentation) | off. | 44bad11 | 2026-12-08 | rust-v0.174.0 | Apache-2.0 | api | 6 exempel | aktiv | låg | teknisk ref. |
| google-gemini/gemini-cli (skills-dokumentation) | off. | 47337ee | 2026-12-08 | v0.72.1 | Apache-2.0 | api | 0 | aktiv | låg | teknisk ref. |
| microsoft/cat-agent-skills | off. | 8ae0d39 | 2026-12-04 | – | MIT | api | 321 | aktiv | hög | återanv. efter anpassning |
| MicrosoftDocs/Agent-Skills | off. | 9b16b5c | 2026-11-09 | – | CC-BY-4.0 (kod MIT) | fil | 201 | aktiv | låg | teknisk ref. |
| github/awesome-copilot | off. | ddc1b0b | 2026-12-08 | – | MIT | api | 493 | aktiv | låg | teknisk ref. |
| agentskills/agentskills | off. | 83021e2 | 2026-11-04 | – | Apache-2.0 (docs CC-BY-4.0) | fil | 0 (spec) | aktiv | medel | teknisk ref. |
| kesslernity/awesome-copilot-agent-skills | gem. | 54c75fc | 2026-12-08 | v1.0.0 | **CC-BY-SA-4.0** | fil | 137 | aktiv | hög | återanv. efter anpassning (ShareAlike) |
| scdenney/open-science-skills | gem. | 71f2c6f | 2026-12-02 | v2.0.0 | **CC-BY-NC-4.0** | fil | 99 | aktiv | hög | **ej tillåten licens** |
| KalarisLabs/research-agent-skills | gem. | 28c7166 | 2026-12-07 | v1.2.0 | MIT (API: NOASSERTION) | fil | 283 | aktiv | medel | återanv. efter anpassning |
| sgarcese/Civic-Analytics-Agent-Workflow-Claude-Skill | gem. | 6acf7bb | 2026-08-30 | – | MIT | api | 1 (+5 delfiler) | långsam | hög | återanv. efter anpassning |
| alirezarezvani/claude-skills | gem. | 40b19f3 | 2026-12-05 | v2.14.20 | MIT | api | 502 | aktiv | medel | återanv. efter anpassning |
| KirKruglov/claude-skills-kit | gem. | ff752e3 | 2026-07-27 | – | MIT | api | 76 | långsam | medel | metodref. |
| sector-skills/nonprofit-skills | gem. | f741eab | 2026-12-08 | – | MIT | api | 102 | aktiv | hög | återanv. efter anpassning |
| JPeetz/agent-skills | gem. | 415711e | 2026-12-07 | v1.0.0 | ingen rot; MIT per skill (100/123) | fil | 123 | aktiv | låg | otillräckligt verifierad |
| Hack23/riksdagsmonitor | gem. | 7013442 | 2026-11-30 | v1.0.102 | Apache-2.0 | api | 92 | **arkiverad** | medel | metodref. |
| JonasWeinert/EconAgentSkills | gem. | c1b8b1e | 2026-05-05 | – | CC0-1.0 (API: NOASSERTION) | fil | 10 | stillastående | medel | metodref. |
| anninhn/econ-research-skills | gem. | 21d1606 | 2026-03-29 | – | MIT | api | 8 | stillastående | medel | återanv. efter anpassning |
| niaodian/auto-empirical-research-skills | gem. | 684b918 | 2026-09-21 | – | CC-BY-SA-4.0 (blandade upstream-licenser) | fil | 1161 | långsam | medel | **olämplig** |
| dathere/qsv | gem. | 461084d | 2026-12-08 | 30.0.0 | MIT (API: NOASSERTION) | fil | 20 | aktiv | medel | teknisk ref. |
| PlanetMarc/AgentSkills | gem. | 47c3cfe | 2026-08-03 | – | **ingen licensfil** | – | 4 | stillastående | låg | **ej tillåten licens** |
| openai/evals | test | 8eac7a7 | 2026-04-14 | – | MIT (API: NOASSERTION) | fil | – | långsam | låg | teknisk ref. |
| promptfoo/promptfoo | test | c06eb65 | 2026-12-08 | 0.127.0 | MIT | api | – | aktiv | medel | teknisk ref. |
| UKGovernmentBEIS/inspect_ai | myndighet | 4a0202b | 2026-12-08 | 0.3.295 | MIT | api | – | aktiv | hög | teknisk ref. |
| vibrantlabsai/ragas (f.d. explodinggradients) | test | 8c63f10 | 2026-11-14 | v0.4.4 | Apache-2.0 | api | – | aktiv | medel | teknisk ref. |
| confident-ai/deepeval | test | 65ccce3 | 2026-12-04 | python-v4.2.4 | Apache-2.0 | api | – | aktiv | medel | teknisk ref. |
| fivetran/great_expectations (f.d. great-expectations) | test | e08d1a8 | 2026-12-07 | 1.25.0 | Apache-2.0 | api | – | aktiv | medel | teknisk ref. |
| unionai-oss/pandera | test | 0a8ea17 | 2026-12-07 | v0.36.0 | MIT | api | – | aktiv | medel | teknisk ref. |
| py-why/dowhy (angivet som pywhy/dowhy) | test | d682629 | 2026-12-07 | v0.14 | MIT | api | – | aktiv | medel | teknisk ref. |
| py-why/EconML (angivet som pywhy/EconML) | test | 0a42032 | 2026-11-23 | v0.17.1 | MIT (API: NOASSERTION) | fil | – | aktiv | låg | teknisk ref. |
| statsmodels/statsmodels | test | 570b8bf | 2026-12-07 | v0.15.0 | BSD-3-Clause | api | – | aktiv | medel | teknisk ref. |
| AI-Lab-for-Cities-at-Harvard/civic-skill-exchange | gem. | 549b053 | 2026-12-07 | – | MIT rot; licens per skill (t.ex. CC0) | fil | 10 | aktiv | hög | återanv. efter anpassning |
| navikt/copilot | myndighet (NO) | 8220bd2 | 2026-12-08 | nav-pilot/2026.12.07 | MIT | api | 44 | aktiv | hög | återanv. efter anpassning |
| digdir/skills | myndighet (NO) | fba40fe | 2026-03-26 | – | MIT (se licensfynd) | api | 2 | stillastående | låg | olämplig |
| developer-overheid-nl/skills-developer-overheid-nl | myndighet (NL) | f0b9ca0 | 2026-10-09 | – | EUPL-1.2 | api | 9 | långsam | medel | teknisk ref. |
| i-dot-ai/themefinder | myndighet (UK) | 09918eb | 2026-12-06 | v0.8.2 | MIT | api | – | aktiv | hög | metodref. |
| i-dot-ai/consult | myndighet (UK) | e3e9e00 | 2026-12-07 | 2.1.0 | MIT | api | – | aktiv | hög | metodref. |
| keemanxp/thematic-analysis-skill | gem. | b4f30e3 | 2026-05-11 | v1.1.0 | MIT | api | 1 | långsam | hög | återanv. efter anpassning |
| dutchy313/indicator-design-skill | gem. | cea76be | 2026-09-25 | – | CC-BY-4.0 | api | 1 | långsam | hög | återanv. efter anpassning |
| isakskogstad/riksdag-regering-plugin | gem. (SE) | d44e70f | 2026-12-03 | – | MIT | api | 9 | aktiv | hög | återanv. efter anpassning |
| baraninja/claude-toolkit | gem. (SE) | 27d905c | 2025-12-23 | – | MIT | api | 16 | stillastående | hög | återanv. efter anpassning |
| The-Agentic-State/agent-governance-card | gem. | b6133df | 2026-10-23 | – | CC-BY-4.0 | api | 1 | långsam | hög | återanv. efter anpassning |
| NVIDIA/SkillEvaluator | test | 8256470 | 2026-12-07 | v1.4.0 | Apache-2.0 | api | 9 | aktiv | medel | teknisk ref. |
| seifreed/skill-veil | test | 15e55ca | 2026-11-02 | v0.3.0 | MIT | api | 35 (fixturer) | aktiv | medel | teknisk ref. |
| 45ck/business-analysis-skills | gem. | 4eedd98 | 2026-12-07 | – | MIT | api | 135 | aktiv | medel | metodref. |
| wai-kwan/risk-discovery | gem. | 6e208dd | 2026-11-14 | – | Apache-2.0 | api | 1 | långsam | medel | otillräckligt verifierad |

Full commit-SHA för varje repo finns i `registry/upstream.json`.

## 3. Bedömning per repo

### Officiella

**anthropics/knowledge-work-plugins (Apache-2.0).** Den bästa officiella källan för generiska arbetsmönster inom kunskapsarbete.
- `data/statistical-analysis` har gott metodinnehåll. Exemplen är affärsmetriker, och regler om små tal och sekretess saknas.
- `data/validate-data` har en mycket bra checklista för analys-QA med fallgropar som join explosion, survivorship bias, average of averages och skiftande nämnare.
- `design/research-synthesis` har ett användbart outputformat: tema, prevalens, citat och implikation. Det saknar dock metodförankring i Braun & Clarke.
- `operations/risk-assessment` är tunn: en 3x3-matris utan källor.
- Licensen tillåter bearbetning med attribution enligt Apache 2.0 (licenstext och angivelse av ändringar).
- Partnerplugins (Apollo, Common Room, Zoom, Slack) ska inte användas.

**anthropics/skills.** Repot saknar rotlicens. Enligt README finns licensen i `LICENSE.txt` per skill, och alla 18 sådana filer var Apache-2.0 vid kontrollen. `doc-coauthoring` saknar egen licensfil och får därför bara användas som idé. `skill-creator` är relevant för skillverket-skill-creator och skillverket-skill-evaluator, men dess skript måste granskas.

**openai/skills.** Licens per skill: mestadels Apache-2.0 och MIT för vercel-deploy. Figma- och Notion-skills har partnerlicenser som inte är Apache. Innehållet är främst utvecklar- och deployverktyg. Repot är en teknisk referens för Codex-formatet (`.system`/`.curated`).

**openai/plugins.** **Ingen licens på rotnivå och ingen i README.** Bara 22 underkataloger har egna licensfiler. Pluginen `data-analytics` (analyze-data-quality, design-kpis, validate-data) är metodiskt intressant men saknar licens, och klassas därför som `ej-tillaten-licens`.

**openai/codex och google-gemini/gemini-cli.** Vi läste bara skills-dokumentationen:
- Codex: `codex-rs/skills/src/assets/samples/*`
- Gemini: `docs/cli/skills.md`, `creating-skills.md`, `skills-best-practices.md`, `using-agent-skills.md` och `docs/tools/activate-skill.md`

Båda är tekniska referenser för plattformsexport.

**microsoft/cat-agent-skills (MIT).** Hög kvalitet. Fyra skills är särskilt relevanta:
- `agent-evaluation-designer`: fem steg, bedömningsmetod vald per scenario, go/no-go-beslut.
- `agent-rai-impact-assessment`: fyra lägen, skadekedjor, evidensnivåer och triggers för känslig användning.
- `workshop-pack-builder`: källspårning per påstående.
- `process-sop-architect`.

Submissions kan ha egna licenser (233 licensfiler), så varje submission måste kontrolleras. Delar som är specifika för Copilot Studio tas bort.

**MicrosoftDocs/Agent-Skills (CC-BY-4.0 för innehåll, MIT för kod).** Bara Azure-skills, inte relevant för metodarbetet.

**github/awesome-copilot (MIT).** Främst utvecklarskills. Observera att `workshop-create` handlar om katalogstruktur, inte om facilitering.

**agentskills/agentskills.** Den normativa specifikationen. Koden är Apache-2.0 och dokumentationen CC-BY-4.0. `docs/specification.mdx` anger fälten `name` (högst 64 tecken), `description` (högst 1024), `license`, `compatibility` (högst 500), `metadata` och `allowed-tools` (experimentellt). `skillstandard.md` bör hänvisa till specifikationen med commit `83021e2`.

### Gemenskap

**kesslernity/awesome-copilot-agent-skills (CC-BY-SA-4.0).** Metodiskt det starkaste gemenskapsrepot för Skillverkets profil. Varje skill märks DRAFT, saknade fakta markeras UNKNOWN, källor spåras som S01… och skillen godkänner eller signerar aldrig något.
- `stakeholder-map-builder` är den bästa intressentanalysen i inventeringen.
- `dpia-draft-pack` fyller inte i riskbedömningen själv utan lämnar den till dataskyddsombudet.
- **ShareAlike:** härledda verk måste licensieras CC-BY-SA-4.0.

**scdenney/open-science-skills (CC-BY-NC-4.0).** Mycket hög metodkvalitet, med skills som `survey-data-audit`, `survey-design` och `literature-review`. Villkoret NonCommercial gör dock att innehållet inte får ingå i Skillverket, eftersom konsulter och leverantörer ska kunna använda den. Innehållet får användas på idénivå. Ett alternativ är att be upphovspersonen om separat licens.

**KalarisLabs/research-agent-skills (MIT enligt licensfilen).** `systematic-review-prisma` bygger på PRISMA 2020, PICO/SPIDER/PCC, RoB 2 och ROBINS-I, och har deterministiska skript för deduplicering och PRISMA-flöde. Det är den bästa grunden för forskningsoversikt. Skillen behöver svenska källor: SwePub, DiVA, SBU, SOU och grå litteratur. `statistical-power` är stark. Resten av repot är främst bio- och ML-skills.

**sgarcese/Civic-Analytics-Agent-Workflow-Claude-Skill (MIT).** En orkestrerare för kommunal policyanalys i fem faser:

| Fas | Metodkälla |
|---|---|
| FRAME | Bloomberg Center |
| ANALYZE | J-PAL |
| COMMUNICATE | GovLab |
| BENCHMARK | jämförelser mellan städer |
| PERFORM | PerformanceStat |

Arkitekturen passar bra för kommunanalys. Beskrivningen är dock övertriggande (”ALWAYS use this skill…”) och måste skrivas om. Datakällorna behöver bytas till Kolada och SCB.

**alirezarezvani/claude-skills (MIT).** Stort repo med ojämn kvalitet. `process-mapper` bygger på BPMN, Lean Six Sigma och Theory of Constraints och har deterministiska skript. Även `data-quality-auditor`, `statistical-analyst` och `skill-security-auditor` är användbara. Skripten vi stickprovade körde bara lokal beräkning.

**KirKruglov/claude-skills-kit (MIT).** Enkla PM-skills. `stakeholder-adapter` kan vara idé till malgruppsanpassning.

**sector-skills/nonprofit-skills (MIT).** Hög metodkvalitet med tydliga gränser mellan skills. Varje skill har `metadata.supervision` och spårbart `date_added_source` (git-SHA), vilket är en förebild för Skillverkets granskningsstatus.
- `nonprofit-outcomes-measurement` (SMART, CREAM, output vs outcome) är en stark grund för indikatorutveckling och effektutvardering.
- `nonprofit-change-management` behöver kompletteras med svenska krav: MBL, samverkan och AFS.

**JPeetz/agent-skills.** Rotlicens saknas och 23 skills saknar licensfil. Flera skills är märkta ”adapted from” andra upphovspersoner, så proveniensen är oklar. Repot innehåller också olämpliga skills, till exempel för reverse engineering av HAR och API:er. Det får bara användas som metodreferens, till exempel `agent-evaluation`.

**Hack23/riksdagsmonitor (Apache-2.0, ARKIVERAT).** Svensk domänkunskap om politik och riksdagsdata. Skillsen har ett beteendestyrande direktiv (”AI FIRST… Minimum 2 iterations”) och en ton av underrättelseanalys. Får bara användas som faktaunderlag efter verifiering.

**JonasWeinert/EconAgentSkills (CC0-1.0).** `stata-regression` följer World Bank DIME och modern DiD/IV/RDD och är god metodreferens för effektutvardering. Den kräver Stata.

**anninhn/econ-research-skills (MIT).** Validatorer för DiD, IV, RDD och event study. Kan användas som checklistor, men källhänvisningar saknas.

**niaodian/auto-empirical-research-skills.** Aggregator. Enligt repots egen licensrevision har 25 samlingar okänd licens, och AGPL, GPL, CC-BY-NC och ”MIT Non-Commercial” förekommer. Repot vendrar skills från andra, bland annat scdenney som är NC-licensierad. Rotens CC-BY-SA kan inte ersätta upstream-licenserna. **Använd inte repot som källa.** Licensrevisionen kan användas som index för att hitta ursprungsrepona.

**dathere/qsv (MIT enligt COPYING).** Datakvalitetsdimensionerna, inklusive ”Injection Safety” (formel- och SQL-injektion i celler), är en bra checklista. Skillsen kräver qsv-binären och är därför en teknisk referens. Observera att `describegpt` skickar data till en LLM.

**PlanetMarc/AgentSkills.** Ingen licensfil, bara `license: MIT` i frontmatter. Skillsen bygger på amerikansk arbetsrätt och är inte relevanta.

### Test och statistik (metod- och teknisk referens)

- **Inspect** (UK AI Security Institute) är myndighetsförankrat och rekommenderas som primär referens för ai-agentutvardering.
- **promptfoo** passar för plattformsövergripande regressionstester i `tests/`.
- **ragas** för rag-utvardering. Repot har flyttat till `vibrantlabsai/ragas`.
- **deepeval** för LLM-as-judge.
- **great_expectations** och **pandera** för datakvalitetsgranskning. great_expectations har flyttat till `fivetran/great_expectations`.
- **dowhy**, **EconML** och **statsmodels** för effektutvardering och statistisk-analys. Repona `pywhy/*` finns inte; rätt organisation är `py-why`.
- **openai/evals** är i huvudsak historisk referens.

### Tillägg från sökningarna

- **AI-Lab-for-Cities-at-Harvard/civic-skill-exchange.** Det initiativ som liknar Skillverket mest. Det har en civic-metadatamodell (`civic.data-sensitivity`, `civic.human-review`, `compatibility: No network access`) och skills för att lokalisera och generalisera skills. `plain-language-notice-rewriter` är CC0.
- **navikt/copilot** (norska NAV). `klarsprak` bygger på språkloven, Språkrådet och ISO 24495-1, och metoden kan föras över direkt till svenska.
- **i-dot-ai/themefinder och i-dot-ai/consult** (brittiska regeringen). LLM-stödd temaanalys av konsultationssvar med mänsklig granskning. Den mest relevanta myndighetsreferensen för tematisk-analys och remissammanstallning.
- **keemanxp/thematic-analysis-skill (MIT).** Braun & Clarke (2006) i sex faser med en 15-punkters checklista. Bör uppdateras med reflexiv TA (2019/2021).
- **dutchy313/indicator-design-skill (CC-BY-4.0).** Mycket god MEL-indikatordesign.
- **isakskogstad/riksdag-regering-plugin (MIT).** Svensk riksdags- och regeringsdata. `allowed-tools` begränsar skripten, vilket är god praxis.
- **baraninja/claude-toolkit (MIT).** Svenska skills, bland annat klarsprak, svara-pa-remiss, enkat-metodik, kolada och scb. Senast uppdaterat 2025-12. Innehåller SKR-specifikt varumärkesinnehåll.
- **The-Agentic-State/agent-governance-card (CC-BY-4.0).** Styrkort för agenter i offentlig förvaltning.
- **developer-overheid-nl** (EUPL-1.2). Förebild för hur en myndighet paketerar sin vägledning som skills.
- **NVIDIA/SkillEvaluator och seifreed/skill-veil.** Kandidater till CI-verktyg för skillverket-skill-evaluator och skillverket-security-reviewer.
- **45ck/business-analysis-skills (MIT).** Bred BA-metodbank: PESTLE, SSM/CATWOE, power-interest, RACI och as-is/to-be.
- **digdir/skills** är olämpligt; se licensfynd.

Övriga kandidater som noterats men inte verifierats: `tflynn05/change-management-skill` (MIT), `krp10/civic-data-analyst` (MIT), `laurenceshan/ai-transformation-workshop` (MIT), `kopfwelt/skills` (design thinking, MIT), `keemanxp/slr-prisma` (via niaodian-indexet), `Iabot-io/public-sector-skills` (MIT, spanska), `tonsbergloftet/kommune-skills` (norsk, saknar licens).

## 4. Licenskonflikter och licensimplikationer

1. **Saknad licens = ej tillåtet att kopiera.** Gäller `openai/plugins` (rot och de flesta plugins), `anthropics/skills/doc-coauthoring`, `PlanetMarc/AgentSkills` (licens bara i frontmatter), 23 skills i `JPeetz/agent-skills` och 25 samlingar i niaodian. Dessa får bara användas som inspiration på idénivå.
2. **CC-BY-NC-4.0 (scdenney).** NonCommercial är oförenligt med en öppen marknadsplats som får användas av leverantörer och konsulter. Klassas som `ej-tillaten-licens`. Det är juridiskt oklart om offentlig verksamhet räknas som ”icke-kommersiell”, och Skillverket bör inte förlita sig på den tolkningen.
3. **CC-BY-SA-4.0 (kesslernity, niaodian).** ShareAlike innebär att en bearbetad skill måste publiceras under CC-BY-SA-4.0 (eller en kompatibel licens), och att den inte får blandas ihop med till exempel MIT- eller Apache-innehåll till en enda skill under annan licens. Det finns två vägar:
   - Härledda skills får en tydlig egen licens, CC-BY-SA-4.0, i frontmatter och LICENSE.
   - Vi använder bara metoden, alltså idéer och struktur, vilket inte omfattas av upphovsrätt, och skriver ny text.
4. **GPL/AGPL** förekommer i niaodian-samlingar och i `stefanoamorelli/estonia-ai-kit` (AGPL-3.0, ej inventerad). Copyleft gäller hela det härledda verket, och AGPL omfattar även nätverkstjänster. Sådant innehåll ska inte tas in i skills eller skript.
5. **EUPL-1.2 (developer-overheid-nl).** Copyleft med kompatibilitetsbilaga. Bearbetningar distribueras under EUPL eller en listad kompatibel licens.
6. **CC-BY-4.0 (MicrosoftDocs, dutchy313, The-Agentic-State, agentskills-dokumentationen).** Tillåter bearbetning, men kräver attribution, länk till licensen och angivelse av ändringar.
7. **Apache-2.0.** Kräver att licenstexten följer med, att NOTICE-filer bevaras (om de finns) och att ändrade filer märks.
8. **Omlicensiering utan grund.** `digdir/skills` publicerar kopior av openai/skills (Apache-2.0) under MIT, utan Apache-licenstext. `JPeetz/agent-skills` sätter MIT på verk som är ”adapted from” andra.
9. **Avvikelser mellan API och licensfil.** API:t svarar `NOASSERTION` för KalarisLabs (MIT), JonasWeinert (CC0), dathere/qsv (MIT), openai/evals (MIT), EconML (MIT) och civic-skill-exchange (MIT), och `none` för de officiella skill-repona från Anthropic och OpenAI. **Skillverkets licensgranskning måste alltid läsa själva licensfilen och licensen per skill.** API:t räcker inte.
10. **Varumärken och organisationsspecifikt innehåll.** SKR:s grafiska profil (baraninja) och skills som anger att de är av NAV eller Microsoft får inte se ut som officiellt innehåll från de organisationerna i Skillverket.

## 5. Säkerhetsfynd

- **Ingen uppenbar skadlig promptinjektion hittades** i lästa filer eller i kodsökningen. Alla träffar på injektionsfraser var **defensiva**, det vill säga detektorer eller varningar:
  - higgsfield-skills i openai/plugins
  - `signal_policy.py` i microsoft/cat
  - `prompt-injection-defense` och `mcp-server-security-review` i JPeetz
  - `skill-security-auditor` i alirezarezvani
  - `prompt-guard` i KalarisLabs
  - Observera att defensiva texter som citerar injektionsfraser kan ge falsklarm i Skillverkets egen skanner. Exempel bör stå i kodblock och märkas.
- **Beteendekapande direktiv.**
  - `Hack23/riksdagsmonitor` inleder varje skill med ”AI FIRST… never accept first-pass quality. Minimum 2 iterations”, vilket överstyr värdagentens beteende.
  - `sgarcese` har en övertriggande beskrivning (”ALWAYS use this skill for any request involving … public policy …”) som kan kapa andra skills.
  - Båda ska neutraliseras vid eventuell anpassning.
- **Olämpliga förmågor.** JPeetz innehåller `har-api-reverse-engineering` och `social-har-api-connectivity`, som kringgår API-villkor.
- **Nätverk och dataflöden.**
  - `dathere/qsv describegpt` skickar data till en LLM.
  - `isakskogstad` anropar data.riksdagen.se, vilket är förväntat och begränsat via `allowed-tools`.
  - deepeval och promptfoo kan skicka telemetri eller data till molntjänster.
  - Partnerplugins kräver externa konton.
- **Skript.** Stickprov utan anmärkning gjordes i:
  - alirezarezvani: process-mapper, data-quality-auditor
  - KalarisLabs: PRISMA-skripten
  - microsoft/cat: process-sop-architect
  - sector-skills: metadataskripten
  - PlanetMarc: `.csx`
  - scdenney: installationsskripten, där `subprocess` bara anropar git och bash för syntaxkontroll

  Repona innehåller tillsammans över 2 000 skript (alirezarezvani 955, KalarisLabs 598, microsoft/cat 391), så **varje skript måste granskas innan det importeras**.
- **Testfixturer.** De 35 SKILL.md-filerna i `seifreed/skill-veil` är sannolikt avsiktligt skadliga testfall och får aldrig importeras.
- **Leveranskedja och proveniens.**
  - niaodian vendrar 76 samlingar som manuella ögonblicksbilder.
  - JonasWeinerts `stata-regression` finns även hos niaodian med ”UNKNOWN” licens.
  - Två repon har bytt ägare: ragas (till vibrantlabsai) och great_expectations (till fivetran).
  - Pinna alltid commit-SHA.
- **Ogrundade påståenden.** ”maturity: production” (PlanetMarc), ”higher quality than any alternative” (JPeetz) och ”23 000+ skills” (niaodian) saknar belägg.

## 6. Backlog: externa skills som inte tagits in än

Prioriterat efter verksamhetsnytta, metodkvalitet och licensläge.

| # | Extern skill (repo/sökväg) | Licens | Föreslaget mål i Skillverket | Åtgärd |
|---|---|---|---|---|
| 1 | kesslernity: `skills/project-management/stakeholder-map-builder` | CC-BY-SA-4.0 | intressentanalys | Metod: källspårning, belagd ståndpunkt, förbud mot personetiketter. Skriv ny text eller publicera som CC-BY-SA. |
| 2 | microsoft/cat: `submissions/agent-evaluation-designer` | MIT | ai-agentutvardering | Anpassa; ta bort Copilot Studio-delar; koppla till Inspect och promptfoo. |
| 3 | microsoft/cat: `submissions/agent-rai-impact-assessment` | MIT | ai-konsekvensbedomning, ai-riskbedomning | Anpassa till AI-förordningen (högrisk, FRIA art. 27) och GDPR. |
| 4 | KalarisLabs: `skills/systematic-review-prisma` | MIT | forskningsoversikt, evidensgradering | Lägg till svenska källor och grå litteratur; behåll skripten efter granskning. |
| 5 | keemanxp: `thematic-analysis/SKILL.md` | MIT | tematisk-analys | Uppdatera med reflexiv TA och offentlig-sektor-exempel. |
| 6 | i-dot-ai/themefinder (metod) | MIT | tematisk-analys, remissammanstallning | Metodreferens för LLM-stödd temaanalys med mänsklig granskning. |
| 7 | anthropics/knowledge-work-plugins: `data/skills/validate-data` | Apache-2.0 | datakvalitetsgranskning, faktagranskning | Anpassa med SCB-kvalitetsdimensioner och sekretess för små tal. |
| 8 | sector-skills: `programs-impact/nonprofit-outcomes-measurement` | MIT | indikatorutveckling, effektutvardering, verksamhetsuppfoljning | Anpassa till svensk styrning och uppföljning. |
| 9 | dutchy313: `indicator-design` | CC-BY-4.0 | indikatorutveckling, nyttorealisering | Anpassa med attribution; byt givarramverk mot regleringsbrev, Kolada och Agenda 2030. |
| 10 | sgarcese: `SKILL.md` + fem fasfiler | MIT | kommunanalys, beslutsunderlag | Behåll fasarkitekturen; byt till Kolada, SCB och RKA:s jämförelsegrupper; neutralisera triggern. |
| 11 | alirezarezvani: `business-operations/skills/process-mapper` | MIT | processkartlaggning, automatiseringsanalys | Anpassa; granska skripten. |
| 12 | microsoft/cat: `submissions/workshop-pack-builder` | MIT | workshopdesign | Dela upp i en metoddel och valfri filgenerering. |
| 13 | sector-skills: `strategy-growth/nonprofit-change-management` | MIT | forandringsledning, organisationsforandring-hr | Lägg till MBL, samverkan och riskbedömning enligt AFS. |
| 14 | navikt/copilot: `skills/klarsprak` | MIT | klarsprak, malgruppsanpassning | Översätt till svensk lag, Myndigheternas skrivregler och ISO 24495-1. |
| 15 | AI-Lab-for-Cities: `plain-language-notice-rewriter` | CC0-1.0 | klarsprak, lattlast | Byt läsbarhetsmått till LIX; bevara lagkrav. |
| 16 | kesslernity: `skills/data-privacy/dpia-draft-pack` | CC-BY-SA-4.0 | konsekvensbedomning-dataskydd | Metod; följ IMY:s vägledning. Ny text eller CC-BY-SA. |
| 17 | KalarisLabs: `skills/statistical-power` | MIT | statistisk-analys, effektutvardering, forskningsdesign | Anpassa; gör Python-beroendet valfritt. |
| 18 | anninhn: `did-validator`, `rdd-validator`, `iv-validator` (+ JonasWeinert `stata-regression`, CC0) | MIT/CC0 | effektutvardering | Checklistor; lägg till källhänvisningar (staggered DiD). |
| 19 | isakskogstad: `samla-underlag`, `lagstiftningskedja`, `remisser` | MIT | lagstiftningsprocess, remissvar, svenska-datakallor | Granska skripten; integrera med Skillverkets källregister. |
| 20 | AI-Lab-for-Cities: civic-metadata + `localize-skill`/`generalize-skill` | MIT/per skill | skillverket-public-sector-adapter, skillstandard | Jämför civic-fälten med `skill-metadata.schema.json`. |
| 21 | dathere/qsv: `.claude/skills/skills/data-quality` (dimensioner) | MIT | datakvalitetsgranskning | Ta med injection safety och referensintegritet i checklistan. |
| 22 | 45ck: `stakeholder-analysis`, `pestle-analysis`, `ssm-analysis`, `raci-matrix` | MIT | intressentanalys, omvarldsanalys, organisationsanalys | Använd som checklistor. |
| 23 | The-Agentic-State: `agent-governance-card` | CC-BY-4.0 | ai-konsekvensbedomning, agentdesign | Anpassa med attribution. |
| 24 | sector-skills: metadata `supervision` + `date_added_source` | MIT | skillstandard, skillverket-method-reviewer | Inför motsvarande fält. |
| 25 | NVIDIA/SkillEvaluator, seifreed/skill-veil, promptfoo, inspect_ai | Apache/MIT | skillverket-skill-evaluator, skillverket-security-reviewer, tests/ | Utvärdera i en isolerad CI-miljö. |
| 26 | alirezarezvani: `engineering/skills/skill-security-auditor` | MIT | skillverket-security-reviewer | Metodreferens för hotmodell. |
| 27 | scdenney: `survey-data-audit` (bara idé) | CC-BY-NC-4.0 | enkatanalys, medarbetarundersokning | Bara idénivå: förregistreringsprincipen och manifest mot export. Kopiera inte. |
| 28 | baraninja: `svara-pa-remiss`, `enkat-metodik`, `rattskallor` | MIT | remissvar, enkatkonstruktion, rattsutredning | Kontrollera aktualiteten och ta bort SKR-varumärke. |

## 7. Rekommendationer

1. Skapa `schemas/upstream.schema.json`. Registret refererar redan till den, men filen finns inte än.
2. Inför ett krav i skillverket-license-reviewer: kontrollera licensfilen per skill, eftersom API:t inte räcker, och pinna commit-SHA för varje upstream.
3. Föra in innehåll under CC-BY-SA kräver ett beslut om licensstrategi: separata CC-BY-SA-skills eller bara metodreferens.
4. Ta in civic-skill-exchange och sector-skills i skillverket-upstream-scout som bevakade källor. Ta också in navikt och i-dot-ai, som är myndighetskällor.
5. Kör om inventeringen kvartalsvis. Nästa kontroll: 2027-03.
