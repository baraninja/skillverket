---
name: skillverket-license-reviewer
description: Gör licens- och distributionsgranskning av externt material för Skillverket – identifierar licens med SPDX-id på repo-, skill- och filnivå, bedömer om avsedd användning (kopiering, bearbetning, inspiration) är förenlig med projektets CC BY 4.0 för innehåll och Apache-2.0 för kod, tillämpar reglerna för ShareAlike, NonCommercial och material utan licens, hanterar attribution och NOTICE, och fyller i docs/mallar/licensgranskning.md. Används när förvaltare frågar "får vi använda …", "vilken licens har …", "licensgranska", "är det här förenligt med CC BY", "behöver vi NOTICE" eller "kan vi ta in den här skillen". Intern förvaltningsskill; ger underlag, inte juridisk rådgivning.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.1
  language: sv
---

# Licens- och distributionsgranskning

Frågan är alltid: *får Skillverket använda just det här materialet på just det här sättet, och sprida resultatet under projektets licenser?* Svaret blir ett av tre: får användas enligt avsikt, endast som inspiration, får inte användas.

## När skillen passar – och inte

Passar: inför import av en extern skill, när externa referenser, mallar eller scripts ska tas med, vid ändrad upstream-licens, och inför release (kontroll av att attribution genereras).

Passar inte:
- Hela importflödet → `skillverket-skill-importer` (som använder denna granskning som grind).
- Upphovsrättsfrågor i en kommuns eller myndighets egen verksamhet → jurist.
- Ändringar av Skillverkets licensmodell → ägaren och förvaltningsgruppen (modell A beslutades 2026-12-09, se `docs/licensmodell.md`).

## Grundregler

1. **Läs licensfilen, inte bara etiketten.** GitHubs API anger repots rotlicens. Skills kan ha egen `LICENSE`/`LICENSE.txt`. Läs filen vid den commit som ska användas och notera SPDX-id (https://spdx.org/licenses/). `NOASSERTION` betyder att GitHub inte kunde avgöra – det är inte en licens.
2. **Ingen licens = inga rättigheter.** Publikt material utan licens är upphovsrättsligt skyddat. Det får inte kopieras eller bearbetas, bara inspirera självständig text.
3. **Projektets regler** (`docs/licensmodell.md`, `CONTRIBUTING.md`):
   - Kan bearbetas in med attribution: MIT, Apache-2.0, BSD, CC BY 4.0, CC0.
   - Kan inte bearbetas in i CC BY 4.0-skills: CC BY-SA, GPL/AGPL (copyleft) – utan att skillens licens ändras genom förvaltningsbeslut.
   - Kan inte användas alls som text: NC-licenser, ingen licens, okänd licens, "all rights reserved".
4. **Ange osäkerhet.** Tolkningsfrågor (t.ex. om korta formuleringar når verkshöjd, om en vägledning från en myndighet är fri) märks som osäkra och lämnas till förvaltare eller jurist. Svenska författningar och myndighetsbeslut är fria enligt 1 kap. 9 § upphovsrättslagen; annat myndighetsmaterial kan vara skyddat.
5. **Rör inte genererade filer.** `THIRD_PARTY_NOTICES.md` och paketens `LICENSE.txt` genereras av `build` från `upstream` i `metadata.yaml`.
6. **Besluta inte åt ägaren.** Licensval, varumärkespolicy och publicering beslutas av förvaltningsgruppen.

## Arbetsgång

1. **Identifiera materialet:** repo, sökväg, commit-SHA (40 tecken), avsedd användning (kopiering, bearbetning, inspiration/metodreferens) och vilken skill det gäller.
2. **Licens per nivå:** repo (API och fil), skillmapp, enskilda filer (filhuvuden, SPDX-License-Identifier), inbäddat tredjepartsmaterial (bilder, citat, mallar, datafiler). Notera om licensen ändrats mellan commits.
3. **Rättigheter och villkor:** modifiering, spridning, attribution, ändringsmärkning, NOTICE, copyleft, NC, varumärken, patentvillkor. Se `references/licensmatris.md`.
4. **Bedöm förenlighet** med målskillens licens (normalt CC-BY-4.0; scripts Apache-2.0).
5. **Fyll i mallen** `docs/mallar/licensgranskning.md` och spara som `skills/<kat>/<id>/reviews/license-<ÅÅÅÅ-MM-DD>.md`.
6. **Åtgärder vid godkänd bearbetning:** `upstream`-post (`relation: adapted`, commit, SPDX-licens), ändringsmärkning i bearbetade filer, NOTICE-innehåll oförändrat i `NOTICE.txt` (byggsystemet hanterar inte NOTICE automatiskt – flagga till förvaltaren), kör `.venv/bin/python -m tooling.skillverket build` så att attribution genereras, och `validate`.
7. **Vid "endast inspiration":** `relation: inspiration` eller `method-reference`, och kontrollera att ingen text eller unik struktur har kopierats.

## Utan verktyg

Utan `gh` eller filåtkomst: granska det som användaren visar, säg vilka nivåer som inte kunnat kontrolleras och ge kommandona (`gh api repos/O/R/license`, `gh api "repos/O/R/contents/PATH/LICENSE.txt?ref=SHA" --jq .content | base64 --decode`). Ge ingen slutsats "får användas" på okontrollerat underlag.

## Leverans

Ifylld licensgranskning med slutsats, motivering per kontrollpunkt, åtgärdslista och öppna frågor till förvaltare/jurist. Vid enkla frågor räcker ett kort svar med regel och källa.

## Kvalitetskontroll

- [ ] SPDX-id och var licensen lästes (API/fil, commit).
- [ ] Alla nivåer kontrollerade eller uttryckligen okontrollerade.
- [ ] Copyleft, NC och avsaknad av licens hanterade enligt reglerna.
- [ ] Attribution och NOTICE-krav omsatta i åtgärder.
- [ ] Osäkerheter lyfta till människa.

## Mänsklig granskning

Förvaltaren godkänner varje slutsats "får användas" innan material förs in. Vid tveksamhet om verkshöjd, licenskompatibilitet, varumärken eller myndighetsmaterial: jurist. Ändrad licens för en skill är förvaltningsgruppens beslut.

## Referensfiler

- `references/licensmatris.md` – vad vanliga licenser tillåter och kräver i Skillverket. Läs i steg 3–4.
- `examples/exempel.md` – tre korta granskningar.
