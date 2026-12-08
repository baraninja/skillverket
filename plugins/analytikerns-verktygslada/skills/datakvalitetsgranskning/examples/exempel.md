# Exempel: Hemtjänstdata inför en kostnadsjämförelse

*Syntetiskt exempel. Kommuner och värden är fiktiva. Profileringen nedan är framtagen genom att faktiskt köra `scripts/profilera.py` på testfilen `tests/fixtures/hemtjanst-kommuner.csv`. Kommunkoderna i filen är bara formatexempel och hör inte ihop med de fiktiva kommunnamnen.*

## Uppdraget

> En controller i Norrby kommun har sammanställt en CSV-fil med hemtjänstuppgifter för sex kommuner 2024–2025 (brukare, timmar per brukare, kostnad, andel nöjda) från Kolada och egna förfrågningar. Kommunstyrelsen vill ha en jämförelse av kostnad per brukare som underlag för budget 2027.

## Hur skillen hanterar det

**1. Analysfråga.** Jämföra kostnad per brukare mellan kommuner och över två år. Rangordning ska presenteras för politiker → höga krav på jämförbarhet.

**2. Profilering (skriptet kört).**

```bash
python scripts/profilera.py tests/fixtures/hemtjanst-kommuner.csv --key kommunkod ar
```

Utdrag ur rapportens varningar:
- `kommunkod`: värden under 1000 – inledande nollor kan ha tappats (0180 → 180).
- 1 helt identisk rad och 1 dubblerad nyckel (0560 / 2025).
- `timmar_per_brukare`: 2 värden som ofta används som felkoder (999), 1 värde med decimalkomma ("32,8"), extremvärden.
- `andel_noja`: 3 saknade värden markerade med ".." (2) och "-" (1).
- `antal_brukare`: 2 celler med värden 1–4.
- `rapportdatum`: 1 datum i framtiden.

**3. Manuell granskning av det skriptet inte ser.**
- Sjöstad förekommer med två olika koder (180 och 1480). Antingen är 180 fel kod eller så är raderna olika kommuner – måste kontrolleras mot SCB:s kodlista.
- Älvdala har 3–4 brukare men en kostnad på drygt 2 miljoner kronor. Uppgiften kan vara korrekt, men kostnad per brukare för så få personer är mycket känslig för enskilda ärenden och kan röja uppgifter om enskilda.
- Ekebys värde 259,0 timmar per brukare 2025 är tio gånger högre än 2024 (26,0) – sannolikt ett inläsnings- eller registreringsfel (25,9?).
- Kostnadsuppgifter från "egna förfrågningar" kan ha olika avgränsningar (t.ex. med eller utan hemsjukvård, overhead). Metadata saknas.

**4. Kvalitetslogg (utdrag).**

| Nr | Dimension | Fynd | Påverkan | Åtgärd |
|---|---|---|---|---|
| 1 | Giltighet | Kommunkod 180 saknar inledande nolla; Sjöstad har två koder | Hög | Kontrollera mot SCB:s kodlista, rätta i källfilen |
| 2 | Unikhet | Bergslunda 2025 förekommer två gånger | Medel | Ta bort dubbletten efter kontroll med dataägaren |
| 3 | Korrekthet | 999 timmar (felkod?) och 259,0 timmar (decimalfel?) | Hög | Begär rättade uppgifter |
| 4 | Jämförbarhet | Kostnadsavgränsning okänd för egna förfrågningar | Hög | Ta fram gemensam definition eller använd endast Kolada-nyckeltal |
| 5 | Röjanderisk | 3–4 brukare i Älvdala | Medel | Redovisa inte kostnad per brukare för Älvdala; slå ihop eller utelämna |
| 6 | Saknade värden | Andel nöjda saknas för Älvdala och Kustby 2025 | Låg (för kostnadsfrågan) | Redovisa som saknat, inte noll |

**5. Lämplighetsbedömning.**

> **Inte lämpliga för en rangordning av kostnad per brukare i nuvarande skick.** De allvarligaste problemen är okänd och troligen olika kostnadsavgränsning mellan kommunerna, uppenbara registreringsfel i timmar och en kommun med så få brukare att nyckeltalet blir både instabilt och röjande. Data kan bli **lämpliga med förbehåll** om (1) kostnaderna hämtas med gemensam definition, t.ex. Koladas nyckeltal för kostnad hemtjänst, (2) felaktiga värden rättas av dataägarna och (3) kommuner med mycket få brukare redovisas sammanslaget. Även då bör skillnader redovisas som ungefärliga och inte som en exakt rangordning.

## Mänsklig granskning
Controllern stämmer av fynd 1–4 med respektive kommuns kontaktperson. En analytiker granskar lämplighetsbedömningen innan underlaget går till kommunstyrelsen.
