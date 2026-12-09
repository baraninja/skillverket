# Geodata och områdeskoder

Härledda från officiella källor med `python -m tooling.skillverket geodata`. Generativ AI får aldrig hitta på eller justera gränser, koder eller värden; filerna ska alltid kunna återskapas från källan.

| Fil | Innehåll | Källa och villkor |
|---|---|---|
| `kommuner.json`, `lan.json` | Förenklade gränser för kommuner och län | SCB, Digitala gränser – CC0 1.0. SCB:s förbehåll: gränserna är inte avsedda för exakta analyser. |
| `la-omraden-2024.json` | Lokala arbetsmarknader 2024 | SCB – CC0 1.0 |
| `kodandringar.csv` | Kommunkodsändringar över tid | SCB – CC0 1.0 |
| `omradeskoder.csv` | Kommun- och länskoder, namn, LA-kod, kommungrupp och DEGURBA | SCB:s kodlistor och kodkopplingar – CC0 1.0. Kommungruppsindelningen (2023) är SKR:s, via SCB. Kolumnen `kolada_namn` kommer från Kolada (RKA) och följer Koladas villkor. |

Källangivelse när uppgifterna återges: "Källa: SCB" (oförändrade), "Egen bearbetning av data från SCB" (bearbetade). Kommungrupper: "Kommungruppsindelning: SKR (2023)". Se även [NOTICE](../../../NOTICE).
