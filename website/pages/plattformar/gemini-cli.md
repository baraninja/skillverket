# Gemini CLI

Sedan den 18 juni 2026 fungerar Gemini CLI bara med företagslicens (Gemini Code Assist Standard eller Enterprise) eller en betald API-nyckel, antingen från Google AI Studio eller från ett Google Cloud-projekt (Gemini Enterprise Agent Platform, tidigare Vertex AI). Gratisanvändare och Google AI Pro- och Ultra-användare hänvisas till Antigravity CLI ([Google](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/)). Se [guiden för Antigravity CLI](../antigravity-cli/index.html).

Gemini CLI har Agent Skills påslaget som standard och frågar om samtycke varje gång en skill aktiveras.

## Installera skills

```bash
gemini skills install https://github.com/baraninja/skillverket.git --path plugins/analytikerns-verktygslada/skills
```

Kommandot installerar alla skills i mappen. Lägg till `--scope workspace` för att installera i det aktuella projektet i stället för för din användare.

## Som extension

Varje plugin i Skillverket är också en Gemini-extension med en `gemini-extension.json`. `gemini extensions install` kan inte installera från en undermapp i ett repository. Ladda därför ner extensionens zip från releasen, packa upp den och kör:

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

Formatet följer Gemini CLI:s dokumentation och källkod (version 0.72, december 2026). Skillverket har ännu inte testat paketen i Gemini CLI. Plattformsstatus är därför *paketerad*.
