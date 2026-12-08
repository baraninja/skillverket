# ADR-0003: Genererade plugins checkas in

**Status:** Beslutad 2026-12-08

## Sammanhang
Claude Code (`/plugin marketplace add owner/repo`) och Codex (`codex plugin marketplace add owner/repo`) klonar marketplace-repot och installerar plugins via relativa sökvägar. Sökvägarna får inte gå utanför plugin-roten, och symlänkar som lämnar roten avvisas av Codex.

## Beslut
`plugins/<namn>/` genereras med kopior av skills och checkas in. Varje plugin-mapp har manifest för flera plattformar: `plugin.json` (Agent Plugins 1.0.0, för Codex och GitHub Copilot), `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json` och `gemini-extension.json`. CI bygger om och kontrollerar att `git diff` är tom.

## Alternativ som förkastades
- Separat distributionsrepo: mer infrastruktur, och historiken skiljs från källan.
- Marketplace-källor av typen `archive`/`github`: stöds inte av Codex.

## Konsekvenser
+ Installation direkt från repositoryt på tre plattformar.
− Innehållet dupliceras i repot (genererat, märkt `linguist-generated`).
