# Skillverket: Sjukfrånvaroanalys

Mäta, redovisa och analysera sjukfrånvaro på gruppnivå enligt lagkraven för årsredovisning, med jämförelser, orsaksanalys kopplad till arbetsmiljön och åtgärder – utan individdata.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `sjukfranvaroanalys` – Analyserar sjukfrånvaro på gruppnivå för kommuner, regioner och statliga myndigheter – nyckeltal (sjukfrånvaro i procent av ordinarie arbetstid, korttid, långti…

## Installation

Claude Code:

```
/plugin install sjukfranvaroanalys --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add sjukfranvaroanalys@skillverket
```

Antigravity CLI:

```
agy plugin install https://github.com/baraninja/skillverket/tree/main/skill-plugins/sjukfranvaroanalys
```

Gemini CLI (företagslicens eller betald API-nyckel):

```
gemini skills install https://github.com/baraninja/skillverket.git --path skill-plugins/sjukfranvaroanalys/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
