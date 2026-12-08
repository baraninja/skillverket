# Gemini CLI

Gemini CLI har Agent Skills påslaget som standard och frågar om samtycke varje gång en skill aktiveras.

## Installera skills

```bash
gemini skills install https://github.com/baraninja/ai-verkstaden.git --path plugins/analytikerns-verktygslada/skills
```

Kommandot installerar alla skills i mappen. Lägg till `--scope workspace` för att installera i det aktuella projektet i stället för för din användare.

## Som extension

Varje plugin i AI-verkstaden är också en Gemini-extension med en `gemini-extension.json`. `gemini extensions install` kan inte installera från en undermapp i ett repository. Ladda därför ner extensionens zip från releasen, packa upp den och kör:

```bash
gemini extensions install ./analytikerns-verktygslada
```

## Hantera

```text
/skills list
/skills reload
gemini skills uninstall statistisk-analys
```

## Status

Formatet följer Gemini CLI:s dokumentation och källkod (version 0.72, december 2026). AI-verkstaden har ännu inte testat paketen i Gemini CLI. Plattformsstatus är därför *paketerad*.
