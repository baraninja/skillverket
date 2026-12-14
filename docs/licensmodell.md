# Licensmodell

**Beslutad 2026-12-09: modell A.** Underlaget finns i [licensforslag.md](licensforslag.md) och [research/licensunderlag.md](research/licensunderlag.md). Repositoryt är fortfarande privat. Att publicera det är ett separat beslut.

| Del | Licens | Omfattar |
|---|---|---|
| Programkod | **Apache-2.0** | `tooling/`, `skills/*/scripts/`, `shared/scripts/`, `tests/`, webbplatsens CSS och JavaScript, CI. Varje kodfil har huvudet `SPDX-License-Identifier: Apache-2.0`, och `skillverket validate` stoppar kodfiler utan det. |
| Innehåll | **CC BY 4.0** | SKILL.md, `references/`, mallar, exempel, testfall, dokumentation, `sources/` och galleriets texter. Licensen anges per skill i `license` i `metadata.yaml` och SKILL.md. |
| Data | **Källans villkor** | `shared/assets/geodata/` (SCB, CC0) och värden i galleriet (SCB CC0, Kolada enligt Koladas villkor). Projektets licenser omfattar inte datan. Se [NOTICE](../NOTICE). |
| Bidrag | **DCO 1.1** | Alla commits signeras med `git commit -s`. Se [CONTRIBUTING.md](../CONTRIBUTING.md). |
| Författarporträtt | **Alla rättigheter förbehållna** | Bilderna i `insights/authors/`. De omfattas inte av CC BY 4.0 och får inte återanvändas utan personens tillstånd. Artiklarnas texter och figurer i `insights/` omfattas av CC BY 4.0. |
| Namn och logotyp | **Varumärkespolicy** | Ingår inte i licenserna. Se [varumarkespolicy.md](varumarkespolicy.md). |

## Varför modell A

- Digg rekommenderar CC BY 4.0 för upphovsrättsskyddat material och en tillåtande licens som Apache-2.0 när både öppen och sluten vidareutveckling ska vara möjlig. Skills ska kunna byggas in i M365-paket och leverantörers lösningar.
- Apache-2.0 hellre än MIT på grund av patentlicensen och NOTICE-mekanismen. Samma uppdelning används av Agent Skills-specifikationen.
- Alla beroenden har tillåtande licenser.

## Så syns licensen i paketen

- Varje byggd skill får en `LICENSE.txt`. Den anger CC BY 4.0 för innehållet och, om skillen innehåller kod, Apache-2.0 för koden. Båda licenstexterna följer då med.
- Plugin-manifesten anger `CC-BY-4.0 AND Apache-2.0`.
- `licenses.json` i varje release beskriver modellen maskinläsbart.

## Vad som kan tas in

- **Kan tas in:** MIT, Apache-2.0, BSD, CC BY 4.0 och CC0, med attribution i `THIRD_PARTY_NOTICES.md` och paketets `LICENSE.txt`. Apache-2.0-material kräver att ändringar anges och att eventuell NOTICE följer med.
- **Kan inte tas in** utan att skillens licens ändras: CC BY-SA och GPL/AGPL. CC BY-NC och material utan licens tas inte in alls.

## Offentliga organisationers bidrag

Anställda som bidrar i tjänsten behöver arbetsgivarens godkännande. Myndigheters material är i regel upphovsrättsskyddat. Undantaget i 9 § upphovsrättslagen gäller bara författningar, beslut och vissa andra handlingar.
