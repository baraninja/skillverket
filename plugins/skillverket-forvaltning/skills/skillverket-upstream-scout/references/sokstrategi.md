# Sökstrategi för upstream-scouting

## Källtyper
| Källtyp | Hur | Kommentar |
|---|---|---|
| GitHub-topics | `gh search repos --topic agent-skills`, `--topic claude-skills`, `--topic codex-skills`, `--topic gemini-cli-extension` | Topics sätts av ägaren; brus förekommer |
| Kodsökning | `gh search code "filename:SKILL.md <ord>"` | Hittar skills i repos som inte är taggade |
| Awesome-listor | Sök `awesome agent skills` och läs listans README via `gh api .../readme` | Listorna är sekundärkällor; kontrollera varje repo |
| Leverantörers officiella repos | anthropics, openai, google-gemini, microsoft | Licens kan skilja per skill |
| Myndigheter och civic tech | Sök efter offentliga organisationer, t.ex. i-dot-ai, navikt, civic-skill-repos | Hög relevans; kontrollera licens per skill |
| Utvärderings- och säkerhetsverktyg | promptfoo, inspect_ai, skill-skannrar | Kandidater för CI, inte för skills |

## Sökfrågor (exempel)
- `gh search repos "skills" --topic agent-skills --updated ">2026-06-01" --sort updated`
- `gh search code "filename:SKILL.md public sector"`, `... "filename:SKILL.md evaluation"`, `... "filename:SKILL.md municipality"`
- Svenska och nordiska: `gh search code "filename:SKILL.md kommun"`, `"filename:SKILL.md förvaltning"`

## Gallringskriterier
1. Har metodinnehåll (inte bara verktygsomslag kring en tjänst).
2. Aktivitet senaste 12 månaderna eller tydligt stabil.
3. Licens finns eller kan klarläggas.
4. Överlappar roadmapen eller fyller en lucka.

## Fallgropar
- `gh search` har kvoter och returnerar max 1 000 träffar; dokumentera frågan och datum.
- Stjärnor mäter popularitet, inte kvalitet.
- Forkar och speglar: registrera originalet.
