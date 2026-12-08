# Förslag till licensmodell inför publicering

Status: **förslag, inget beslut.** Underlaget med källor finns i `docs/research/licensunderlag.md` (verifierat 2026-12-08). Publicering, licensval och namnfrågan är separata beslut som du fattar.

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
3. **Apache-2.0 hellre än MIT,** eftersom Apache har en uttrycklig patentlicens och en NOTICE-mekanism. Det är också samma uppdelning som Agent Skills-specifikationen (Apache för kod, CC BY 4.0 för dokumentation) och som anthropics/skills.
4. **Minst arbete och lägst risk.** `license: CC-BY-4.0` står redan i alla skills och licenstexterna finns i `LICENSES/`. Det som återstår är SPDX-huvuden i skriptfiler, en `NOTICE`-fil och DCO i `CONTRIBUTING.md`.
5. **Alla beroenden har tillåtande licenser** (MIT, BSD, PSF-baserad, Apache). Inget hindrar Apache-2.0.

### När modell B (EUPL-1.2 för kod) är bättre

Om en myndighet eller kommunsektorn ska äga och förvalta projektet som en gemensam plattform, och målet är att alla förbättringar ska komma tillbaka. EUPL har giltig svensk text och leder till svensk lag. Det skulle tala för den.

## Före publicering, oberoende av licens

1. **Namnet "AI-verkstaden" krockar med ett statligt uppdrag.** Regeringen har gett Försäkringskassan och Skatteverket i uppdrag att etablera en "AI-verkstad för den offentliga förvaltningen" (Fi2026/00018, 2026-01-26). Den finns redan som **AI-verkstaden** på aiverkstaden.se, med samma målgrupp: myndigheter, kommuner och regioner. Projektet bör byta namn, eller samordna med uppdraget, innan det publiceras. Annars finns risk för förväxling och för att projektet uppfattas som det statliga uppdraget. Det är just det sken av statlig förankring som projektets egna principer säger att det ska undvika. Ett namnbyte påverkar `registry/project.yaml`, M365-manifesten, webbplatsen och alla paket. Det är tekniskt enkelt eftersom namnet genereras från ett ställe. Varumärkesregistren hos PRV och EUIPO är inte genomsökta.
2. **Kolada:** villkoren förbjuder att Kolada anges som källa för egna bearbetningar. Skillen `svenska-datakallor` och demos med egna beräkningar har rättats till "Egen bearbetning av data från Kolada".
3. **Ingen påstådd samverkan:** varken SCB, RKA eller Kolada får framställas som partner. Det följer redan av projektets principer.
4. **Kontrollera ursprung:** inget upstream-material är kopierat. Ikoner och kod är skrivna inom projektet. THIRD_PARTY_NOTICES behöver bara omfatta beroenden och data.

## Om modell A väljs

- [ ] Lägg till SPDX-huvud (`# SPDX-License-Identifier: Apache-2.0`) i alla `.py`- och `.js`-filer. Det kan automatiseras och kontrolleras i `aiv validate`.
- [ ] Skapa `NOTICE` med upphovsangivelse och dataattribution för SCB och Kolada.
- [ ] Uppdatera README, `docs/licensmodell.md`, `docs/villkor.md` och `CONTRIBUTING.md` med DCO.
- [ ] Skriv en kort varumärkespolicy, när namnet är bestämt.
- [ ] Ta bort markeringen "förslag" från `license:` i skillsen och på webbplatsen.
