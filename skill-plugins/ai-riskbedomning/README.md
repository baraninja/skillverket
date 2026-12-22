# Skillverket: AI-riskbedömning

Preliminär klassning av en AI-användning enligt AI-förordningen och riskbedömning med skadekedjor, riskregister och klassnings-PM som underlag för juridisk prövning.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `ai-riskbedomning` – Gör en preliminär AI-riskbedömning av en konkret AI-användning i offentlig sektor – klassning enligt AI-förordningen (förbjudna AI-praktiker, högrisk enligt bil…

## Installation

Claude Code:

```
/plugin install ai-riskbedomning --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add ai-riskbedomning@skillverket
```

Antigravity CLI:

```
agy plugin install https://github.com/baraninja/skillverket/tree/main/skill-plugins/ai-riskbedomning
```

Gemini CLI (företagslicens eller betald API-nyckel):

```
gemini skills install https://github.com/baraninja/skillverket.git --path skill-plugins/ai-riskbedomning/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
