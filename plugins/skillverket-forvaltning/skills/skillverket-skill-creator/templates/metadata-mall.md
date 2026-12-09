# Mall för metadata.yaml

Kopiera blocket till `metadata.yaml` i den nya skillmappen och fyll i.

```yaml
# Mall för metadata.yaml. Ersätt alla <...>. Schema: schemas/skill-metadata.schema.json
id: <skill-id>
version: 0.1.0
name:
  sv: <Visningsnamn>
  en: <Display name>
summary:
  sv: <En mening om vad skillen gör.>
  en: <One sentence.>
category: <kategori-id ur registry/taxonomy.yaml>
tags: [<sökord>]
audiences: [<målgrupp ur taxonomin>]
sectors: [kommun, region, stat]
example_prompts:
  - <Typisk fråga med verksamhetens ord>
inputs:
  - <Vad användaren behöver ge>
outputs:
  - <Vad skillen levererar>
capability:
  base: 1
  enhanced: 3
  optional_tools: [web_search]
risk:
  class: <lag|medel|hog>
  notes: <Varför denna riskklass och hur risken hanteras.>
status: under-utveckling        # strukturellt-verifierad först när validate passerar
platforms:
  claude-code: paketerad
  codex: paketerad
  gemini-cli: paketerad
  m365-copilot: paketerad
sources: [<id i sources/>]
upstream: []                    # {repo, path, commit, relation, license} om extern skill använts
related: [<skill-id eller roadmap-id>]
license: CC-BY-4.0
languages: [sv]
review:
  ai_method_review: null        # sätts bara av skillverket-method-reviewer
  human_review: null            # sätts aldrig av AI
changelog:
  - {version: 0.1.0, date: <ÅÅÅÅ-MM-DD>, change: Första version.}
```
