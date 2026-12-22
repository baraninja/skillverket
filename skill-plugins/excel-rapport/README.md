# Skillverket: Avancerade Excel-rapporter och Excel-dashboards

Bygger spårbara Excel-rapporter och dashboards för uppföljning – data som Excel-tabell, rapportblad med formler, förändringar, summor, villkorsstyrd formatering, namngivna områden, dashboard med listval och diagram samt blad med källa och kvalitetsnoter – och granskar befintliga arbetsböcker. Saknade värden visas som saknade; pivottabeller, utsnitt och kartdiagram vägleds med steg och Copilot-uppmaningar.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `excel-rapport` – Bygger avancerade Excel-rapporter och Excel-dashboards för uppföljning i offentlig sektor – data som Excel-tabell, rapportblad med formler (inte inskrivna tal),…

## Installation

Claude Code:

```
/plugin install excel-rapport --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add excel-rapport@skillverket
```

Antigravity CLI:

```
agy plugin install https://github.com/baraninja/skillverket/tree/main/skill-plugins/excel-rapport
```

Gemini CLI (företagslicens eller betald API-nyckel):

```
gemini skills install https://github.com/baraninja/skillverket.git --path skill-plugins/excel-rapport/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
