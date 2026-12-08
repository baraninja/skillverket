# Plattformsformat för Agent Skills – underlag för AI-verkstaden

Åtkomstdatum för samtliga källor: **2026-12-08** (om inget annat anges).
Lokalt verifierade verktyg: `claude` v2.1.339 och `codex-cli` v0.167.0 (bara hjälpkommandon har körts). Gemini CLI är inte installerat lokalt; uppgifterna kommer från dokumentation och källkod (senaste release v0.72.1, 2026-12-07).

Klassning per påstående:

- **[OFFICIELL]**: står i leverantörens officiella dokumentation, eller har verifierats i officiell källkod eller CLI-hjälp
- **[PREVIEW]**: experimentellt, förhandsversion eller Frontier
- **[MILJÖ]**: beror på licens, tenant-inställningar, version eller värdmiljö
- **[OVERIFIERAT]**: sekundärkälla eller egen slutsats som inte är bekräftad mot primärkälla

---

## 0. Sammanfattning för byggsystemet

1. **Den gemensamma nämnaren är skill-mappen enligt agentskills.io**: `<namn>/SKILL.md` med frontmattern `name` och `description`, plus valfria `scripts/`, `references/` och `assets/`. Alla fyra plattformar läser formatet. M365 Copilot gör det genom egna uppladdnings- och paketeringsvägar.
2. **Namnregel som fungerar överallt**: `^[a-z0-9]+(-[a-z0-9]+)*$`, högst 64 tecken och samma som mappnamnet. Använd inte å, ä eller ö: referensvalideraren `skills-ref` släpper igenom Unicode-bokstäver, men specen och Microsoft kräver a-z och 0-9. `description` får vara högst 1024 tecken. Claude Code trunkerar `description`+`when_to_use` vid 1 536 tecken.
3. **Storlek**: SKILL.md under 500 rader och under ungefär 5 000 tokens (specens rekommendation). Microsoft kräver att instruktionerna är under 20 000 tecken. Den strängaste filgränsen är Cowork: högst 20 companion-filer per skill, 5 MB per fil och 10 MB totalt.
4. **Pluginmanifest per plattform**:
   - Claude Code: `.claude-plugin/plugin.json`
   - Codex: rot-`plugin.json` med `$schema` för Agent Plugins **1.0.0**, eller `.codex-plugin/plugin.json`. Codex läser även `.claude-plugin/plugin.json`.
   - GitHub Copilot: rot-`plugin.json` enligt Agent Plugins 1.0.0
   - Gemini: `gemini-extension.json` i roten
   - M365: `manifest.json` (Microsoft 365 app manifest v1.28/1.29) med `agentSkills`, eller `declarativeAgent.json` v1.9 med `agent_skills`
5. **Marknadsplatsfiler**:
   - Claude: `.claude-plugin/marketplace.json`. Codex läser den också, som "legacy-compatible".
   - Codex: `.agents/plugins/marketplace.json`
   - GitHub Copilot CLI: `.github/plugin/marketplace.json`
   - Gemini: ingen fil. Galleriet indexerar repon med GitHub-topic `gemini-cli-extension`.
   - M365: ingen fil, utan app-paket (zip) och adminuppladdning
6. **Relativa sökvägar** måste börja med `./` och får aldrig innehålla `..` eller lämna plugin-roten (Claude, Codex, Agent Plugins, M365). Symlänkar ut ur plugin-roten avvisas eller hoppas över. **Byggsystemet bör därför kopiera skills in i varje pluginkatalog och inte symlänka.**

---

## 1. Agent Skills-specifikationen (agentskills.io)

Källa: `github.com/agentskills/agentskills`, Apache-2.0, senast pushad 2026-11-04.

### Funktioner

| Område | Innehåll | Status |
|---|---|---|
| Katalog | `skill-name/SKILL.md` (krävs), `scripts/`, `references/`, `assets/` (valfria; konventioner) | [OFFICIELL] |
| `name` | Krävs. 1–64 tecken, gemena `a-z`, `0-9` och `-`, inte inledande eller avslutande `-`, inte `--`, **måste matcha mappnamnet** | [OFFICIELL] |
| `description` | Krävs. 1–1024 tecken, icke-tom. Ska beskriva vad skillen gör och när den ska användas | [OFFICIELL] |
| `license` | Valfri. Licensnamn eller hänvisning till en medföljande licensfil | [OFFICIELL] |
| `compatibility` | Valfri. 1–500 tecken (miljökrav) | [OFFICIELL] |
| `metadata` | Valfri. Map från sträng till sträng | [OFFICIELL] |
| `allowed-tools` | Valfri. Mellanslagsseparerad sträng | [PREVIEW] (märkt "Experimental" i specen) |
| Progressive disclosure | Metadata ~100 tokens laddas vid start, body under 5 000 tokens vid aktivering, resurser vid behov | [OFFICIELL] |
| Storleksråd | "Keep your main SKILL.md under 500 lines". Filreferenser bara en nivå djupt från SKILL.md | [OFFICIELL] |
| Validator | `skills-ref validate ./my-skill` (Python-referensbibliotek, "demonstration purposes only") | [OFFICIELL] |
| Gemensam sökväg | `.agents/skills/` (projekt) och `~/.agents/skills/` (användare) beskrivs som "widely-adopted convention" i implementatörsguiden. Specen kräver inte någon plats | [OFFICIELL] (som rekommendation) |

### Minimal giltig SKILL.md

```markdown
---
name: protokoll-sammanfattning
description: Sammanfattar nämndprotokoll till beslutslista och åtgärdspunkter. Använd när användaren laddar upp eller klistrar in ett protokoll från en kommunal nämnd.
license: CC-BY-4.0
compatibility: Fungerar utan nätverk och skript.
metadata:
  author: ai-verkstaden
  version: "1.0.0"
---

# Protokollsammanfattning
...
```

### Observationer om validatorn (källkod `skills-ref/src/skills_ref/validator.py`)

