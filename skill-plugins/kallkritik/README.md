# Skillverket: Källkritik

Bedöm en källas trovärdighet och användbarhet för ett syfte med klassiska kriterier (äkthet, tid, beroende, tendens), lateral läsning och SIFT.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `kallkritik` – Bedömer hur trovärdig och användbar en källa är för ett visst syfte – webbsida, rapport, studie, preprint, tankesmedjerapport, lobbyunderlag, nyhetsartikel, Wik…

## Installation

Claude Code:

```
/plugin install kallkritik --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add kallkritik@skillverket
```

Antigravity CLI:

```
agy plugin install https://github.com/baraninja/skillverket/tree/main/skill-plugins/kallkritik
```

Gemini CLI (företagslicens eller betald API-nyckel):

```
gemini skills install https://github.com/baraninja/skillverket.git --path skill-plugins/kallkritik/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
