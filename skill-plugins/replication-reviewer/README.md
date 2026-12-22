# Skillverket: Replication Reviewer

Judge how much weight a research finding can bear – separate reproducibility, robustness and replicability, check warning signs and weigh replications.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `replication-reviewer` – Judges how far a research finding can be trusted by separating reproducibility (same data, same analysis), robustness (same data, other reasonable analyses), re…

## Installation

Claude Code:

```
/plugin install replication-reviewer --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add replication-reviewer@skillverket
```

Antigravity CLI:

```
agy plugin install https://github.com/baraninja/skillverket/tree/main/skill-plugins/replication-reviewer
```

Gemini CLI (företagslicens eller betald API-nyckel):

```
gemini skills install https://github.com/baraninja/skillverket.git --path skill-plugins/replication-reviewer/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