- `ALLOWED_FIELDS = {name, description, license, allowed-tools, metadata, compatibility}`. Andra fält i frontmattern ger fel. Det betyder att Claude-specifika fält som `disable-model-invocation` och `when_to_use` underkänns av `skills-ref`. [OFFICIELL]
- Namnkontrollen använder `c.isalnum()` efter NFKC, vilket släpper igenom å, ä och ö trots att specen säger a-z. **Byggsystemet bör ha en egen strängare regex.** [OFFICIELL] (källkod)
- `find_skill_md` accepterar också `skill.md` med gemener, men föredrar `SKILL.md`. [OFFICIELL] (källkod)
- Implementatörsguiden rekommenderar "lenient validation": namn som inte matchar mappen eller är längre än 64 tecken ger varning men laddas ändå. Klienter kan alltså vara slappare än specen. [OFFICIELL]

### Närliggande standard: Agent Plugins (agent-plugins.org)

Källa: `github.com/agentplugins/agent-plugins-spec`. Den styrande kommittén har medlemmar från Amazon, Cursor, Microsoft, OpenAI och Vercel. Anthropic och Google finns inte med i den uppräkningen.

- **1.0.0 är publicerad. 1.1.0 är "Working Draft"** och lägger till hooks. [OFFICIELL]
- Layout: `plugin.json` i roten (krävs), `skills/<namn>/SKILL.md` (fast plats, inte rekursivt), `mcp.json`, `assets/icon.png`, och klientspecifika kataloger med reverse-domain-namn. [OFFICIELL]
- Manifestet är stängt (closed schema). 1.0.0 tillåter `$schema`, `name`, `version`, `description`, `author`, `homepage`, `repository`, `license`, `keywords` och `extensions`. 1.1.0 lägger till `displayName`, `privacyPolicyUrl` och `termsOfServiceUrl`. Okända toppfält rapporteras och ignoreras. [OFFICIELL]
- `name` i 1.0.0 följer regexen `^(?!.*(?:--|\.\.))[a-z0-9](?:[a-z0-9.-]*[a-z0-9])?$` och är högst 64 tecken. [OFFICIELL]
- `plugin.json` får inte peka om komponentplatser, så `skills` som fält finns inte i standarden. [OFFICIELL]
- Spec-versionen anges i `$schema`, och klienter måste avvisa versioner de inte stöder. **Codex 0.167 stöder bara `https://agent-plugins.org/schemas/1.0.0/plugin.schema.json`** (källkod `codex-rs/utils/plugins/src/plugin_namespace.rs`). Använd därför 1.0.0. [OFFICIELL]

```json
{
  "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
  "name": "ai-verkstaden-protokoll",
  "version": "1.0.0",
  "description": "Metodskills för protokollarbete i kommuner",
  "author": { "name": "AI-verkstaden" },
  "license": "CC-BY-4.0",
  "keywords": ["kommun", "protokoll"]
}
```

---

## 2. Anthropic Claude Code

Källor: code.claude.com/docs (skills, plugins/manifest-reference, plugins/marketplace-reference, plugins/create-marketplace, plugins/host-marketplace) samt lokal CLI-hjälp i v2.1.339.

### Funktioner

| Funktion | Detalj | Status |
|---|---|---|
| Agent Skills (SKILL.md) | Följer agentskills.io med egna tillägg | [OFFICIELL] |
| Personliga skills | `~/.claude/skills/<namn>/SKILL.md` | [OFFICIELL] |
| Projektskills | `.claude/skills/<namn>/SKILL.md`, även nästlat `<subdir>/.claude/skills/` och kataloger tillagda med `--add-dir` | [OFFICIELL] |
| Enterprise | `.claude/skills/` i katalogen för managed settings | [OFFICIELL] |
| Prioritet | enterprise > personal > project. Pluginskills namnrymdas (`/plugin:skill`) och krockar inte | [OFFICIELL] |
| `.agents/skills` | **Nämns inte** i Claude Code-dokumentationen | [OVERIFIERAT] (anta att den inte läses) |
| Plugins | `.claude-plugin/plugin.json` (valfritt) och `skills/` i plugin-roten | [OFFICIELL] |
| Marknadsplatser | `.claude-plugin/marketplace.json` | [OFFICIELL] |
| Validering | `claude plugin validate <path> [--strict] [--json] [--profile directory]` finns. Den validerar plugin, marknadsplats eller en katalog med skills | [OFFICIELL] (verifierad lokalt) |
| Release-taggar | `claude plugin tag [path]` skapar taggen `{name}--v{version}` | [OFFICIELL] (lokalt) |
| Auto-update | Avstängt som standard för tredjepartsmarknadsplatser. Användaren slår på det i `/plugin` > Marketplaces, eller admin sätter `autoUpdate: true` | [OFFICIELL] |
| claude.ai / Skills API | Uppladdade skills får bara innehålla specfälten, annars felet "Unexpected key(s)" | [OFFICIELL] |

### SKILL.md-frontmatter (Claude Code)

- `name`: standard är mappnamnet. Konventionen är gemener, siffror och bindestreck. Kontrolltecken, bidi-tecken och `<` eller `>` avvisas. Namnet `anthropic-skills` är reserverat.
- `description`: rekommenderat. Tillsammans med `when_to_use` **trunkeras den vid 1 536 tecken** i listningen.
- Claude-specifika fält: `when_to_use`, `argument-hint`, `arguments`, `disable-model-invocation`, `user-invocable`, `allowed-tools`, `disallowed-tools`, `model`, `effort`, `context: fork`, `agent`, `background`, `hooks`, `paths`, `shell`, `metadata`.
- `license` och `compatibility` (högst 500 tecken) accepteras men påverkar inget. Okända fält ignoreras tyst. [OFFICIELL]
- SKILL.md bör vara under 500 rader. Efter komprimering behålls de första 5 000 tokens per skill, med en gemensam budget på 25 000 tokens. [OFFICIELL]
- Ersättningsvariabler i body: `${CLAUDE_SKILL_DIR}`, och för pluginskills `${CLAUDE_PLUGIN_ROOT}`. [OFFICIELL]

> Byggregel: för att samma SKILL.md ska klara `skills-ref`, claude.ai-uppladdning och M365 ska bara specfälten användas i den kanoniska källan. Claude-specifika fält kan läggas in vid export till Claude.

### `.claude-plugin/plugin.json`

