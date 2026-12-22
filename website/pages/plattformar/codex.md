# OpenAI Codex

Codex läser Agent Skills och har plugin-marknadsplatser. Skillverket publicerar en Codex-marknadsplats i `.agents/plugins/marketplace.json`.

## Installera en plugin

```bash
codex plugin marketplace add baraninja/skillverket
codex plugin add analytikerns-verktygslada@skillverket
```

## Installera en enskild skill

```bash
codex plugin add enkatanalys@skillverket
```

Utan plugin, i en Codex-session:

```text
$skill-installer install https://github.com/baraninja/skillverket/tree/main/plugins/data-statistics/skills/statistisk-analys
```

Eller manuellt: kopiera skillmappen till `~/.agents/skills/<skill>/` (användarnivå) eller `.agents/skills/<skill>/` i ett repository. Starta sedan om Codex.

## Uppdatera

```bash
codex plugin marketplace upgrade skillverket
```

## Begränsningar

- Codex stöder relativa sökvägar och git-källor i marknadsplatsen, men inte källtyperna `github`, `archive` eller `command`. Skillverket använder relativa sökvägar.
- Scripts i skills kör i Codex sandbox enligt dina inställningar för godkännande.
