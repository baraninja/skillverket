# Specifikationen för bygg_dashboard.py

En JSON-fil med inställningar, nyckeltal och data. Data kan ligga i specifikationen (`data`) eller i en separat fil (`data_fil`, sökväg relativt specifikationen).

## Toppnivå

| Fält | Krav | Beskrivning |
|---|---|---|
| `titel` | ja | Dashboardens rubrik |
| `underrubrik` | rekommenderas | Vad, vilka enheter och vilken period |
| `organisation` | nej | Visas ovanför rubriken. Fiktiva exempel märks "(fiktiv)" |
| `designuttryck` | nej | `institutionell`, `datadriven` (standard), `pedagogisk`, `minimalistisk`, `redaktionell` med flera (skillverket_design) |
| `profil` | nej | Organisationens egen grafiska profil från `grafisk-profil` |
| `kalla` | ja | Källrad, t.ex. "Källa: Kolada (RKA)." |
| `uppdatering` | ja | Uppdateringsrytm, t.ex. "Månadsvis, den 10:e arbetsdagen" |
| `hamtad` | rekommenderas | Datum då data hämtades |
| `enhetsnamn` | nej | Etikett för enhetsfiltret (standard "Enhet"; t.ex. "Kommun") |
| `periodnamn` | nej | Etikett för periodfiltret (standard "Period") |
| `jamforelse` | nej | Enhet som jämförs med i rutor och diagram (t.ex. "Riket") |
| `standardenhet` | nej | Enheten som visas först |
| `status_marginal` | nej | Andel av målvärdet som räknas som "nära målet" (standard 0,05) |
| `matt` | ja | Lista med nyckeltal (se nedan) |
| `data` eller `data_fil` | ja | Data i långt format |
| `noter` | nej | Allmänna noter under "Om data och kvalitet" |
| `filnamn` | nej | Namn på exporterad CSV-fil |

## Nyckeltal (`matt`)

```json
{"id": "U21468", "namn": "Nöjdhet hemtjänst", "enhet": "%", "decimaler": 0,
 "riktning": "hogre_battre", "mal": 90, "jamforbar": true,
 "beskrivning": "Andel 65+ med hemtjänst som är mycket eller ganska nöjda sammantaget.",
 "kvalitet": "Enkät; ingen mätning 2021. Små kommuner har större slumpvariation."}
```

| Fält | Beskrivning |
|---|---|
| `id` | Måttets id i data (t.ex. Koladas KPI-id) |
| `namn` | Kort namn för rutan |
| `enhet` | `%`, `kr`, `tkr`, `dagar`, `personer` … Förändringar för `%` visas i procentenheter |
| `decimaler` | Antal decimaler |
| `riktning` | `hogre_battre`, `lagre_battre` eller `ingen` |
| `mal` | Målvärde. Utelämna om inget mål finns. Ange källan i `beskrivning` eller `noter`; märk fiktiva mål |
| `jamforbar` | `false` om jämförelseenheten inte är jämförbar för måttet (t.ex. en summa över alla enheter) |
| `beskrivning` | Vad som mäts |
| `kvalitet` | Brister, brott, eftersläpning, osäkerhet |

## Data i långt format

En rad per enhet, period och mått.

CSV (semikolon eller komma; decimalkomma eller decimalpunkt):
```
enhet;period;matt;varde
Riket;2024;N15428;84,1
Västerås;2024;N15428;83,6
Västerås;2025;N15428;
```

JSON:
```json
"data": [{"enhet": "Riket", "period": "2024", "matt": "N15428", "varde": 84.1}]
```

- Tomt värde, `null` eller `..` betyder att uppgift saknas – det visas som ".." och räknas inte som noll.
- Perioder sorteras som text: använd `2025` för år och `2025-03` för månader (månader visas som "mar 2025").
- Jämförelseenheten (t.ex. Riket) är en vanlig enhet i data.

## Kommandoraden

| Flagga | Betydelse |
|---|---|
| `--out FIL` | Utfil (.html) |
| `--kontroll` | Validera data och specifikation utan att skriva fil |

Felkoder: 1 = ingen utfil angiven, 2 = fel i specifikation eller data.

## Hämta data från Kolada

Hämta värden med Koladas API (version 3) utanför skriptet – skriptet gör inga nätverksanrop – och spara dem som CSV i långt format. Använd totalvärdet (kön "T") om inte könsuppdelning är syftet. Ange KPI-id, hämtdatum och "Källa: Kolada (RKA)".
