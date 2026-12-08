# Installera AI-verkstaden

> Repositoryt är privat under förhandsversionen. Installation från GitHub kräver då att du har läsbehörighet och är inloggad i git (`gh auth login`). För Claude Code kan `CLAUDE_CODE_PLUGIN_PREFER_HTTPS=1` behövas om du saknar SSH-nyckel.

Ersätt `baraninja/ai-verkstaden` med aktuell sökväg om repositoryt har flyttats.

## Välj vad du installerar

- **En verktygslåda** för din yrkesroll, till exempel `utredarens-verktygslada` eller `analytikerns-verktygslada`.
- **En kategori**, till exempel `research-analysis` eller `public-administration`.
- **En enskild skill**: Codex, Gemini CLI och Microsoft 365 Copilot.

Fullständig lista finns i [katalog.md](katalog.md). Verktygslådorna finns i `registry/collections.yaml`.

## Claude Code

```text
/plugin marketplace add baraninja/ai-verkstaden
/plugin install analytikerns-verktygslada@ai-verkstaden
/reload-plugins
```

I terminalen:

```bash
claude plugin marketplace add baraninja/ai-verkstaden
claude plugin install analytikerns-verktygslada@ai-verkstaden
```

- **Dela med teamet:** `claude plugin marketplace add baraninja/ai-verkstaden --scope project`. Det skriver `.claude/settings.json` i projektet.
- **Uppdatera:** `claude plugin marketplace update ai-verkstaden` och därefter `claude plugin update <plugin>@ai-verkstaden`. Automatisk uppdatering är avstängd som standard för tredjepartsmarknadsplatser.
- **Använda:** skills aktiveras automatiskt när frågan passar. Du kan också anropa en skill direkt med `/<plugin>:<skill>`.
- **Enskild skill utan plugin:** kopiera mappen `plugins/<plugin>/skills/<skill>/` till `~/.claude/skills/` (användarnivå) eller `.claude/skills/` (projektnivå).

## OpenAI Codex

```bash
codex plugin marketplace add baraninja/ai-verkstaden
codex plugin add analytikerns-verktygslada@ai-verkstaden
```

- **Enskild skill**, i en Codex-session:
  ```text
  $skill-installer install https://github.com/baraninja/ai-verkstaden/tree/main/plugins/data-statistics/skills/statistisk-analys
  ```
- **Manuellt:** kopiera skillmappen till `~/.agents/skills/<skill>/` eller `<repo>/.agents/skills/<skill>/` och starta om Codex.
- **Uppdatera:** `codex plugin marketplace upgrade ai-verkstaden`.

## Gemini CLI

Skills, alla i en kategori eller verktygslåda:

```bash
gemini skills install https://github.com/baraninja/ai-verkstaden.git --path plugins/analytikerns-verktygslada/skills
# projektnivå:
gemini skills install https://github.com/baraninja/ai-verkstaden.git --path plugins/analytikerns-verktygslada/skills --scope workspace
```

- **Som extension:** ladda ner `<plugin>-<version>.zip` från releasen och packa upp den. Kör sedan `gemini extensions install ./<katalog>` (eller `gemini extensions link`). Extensions installeras utanför den interaktiva sessionen och kräver omstart.
- **Hantera:** `/skills list`, `/skills reload`, `gemini skills uninstall <skill>`.
- Gemini frågar om samtycke varje gång en skill aktiveras.

## Microsoft 365 Copilot

**Personlig skill** (kräver Microsoft 365 Copilot-licens):

1. Ladda ner skillens zip för M365, `<skill>-<version>.zip`, från releasen eller skillens sida på webbplatsen. `SKILL.md` ligger i zip-filens rot.
2. Öppna Copilot Chat och välj **Agenter → Fler agenter → Lägg till → Ladda upp skill**.
3. Välj zip-filen. Skillen används när din fråga passar, eller när du anropar den uttryckligen.

**Dela med kollegor (Agent Builder):**

1. Skapa en agent i Agent Builder och ge den ett namn, till exempel "Analysstöd".
2. Under **Konfigurera → Skills**: ladda upp upp till 8 skill-zippar, till exempel analytikerns verktygslåda.
3. Skriv en kort instruktion till agenten: "Använd AI-verkstadens skills när de är relevanta. Följ deras principer om källor och osäkerhet."
4. Dela agenten.

**Hela organisationen (IT):** se [plattformar.md](plattformar.md#microsoft-365-copilot-tre-vägar).

## Verifiera nedladdade paket

Varje release innehåller `SHA256SUMS`:

```bash
shasum -a 256 -c SHA256SUMS --ignore-missing
```
