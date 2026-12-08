# Profileringsrapport: hemtjanst-kommuner.csv

Skapad 2026-12-08 med `profilera.py` (pandas 3.1.2). Maskinell profilering – bedömningen av lämplighet görs av människa.

## Översikt

| Egenskap | Värde |
|---|---|
| Fil | hemtjanst-kommuner.csv |
| Format | CSV |
| Teckenkodning | utf-8-sig |
| Avgränsare | automatiskt identifierad |
| Rader (exkl. rubrikrad) | 13 |
| Kolumner | 9 |
| Decimaltecken som antagits | . |
| Gräns för små tal | värden 1–4 flaggas |

## Kolumner och saknade värden

Saknade = tomma celler + dolda markeringar (t.ex. '..', '-', 'saknas').

| Kolumn | Tolkad typ | Ifyllda | Saknade | Andel saknade | Unika | Exempel |
|---|---|---|---|---|---|---|
| kommunkod | numerisk | 13 | 0 | 0 % | 7 | 0180, 180, 1480 |
| kommun | text | 13 | 0 | 0 % | 6 | Norrby, Sjöstad, Älvdala |
| ar | numerisk | 13 | 0 | 0 % | 2 | 2024, 2025 |
| kommungrupp | text | 13 | 0 | 0 % | 5 | Storstad, Större stad, Landsbygdskommun |
| antal_brukare | numerisk | 13 | 0 | 0 % | 12 | 1520, 1588, 640 |
| timmar_per_brukare | numerisk | 13 | 0 | 0 % | 12 | 28.4, 29.1, 31.0 |
| kostnad_tkr | numerisk | 12 | 1 | 7,7 % | 11 | 412000, 431500, 188200 |
| andel_noja | numerisk | 10 | 3 | 23,1 % | 10 | 81, 79, 84 |
| rapportdatum | datum | 13 | 0 | 0 % | 3 | 2025-03-01 – 2027-01-15 |

### Dolda markeringar för saknat eller skyddat värde

Kontrollera i metadata vad markeringarna betyder (t.ex. sekretess, uppgift saknas, noll). Behandla dem aldrig som noll.

| Kolumn | Markering (antal) |
|---|---|
| andel_noja | '..' (2), '-' (1) |

## Dubbletter

| Kontroll | Resultat |
|---|---|
| Helt identiska rader (utöver första förekomst) | 1 |
| Rader med samma nyckel (kommunkod, ar) | 1 |
| Exempel på dubblerade nycklar | 0560 / 2025 |

## Numeriska kolumner

| Kolumn | Antal | Medel | Std | Min | Median | Max | Negativa | Nollor | Extremvärden |
|---|---|---|---|---|---|---|---|---|---|
| kommunkod | 13 | 930,77 | 857,56 | 180 | 560 | 2 580 | 0 | 0 | 0 |
| ar | 13 | 2 024,54 | 0,52 | 2 024 | 2 025 | 2 025 | 0 | 0 | 0 |
| antal_brukare | 13 | 431,62 | 537,89 | 3 | 210 | 1 588 | 0 | 0 | 0 |
| timmar_per_brukare | 12 | 212,72 | 372,97 | 26 | 32,15 | 999 | 0 | 0 | 2 |
| kostnad_tkr | 12 | 111 541,67 | 152 576,33 | 2 100 | 49 850 | 431 500 | 0 | 0 | 2 |
| andel_noja | 10 | 80,90 | 3,35 | 77 | 80,50 | 88 | 0 | 0 | 0 |

## Varningar att följa upp

- `kommunkod`: ser ut som en kod (t.ex. kommunkod) men har värden under 1000 – inledande nollor kan ha tappats (0180 → 180).
- `kommungrupp`: 1 värden har inledande eller avslutande mellanslag.
- `kommungrupp`: kategorier som bara skiljer sig i skiftläge eller mellanslag: ['pendlingskommun'].
- `antal_brukare`: 2 celler med värden 1–4. Om kolumnen är antal personer kan det finnas röjanderisk vid publicering.
- `timmar_per_brukare`: 1 värden kunde inte tolkas som tal, t.ex. ['32,8'].
- `timmar_per_brukare`: värden med decimalkomma hittades – kontrollera --decimal.
- `timmar_per_brukare`: 2 extremvärden (utanför kvartil ± 3 × IQR) – kontrollera, ta inte bort automatiskt.
- `timmar_per_brukare`: 2 värden som ofta används som felkoder (t.ex. 99, 999, -9).
- `kostnad_tkr`: 2 extremvärden (utanför kvartil ± 3 × IQR) – kontrollera, ta inte bort automatiskt.
- `rapportdatum`: 1 datum ligger i framtiden.
- 1 helt identiska rader – kontrollera om de är verkliga upprepningar eller inläsningsfel.

## Detta har skriptet inte bedömt

- Om värdena är korrekta i förhållande till verkligheten (kräver jämförelse med källa).
- Definitioner, populationsavgränsning, klassificeringsbyten och jämförbarhet över tid.
- Bortfallets mekanism (MCAR, MAR, MNAR) och täckningsfel.
- Om data är lämpliga för analysfrågan – det görs i skillens lämplighetsbedömning.

