# Skillverket: Interaktivt utbildningsmaterial

Fristående, tillgängliga utbildningsmoduler i en HTML-fil med lärandemål, kunskapsfrågor med återkoppling, förgrenade scenarier, ordlista, källor, framstegsvisning och utskriftsläge med facit – utan nätverkstrafik och utan spårning.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `interaktivt-utbildningsmaterial` – Bygger fristående, tillgängliga utbildningsmoduler som en enda HTML-fil – avsnitt med lärandemål, kunskapsfrågor med återkoppling per svar, förgrenade scenarier…

## Installation

Claude Code:

```
/plugin install interaktivt-utbildningsmaterial --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add interaktivt-utbildningsmaterial@skillverket
```

Antigravity CLI:

```
agy plugin install https://github.com/baraninja/skillverket/tree/main/skill-plugins/interaktivt-utbildningsmaterial
```

Gemini CLI (företagslicens eller betald API-nyckel):

```
gemini skills install https://github.com/baraninja/skillverket.git --path skill-plugins/interaktivt-utbildningsmaterial/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
