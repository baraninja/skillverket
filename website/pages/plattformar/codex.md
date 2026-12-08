# OpenAI Codex

Codex läser Agent Skills och har plugin-marknadsplatser. AI-verkstaden publicerar en Codex-marknadsplats i `.agents/plugins/marketplace.json`.

## Installera en plugin

```bash
codex plugin marketplace add baraninja/ai-verkstaden
codex plugin add analytikerns-verktygslada@ai-verkstaden
```

## Installera en enskild skill

I en Codex-session:

```text
$skill-installer install https://github.com/baraninja/ai-verkstaden/tree/main/plugins/data-statistics/skills/statistisk-analys
```

Eller manuellt: kopiera skillmappen till `~/.agents/skills/<skill>/` (användarnivå) eller `.agents/skills/<skill>/` i ett repository. Starta sedan om Codex.

## Uppdatera

```bash
codex plugin marketplace upgrade ai-verkstaden
```

## Begränsningar

- Codex stöder relativa sökvägar och git-källor i marknadsplatsen, men inte källtyperna `github`, `archive` eller `command`. AI-verkstaden använder relativa sökvägar.
- Scripts i skills kör i Codex sandbox enligt dina inställningar för godkännande.
