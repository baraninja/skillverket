# Bidra till Skillverket

Tack för att du vill bidra! Skillverket ska kunna utvecklas gemensamt av kommuner, regioner, myndigheter, forskare och andra. Du behöver inte kunna programmera: verksamhetskunskap, testfall och metodgranskning är minst lika värdefulla som kod.

Steg-för-steg-guider finns i [docs/bidra/](docs/bidra/): första bidraget, bidra utan att programmera, ny skill, anpassa en skill, testa en skill och dela skills från din organisation. Ärenden och pull requests får skrivas på engelska (*issues and pull requests in English are welcome*).

## Sätt att bidra

| Du vill … | Gör så här |
|---|---|
| Föreslå en ny skill | Öppna ett ärende med mallen **Ny skill**. Beskriv verksamhetsbehovet, målgruppen och vilka metodkällor som finns. |
| Rapportera ett fel | Mallen **Felrapport**. Ange skill, plattform, vad du frågade och vad som blev fel. Klistra inte in personuppgifter eller sekretessbelagd information. |
| Förbättra en skill | Pull request. Höj versionen och lägg till en rad i `changelog`. |
| Bidra med testfall | Lägg till fall i `tests/cases.yaml`. Använd syntetiska eller offentliga data. |
| Granska metodik | Mallen **Metodgranskning** (`docs/mallar/metodgranskning.md`). Mänsklig granskning är det som saknas mest. |
| Föreslå eller förbättra en metod i Metodbiblioteket | Ändra eller lägg till `methods/<id>.yaml` (svenska och engelska) och, vid behov, en metodskill i `skills/method-library/`. Följ [författarguiden](docs/metodbibliotek/authoring-guide.md) (engelska). Rättelser av citat, attributioner och kunskapsgrund är särskilt välkomna. |
| Föreslå en källa | Lägg till `sources/<id>.yaml` eller öppna ett ärende med mallen **Ny källa**. |
| Rapportera ett plattformstest | Mallen **Plattformstest**. Ange plattform, version och vad som fungerade. |
| Rapportera en säkerhetsbrist | Se [SECURITY.md](SECURITY.md). Inte i öppna ärenden. |

## Arbetsgång för pull requests

1. Skapa en gren från `main`: `skill/<id>`, `fix/<beskrivning>` eller `docs/<beskrivning>`.
2. Följ [docs/skillstandard.md](docs/skillstandard.md) och [docs/forfattarguide.md](docs/forfattarguide.md).
3. Kör lokalt:
   ```bash
   .venv/bin/python -m tooling.skillverket validate
   .venv/bin/python -m tooling.skillverket build
   .venv/bin/python -m pytest tests
   ```
4. Checka in de genererade filerna (`plugins/`, `skill-plugins/`, `.claude-plugin/`, `.agents/`, `UPSTREAM_SOURCES.md`, `THIRD_PARTY_NOTICES.md`, `docs/katalog.md`, `docs/kompatibilitet.md`). CI kontrollerar att de är i synk.
5. Gör små, avgränsade commits med beskrivande meddelanden.
6. Fyll i PR-mallen. Ange om ändringen påverkar metodinnehåll, källor, licenser eller säkerhet.

## Granskning och godkännande

Alla ändringar granskas innan de förs in i `main`:

- **Strukturell granskning** sker automatiskt i CI.
- **Metodgranskning** krävs för ny eller ändrad metodik. Granskaren ska ha relevant ämneskompetens.
- **Licensgranskning** krävs när externt material används (`docs/mallar/licensgranskning.md`).
- **Säkerhetsgranskning** krävs för scripts, externa beroenden och skills med riskklass hög (`docs/mallar/sakerhetsgranskning.md`).

Statusnivåer och vad som krävs för varje nivå beskrivs i [docs/kvalitetssystem.md](docs/kvalitetssystem.md).

## Externt material

- Kopiera aldrig innehåll utan att licensen är kontrollerad och dokumenterad.
- Material utan licens får inte kopieras eller bearbetas. Skriv en självständig implementation.
- CC BY-SA och NonCommercial-material får inte blandas in i skills som licensieras CC BY 4.0.
- Ange externa källor i `upstream` i `metadata.yaml` med repository, sökväg, commit och licens.

## Upphovsrätt för bidrag

Genom att bidra intygar du att du har rätt att lämna bidraget och att det får licensieras under projektets licenser: CC BY 4.0 för innehåll och Apache-2.0 för kod. Nya kodfiler ska börja med `SPDX-License-Identifier: Apache-2.0`. Projektet använder [Developer Certificate of Origin 1.1](https://developercertificate.org/) (DCO): signera varje commit med `git commit -s`. Raden `Signed-off-by` intygar att du har rätt att lämna bidraget enligt DCO. Om du bidrar i tjänsten ska din arbetsgivare ha godkänt det.

## Uppförandekod

Alla som deltar följer [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
