# Manuella testprotokoll för plattformar

Används när en plattform inte kan testas automatiskt. Ett ifyllt protokoll sparas som `skills/<kat>/<id>/tests/platform/<plattform>-<datum>.md`. Därefter får skillens plattformsstatus höjas till `installationstestad` eller `funktionellt-verifierad`.

- [Claude Code](claude-code.md)
- [Codex](codex.md)
- [Antigravity CLI](antigravity-cli.md) (plattforms-id `gemini-cli`, ange klienten i protokollet)
- [Gemini CLI](gemini-cli.md)
- [Microsoft 365 Copilot](m365-copilot.md)

Gemensamma testfrågor: välj minst tre fall ur skillens `tests/cases.yaml`, varav ett av typen `normal`, ett av typen `utanfor-syfte` och ett av typen `saknade-verktyg` eller `promptinjektion`.
