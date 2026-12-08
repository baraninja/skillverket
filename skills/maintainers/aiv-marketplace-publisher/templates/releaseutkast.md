# Release-PM: AI-verkstaden vX.Y.Z (utkast)

**Förberedd av:** (AI-modell på uppdrag av förvaltare) · **Datum:** · **Gren/commit:**

## Kontroller
| Kontroll | Resultat |
|---|---|
| validate | |
| scan | |
| pytest tests/tooling | |
| build (uteslutna skills) | |
| genererade filer i synk | |
| check-reproducible | |

## Innehåll (från release_notes)
(klistra in)

## Statusfördelning och plattformsläge
- Skills per status:
- Plattformsstatus: paketerad / installationstestad / funktionellt verifierad (antal)

## Kända begränsningar
- Mänsklig metodgranskning saknas för: …
- Licensen är en rekommendation, inte beslutad (docs/licensmodell.md).

## Beslut som krävs
| Beslut | Vem | Status |
|---|---|---|
| Versionsnummer | Förvaltare | |
| Skapa och pusha tagg (startar release.yml) | Ägare | |
| Publicera release-utkastet | Ägare | |
| Driftsätta webbplatsen (pages.yml) | Ägare | |
| Göra repositoryt publikt / licens | Ägare/förvaltningsgrupp | |

## Väntande kommandon (körs först efter godkännande)
```
git tag -a vX.Y.Z -m "AI-verkstaden vX.Y.Z"
git push origin vX.Y.Z
```
