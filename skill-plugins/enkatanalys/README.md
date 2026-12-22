# Skillverket: Analys av enkätsvar

Analysera enkätsvar med datatvätt, bortfallsanalys, viktning, korrekt redovisning av Likertfrågor och andelar med osäkerhet samt skydd för små grupper.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `enkatanalys` – Analyserar inkomna enkätsvar för offentlig sektor – datatvätt, svarsfrekvens och bortfallsanalys, viktning (när och hur, med reservationer), Likertfrågor (förde…

## Installation

Claude Code:

```
/plugin install enkatanalys --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add enkatanalys@skillverket
```

Antigravity CLI:

```
agy plugin install https://github.com/baraninja/skillverket/tree/main/skill-plugins/enkatanalys
```

Gemini CLI (företagslicens eller betald API-nyckel):

```
gemini skills install https://github.com/baraninja/skillverket.git --path skill-plugins/enkatanalys/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
