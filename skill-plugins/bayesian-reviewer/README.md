# Skillverket: Bayesian Reviewer

Judge how much evidence should change an assessment – with base rates, likelihood ratios and natural frequencies, and without false precision.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `bayesian-reviewer` – Applies Bayesian updating to judge how much evidence should change an assessment – starting from the base rate of a relevant reference class, estimating how muc…

## Installation

Claude Code:

```
/plugin install bayesian-reviewer --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add bayesian-reviewer@skillverket
```

Gemini CLI:

```
gemini skills install https://github.com/baraninja/skillverket.git --path skill-plugins/bayesian-reviewer/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