- Manifestet är **valfritt**. Utan manifest laddas standardlayouten, och namnet tas från marknadsplatsposten eller katalognamnet. [OFFICIELL]
- Bara `name` krävs. Namnet ska vara kebab-case utan mellanslag, `@`, `:` eller `/`. Namn som börjar med `claude-`, `anthropic-` eller `cc-plugin-` ger fel, liksom `official` intill `claude`. [OFFICIELL]
- Övriga fält: `$schema`, `displayName`, `version`, `description`, `author{name,email,url}`, `homepage`, `repository`, `license`, `keywords`, `metadata`, `defaultEnabled`, `engines{claude-code}`, `dependencies`, `network`, `userConfig`, `channels`, `skills`, `commands`, `agents`, `hooks`, `mcpServers`, `lspServers`, `outputStyles`, `workflows` och `experimental`. Fälten `icon`, `documentationUrl`, `supportUrl`, `privacyPolicyUrl` och `termsOfServiceUrl` läses bara av Anthropics katalog. [OFFICIELL]
- **`skills`** tar en sökväg eller en array av sökvägar till kataloger. **Fältet lägger till kataloger utöver standardkatalogen `skills/`**, det ersätter den inte. `"."` betyder plugin-roten. En plugin med `SKILL.md` i roten och utan `skills/` laddas som en enda skill. [OFFICIELL]
- **Sökvägsregler**: alla komponentsökvägar ska vara relativa och börja med `./`. **De måste ligga inom plugin-roten och finnas.** En sökväg med `..` ger felet `Path contains ".." which could be a path traversal attempt`, och en sökväg utanför roten ger `path escapes plugin directory`. [OFFICIELL]
- **Symlänkar** vid kopiering till cachen (git-hostad marknadsplats):
  - inom pluginens egen katalog: bevaras
  - till annan plats **inom samma marknadsplats**: dereferenseras och innehållet kopieras
  - utanför marknadsplatsen: hoppas över

  För lokala sökvägar bevaras bara symlänkar inom pluginen. [OFFICIELL]
- `version`: när fältet är satt **låses** användarna vid den versionen tills strängen ändras. Utan `version` följer användarna commits. Sätt inte `version` både i `plugin.json` och i marknadsplatsposten. [OFFICIELL]
- En `CLAUDE.md` i plugin-roten laddas inte. [OFFICIELL]

```json
{
  "name": "protokoll",
  "displayName": "Protokollmetoder",
  "version": "1.0.0",
  "description": "Metodskills för nämndprotokoll",
  "author": { "name": "AI-verkstaden" },
  "license": "CC-BY-4.0",
  "keywords": ["kommun"]
}
```

### `.claude-plugin/marketplace.json`

Toppfält som krävs: `name`, `owner{name}` och `plugins[]`. [OFFICIELL]

- `name`: bokstäver, siffror, `.`, `_` och `-`. Ska börja alfanumeriskt och får inte innehålla `..`. Många namn är **reserverade**, till exempel `agent-skills`, `claude-plugins-official`, `anthropic-*` och namn som börjar med `claudeai-`. Namn med icke-ASCII-tecken räknas som imitation och avvisas. [OFFICIELL]
- Valfria fält: `$schema`, `description` (varning om det saknas), `version`, `metadata.{description,version,pluginRoot}`, `forceRemoveDeletedPlugins`, `allowCrossMarketplaceDependenciesOn` och `renames`. [OFFICIELL]
- Plugin-poster: `name` och `source` krävs. Därutöver finns `description`, `version`, `category`, `tags`, `strict` (standard `true`), `relevance`, `dependencies`, `engines`, `defaultEnabled`, `displayName`, `metadata`, `headers` och `headersHelper`, samt alla `plugin.json`-fält. [OFFICIELL]
- **Källformer för `source`**:
  - relativ sträng `"./plugins/x"`: måste börja med `./`, utan `..`, med framåtsnedstreck och relativt marknadsplatsens rot (katalogen som innehåller `.claude-plugin/`), eller ett bart namn under `metadata.pluginRoot`
  - `{"source":"github","repo":"owner/repo","ref":"…","sha":"<40 hex>"}`
  - `{"source":"url","url":"https://…git","ref","sha"}`
  - `{"source":"git-subdir","url":"owner/repo eller git-URL","path":"tools/x","ref","sha"}`
  - `{"source":"npm","package","version","registry"}`
  - `{"source":"archive","url":"https://….zip","sha256":"…"}` (högst 256 MiB)
  - `{"source":"command","command","timeout","mode"}`

  [OFFICIELL]
- **Strict mode**:
  - utan `plugin.json` fungerar posten som manifest
  - med `plugin.json` och `strict: true` läggs postens komponentfält (`skills`, `commands` och så vidare) till manifestets
  - med `strict: false` och komponentfält i posten blir det konflikt och pluginen laddas inte

  [OFFICIELL]
- Relativa källor fungerar inte om marknadsplatsen läggs till som en ren URL till `marketplace.json`. Använd ett git-repo. [OFFICIELL]

```json
{
  "name": "ai-verkstaden",
  "description": "Metodskills för svensk offentlig sektor",
  "owner": { "name": "AI-verkstaden" },
  "plugins": [
    { "name": "protokoll", "source": "./plugins/protokoll", "description": "Metodskills för nämndprotokoll", "category": "offentlig-forvaltning" }
  ]
}
```

### Installationskommandon (verifierade i CLI-hjälpen)

```bash
# I sessionen
/plugin marketplace add <owner>/<repo>          # även owner/repo#ref, git-URL, lokal sökväg, URL till marketplace.json
/plugin install <plugin>@<marketplace>
/plugin marketplace update <marketplace>
/reload-plugins

# I skalet
claude plugin marketplace add <owner>/<repo> [--scope user|project|local] [--sparse .claude-plugin plugins]
claude plugin install <plugin>@<marketplace> [-s user|project|local]
claude plugin install <plugin> --marketplace <owner/repo>   # lägger till marknadsplatsen vid behov
claude plugin update <plugin>@<marketplace>
claude plugin marketplace update [name]
claude plugin list | details <name> | enable | disable | uninstall
claude plugin validate <path> --strict
claude plugin tag [path] [--push]
```

Teamdelning sker med `claude plugin marketplace add <owner/repo> --scope project`, som skriver `.claude/settings.json` med `extraKnownMarketplaces` (och `enabledPlugins`). [OFFICIELL]

