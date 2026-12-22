# Skillverket: Epistemic Reviewer

Review whether a text's claims are supported by its evidence and whether the certainty of the wording is calibrated – using Toulmin's argument model and calibrated likelihood terms.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `epistemic-reviewer` – Reviews whether a text claims the right amount – mapping each central claim to its grounds, its often unstated warrant and its qualifier (Toulmin's argument mod…

## Installation

Claude Code:

```
/plugin install epistemic-reviewer --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add epistemic-reviewer@skillverket
```

Antigravity CLI:

```
agy plugin install https://github.com/baraninja/skillverket/tree/main/skill-plugins/epistemic-reviewer
```

Gemini CLI (företagslicens eller betald API-nyckel):

```
gemini skills install https://github.com/baraninja/skillverket.git --path skill-plugins/epistemic-reviewer/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
