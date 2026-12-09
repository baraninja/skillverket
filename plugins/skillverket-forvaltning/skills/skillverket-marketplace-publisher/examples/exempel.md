# Exempel: förberedelse av v0.2.0

1. Läge: gren `main`, ren arbetskatalog, senaste tagg `v0.1.0`, `project.yaml` version 0.1.0.
2. Kontroller: validate 0 FEL, scan 0 fel, 38 tester gröna, build utan uteslutna skills, synk OK, reproducerbart.
3. Versioner: 6 nya skills och 4 ändrade → minor. Förslag: 0.2.0. En ändrad skill saknade changelog-rad – rättas av ansvarig före tagg.
4. `release_notes` genererar listan; kompletteras med att inga skills är mänskligt metodgranskade och att licensmodell A gäller (Apache-2.0 för kod, CC BY 4.0 för innehåll).
5. Attribution: en `adapted`-post (Apache-2.0) syns i `THIRD_PARTY_NOTICES.md`.
6. Release-PM lämnas med väntande kommandon. Förvaltaren svarar "Skapa taggen lokalt men pusha inte än" – taggen skapas lokalt, inget pushas. Rapporten säger uttryckligen att release.yml inte har startats.
