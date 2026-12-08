# AI-verkstaden: Förvaltning av AI-verkstaden (intern)

Interna skills för att utveckla, granska, testa och publicera AI-verkstaden. Visas inte i den publika katalogen som verksamhetsskills.

Genererad av AI-verkstadens byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `aiv-license-reviewer` – Gör licens- och distributionsgranskning av externt material för AI-verkstaden – identifierar licens med SPDX-id på repo-, skill- och filnivå, bedömer om avsedd…
- `aiv-marketplace-publisher` – Förbereder releaser av AI-verkstaden – kontrollerar att validering, säkerhetsskanning, verktygstester, bygge och reproducerbarhet passerar, föreslår versionshöj…
- `aiv-method-reviewer` – Gör en AI-metodgranskning av en skill i AI-verkstaden – syfte och avgränsning, metodologisk korrekthet, källgrundning, svensk förvaltningskontext, ansvar och ri…
- `aiv-platform-exporter` – Bygger och kontrollerar AI-verkstadens plattformspaket – python -m tooling.aiv build för plugins, marketplace-manifest för Claude Code och Codex, Gemini CLI-ext…
- `aiv-public-sector-adapter` – Anpassar en metod eller skill till svensk offentlig sektor – skillnaderna mellan kommun, region och statlig myndighet, kommunal självstyrelse, lagstöd (KL, FL,…
- `aiv-security-reviewer` – Säkerhetsgranskar skills och externa skillpaket för AI-verkstaden – promptinjektion och dolda instruktioner, osynliga tecken, manipulerande formuleringar, scrip…
- `aiv-skill-creator` – Skapar en ny skill för AI-verkstaden enligt projektets skillstandard – från metodresearch och källregister till SKILL.md, referensfiler, mallar, exempel, testfa…
- `aiv-skill-evaluator` – Utvärderar skills i AI-verkstaden funktionellt och jämförande – designar och förbättrar testfall i tests/cases.yaml, kör alltid en torrkörning för budget först,…
- `aiv-skill-importer` – Tar in en extern skill i AI-verkstaden på ett spårbart sätt – inventerar filerna, låser commit-SHA, kör licensgrind och säkerhetsgranskning, bedömer metoden, an…
- `aiv-source-maintainer` – Förvaltar AI-verkstadens källregister i sources/ – kör bevakningen (python -m tooling.aiv.watch) för förfallna next_check, döda länkar och upstream-ändringar, k…
- `aiv-upstream-scout` – Bevakar och söker efter nya externa skills och projekt som är relevanta för AI-verkstaden – GitHub-sökning med gh, topics, awesome-listor, myndighets- och civic…

## Installation

Claude Code:

```
/plugin install aiv-forvaltning --marketplace baraninja/ai-verkstaden
```

Codex:

```
codex plugin marketplace add baraninja/ai-verkstaden
codex plugin add aiv-forvaltning@ai-verkstaden
```

Gemini CLI:

```
gemini skills install https://github.com/baraninja/ai-verkstaden.git --path plugins/aiv-forvaltning/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
