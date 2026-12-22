# Skillverket: Webbpresentationer och scrollytelling

Presentationer och datadrivna berättelser som en fristående HTML-fil – helskärmsbildspel med tangentbords- och pekstyrning, översikt, talarvy, stegvis visning, räknande nyckeltal, SVG-diagram och PDF-utskrift, eller scrollytelling där ett klistrat diagram byter tillstånd när läsaren rullar. Inga externa beroenden; följer reducerad rörelse och WCAG 2.2.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `webbpresentation` – Bygger presentationer och datadrivna berättelser som en enda fristående HTML-fil – helskärmsbildspel med tangentbords- och pekstyrning, förloppsindikator, stegv…

## Installation

Claude Code:

```
/plugin install webbpresentation --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add webbpresentation@skillverket
```

Antigravity CLI:

```
agy plugin install https://github.com/baraninja/skillverket/tree/main/skill-plugins/webbpresentation
```

Gemini CLI (företagslicens eller betald API-nyckel):

```
gemini skills install https://github.com/baraninja/skillverket.git --path skill-plugins/webbpresentation/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
