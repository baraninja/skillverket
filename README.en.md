# Skillverket

**Skillverket is an open, vendor-independent collection of AI skills for the public sector.** It provides practical examples, reusable reference implementations and methodological guidance that can be used, adapted and extended across AI platforms.

Website: [skillverket.se](https://skillverket.se) · [Svenska](README.md)

A *skill* is a folder of instructions, method guidance, templates and examples that an AI assistant loads when a task calls for it. Skillverket's skills cover investigation and policy analysis, statistics and data quality, governance and performance management, administrative law support, plain-language communication, HR, procurement, digitalisation and AI, and visual work such as presentations, maps, infographics and report design. They follow the open [Agent Skills](https://agentskills.io) specification and are written once, then packaged for several platforms.

## Who it is for

Skillverket is built for Swedish municipalities, regions and government agencies, and the skills themselves are written in Swedish. They rely on Swedish law, Swedish methodological sources and Swedish public administration practice. Its structure, quality system, build tooling and many of its methods are nonetheless useful elsewhere:

- **Generally reusable:** method skills such as data quality review, thematic analysis, research synthesis, presentation design, chart and map design.
- **Public-sector specific:** decision memos, risk and impact assessments, service evaluation, procurement preparation.
- **Sweden specific:** skills that apply Swedish legislation (e.g. the Public Access to Information and Secrecy Act, the Local Government Act, the Administrative Procedure Act) or Swedish statistics sources.

**The Method Library** is the exception: its skills are written in English and answer in the user's language. It covers established methods, theories and thinking tools in nine areas – perspectives and critical thinking, decision making, creativity, strategic foresight, problem diagnosis, learning, negotiation and collaboration, organisational thinking and scientific methods – each with theory, use, examples, evidence base, limitations and sources in English and Swedish: [skillverket.se/en/method-library](https://skillverket.se/en/method-library/). One toolbox per area can be installed as a plugin.

International users are welcome to reuse and adapt skills. Localised versions for other countries can be contributed as separate skills when there is a concrete need; existing skills are not being translated wholesale.

## Before you use a skill

- **Skills are examples and working aids, not guarantees of correct results.** Test, review and adapt them to your context.
- **Maturity varies.** Almost all skills are currently at the *Tested* level: their test cases have been run against an AI model with at least 80 % passing. The others are at the *Example* level. No skill has yet been reviewed by a human expert. The level is shown on every skill.
- **Platform support varies.** What is packaged and what has actually been tested is stated per skill and platform.
- **Judge AI output against the nature and risk of the task.** Skills do not replace professional judgement, legal review or organisational responsibility. Skills in law, secrecy, data protection, HR and decision support carry specific limitations and require human review before real use.
- **Independent initiative.** Despite the name ("-verket" is a common suffix for Swedish agencies), Skillverket is not a government agency, and it is not a product of, or endorsed by, SKR (the Swedish Association of Local Authorities and Regions), any government agency or any AI vendor.

## Quick start

**Claude Code**

```text
/plugin marketplace add baraninja/skillverket
/plugin install utredarens-verktygslada@skillverket
```

**OpenAI Codex**

```bash
codex plugin marketplace add baraninja/skillverket
codex plugin add utredarens-verktygslada@skillverket
```

**Antigravity CLI**

```bash
agy plugin install https://github.com/baraninja/skillverket/tree/main/plugins/utredarens-verktygslada
```

**Gemini CLI** (enterprise licence or paid API key)

```bash
gemini skills install https://github.com/baraninja/skillverket.git --path plugins/utredarens-verktygslada/skills
```

**Microsoft 365 Copilot:** download a skill's zip from the release or the website, then choose *Agents → More agents → Add → Upload skill* in Copilot Chat. Organisation-wide app packages are described in [docs/m365-organisationsdistribution.md](docs/m365-organisationsdistribution.md) (Swedish).

`utredarens-verktygslada` is the investigator's toolbox. Other toolboxes target analysts, managers, HR, communicators, digitalisation strategists, finance and procurement, records managers, service developers and visual communication. Every skill can also be installed on its own, by its id: `/plugin install enkatanalys@skillverket` or `codex plugin add enkatanalys@skillverket`. Full instructions: [docs/installation.md](docs/installation.md) (Swedish).

| Platform | Distribution | Skillverket packages |
|---|---|---|
| Claude Code | Plugin marketplace (`.claude-plugin/marketplace.json`) | Structurally verified (`claude plugin validate`) |
| OpenAI Codex | Plugin marketplace (`.agents/plugins/marketplace.json`) | Structurally verified against documented format |
| Antigravity CLI | Plugin straight from GitHub (`agy plugin install`) | Structurally verified (`agy plugin validate`) |
| Gemini CLI (enterprise licence or paid API key) | Extensions (`gemini-extension.json`) and `gemini skills install` | Partly verified (format per documentation) |
| Microsoft 365 Copilot | One zip per skill, Agent Builder bundles, app packages | Structurally verified against Microsoft schemas and limits |

## Maturity levels

| Level | Meaning |
|---|---|
| Experimental | Under development, experimental channel only |
| Example | Passes all automated checks (format, metadata, sources, licence, security scan) and has at least ten test cases. Not human-reviewed. |
| Tested | Test cases run against an AI model with at least 80 % passing |
| Reviewed | Method reviewed by a named person with relevant expertise |
| Recommended | Approved for pilot or production after documented trial |

Levels group the formal statuses in `registry/taxonomy.yaml`. The validator rejects any status without evidence; no skill can be marked human-reviewed without a stored review record. Each skill also has a risk class (low, medium, high) that determines required safeguards. See [docs/kvalitetssystem.md](docs/kvalitetssystem.md) (Swedish) and test reports in [docs/testresultat/](docs/testresultat/).

## How a skill is built

```text
skills/<category>/<skill-id>/
  SKILL.md          instructions (Agent Skills frontmatter only: name, description)
  metadata.yaml     catalogue contract: version, status, risk, platforms, sources, licence, changelog
  references/       method guidance loaded on demand
  templates/        reusable templates
  examples/         worked examples
  scripts/          optional deterministic helpers (Python, no network calls)
  tests/cases.yaml  at least ten functional test cases, including prompt injection and out-of-scope requests
```

At build time, shared principles (`shared/policies/`), a generated source list and a licence file are added to every package, so nothing is maintained in four places.

## Architecture in brief

- **Single source of truth** in `skills/` (and `methods/` for the Method Library's method descriptions, see ADR-0009); everything in `plugins/`, `skill-plugins/`, `.claude-plugin/`, `.agents/` and `dist/` is generated.
- **Registries** as static JSON (catalogue, per platform, per category, collections, compatibility, sources, licences, roadmap). No server needed.
- **Quality gates**: structural validation, security scan, evidence-backed statuses, reproducible builds verified in CI.
- **Evaluation**: comparative tests (baseline vs skill) with deterministic checks and a blinded LLM judge.
- **Website**: plain static HTML generated from the registry, served from Cloudflare Workers Static Assets.

See [docs/arkitektur.md](docs/arkitektur.md) and the ADRs in `docs/adr/` (Swedish).

## Development

```bash
uv venv .venv && uv pip install --python .venv/bin/python -r requirements.txt
.venv/bin/python -m tooling.skillverket validate             # structural checks
.venv/bin/python -m tooling.skillverket build                # registries, packages, plugins, docs, website
.venv/bin/python -m tooling.skillverket check-reproducible   # build twice, compare SHA-256 sums
.venv/bin/python -m pytest tests                             # tooling tests
.venv/bin/python -m tooling.skillverket publish-check        # pre-release check (secrets, licences, metadata, site)
```

## Contributing

Contributions are welcome from developers and non-developers alike: propose a skill, report a problem, share domain expertise, suggest sources, report platform tests or review content in your field. See [CONTRIBUTING.md](CONTRIBUTING.md) (Swedish; issues and pull requests in English are fine). Contributions are accepted under the Developer Certificate of Origin (`git commit -s`). Report security issues privately as described in [SECURITY.md](SECURITY.md).

## Licence

- **Code:** Apache-2.0 ([LICENSES/Apache-2.0.txt](LICENSES/Apache-2.0.txt)).
- **Content** (skills, references, templates, documentation): CC BY 4.0 ([LICENSES/CC-BY-4.0.txt](LICENSES/CC-BY-4.0.txt)).
- **Third-party material** is listed with its licence in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md); data follows each source's terms ([NOTICE](NOTICE)).
- **The name Skillverket** is not licensed ([docs/varumarkespolicy.md](docs/varumarkespolicy.md)).

Commercial use is permitted under these licences.
