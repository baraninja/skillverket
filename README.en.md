# Skillverket

**Skillverket – an open, quality-assured and vendor-independent marketplace for AI skills in the public sector.**

Skillverket collects method skills for investigation, analysis, statistics, governance, communication and service development in Swedish municipalities, regions and government agencies. Skills follow the open [Agent Skills](https://agentskills.io) specification and are written once, then exported by a build system to:

- **Claude Code**: plugin marketplace (`.claude-plugin/marketplace.json`) with one plugin per category and per role-based toolbox.
- **OpenAI Codex**: plugin marketplace (`.agents/plugins/marketplace.json`); plugins carry an Agent Plugins 1.0.0 `plugin.json`.
- **Gemini CLI**: every plugin folder is also a Gemini extension (`gemini-extension.json`). Skills are installable with `gemini skills install <repo> --path plugins/<plugin>/skills`.
- **Microsoft 365 Copilot**: one zip per skill with `SKILL.md` at the root, for Copilot Chat skill upload and Agent Builder.

> **Preview.** Skillverket is an independent project. Despite the name, it is not a Swedish government agency, and it is not endorsed by any government agency, by SKR or by any AI vendor. No skill has yet been reviewed by a human domain expert.

User-facing content (skills, examples, user guides) is in Swedish. Technical documentation is partly in English, and the architecture is prepared for more languages: `name` and `summary` in metadata are bilingual, and the `languages` field supports localised variants.

## Quick start (developers)

```bash
uv venv .venv && uv pip install --python .venv/bin/python -r requirements.txt
.venv/bin/python -m tooling.skillverket validate             # structural checks (Agent Skills spec + metadata contract)
.venv/bin/python -m tooling.skillverket build                # registries, packages, plugins, docs, static website
.venv/bin/python -m tooling.skillverket check-reproducible   # build twice, compare SHA-256 sums
.venv/bin/python -m pytest tests                     # tooling tests
.venv/bin/python -m tooling.skillverket eval --skills forskningsoversikt --conditions baseline skill --provider dry-run
```

## Architecture in brief

- **Single source of truth**: `skills/<category>/<id>/` holds `SKILL.md` (with only spec-compliant frontmatter), `metadata.yaml` (catalogue contract), `references/`, `templates/`, `examples/` and `tests/cases.yaml`.
- **Shared content injected at build time**: common principles (`shared/policies/`), a generated source list (`references/kallor.md`) and a licence file are added to every exported package. Nothing is maintained in four places.
- **Registries**: generated as static JSON (`dist/<channel>/registry/`): catalogue, per-platform, per-category, collections, compatibility matrix, sources, licences, versions and roadmap. No server needed.
- **Quality gates**: the validator enforces evidence for every claimed status, for example that functional test results exist and that human review is documented.
- **Reproducible builds**: deterministic zips (fixed timestamps, sorted entries), verified in CI.
- **Evaluation**: `tooling/skillverket/evaluate.py` runs comparative tests (baseline, generic instruction, upstream skill, Skillverket skill, skill plus references) with deterministic checks and a blinded LLM judge.

See [docs/arkitektur.md](docs/arkitektur.md) (Swedish) and the architecture decision records in `docs/adr/`.

## License

Apache-2.0 for code and CC BY 4.0 for content (skills, references, templates, documentation). Data follows each source's terms (see [NOTICE](NOTICE)). The name Skillverket is not licensed (see [docs/varumarkespolicy.md](docs/varumarkespolicy.md)). Contributions are accepted under the Developer Certificate of Origin. See [LICENSE](LICENSE).
