# Skillverket: HR-specialistens verktygslåda

Kompetensförsörjning, personalstatistik, arbetsmiljö, rekrytering och förändring.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `kompetensforsorjningsanalys` – Tar fram kompetensförsörjningsanalyser och kompetensförsörjningsplaner för kommuner, regioner och myndigheter – nuläge (åldersstruktur, pensionsavgångar, person…
- `sjukfranvaroanalys` – Analyserar sjukfrånvaro på gruppnivå för kommuner, regioner och statliga myndigheter – nyckeltal (sjukfrånvaro i procent av ordinarie arbetstid, korttid, långti…
- `arbetsmiljoanalys` – Stöder arbetsmiljöanalys och riskbedömning i det systematiska arbetsmiljöarbetet (SAM, AFS 2023:1) och den organisatoriska och sociala arbetsmiljön (OSA, AFS 20…
- `rekryteringsprofil` – Ger metodstöd för kompetensbaserad rekrytering i offentlig sektor – behovs- och kravanalys, kravprofil med skilda krav och meriter, annonsunderlag, strukturerad…
- `forandringsledning` – Planerar och stödjer förändringar i offentlig verksamhet – förändringsbehov, nulägesanalys, målbild, förändringsberedskap, intressenter, förankring och delaktig…
- `statistisk-analys` – Planerar, genomför och tolkar statistiska analyser för offentlig sektor – metodval utifrån fråga och datatyp, beskrivande statistik, spridning, gruppjämförelser…

## Installation

Claude Code:

```
/plugin install hr-verktygslada --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add hr-verktygslada@skillverket
```

Antigravity CLI:

```
agy plugin install https://github.com/baraninja/skillverket/tree/main/plugins/hr-verktygslada
```

Gemini CLI (företagslicens eller betald API-nyckel):

```
gemini skills install https://github.com/baraninja/skillverket.git --path plugins/hr-verktygslada/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
