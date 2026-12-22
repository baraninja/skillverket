# Plattformsstöd

Sammanfattning av vad Skillverket stöder per plattform, och hur säkert stödet är. Detaljerad research med källor finns i [research/plattformar.md](research/plattformar.md), verifierad 2026-12-08.

## Klassificering

| Klass | Betydelse |
|---|---|
| **Officiellt stött** | Dokumenterat av leverantören som allmänt tillgängligt (GA) |
| **Experimentellt/förhandsversion** | Dokumenterat men märkt preview, experimental, Frontier eller liknande |
| **Miljöberoende** | Beror på licens, administratörsinställningar eller tenantpolicy |
| **Strukturellt verifierat** | Skillverkets paket uppfyller det dokumenterade formatet och plattformens validerare där sådan finns |
| **Funktionellt verifierat** | Skills har installerats och testfall har körts i plattformen med sparat protokoll |
| **Ej verifierat** | Inte kontrollerat, eller kunde inte kontrolleras |

## Översikt

| Funktion | Claude Code | Codex | Gemini CLI | M365 Copilot |
|---|---|---|---|---|
| Agent Skills (`SKILL.md`) | Officiellt | Officiellt | Officiellt (på som standard) | Officiellt (Copilot Chat, GA 2026-11) – miljöberoende |
| Progressive disclosure (referensfiler) | Officiellt | Officiellt | Officiellt | Officiellt |
| Marketplace från GitHub | Officiellt (`.claude-plugin/marketplace.json`) | Officiellt (`.agents/plugins/marketplace.json`) | Nej – galleri via GitHub-topic. Skills installeras från git | Nej – uppladdning eller app-paket via admin |
| Installation av enskild skill | Via plugin, eller kopiera till `~/.claude/skills/` | `$skill-installer` eller `~/.agents/skills/` | `gemini skills install <git> --path` | Ladda upp zip i Copilot Chat |
| Skillpaket | Plugins | Plugins | Extensions | Agent Builder (högst 8 skills per agent), app-paket |
| Scripts | Ja | Ja | Ja (samtycke) | Ja, i sandbox utan nätverk |
| Användar- och projektnivå | Ja | Ja | Ja | Personliga skills, delade agenter, organisationsnivå via admin |
| **Skillverkets paket – strukturellt verifierat** | Ja (`claude plugin validate` godkänt) | Ja (format enligt källkod och dokumentation) | Delvis (format enligt dokumentation; CLI inte installerat i testmiljön) | Ja (format och gränser kontrolleras vid export) |
| **Funktionellt verifierat** | Se `docs/testresultat/` | Se `docs/testresultat/` | Ej verifierat | Ej verifierat – manuellt testprotokoll finns |

## Antigravity CLI

Antigravity CLI läser samma pluginmappar som Codex (`plugin.json` enligt Agent Plugins 1.0.0 och `skills/<id>/SKILL.md`). Inget eget paketformat behövs. Skillarnas metadata använder därför det gemensamma plattforms-id:t `gemini-cli` för både Antigravity och Gemini CLI.

| Funktion | Stöd |
|---|---|
| Installation från undermapp på GitHub | Ja, `agy plugin install https://github.com/<repo>/tree/<gren>/plugins/<plugin>`. Står i `agy plugin validate --help`, inte i webbdokumentationen (2026-12-22). |
| Installation av enskild skill | Ja, från `skill-plugins/<skill>` |
| Marketplace från GitHub | Nej, bara Googles egna |
| Låsning till commit | Nej, bara gren |
| Projektnivå | Ja, `.agents/plugins/` |

