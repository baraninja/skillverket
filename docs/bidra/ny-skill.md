# Utveckla en ny skill

Den fullständiga arbetsgången finns i [författarguiden](../forfattarguide.md) och kontraktet i [skillstandarden](../skillstandard.md). Kortversion:

1. **Kontrollera att skillen inte redan finns** i [katalogen](../katalog.md) eller [roadmapen](../../registry/roadmap.yaml). Öppna gärna ett ärende med mallen *Ny skill* först, så att vi kan diskutera avgränsningen.
2. **Skapa mappen** `skills/<kategori>/<id>/` (id med a–z, 0–9 och bindestreck, utan å, ä och ö). Utgå från referensexemplet `skills/research-analysis/forskningsoversikt/`.
3. **Skriv** `SKILL.md` (helst under 250 rader), `metadata.yaml`, referensfiler, minst ett exempel med syntetiska data och minst tio testfall i `tests/cases.yaml` (tolv för högriskskills), inklusive promptinjektion och en fråga utanför syftet.
4. **Lägg till källor** i `sources/` och ange bara `verified` för källor du själv har öppnat och kontrollerat.
5. **Validera och bygg:**
   ```bash
   .venv/bin/python -m tooling.skillverket validate
   .venv/bin/python -m tooling.skillverket build
   .venv/bin/python -m pytest tests
   ```
6. **Sätt status** `strukturellt-verifierad` när valideringen passerar. Högre status kräver dokumenterade belägg och sätts i granskningen.
7. **Öppna en pull request** och checka in de genererade filerna.

Skript i en skill granskas särskilt: de ska vara deterministiska, bara använda standardbiblioteket eller dokumenterade paket, inte göra nätverksanrop och börja med `SPDX-License-Identifier: Apache-2.0`.

AI-agenter kan använda förvaltningsskillen `skillverket-skill-creator` för samma arbetsgång.
