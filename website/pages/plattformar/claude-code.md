# Claude Code

Claude Code har inbyggt stöd för Agent Skills och plugin-marknadsplatser. Skillverket är en marknadsplats med en plugin per kategori och per verktygslåda.

## Installera

Skriv i Claude Code:

```text
/plugin marketplace add baraninja/ai-verkstaden
/plugin install utredarens-verktygslada@skillverket
/reload-plugins
```

Eller i terminalen:

```bash
claude plugin marketplace add baraninja/ai-verkstaden
claude plugin install utredarens-verktygslada@skillverket
```

Under förhandsversionen är repositoryt privat. Du behöver läsbehörighet och git-inloggning (till exempel `gh auth login`).

## Använda

Skills aktiveras automatiskt när din fråga passar beskrivningen. Du kan också anropa en skill direkt, till exempel `/utredarens-verktygslada:forskningsoversikt`.

## Uppdatera

```bash
claude plugin marketplace update skillverket
claude plugin update utredarens-verktygslada@skillverket
```

## Dela med ett team

`claude plugin marketplace add baraninja/ai-verkstaden --scope project` lägger till marknadsplatsen i projektets `.claude/settings.json`, så att alla i projektet får den.

## Enskild skill utan plugin

Kopiera skillens mapp från `plugins/<plugin>/skills/<skill>/` till `~/.claude/skills/` för användarnivå, eller till `.claude/skills/` i ett projekt.