### Begränsningar

- Det finns ingen fältnivå för autentisering i `marketplace.json`. Privata repon kräver git-credentials hos varje användare. Sätt `CLAUDE_CODE_PLUGIN_PREFER_HTTPS=1` om SSH-nyckel saknas. [OFFICIELL]
- Git LFS-filer hämtas inte. [OFFICIELL]
- En användare kan inte ha två marknadsplatser med samma `name`. [OFFICIELL]

### Licens och kostnad

Claude Code kräver en Claude-prenumeration (Pro, Max, Team eller Enterprise) eller API-krediter. Priser har inte verifierats i denna genomgång. [OVERIFIERAT]

---

## 3. OpenAI Codex (CLI 0.167.0)

Källor: learn.chatgpt.com/docs/build-skills (developers.openai.com/codex/skills omdirigeras dit), developers.openai.com/codex/plugins/build, källkod i `github.com/openai/codex` (main, 2026-12-08), `github.com/openai/plugins`, `github.com/openai/skills` (**markerat deprecated**) och lokal `codex --help`.

### Funktioner

| Funktion | Detalj | Status |
|---|---|---|
| Agent Skills | SKILL.md. Krav: `name` och `description` | [OFFICIELL] |
| Repo-skills | `.agents/skills` i cwd, varje förälder upp till repo-roten, samt `.codex/skills` i projektets config-mapp (källkod) | [OFFICIELL] |
| Användarskills | `~/.agents/skills` (dokumenterat). `$CODEX_HOME/skills`, dvs. `~/.codex/skills`, läses fortfarande men är **"Deprecated user skills location … kept for backward compatibility"** (källkod `ext/skills/src/host_roots.rs`) | [OFFICIELL] |
| Admin och system | `/etc/codex/skills`. Systemskills som `skill-creator` och `skill-installer` följer med | [OFFICIELL] |
| Gränser | `name` ≤ 64 tecken (validerat). `description` krävs och är icke-tom; ingen längdgräns för SKILL.md i parsern, men `openai.yaml`-fält är begränsade till 1024. Skanningsdjup 6, högst 2000 kataloger per rot. Skillistan tar högst 2 % av kontexten (8 000 tecken om okänt) | [OFFICIELL] (källkod och dokumentation) |
| `agents/openai.yaml` | Valfri. `interface{display_name, short_description, icon_small, icon_large, brand_color, default_prompt}`, `policy{allow_implicit_invocation}` (standard `true`), `dependencies{tools[]}` | [OFFICIELL] |
| Anrop | `$skill-namn` eller `/skills` i CLI och IDE. `@skill` i ChatGPT | [OFFICIELL] |
| `$skill-installer` | Installerar från openai/skills eller en GitHub-sökväg till **`$CODEX_HOME/skills/<namn>`** (dvs. den utfasade platsen) | [OFFICIELL] |
| Plugins | Rot-`plugin.json` (Agent Plugins 1.0.0) eller `.codex-plugin/plugin.json`. `.claude-plugin/plugin.json` och `.cursor-plugin/plugin.json` läses också | [OFFICIELL] (källkod och dokumentation) |
| Marknadsplatser | `.agents/plugins/marketplace.json`, `~/.agents/plugins/marketplace.json` och den "legacy-compatible" `.claude-plugin/marketplace.json` | [OFFICIELL] |
| Feature-flaggor | `plugins` stable=true och `skill_search` stable=true (`codex features list`) | [OFFICIELL] (lokalt) |
| ChatGPT | Skills i plugins fungerar även i ChatGPT (webb, desktop och mobil) | [MILJÖ] |

### Manifestupptäckt (källkod `plugin_namespace.rs`)

1. Codex läser rot-`plugin.json` om den har en `$schema` som börjar med `https://agent-plugins.org/schemas/`. Bara 1.0.0 stöds. En symlänkad `plugin.json` avvisas.
2. Annars provas `DISCOVERABLE_PLUGIN_MANIFEST_PATHS` i tur och ordning: `.codex-plugin/plugin.json`, `.claude-plugin/plugin.json` och `.cursor-plugin/plugin.json`. Ordningen är en slutsats från testkonstanterna. [OFFICIELL]/[OVERIFIERAT]

`.codex-plugin/plugin.json` från openai/plugins (verkligt exempel, nedkortat):

```json
{
  "name": "protokoll",
  "version": "1.0.0",
  "description": "Metodskills för nämndprotokoll",
  "author": { "name": "AI-verkstaden" },
  "license": "CC-BY-4.0",
  "skills": "./skills/",
  "interface": {
    "displayName": "Protokollmetoder",
    "shortDescription": "Sammanfatta och granska protokoll",
    "developerName": "AI-verkstaden",
    "category": "Productivity"
  }
}
```

Regler för `interface` i källkoden: högst 3 `defaultPrompt`, vardera högst 512 tecken. [OFFICIELL]

### Marknadsplats: `.agents/plugins/marketplace.json`

Raw-schemat i källkoden (`core-plugins/src/marketplace.rs`):

- toppfält: `name` (krävs), `interface.displayName` och `plugins[]`
- post: `name`, `source`, `policy{installation, authentication, products}` och `category`, plus övriga manifestfält flattenade
- standardvärden: `installation=AVAILABLE` (andra värden är `INSTALLED_BY_DEFAULT` och `NOT_AVAILABLE`) och `authentication=ON_INSTALL` (eller `ON_USE`)

Dokumentationen säger att `policy` och `category` krävs per post. [OFFICIELL]

**Källformer i Codex**: en sträng (lokal sökväg), `{"source":"local","path"}`, `{"source":"url","url","path?","ref?","sha?"}`, `{"source":"git-subdir","url","path","ref?","sha?"}` och `{"source":"npm","package","version?","registry?"}`. **Codex har inte `github`, `archive` eller `command`.** Sådana poster hoppas över som "Unsupported". En gemensam `.claude-plugin/marketplace.json` för både Claude och Codex bör därför använda **relativa strängkällor**. [OFFICIELL] (källkod)

Plugin- och marknadsplatsnamn: ASCII-alfanumeriska tecken, `-` och `_` (och `.` med restriktioner), enligt `plugin_id.rs`. [OFFICIELL]

