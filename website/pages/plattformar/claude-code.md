# Claude Code

Claude Code har inbyggt stöd för Agent Skills och plugin-marknadsplatser. Skillverket är en marknadsplats med en plugin per kategori, per verktygslåda och per skill.

## Installera

Skriv i Claude Code:

```text
/plugin marketplace add baraninja/skillverket
/plugin install utredarens-verktygslada@skillverket
/reload-plugins
```

Eller i terminalen:

```bash
claude plugin marketplace add baraninja/skillverket
claude plugin install utredarens-verktygslada@skillverket
```

Repositoryt är publikt, så ingen inloggning på GitHub behövs. Saknar du SSH-nyckel kan `CLAUDE_CODE_PLUGIN_PREFER_HTTPS=1` behövas.

## Använda

Skills aktiveras automatiskt när din fråga passar beskrivningen. Du kan också anropa en skill direkt, till exempel `/utredarens-verktygslada:forskningsoversikt`.

## Uppdatera

```bash
claude plugin marketplace update skillverket
claude plugin update utredarens-verktygslada@skillverket
```

## Dela med ett team

`claude plugin marketplace add baraninja/skillverket --scope project` lägger till marknadsplatsen i projektets `.claude/settings.json`, så att alla i projektet får den.

## Enskild skill

```text
/plugin install enkatanalys@skillverket
```

Välj antingen den enskilda skillen eller en kategori eller verktygslåda som innehåller den. Installerar du båda får du skillen två gånger.

## Enskild skill utan plugin

Kopiera skillens mapp från `plugins/<plugin>/skills/<skill>/` till `~/.claude/skills/` för användarnivå, eller till `.claude/skills/` i ett projekt.
