# Antigravity CLI

Antigravity CLI (`agy`) är Googles efterföljare till Gemini CLI för privatpersoner. Det läser Agent Skills och kan installera Skillverkets plugins direkt från GitHub.

## Installera en plugin

```bash
agy plugin install https://github.com/baraninja/skillverket/tree/main/plugins/analytikerns-verktygslada
```

Installera inte från repositoryts rot (`https://github.com/baraninja/skillverket`). Då installeras alla plugins, och många skills hamnar dubbelt.

## Installera en enskild skill

```bash
agy plugin install https://github.com/baraninja/skillverket/tree/main/skill-plugins/enkatanalys
```

## I ett projekt

Kopiera pluginmappen till `.agents/plugins/` i projektets rot. Då gäller den bara där.

## Uppdatera och hantera

Kör installationskommandot igen för att uppdatera. Den tidigare versionen ersätts.

```bash
agy plugin list
agy plugin uninstall enkatanalys
```

## Begränsningar

- Det går att ange en gren i adressen, men inte en commit.
- Antigravity läser inte Skillverkets marketplace-filer, så `enkatanalys@skillverket` fungerar inte.

## Status

Installation av en kategori och en enskild skill är provad med version 1.6.1 den 22 december 2026. Skillen hittades och lästes i en session. Inga testfall har körts i plattformen, så skillarnas plattformsstatus är fortfarande *paketerad*.
