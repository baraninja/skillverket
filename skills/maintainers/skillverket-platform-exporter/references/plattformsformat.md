# Plattformsformat som byggsystemet genererar

Källa: `tooling/skillverket/platforms.py` och `docs/research/plattformar.md` (verifierad 2026-12-08). Kontrollera där vid tveksamhet – formaten ändras.

## Gemensamt (normaliserat paket, `build/<kanal>/skills/<id>/`)
SKILL.md + resurser (utan `tests/`, `metadata.yaml`, `README.md`) + injicerade `references/skillverket-principer.md`, `references/kallor.md`, `LICENSE.txt`. Frontmatter: endast Agent Skills-fälten; `name` = mappnamn, a–z/0–9/bindestreck, max 64; `description` max 1 024 tecken, inga vinkelparenteser.

## Plugins (`plugins/<namn>/`, incheckade)
En per kategori (interna: `skillverket-forvaltning`) och en per verktygslåda i `registry/collections.yaml`.
| Fil | Plattform |
|---|---|
| `.claude-plugin/plugin.json` | Claude Code |
| `plugin.json` (Agent Plugins 1.0.0, stängt schema) | Codex m.fl. |
| `.codex-plugin/plugin.json` | Codex (reserv) |
| `gemini-extension.json` | Gemini CLI-extension |
| `skills/<id>/` | Alla |
| `README.md` | Människor |

## Marketplace-manifest (repo-roten, stabil kanal)
- `.claude-plugin/marketplace.json` – Claude Code; relativa källor till `./plugins/<namn>`.
- `.agents/plugins/marketplace.json` – Codex; `policy` och `category`.

## Release-paket (`dist/stable/`)
- `skills/<id>-<version>.zip` (med mapp), `packages/gemini/<plugin>-<version>.zip`, `packages/collections/<namn>.zip`.
- `packages/m365/<id>-<version>.zip` med SKILL.md i roten.
- `registry/*.json` inkl. `export-report.json`, samt `SHA256SUMS`.

## Microsoft 365 Copilot – kontroller i `m365_check`
SKILL.md ≤ 20 000 tecken; ≤ 20 kompletterande filer; ≤ 10 MB totalt; katalogdjup ≤ 3; endast tillåtna filtyper (t.ex. .md, .txt, .json, .yaml, .csv, .py – inte .svg); ingen UTF-8 BOM. Agent Builder: högst 8 skills per agent.

## Installation (för protokoll)
- Claude Code: `/plugin marketplace add <repo>`, `/plugin install <plugin>@skillverket`.
- Codex: `codex plugin marketplace add <repo>`, `codex plugin add <plugin>@skillverket`.
- Gemini CLI: `gemini skills install https://github.com/<repo>.git --path plugins/<plugin>/skills`.
- M365: ladda upp zip i Copilot Chat (kräver licens).
