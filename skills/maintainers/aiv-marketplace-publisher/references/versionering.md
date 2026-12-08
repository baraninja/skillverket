# Versionering

AI-verkstaden använder Semantic Versioning 2.0.0 (`semver-2-0-0`) på två nivåer.

## Skills (`metadata.yaml` och SKILL.md-frontmatter, `docs/skillstandard.md` avsnitt 9)
| Höjning | När | Exempel |
|---|---|---|
| Patch (0.1.0 → 0.1.1) | Språk, förtydliganden, uppdaterad källa utan ändrat råd | Myndighetsnamn rättat i en referensfil |
| Minor (0.1.1 → 0.2.0) | Ny metodik, nya avsnitt, nya mallar, nya testfall som ändrar förväntat beteende | Ny metod för små tal |
| Major (0.2.0 → 1.0.0) | Ändrat syfte eller bakåtinkompatibel struktur (t.ex. mallar med andra fält) | Skillen delas i två |
Varje höjning har en changelog-rad `{version, date, change}`. Id byts aldrig.

## Marketplace (`registry/project.yaml` → `version`)
Följer releasen; plugins får samma version och användare uppdateras när den höjs.
- Patch: rättelser i befintliga skills.
- Minor: nya skills eller nya plugins/verktygslådor.
- Major: borttagna eller omdöpta plugins, ändrad paketstruktur.
Förhandsversioner (`0.2.0-rc.1`) kan användas för pilotgrupper.

## Taggar
`vX.Y.Z` = marketplace-versionen. Taggen startar `.github/workflows/release.yml` när den pushas – därför är push av tagg ett publiceringssteg som kräver godkännande. `claude plugin tag` skapar taggar av formen `{namn}--v{version}` per plugin och används inte i AI-verkstadens flöde utan beslut.
