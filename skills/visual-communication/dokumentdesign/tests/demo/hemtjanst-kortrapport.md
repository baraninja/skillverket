---
title: Kostnaden för hemtjänsten i sex kommuner
subtitle: Kortrapport med nyckeltal ur Kolada 2019–2025
document_type: Kortrapport
organisation: AI-verkstaden (demonstration)
author: AI-verkstaden
date: 2026-12-08
keywords: hemtjänst, Kolada, kortrapport
expression: vetenskaplig
cover: ja
toc: nej
---

# Sammanfattning

Kostnaden per hemtjänsttagare i äldreomsorgen har ökat i fem av sex jämförda kommuner mellan 2019 och 2025. I riket ökade den från 291 till 385 tusen kronor.[^1] Linköping sticker ut med ett värde som är mer än dubbelt så högt som övriga kommuners, vilket behöver kontrolleras innan det används i en jämförelse.

:::faktaruta Om nyckeltalen
Rapporten använder två nyckeltal ur Kolada, hämtade 2026-12-08 via Kolada API v3.
- N21006 Kostnad hemtjänst äldreomsorg, kronor per hemtjänsttagare
- N21826 Beviljade hemtjänsttimmar per hemtjänsttagare och månad (65+, timregistrerade)
- Tidsseriebrott 2020/2021: antalet hemtjänsttagare räknas från 2021 som en kommunindividuell median
:::

# Kostnad per hemtjänsttagare

Tabell: Kostnad hemtjänst äldreomsorg, tusen kronor per hemtjänsttagare
| Kommun | 2019 | 2025 | Förändring (%) |
|---|---|---|---|
| Jönköping | 274 | 411 | 50 |
| Linköping | 228 | 790 | 246 |
| Norrköping | 271 | 353 | 30 |
| Uppsala | 257 | 317 | 23 |
| Västerås | 250 | 334 | 34 |
| Örebro | 364 | 336 | -8 |
| Riket | 291 | 385 | 33 |
Egen bearbetning av data från Kolada (RKA), nyckeltal N21006: avrundat till tusen kronor.

```diagram
{"chart": "bar", "caption": "Kostnad per hemtjänsttagare 2025, tusen kronor",
 "categories": ["Linköping", "Jönköping", "Riket", "Norrköping", "Örebro", "Västerås", "Uppsala"],
 "series": [{"name": "2025", "values": [790, 411, 385, 353, 336, 334, 317]}],
 "highlight": "Riket", "unit": "tusen kronor", "decimals": 0, "height_cm": 7,
 "source": "Kolada (RKA), N21006. Egen bearbetning.",
 "alt": "Liggande stapeldiagram. Kostnad per hemtjänsttagare 2025 i tusen kronor: Linköping 790, Jönköping 411, riket 385, Norrköping 353, Örebro 336, Västerås 334 och Uppsala 317."}
```

## Beviljade timmar

Antalet beviljade timmar per hemtjänsttagare och månad varierar mer mellan kommunerna än över tid. Örebro låg på drygt 49 timmar både 2019 och 2025, medan Linköping minskade från 30 till 22 timmar. För Norrköping saknas värde för 2025.

> Ett nyckeltal är en signal att ställa frågor om, inte ett svar i sig. -- Demonstrationstext, AI-verkstaden

# Tolkning och förbehåll

Kolada anger att kostnadsmåttet bör användas med försiktighet vid jämförelser, eftersom biståndsbedömning och ambitionsnivå skiljer sig lokalt och täljare och nämnare delvis fångar olika populationer.[^2] Jämförelser över tidsseriebrottet 2020/2021 bör göras med försiktighet.

- Kontrollera Linköpings värden med kommunen innan de används.
- Redovisa alltid nyckeltalets definition tillsammans med siffran.
- Komplettera med kvalitetsmått, till exempel brukarbedömning.

[^1]: Kolada (RKA), nyckeltal N21006, kommun 0000 (riket), åren 2019 och 2025. Hämtat 2026-12-08 via https://api.kolada.se/v3/.
[^2]: Ur Koladas beskrivning av nyckeltalet N21006.
