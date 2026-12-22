# Skillverket: Förbättring av befintliga presentationer

Analyserar en befintlig PowerPoint bild för bild – textmängd, teckenstorlek, typsnitt, färger, kontrast, alt-text, rubriker, överlapp, läsordning och mallrester – ger en prioriterad åtgärdslista, gör säkra automatiska rättningar i en ny fil och leder omarbetningen till budskapsrubriker och tydligare bilder via ett specifikationsutkast.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `presentationsforbattring` – Förbättrar befintliga PowerPoint-presentationer i offentlig sektor. Analyserar en .pptx bild för bild – textmängd, minsta teckenstorlek, typsnitt och färger, fo…

## Installation

Claude Code:

```
/plugin install presentationsforbattring --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add presentationsforbattring@skillverket
```

Antigravity CLI:

```
agy plugin install https://github.com/baraninja/skillverket/tree/main/skill-plugins/presentationsforbattring
```

Gemini CLI (företagslicens eller betald API-nyckel):

```
gemini skills install https://github.com/baraninja/skillverket.git --path skill-plugins/presentationsforbattring/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
