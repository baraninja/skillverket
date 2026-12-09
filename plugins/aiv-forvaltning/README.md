# Skillverket: Förvaltning av Skillverket (intern)

Interna skills för att utveckla, granska, testa och publicera Skillverket. Visas inte i den publika katalogen som verksamhetsskills.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `aiv-license-reviewer` – Gör licens- och distributionsgranskning av externt material för Skillverket – identifierar licens med SPDX-id på repo-, skill- och filnivå, bedömer om avsedd an…
- `aiv-marketplace-publisher` – Förbereder releaser av Skillverket – kontrollerar att validering, säkerhetsskanning, verktygstester, bygge och reproducerbarhet passerar, föreslår versionshöjni…
- `aiv-method-reviewer` – Gör en AI-metodgranskning av en skill i Skillverket – syfte och avgränsning, metodologisk korrekthet, källgrundning, svensk förvaltningskontext, ansvar och risk…
- `aiv-platform-exporter` – Bygger och kontrollerar Skillverkets plattformspaket – python -m tooling.aiv build för plugins, marketplace-manifest för Claude Code och Codex, Gemini CLI-exten…
- `aiv-public-sector-adapter` – Anpassar en metod eller skill till svensk offentlig sektor – skillnaderna mellan kommun, region och statlig myndighet, kommunal självstyrelse, lagstöd (KL, FL,…
- `aiv-security-reviewer` – Säkerhetsgranskar skills och externa skillpaket för Skillverket – promptinjektion och dolda instruktioner, osynliga tecken, manipulerande formuleringar, scripts…
- `aiv-skill-creator` – Skapar en ny skill för Skillverket enligt projektets skillstandard – från metodresearch och källregister till SKILL.md, referensfiler, mallar, exempel, testfall…
- `aiv-skill-evaluator` – Utvärderar skills i Skillverket funktionellt och jämförande – designar och förbättrar testfall i tests/cases.yaml, kör alltid en torrkörning för budget först, d…
- `aiv-skill-importer` – Tar in en extern skill i Skillverket på ett spårbart sätt – inventerar filerna, låser commit-SHA, kör licensgrind och säkerhetsgranskning, bedömer metoden, anpa…
- `aiv-source-maintainer` – Förvaltar Skillverkets källregister i sources/ – kör bevakningen (python -m tooling.aiv.watch) för förfallna next_check, döda länkar och upstream-ändringar, kon…
- `aiv-upstream-scout` – Bevakar och söker efter nya externa skills och projekt som är relevanta för Skillverket – GitHub-sökning med gh, topics, awesome-listor, myndighets- och civic-r…

## Installation

Claude Code:

```
/plugin install aiv-forvaltning --marketplace baraninja/ai-verkstaden
```

Codex:

```
codex plugin marketplace add baraninja/ai-verkstaden
codex plugin add aiv-forvaltning@skillverket
```

Gemini CLI:

```
gemini skills install https://github.com/baraninja/ai-verkstaden.git --path plugins/aiv-forvaltning/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
