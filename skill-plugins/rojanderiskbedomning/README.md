# Skillverket: Röjandekontroll av statistik

Upptäcka och minska risken att tabeller, diagram, kartor och mikrodata röjer uppgifter om enskilda, och dokumentera kontrollen som underlag för sekretess- och dataskyddsbeslut.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `rojanderiskbedomning` – Stöd för röjandekontroll av statistik (statistical disclosure control) innan tabeller, diagram, kartor eller mikrodata lämnas ut eller publiceras – små celler o…

## Installation

Claude Code:

```
/plugin install rojanderiskbedomning --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add rojanderiskbedomning@skillverket
```

Antigravity CLI:

```
agy plugin install https://github.com/baraninja/skillverket/tree/main/skill-plugins/rojanderiskbedomning
```

Gemini CLI (företagslicens eller betald API-nyckel):

```
gemini skills install https://github.com/baraninja/skillverket.git --path skill-plugins/rojanderiskbedomning/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