```json
{
  "name": "ai-verkstaden",
  "interface": { "displayName": "AI-verkstaden" },
  "plugins": [
    {
      "name": "protokoll",
      "source": { "source": "local", "path": "./plugins/protokoll" },
      "policy": { "installation": "AVAILABLE", "authentication": "ON_INSTALL" },
      "category": "Productivity"
    }
  ]
}
```

`agents/openai.yaml` (valfri, inuti skill-mappen):

```yaml
interface:
  display_name: "Protokollsammanfattning"
  short_description: "Sammanfattar nämndprotokoll till beslutslista"
  default_prompt: "Sammanfatta det bifogade protokollet."
policy:
  allow_implicit_invocation: true
```

### Installationskommandon (verifierade i `codex plugin … --help`)

```bash
codex plugin marketplace add <owner>/<repo>[@ref] [--ref <ref>] [--sparse <path>]   # även HTTPS/SSH-git-URL eller lokal sökväg
codex plugin marketplace list | upgrade [name] | remove <name>
codex plugin add <plugin>@<marketplace>          # eller: codex plugin add <plugin> -m <marketplace>
codex plugin list | remove <plugin>

# Fristående skill (i Codex-sessionen)
$skill-installer install https://github.com/<owner>/<repo>/tree/<ref>/<path-to-skill>
# Manuellt: kopiera mappen till ~/.agents/skills/<namn>/ eller <repo>/.agents/skills/<namn>/ och starta om Codex
```

### Begränsningar

- `openai/skills` är **deprecated** till förmån för `openai/plugins`. [OFFICIELL]
- Skills med samma namn slås inte ihop och kan visas dubbelt. [OFFICIELL]
- En ny skill syns först efter omstart. [OFFICIELL]

### Licens och kostnad

Codex ingår i ChatGPT-planer (Plus, Pro, Business, Enterprise och Edu) eller körs med API-nyckel. Exakta planvillkor har inte verifierats. [OVERIFIERAT]

---

## 4. Google Gemini CLI

Källor: `github.com/google-gemini/gemini-cli` docs/cli/skills.md, docs/cli/using-agent-skills.md, docs/cli/creating-skills.md, docs/extensions/reference.md, docs/extensions/releasing.md, docs/reference/configuration.md och källkod (main, 2026-12-08). Senaste release är v0.72.1.

### Funktioner

| Funktion | Detalj | Status |
|---|---|---|
| Agent Skills | "Based on the Agent Skills open standard". `skills.enabled` har **standard `true`**, alltså ingen experimentflagga längre. Admin kan stänga av via `admin.skills.enabled` | [OFFICIELL] |
| Platser (stigande prioritet) | built-in < extension-skills < användare (`~/.gemini/skills/` eller aliaset `~/.agents/skills/`) < workspace (`.gemini/skills/` eller aliaset `.agents/skills/`). Inom samma nivå vinner `.agents/skills/` | [OFFICIELL] |
| Aktivering | Verktyget `activate_skill` med **samtyckesdialog vid varje aktivering**. Skill-katalogen läggs till i tillåtna sökvägar | [OFFICIELL] |
| Frontmatter | `name` (bör matcha mappen) och `description`. Parsern läser bara `name` och `description` | [OFFICIELL] |
| Upptäckt | Glob-mönstret `['SKILL.md', '*/SKILL.md']`, alltså bara en nivå ned från sökroten | [OFFICIELL] (källkod `skillLoader.ts`) |
| `.skill`-paket | Zip-fil skapad med `node scripts/package_skill.cjs` (skill-creator). `gemini skills install` accepterar `.skill` | [OFFICIELL] |
| Extensions | `gemini-extension.json` i roten. `skills/<namn>/SKILL.md` i extensionen laddas automatiskt | [OFFICIELL] |
| Galleri | geminicli.com/extensions. Krav: publikt GitHub-repo, topic `gemini-cli-extension` och manifest i **repo-roten** (eller i release-arkivet). Repon crawlas dagligen | [OFFICIELL] |
| Subagenter i extension | `agents/*.md` | [PREVIEW] |

### `gemini-extension.json`

- `name` och `version` krävs (källkod `extension-manager.ts`).
- `name` måste matcha `^[a-zA-Z0-9-]+$` (inga punkter eller understreck) och bör matcha katalognamnet.
- `version` bör vara semver; `gemini extensions validate` varnar annars.
- Övriga fält: `description`, `mcpServers`, `contextFileName`, `excludeTools`, `migratedTo`, `plan`, `settings[]` och `themes`. Hooks läggs i `hooks/hooks.json`, kommandon som TOML i `commands/` och policyer i `policies/*.toml`.

[OFFICIELL]

```json
{
  "name": "ai-verkstaden-protokoll",
  "version": "1.0.0",
  "description": "Metodskills för nämndprotokoll"
}
```

Layout:

```text
ai-verkstaden-protokoll/
├── gemini-extension.json
└── skills/
    └── protokoll-sammanfattning/
        └── SKILL.md
```

### Installationskommandon

```bash
# Skills
gemini skills install https://github.com/<owner>/<repo>.git [--path <underkatalog>] [--scope user|workspace] [--consent]
gemini skills install ./lokal-katalog   # eller en .skill-fil
gemini skills link ./sökväg [--scope …]
gemini skills list [--all] ;  gemini skills uninstall <namn> [--scope workspace]
/skills list | reload | enable <namn> | disable <namn> | link <path>

# Extensions (inte i interaktivt läge; kräver omstart)
gemini extensions install https://github.com/<owner>/<repo> [--ref <ref>] [--auto-update] [--pre-release] [--consent]
gemini extensions update <namn> | --all
gemini extensions validate <path>
gemini extensions link <path> ; gemini extensions uninstall <namn>
```

Anmärkningar från källkoden:

- `gemini skills install` med `--path skills` installerar **alla** skills som ligger en nivå ned. Målmappen döps efter frontmatterns `name`, och en befintlig skill med samma namn skrivs över.
- `gemini extensions install` har **ingen `--path`**. Extensionen måste ligga i repo-roten, eller i ett eget repo eller release-arkiv.

[OFFICIELL] (källkod)

### Begränsningar

