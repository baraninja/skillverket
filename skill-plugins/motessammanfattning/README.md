# Skillverket: Mötessammanfattning och beslutslogg

Gör anteckningar och transkript till trogna mötessammanfattningar med beslut, åtgärder, öppna frågor och beslutslogg – och skiljer minnesanteckningar från formella protokoll.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `motessammanfattning` – Gör mötesanteckningar, transkript och stödord till en mötessammanfattning med beslut, åtgärdspunkter (vem gör vad till när), öppna frågor och en beslutslogg som…

## Installation

Claude Code:

```
/plugin install motessammanfattning --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add motessammanfattning@skillverket
```

Antigravity CLI:

```
agy plugin install https://github.com/baraninja/skillverket/tree/main/skill-plugins/motessammanfattning
```

Gemini CLI (företagslicens eller betald API-nyckel):

```
gemini skills install https://github.com/baraninja/skillverket.git --path skill-plugins/motessammanfattning/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
