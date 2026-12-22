# Skillverket: Visuella processkartor, organisationsscheman och systemdiagram

Strukturdiagram för offentlig sektor – simbanor (BPMN-lite), flöden, organisationsscheman, beslutsträd, makt/intresse-matriser, ekosystemkartor, kundresor, tjänstekartor, orsaksloopar, Gantt-scheman och färdplaner med svenska datum, beroendenätverk och RACI – med automatisk layout, överlappskontroll och export till SVG, draw.io, Mermaid och redigerbar PowerPoint.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `visuella-diagram` – Ritar processkartor med simbanor (BPMN-lite), flödesscheman, organisationsscheman, beslutsträd, makt/intresse-matriser, ekosystemkartor, kundresor, tjänstekarto…

## Installation

Claude Code:

```
/plugin install visuella-diagram --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add visuella-diagram@skillverket
```

Antigravity CLI:

```
agy plugin install https://github.com/baraninja/skillverket/tree/main/skill-plugins/visuella-diagram
```

Gemini CLI (företagslicens eller betald API-nyckel):

```
gemini skills install https://github.com/baraninja/skillverket.git --path skill-plugins/visuella-diagram/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