- Gemini CLI läser inte `.claude-plugin`, Agent Plugins `plugin.json` eller några marknadsplatsfiler. Sökningar i repot efter "claude-plugin" och "agent-plugins.org" gav inga träffar. [OFFICIELL] (negativt resultat i kodsökning)
- En extension per repo-rot behövs för galleriet. En monorepo med många extensions kräver separata repon eller release-arkiv. [OFFICIELL]/[OVERIFIERAT]
- Varje aktivering kräver användarens samtycke. [OFFICIELL]

### Licens och kostnad

Gratisnivå med Google-konto, samt Gemini Code Assist Standard/Enterprise och API-nyckel. Kvoter och priser har inte verifierats. [OVERIFIERAT]

---

## 5. Microsoft 365 Copilot (och GitHub Copilot)

Källor (Microsoft Learn, alla uppdaterade 2026-11):

- learn.microsoft.com/en-us/plugins/build-copilot-chat-skills (2026-11-19)
- /plugins/agent-builder-add-skills (2026-11-16)
- /plugins/declarative-agent-skills (2026-11-19)
- /plugins/prerequisites (2026-11-16)
- /microsoft-365/copilot/extensibility/declarative-agent-manifest-1.9 (2026-11-30)
- /microsoft-365/copilot/cowork/cowork-plugin-development (2026-11-17)
- /microsoft-copilot-studio/agents-experience/skills-overview och skills-add-existing (2026-11-27)
- support.microsoft.com "Create and edit skills with Copilot"

### Nuläge (december 2026): M365 stöder SKILL.md

| Yta | Stöd för SKILL.md | Uppladdning | Gränser | Licens | Status |
|---|---|---|---|---|---|
| **Copilot Chat, personliga skills** | Ja, agentskills.io-format | Copilot Chat > Agents > More agents > Add-menyn > **Upload skill**. Antingen `SKILL.md` ensam eller zip med `SKILL.md` **i roten**, utan extra mappnivå | Rekommendationen är SKILL.md under 20 000 tecken. Bara vissa filtyper. Skript körs utan nätverk och utan paketinstallation | **Endast "Microsoft Copilot (Premium)"**, inte Copilot Chat (Basic) | **GA** enligt Learn 2026-11-19 [OFFICIELL] |
| **Agent Builder** (deklarativ agent) | Ja | Configure > Skills > Add. **Endast komplett `.zip`**; en ensam SKILL.md accepteras inte | 8 skills per agent, zip högst 50 MB, högst 25 MB per fil, högst 350 filer, katalogdjup högst 3, instruktioner under 20 000 tecken. Skills kan inte återanvändas mellan agenter | En M365-prenumeration med Copilot Chat räcker; **add-on-licens krävs inte**. Vissa kapabiliteter kräver licens eller PAYG | [OFFICIELL] (statusen GA eller preview är inte uttryckligen angiven) |
| **Copilot Studio** (agenter med Microsoft Copilot-harness) | Ja | Build > Skills > Upload a skill. Markdown-fil eller zip med SKILL.md | Ingen storleksgräns anges. Beskrivningen får inte vara "too long". Kodning UTF-8 utan BOM | **Användningsbaserat (Copilot Credits)**. Harness-agenten skapas via "Create an agent (preview)" | [PREVIEW]/[MILJÖ] |
| **Copilot Cowork-plugin** | Ja, "Follows agentskills.io" | Zip-fil = M365 app-paket (`manifest.json` med `agentSkills`). Delas via `wiqd plugin share` eller laddas upp av admin under M365 admin center > Agents > Tools > Registry > Upload | Per skill: högst 20 companion-filer, 5 MB per fil, 10 MB totalt och 15 s nedladdningstid. Inga dolda filer, ingen `..` | **M365 Copilot-licens per användare** | Cowork: Frontier/preview. wiqd CLI: preview [PREVIEW] |
| **Plugin-paketerade skills i Chat** | Ja (`agentSkills` i app-manifestet) | Work IQ Dev Tools (`wiqd`), publicering eller delning | Värdspecifika gränser | Premium | [OFFICIELL] |
| **Deklarativ agent (pro-code)** | Ja: `agent_skills` i `declarativeAgent.json` **v1.9** | App-paket (zip) via Agents Toolkit eller wiqd. Sideloading kräver admininställningen "Upload custom apps" | Högst 8 `agent_skills`. Instruktionerna i agenten högst **8 000 tecken**, `name` högst 100 och `description` högst 1 000. EmbeddedKnowledge högst 10 filer à 1 MB. App-paketet högst 10 MB (Toolkit) | Som för Agent Builder | [OFFICIELL] |
| Notebooks/Pages | Inget dokumenterat stöd för SKILL.md hittades | – | – | – | [OVERIFIERAT] |

Andra krav [OFFICIELL]:

- Microsoft kräver att `name` matchar mappen exakt och följer `1-64 lowercase alphanumeric characters and hyphens, with no leading, trailing, or consecutive hyphens`. `description` får vara 1–1 024 tecken.
- Tenanter med Purview Information Barriers saknar skills i Chat, och slutanvändare kan inte lägga till skills i agenter.
- Skill-filer lagras i tenant-scopade SharePoint Embedded-containrar. Känslighetsetiketter behålls. Double Key Encryption stöds inte.

Tillåtna filtyper (Chat och agentskills):

- Dokument och resurser: `.json .xml .yaml .yml .ini .config .utf8 .docx .doc .docm .pdf .ppt .pptx .ppsm .xlsx .xls .xlsm .csv .tsv .txt .rtf .md .html .htm .png .jpg .jpeg .gif .bmp .log`
- Skript: `.py .js .mjs .cjs .ts .mts .sh .bash`

**`.svg` finns inte med.** Sandboxen har förinstallerade bibliotek som pandas, python-docx, openpyxl, pypdf och matplotlib, men nätverket är avstängt. [OFFICIELL]

### Filformat

Zip för personlig skill och Agent Builder (SKILL.md i roten):

```text
protokoll-sammanfattning.zip
├── SKILL.md
├── references/
│   └── beslutsformat.md
└── scripts/
    └── rensa.py
```

`declarativeAgent.json` v1.9 (minimum plus skills):

