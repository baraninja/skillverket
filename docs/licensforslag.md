# Förslag till licensmodell inför publicering

Status: **modell A beslutades 2026-12-09.** Genomförandet beskrivs i [licensmodell.md](licensmodell.md). Underlaget med källor finns i `docs/research/licensunderlag.md` (verifierat 2026-12-08). Publicering är fortfarande ett separat beslut.

## Rekommendation: modell A

| Del | Licens | Omfattar |
|---|---|---|
| Kod | **Apache-2.0** | `tooling/`, `skills/*/scripts/`, `shared/scripts/`, webbplatsens CSS och JS, CI |
| Innehåll | **CC BY 4.0** | SKILL.md, `references/`, mallar, dokumentation, `sources/`, galleriets texter |
| Data | **Källans villkor** | `shared/assets/geodata/` (SCB, CC0), värden i galleriet (SCB CC0; Kolada enligt Koladas villkor). Projektets licens omfattar inte datan. |
| Bidrag | **DCO** (Developer Certificate of Origin, `Signed-off-by`) | Alla pull requests |
| Namn och logotyp | **Varumärkespolicy**, kort och skild från licensen | Ändrade versioner får inte ge sken av att vara originalet |

### Motivering

1. **Digg rekommenderar CC BY 4.0 för upphovsrättsskyddat material och avråder från CC BY-SA.** Metodtexterna i skillsen är skyddade, så CC0 passar inte. CC0 är enligt Digg avsett för material utan upphovsrättsligt skydd.
2. **Skillsen ska byggas in i andra miljöer.** Det gäller M365-paket, Copilot-agenter och leverantörers lösningar. Digg rekommenderar en tillåtande licens som Apache-2.0 eller MIT när både öppen och sluten vidareutveckling ska vara möjlig. EUPL rekommenderas när vidareutvecklingen ska förbli öppen. Med EUPL skulle en leverantör som bygger in ändrade skript behöva dela dem. Hur copyleft fungerar för skript som körs av AI-agenter är juridiskt oprövat. Det skapar osäkerhet, och osäkerhet höjer tröskeln för kommuner.
3. **Apache-2.0 hellre än MIT,** eftersom Apache har en uttrycklig patentlicens och en NOTICE-mekanism. Det är också samma uppdelning som Agent Skills-specifikationen (Apache för kod, CC BY 4.0 för dokumentation). anthropics/skills använder däremot Apache-2.0 för hela skillmappen, även SKILL.md (rättat 2026-12-09).
4. **Minst arbete och lägst risk.** `license: CC-BY-4.0` står redan i alla skills och licenstexterna finns i `LICENSES/`. Det som återstår är SPDX-huvuden i skriptfiler, en `NOTICE`-fil och DCO i `CONTRIBUTING.md`.
5. **Alla beroenden har tillåtande licenser** (MIT, BSD, PSF-baserad, Apache). Inget hindrar Apache-2.0.

### När modell B (EUPL-1.2 för kod) är bättre

Om en myndighet eller kommunsektorn ska äga och förvalta projektet som en gemensam plattform, och målet är att alla förbättringar ska komma tillbaka. EUPL har giltig svensk text och leder till svensk lag. Det skulle tala för den.

## Före publicering, oberoende av licens

1. **Namnet: åtgärdat.** Det tidigare namnet "AI-verkstaden" krockade med Försäkringskassans och Skatteverkets regeringsuppdrag "AI-verkstad för den offentliga förvaltningen" (Fi2026/00018), som finns som AI-verkstaden på aiverkstaden.se med samma målgrupp. Projektet bytte därför namn till **Skillverket** 2026-12-09. En webbsökning gav ingen träff på namnet. PRV:s och EUIPO:s varumärkesregister är inte genomsökta. Ändelsen "-verket" kan läsas som namnet på en myndighet, så README och webbplats säger uttryckligen att projektet inte är en myndighet. GitHub-repositoryt heter fortfarande `ai-verkstaden`; att byta namn på det är ett separat beslut.
2. **Kolada:** villkoren förbjuder att Kolada anges som källa för egna bearbetningar. Skillen `svenska-datakallor` och demos med egna beräkningar har rättats till "Egen bearbetning av data från Kolada".
3. **Ingen påstådd samverkan:** varken SCB, RKA eller Kolada får framställas som partner. Det följer redan av projektets principer.
4. **Kontrollera ursprung:** QR-modulen (`shared/scripts/skillverket_qr.py`) är bearbetad från Project Nayukis QR Code generator (MIT) och redovisas i THIRD_PARTY_NOTICES och paketens LICENSE.txt (rättat 2026-12-09 efter licensgranskning). Övrig kod och ikoner är skrivna inom projektet.

## Genomfört 2026-12-09

- [x] SPDX-huvud `Apache-2.0` i alla kodfiler. `skillverket validate` stoppar kodfiler utan huvud.
- [x] `NOTICE` med upphovsangivelse och dataattribution för SCB och Kolada, och `LICENSE` som förklarar uppdelningen.
- [x] README, `docs/licensmodell.md`, `docs/villkor.md`, `CONTRIBUTING.md` och PR-mallen uppdaterade med DCO.
- [x] Varumärkespolicy: `docs/varumarkespolicy.md`.
- [x] Markeringen "föreslagen" borttagen i byggets `licenses.json`. Paketens `LICENSE.txt` anger CC BY 4.0 för innehåll och Apache-2.0 för kod.
- [ ] Sök i PRV:s och EUIPO:s varumärkesregister före publicering.
