# Skillverket: Kartor på DeSO och RegSO

Kartor och områdesanalyser inom en kommun på SCB:s DeSO och RegSO 2025 – extrakt ur SCB:s öppna GeoPackage med topologibevarande förenkling, kodtolkning med versionskontroll, koroplet med inzoomning, numrerad översiktskarta och röjandeprövning av små tal.

Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.

## Skills

- `deso-regso-kartor` – Gör kartor och analyser inom en kommun på SCB:s statistikområden DeSO (demografiska statistikområden) och RegSO (regionala statistikområden), 2025 års indelning…

## Installation

Claude Code:

```
/plugin install deso-regso-kartor --marketplace baraninja/skillverket
```

Codex:

```
codex plugin marketplace add baraninja/skillverket
codex plugin add deso-regso-kartor@skillverket
```

Antigravity CLI:

```
agy plugin install https://github.com/baraninja/skillverket/tree/main/skill-plugins/deso-regso-kartor
```

Gemini CLI (företagslicens eller betald API-nyckel):

```
gemini skills install https://github.com/baraninja/skillverket.git --path skill-plugins/deso-regso-kartor/skills
```

Övriga plattformar och detaljer: `docs/installation.md`.