```json
{
  "$schema": "https://developer.microsoft.com/json-schemas/copilot/declarative-agent/v1.9/schema.json",
  "version": "v1.9",
  "name": "Protokollhjälpen",
  "description": "Hjälper nämndsekreterare att sammanfatta protokoll",
  "instructions": "Använd skillen protokoll-sammanfattning när användaren vill sammanfatta ett protokoll.",
  "agent_skills": [ { "folder": "./skills/protokoll-sammanfattning" } ]
}
```

`folder` ska vara relativ till manifestet och använda `/`, utan `../`.

Cowork- och plugin-app-paket, `manifest.json` (v1.28; schemat är strikt med `additionalProperties: false`):

```json
{
  "$schema": "https://developer.microsoft.com/json-schemas/teams/v1.28/MicrosoftTeams.schema.json",
  "manifestVersion": "1.28",
  "version": "1.0.0",
  "id": "00000000-0000-0000-0000-000000000000",
  "developer": { "name": "AI-verkstaden", "websiteUrl": "https://example.se", "privacyUrl": "https://example.se/integritet", "termsOfUseUrl": "https://example.se/villkor" },
  "name": { "short": "Protokollmetoder", "full": "AI-verkstaden Protokollmetoder" },
  "description": { "short": "Metodskills för protokoll", "full": "Metodskills för sammanfattning och granskning av nämndprotokoll." },
  "icons": { "color": "color.png", "outline": "outline.png" },
  "accentColor": "#2B579A",
  "agentSkills": [ { "folder": "./skills/protokoll-sammanfattning" } ]
}
```

Zipfilen innehåller `manifest.json`, `color.png` (192×192), `outline.png` (32×32) och `skills/…` i roten. `wiqd plugin create` använder `manifestVersion` 1.29. [OFFICIELL]

Konverteringsverktyg [PREVIEW]:

- `wiqd plugin import --path ./my-claude-plugin --privacy-url … --terms-url …`
- `atk import openplugin --path …` läser `.claude-plugin/plugin.json`, `.cursor-plugin/plugin.json` eller `.plugin/plugin.json` och kopierar `skills/*/SKILL.md` "verbatim – identical format"
- `wiqd plugin export --format claude-plugin`

### Mest praktiska väg för en svensk kommun med M365 Copilot utan Copilot Studio

1. **Användare med M365 Copilot-licens ("Premium")**: ladda ned skill-zippen (eller SKILL.md) från AI-verkstaden och välj Copilot Chat > Agents > More agents > Upload skill. Det kräver ingen admin och ingen Studio, och skillen kan anropas automatiskt eller manuellt. [OFFICIELL]
2. **Dela med kollegor, inklusive Copilot Chat-användare utan add-on**: skapa en agent i **Agent Builder** och ladda upp samma zip under Configure > Skills. Dela sedan agenten. Add-on-licens krävs inte för Agent Builder, men kunskap från SharePoint eller inbäddade filer kräver PAYG eller licens. [OFFICIELL]/[MILJÖ]
3. **Hela organisationen**: IT paketerar ett M365 app-paket (`manifest.json` med `agentSkills`) med wiqd eller Agents Toolkit. Paketet laddas upp i M365 admin center (Agents > Tools > Registry) eller sideloadas, beroende på tenantpolicy. [OFFICIELL]/[PREVIEW]
4. **Om skills är avstängda** (Basic, Information Barriers eller tenantpolicy): klistra in en kortad version (högst 8 000 tecken) som instruktioner i en Agent Builder-agent. Det ger metodstöd men inte progressive disclosure eller skript. [OFFICIELL] (8 000-gränsen)

**Exportkrav som följer av detta**:

- en zip per skill med `SKILL.md` i roten
- ASCII-kebab-namn som matchar mappnamnet
- `description` högst 1 024 tecken och SKILL.md under 20 000 tecken
- högst 20 companion-filer (5 MB per fil, 10 MB totalt) för att klara även Cowork
- katalogdjup högst 3
- bara tillåtna filtyper, inga dolda filer och inga skript som kräver nätverk
- UTF-8 utan BOM
- citattecken runt YAML-värden som innehåller kolon

### Licens och kostnad

- Microsoft Learn: personliga skills i Chat kräver "Microsoft Copilot (Premium)", och Cowork kräver en M365 Copilot-licens per användare. Agent Builder kräver bara en M365-prenumeration med Copilot Chat. PAYG (Copilot Credits) behövs för SharePoint-, connector- och inbäddad filkunskap utan licens. [OFFICIELL]
- Licensmodeller: M365 Copilot add-on, Copilot Business, M365 E7 (Frontier Suite) och PAYG. [OFFICIELL]
- Listpriset uppges i sekundärkällor till 30 USD per användare och månad för M365 Copilot; Copilot Business kostar 21 USD. Priser för svensk offentlig sektor via ramavtal är inte verifierade. Att "Premium" skulle ha bytt namn till "(add-on)" i oktober 2026 är också overifierat. [OVERIFIERAT]
- Copilot Studio-agenter med harness drar Copilot Credits. [OFFICIELL]

### GitHub Copilot (separat produkt)

| Funktion | Detalj | Status |
|---|---|---|
| Skills i projekt | `.github/skills`, `.claude/skills` och `.agents/skills` | [OFFICIELL] |
| Personliga skills | `~/.copilot/skills` och `~/.agents/skills` | [OFFICIELL] |
| Ytor | Copilot CLI, cloud agent, code review och agent-läge i VS Code, Visual Studio och JetBrains | [OFFICIELL]/[MILJÖ] |
| Plugins | Rot-`plugin.json` med Agent Plugins 1.0.0 och `extensions.com.github.copilot` (exempel i github/awesome-copilot) | [OFFICIELL] (verkligt repo) |
| Marknadsplats | `.github/plugin/marketplace.json` med Claude-likt schema (`name`, `owner`, `metadata` och `plugins[]`) | [OFFICIELL] (verkligt repo) |
| Installation | `copilot plugin marketplace add <owner>/<repo>` och `copilot plugin install <plugin>@<marketplace>`; `gh skill` för enskilda skills | [OFFICIELL] (README) / [OVERIFIERAT] (`gh skill`-syntax) |

### Microsofts egna referensrepon