Sedan den 18 juni 2026 fungerar Gemini CLI bara med företagslicens (Gemini Code Assist Standard eller Enterprise) eller en betald API-nyckel, antingen från Google AI Studio eller från ett Google Cloud-projekt (Gemini Enterprise Agent Platform, tidigare Vertex AI, [Google Cloud](https://cloud.google.com/blog/products/ai-machine-learning/introducing-gemini-enterprise-agent-platform)). Gratisanvändare och Google AI Pro- och Ultra-användare hänvisas till Antigravity CLI ([Google](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/)).

## Gemensamma begränsningar som exporten tar hänsyn till

- `name` med a–z, 0–9 och bindestreck, högst 64 tecken, samma som mappnamnet.
- `description` högst 1 024 tecken, utan `<` och `>`.
- SKILL.md under 500 rader. För Microsoft 365 Copilot även under 20 000 tecken.
- Högst 20 kompletterande filer per skill, 5 MB per fil och 10 MB totalt (Copilot Cowork, den striktaste gränsen). Katalogdjup högst 3.
- Endast filtyper som Copilot tillåter (till exempel inte `.svg`).
- Inga symlänkar och inga sökvägar utanför plugin-roten.

## Installationstester

| Plattform | Vad som är testat | Datum |
|---|---|---|
| Claude Code | `claude plugin validate` på marknadsplatsen och alla 24 plugins; alla 24 installerade (Claude Code 2.1.340) | 2026-12-09 |
| Codex | Alla 24 plugins installerade (codex-cli 0.167.0) | 2026-12-09 |
| Antigravity CLI | `agy plugin validate` på två plugins, installation av en kategori och en enskild skill från GitHub, samt en session där skillen hittades och lästes (agy 1.6.1) | 2026-12-22 |
| Gemini CLI | Paketens manifest kontrollerade; CLI:t finns inte i testmiljön, så installation är inte testad | 2026-12-09 |
| Microsoft 365 Copilot | Ägaren har laddat upp, installerat och använt en skill i Copilot. Inget ifyllt protokoll finns ännu | 2026-12-10 |

Skillarnas plattformsstatus är fortfarande `paketerad`. Den höjs till `installationstestad` först när ett ifyllt protokoll enligt [plattformstester](plattformstester/README.md) finns för skillen.

## Kostnader och licenser (ej verifierade belopp)

- **Claude Code:** kräver Claude-prenumeration (Pro, Max, Team eller Enterprise) eller API-krediter.
- **Codex:** ingår i ChatGPT-planer eller körs med API-nyckel.
- **Antigravity CLI:** Google-konto. Gränserna beror på plan.
- **Gemini CLI:** Gemini Code Assist Standard eller Enterprise, eller betald API-nyckel från Google AI Studio eller Google Cloud (Gemini Enterprise Agent Platform, tidigare Vertex AI).
- **Microsoft 365 Copilot:** personliga skills i Copilot Chat kräver licensen Microsoft 365 Copilot ("Premium"/add-on), inte bara den kostnadsfria Copilot Chat. Agent Builder kan användas utan add-on, men kunskapskällor kan kräva licens eller betalning per användning. Copilot Studio debiteras med Copilot Credits.

Priserna förändras ofta och avtalsvillkor för offentlig sektor varierar. Kontrollera med leverantören eller ramavtalet.

## Microsoft 365 Copilot: tre vägar

1. **Personlig skill** (snabbast): ladda upp skillens zip i Copilot Chat. Kräver Copilot-licens.
2. **Delad agent:** skapa en agent i Agent Builder och ladda upp upp till 8 skill-zippar. Dela agenten med kollegor.
3. **Hela organisationen:** IT bygger ett app-paket (`manifest.json` med `agentSkills`) från Skillverkets plugin-mapp, till exempel med Microsoft 365 Agents Toolkit (`atk import openplugin` läser `.claude-plugin/plugin.json`). Paketet laddas upp i administrationscentret. Den här vägen är delvis i förhandsversion.

Om skills är avstängda i organisationen kan en kortad version av SKILL.md (högst 8 000 tecken) klistras in som instruktioner i en Agent Builder-agent. Då förloras progressive disclosure och scripts.
