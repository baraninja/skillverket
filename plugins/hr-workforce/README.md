# Skillverket: HR och kompetensförsörjning

Kompetensförsörjning, personalanalys, rekrytering, arbetsmiljö, bemanning och organisationsutveckling.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `arbetsmiljoanalys` – Stöder arbetsmiljöanalys och riskbedömning i det systematiska arbetsmiljöarbetet (SAM, AFS 2023:1) och den organisatoriska och sociala arbetsmiljön (OSA, AFS 20…
- `kompetensforsorjningsanalys` – Tar fram kompetensförsörjningsanalyser och kompetensförsörjningsplaner för kommuner, regioner och myndigheter – nuläge (åldersstruktur, pensionsavgångar, person…
- `rekryteringsprofil` – Ger metodstöd för kompetensbaserad rekrytering i offentlig sektor – behovs- och kravanalys, kravprofil med skilda krav och meriter, annonsunderlag, strukturerad…
- `sjukfranvaroanalys` – Analyserar sjukfrånvaro på gruppnivå för kommuner, regioner och statliga myndigheter – nyckeltal (sjukfrånvaro i procent av ordinarie arbetstid, korttid, långti…

## Installation

Claude Code:

```
/plugin install hr-workforce --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add hr-workforce@skillverket
```

Antigravity CLI:

```
agy plugin install https://github.com/baraninja/skillverket/tree/main/plugins/hr-workforce
```

Gemini CLI (företagslicens eller betald API-nyckel):

```
gemini skills install https://github.com/baraninja/skillverket.git --path plugins/hr-workforce/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