- `MicrosoftDocs/Agent-Skills` publicerar samma `skills/` med rot-`plugin.json` (utan `$schema`), `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json` (med `"source": "./"` och `skills: ["./skills"]`), `.codex-plugin/plugin.json` och `.agents/plugins/marketplace.json`. Repot visar alltså en multiplattformslayout i praktiken. [OFFICIELL] (verkligt repo)
- `microsoft/cat-agent-skills` är ett communitygalleri (Astro-sajt) med skills och plugins för Cowork, Copilot Studio och Scout, med inskick under `submissions/`. [OFFICIELL] (repo)

---

## 6. Rekommenderad repo- och exportlayout (slutsats, [OVERIFIERAT] som helhet)

```text
ai-verkstaden/
├── skills/<skill>/SKILL.md                     # kanonisk källa, endast spec-fält
├── .claude-plugin/marketplace.json             # Claude, och Codex legacy; relativa strängkällor
├── .agents/plugins/marketplace.json            # Codex (policy och category)
├── .github/plugin/marketplace.json             # GitHub Copilot CLI
└── dist/                                       # genereras och checkas in, utan symlänkar
    └── plugins/<plugin>/
        ├── plugin.json                         # Agent Plugins 1.0.0 (Codex och Copilot)
        ├── .claude-plugin/plugin.json          # Claude
        ├── .codex-plugin/plugin.json           # valfri; Codex föredrar rot-plugin.json med $schema
        └── skills/<skill>/...                  # kopior
# Gemini: separat repo eller release-arkiv per extension med gemini-extension.json + skills/ i roten
# M365: dist/m365/<skill>.zip (SKILL.md i roten) och valfritt dist/m365/<plugin>-app.zip (manifest.json + ikoner + skills/)
```

Obs: om rot-`plugin.json` och `.claude-plugin/plugin.json` ligger i samma pluginkatalog ignorerar Claude Code rot-filen. Det är en slutsats, eftersom Claude-dokumentationen bara nämner `.claude-plugin/plugin.json` och okända filer inte laddas. Codex väljer rot-filen om den har ett giltigt `$schema`. [OVERIFIERAT]

---

## 7. Källor (åtkomst 2026-12-08)

Agent Skills / Agent Plugins
- https://github.com/agentskills/agentskills (docs/specification.mdx, docs/client-implementation/adding-skills-support.mdx, skills-ref/src/skills_ref/validator.py, parser.py)
- https://agentskills.io/specification
- https://agent-plugins.org och https://github.com/agentplugins/agent-plugins-spec (README.md, spec/1.0.0.md, spec/1.1.0.md, schemas/1.0.0/plugin.schema.json, schemas/1.1.0/plugin.schema.json)

Claude Code
- https://code.claude.com/docs/en/skills
- https://code.claude.com/docs/en/plugins-reference (plugins/manifest-reference)
- https://code.claude.com/docs/en/plugin-marketplaces (plugins/create-marketplace)
- https://code.claude.com/docs/en/plugins/marketplace-reference.md
- https://code.claude.com/docs/en/plugins/host-marketplace.md
- Lokal CLI: `claude plugin --help`, `claude plugin marketplace --help`, `claude plugin validate --help`, `claude plugin install --help`, `claude plugin marketplace add --help`, `claude plugin tag --help` (v2.1.339)

OpenAI Codex
- https://learn.chatgpt.com/docs/build-skills (omdirigerad från https://developers.openai.com/codex/skills)
- https://developers.openai.com/codex/plugins/build
- https://github.com/openai/codex: codex-rs/skills/src/parser.rs, codex-rs/skills/src/interface.rs, codex-rs/ext/skills/src/loader/mod.rs, codex-rs/ext/skills/src/host_roots.rs, codex-rs/core-plugins/src/marketplace.rs, codex-rs/core-plugins/src/manifest.rs, codex-rs/utils/plugins/src/plugin_namespace.rs, codex-rs/core-plugin-common/src/plugin_id.rs
- https://github.com/openai/plugins (.agents/plugins/marketplace.json, plugins/linear/.codex-plugin/plugin.json, plugins/airtable/skills/airtable-cli/agents/openai.yaml)
- https://github.com/openai/skills (README: deprecated; skills/.system/skill-installer/SKILL.md)
- Lokal CLI: `codex --help`, `codex plugin --help`, `codex plugin add --help`, `codex plugin marketplace add --help`, `codex features list` (v0.167.0)

Gemini CLI
- https://github.com/google-gemini/gemini-cli: docs/cli/skills.md, docs/cli/using-agent-skills.md, docs/cli/creating-skills.md, docs/cli/cli-reference.md, docs/extensions/reference.md, docs/extensions/releasing.md, docs/reference/configuration.md, packages/cli/src/commands/skills/install.ts, packages/cli/src/commands/extensions/install.ts, packages/cli/src/utils/skillUtils.ts, packages/core/src/skills/skillLoader.ts, packages/cli/src/config/extension-manager.ts, packages/cli/src/commands/extensions/validate.ts
- https://geminicli.com/extensions/browse/

Microsoft
- https://learn.microsoft.com/en-us/plugins/build-copilot-chat-skills
- https://learn.microsoft.com/en-us/plugins/agent-builder-add-skills
- https://learn.microsoft.com/en-us/plugins/declarative-agent-skills
- https://learn.microsoft.com/en-us/plugins/prerequisites (omdirigerad från /microsoft-365-copilot/extensibility/prerequisites)
- https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/declarative-agent-manifest-1.9
- https://learn.microsoft.com/en-us/microsoft-365/copilot/cowork/cowork-plugin-development
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/skills-overview
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/skills-add-existing
- https://support.microsoft.com/en-us/microsoft-365-copilot/create-edit-skills-copilot
- https://github.com/MicrosoftDocs/Agent-Skills
- https://github.com/microsoft/cat-agent-skills
- Sekundärt (prisuppgifter, overifierade): https://www.microsoft.com/en-us/microsoft-365/blog/2025/12/04/advancing-microsoft-365-new-capabilities-and-pricing-update, https://fourweekmba.com/ai-microsoft-unbundles-copilot-from-365-same-price-dec-1/

GitHub Copilot
- https://docs.github.com/en/copilot/concepts/agents/about-agent-skills
- https://github.com/github/awesome-copilot (README.md, .github/plugin/marketplace.json, plugins/accessibility-kanban/plugin.json)
