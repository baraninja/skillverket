# Skillverket: Concept Mapping

Builds, coaches and reviews concept maps in which every labelled link is a testable proposition – as text or Mermaid.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `concept-mapping` – Builds, coaches and reviews concept maps in Novak's sense – concepts as nodes joined by labelled links so that every link reads as a testable proposition, organ…

## Installation

Claude Code:

```
/plugin install concept-mapping --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add concept-mapping@skillverket
```

Antigravity CLI:

```
agy plugin install https://github.com/baraninja/skillverket/tree/main/skill-plugins/concept-mapping
```

Gemini CLI (företagslicens eller betald API-nyckel):

```
gemini skills install https://github.com/baraninja/skillverket.git --path skill-plugins/concept-mapping/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
