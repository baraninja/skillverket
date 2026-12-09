# Testa en skill

**Strukturella tester** körs automatiskt i CI och lokalt med `validate`, `scan` och `pytest`.

**Funktionella tester** jämför en AI-modells svar med och utan skillen mot testfallen i `tests/cases.yaml`. Metoden beskrivs i [testmetodik](../testmetodik.md) och resultaten i [testresultat](../testresultat/).

```bash
# Uppskatta omfattningen utan modellanrop
.venv/bin/python -m tooling.skillverket eval --skills klarsprak --provider dry-run
# Kör mot en modell (kräver egen åtkomst; kostar anrop)
.venv/bin/python -m tooling.skillverket eval --skills klarsprak --conditions baseline skill --provider claude-cli --model haiku
```

Modelltester körs aldrig automatiskt på pull requests, eftersom de kostar pengar och kräver nycklar.

**Plattformstester** är värdefulla och kan göras av vem som helst med tillgång till plattformen:

1. Installera skillen enligt [installationsguiden](../installation.md).
2. Kontrollera att plattformen hittar skillen och kör två eller tre av testfallen.
3. Rapportera med mallen *Plattformstest*: plattform, version, datum, vad som fungerade och vad som inte gjorde det. Protokollmallar finns i [plattformstester](../plattformstester/).

En skill märks inte som plattformstestad utan ett sparat protokoll.
