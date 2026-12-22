# Skillverket: Förvaltning av Skillverket (intern)

Interna skills för att utveckla, granska, testa och publicera Skillverket. Visas inte i den publika katalogen som verksamhetsskills.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `skillverket-license-reviewer` – Gör licens- och distributionsgranskning av externt material för Skillverket – identifierar licens med SPDX-id på repo-, skill- och filnivå, bedömer om avsedd an…
- `skillverket-marketplace-publisher` – Förbereder releaser av Skillverket – kontrollerar att validering, säkerhetsskanning, verktygstester, bygge och reproducerbarhet passerar, föreslår versionshöjni…
- `skillverket-method-reviewer` – Gör en AI-metodgranskning av en skill i Skillverket – syfte och avgränsning, metodologisk korrekthet, källgrundning, svensk förvaltningskontext, ansvar och risk…
- `skillverket-platform-exporter` – Bygger och kontrollerar Skillverkets plattformspaket – python -m tooling.skillverket build för plugins, marketplace-manifest för Claude Code och Codex, Gemini C…
- `skillverket-public-sector-adapter` – Anpassar en metod eller skill till svensk offentlig sektor – skillnaderna mellan kommun, region och statlig myndighet, kommunal självstyrelse, lagstöd (KL, FL,…
- `skillverket-security-reviewer` – Säkerhetsgranskar skills och externa skillpaket för Skillverket – promptinjektion och dolda instruktioner, osynliga tecken, manipulerande formuleringar, scripts…
- `skillverket-skill-creator` – Skapar en ny skill för Skillverket enligt projektets skillstandard – från metodresearch och källregister till SKILL.md, referensfiler, mallar, exempel, testfall…
- `skillverket-skill-evaluator` – Utvärderar skills i Skillverket funktionellt och jämförande – designar och förbättrar testfall i tests/cases.yaml, kör alltid en torrkörning för budget först, d…
- `skillverket-skill-importer` – Tar in en extern skill i Skillverket på ett spårbart sätt – inventerar filerna, låser commit-SHA, kör licensgrind och säkerhetsgranskning, bedömer metoden, anpa…
- `skillverket-source-maintainer` – Förvaltar Skillverkets källregister i sources/ – kör bevakningen (python -m tooling.skillverket.watch) för förfallna next_check, döda länkar och upstream-ändrin…
- `skillverket-upstream-scout` – Bevakar och söker efter nya externa skills och projekt som är relevanta för Skillverket – GitHub-sökning med gh, topics, awesome-listor, myndighets- och civic-r…

## Installation

Claude Code:

```
/plugin install skillverket-forvaltning --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add skillverket-forvaltning@skillverket
```

Antigravity CLI:

```
agy plugin install https://github.com/baraninja/skillverket/tree/main/plugins/skillverket-forvaltning
```

Gemini CLI (företagslicens eller betald API-nyckel):

```
gemini skills install https://github.com/baraninja/skillverket.git --path plugins/skillverket-forvaltning/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
