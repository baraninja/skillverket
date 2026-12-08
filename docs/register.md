# Maskinläsbart register

Bygget genererar statiska JSON-filer i `dist/<kanal>/registry/`. De publiceras med webbplatsen under `/registry/` och som release-artefakter.

| Fil | Innehåll |
|---|---|
| `catalog.json` | Fullständig katalog (`schema: ai-verkstaden/catalog/v1`): alla fält per skill, inklusive paket och kontrollsummor |
| `index.json` | Lättviktigt index över publika skills |
| `categories/<id>.json` | Skills per kategori |
| `platforms/<id>.json` | Skills och status per plattform |
| `compatibility.json` | Kompatibilitetsmatris |
| `collections.json` | Verktygslådor (inklusive planerade men saknade skills) |
| `sources.json` | Källregister med `used_by` |
| `licenses.json` | Licenser för eget innehåll och upstream |
| `versions.json` | Version och SHA-256 per skill |
| `roadmap.json` | Roadmap med implementeringsstatus |
| `taxonomy.json` | Kategorier, målgrupper, nivåer, statusar |
| `export-report.json` | Plugins och kontroll av M365-gränser |

## Fält i `catalog.json` (per skill)

`id` (stabilt), `version`, `name{sv,en}`, `summary{sv,en}`, `description`, `category`, `tags`, `audiences`, `sectors`, `domains`, `example_prompts`, `inputs`, `outputs`, `languages`, `capability{base,enhanced,optional_tools,required_tools}`, `standalone`, `external_dependencies`, `risk{class,notes}`, `status`, `platforms{…}`, `sources`, `upstream`, `related`, `depends_on`, `license`, `internal`, `review`, `tests{functional_cases,latest_result}`, `changelog`, `updated`, `path`, `package{zip,sha256,tree_sha256,files}`.

Scheman finns i `schemas/`. En framtida publik läs-API behövs inte så länge statiska filer räcker.
