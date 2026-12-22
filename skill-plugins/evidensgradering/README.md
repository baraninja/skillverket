# Skillverket: Evidensgradering

Bedöm och redovisa den samlade evidensens tillförlitlighet med GRADE, GRADE-CERQual och alternativ som Oxford CEBM, Maryland SMS och What Works-standarder, och för in den korrekt i beslutsunderlag.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `evidensgradering` – Bedömer och redovisar hur tillförlitlig den samlade evidensen är – GRADE med de fem nedgraderingsdomänerna, uppgradering och Summary of Findings-tabell, GRADE-C…

## Installation

Claude Code:

```
/plugin install evidensgradering --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add evidensgradering@skillverket
```

Antigravity CLI:

```
agy plugin install https://github.com/baraninja/skillverket/tree/main/skill-plugins/evidensgradering
```

Gemini CLI (företagslicens eller betald API-nyckel):

```
gemini skills install https://github.com/baraninja/skillverket.git --path skill-plugins/evidensgradering/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
