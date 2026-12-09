# Datakällor för demografisk analys

Allmän vägledning om källor finns i `svenska-datakallor`. Här står det som är specifikt för demografi. Tabell-id gäller SCB:s Statistikdatabas och PxWebApi 2 (kontrollerade 2026-12-08). SCB delar ofta upp tabellerna i en historisk (t.ex. 1968–2024) och en ny från referensår 2025 – hämta båda och kontrollera att definitionerna är desamma.

## Befolkningsstatistik (SCB, BE0101, officiell statistik)

| Uppgift | Tabeller | Anmärkning |
|---|---|---|
| Folkmängd 31 december per ålder och kön | TAB638 (1968–2024), TAB5557 (2025) | Ettårsklasser 0–99 och 100+; civilstånd summeras |
| Döda per ålder och kön | TAB960 (1968–2024), TAB6757 (2025) | Ålder uppnådd under året |
| Födda efter moderns ålder och barnets kön | TAB1264 (1968–2024), TAB6401 (2025) | Moderns ålder –14, 15–48, 49+ och uppgift saknas |
| Flyttningar per ålder och kön | TAB1212 (1997–2024), TAB6640 (2025) | Inrikes in- och utflyttningar, invandringar, utvandringar |
| Komponenter per helår | TAB5169 (2000–2024), TAB6481 (2025–) | Folkmängd, födda, döda, flyttningar per kategori, justeringspost |
| Demografisk försörjningskvot | TAB4642 (2000–2025) | Totalt, unga 0–19, äldre 65+ per 100 i åldern 20–64 |
| Summerad fruktsamhet per region | TAB4805 | Använd för kontroll av egna fruktsamhetstal |

**Röjandeskydd från 2025.** SCB tillför från referensår 2025 en liten kontrollerad slumpmässig osäkerhet i alla redovisade uppgifter (Cell Key Method). Totaler är därför inte alltid lika med summan av delarna, och summerade delar får större osäkerhet. För små kommuner märks det: summan av ettårsklasserna kan avvika med tiotals personer från publicerad folkmängd. Hantera det genom att kalibrera åldersfördelningen till publicerad total (`totaler` i specifikationen) och redovisa resten.

**Indelning.** Kommunkoder är fyra tecken (spara som text). Indelningsändringar sedan 1992 finns i `kartvisualisering`. Kontrollera att tidsserien avser samma geografi.

## Framskrivningar (SCB, BE0401)

| Uppgift | Tabeller | Anmärkning |
|---|---|---|
| Riksframskrivning 2026 – folkmängd per ålder och kön | TAB5974 (2026–2120) | Officiell statistik; publicerad 2026-04-16 |
| Riksframskrivning – översikt över födda, döda, migration | TAB4161 | |
| Regional framskrivning för län och kommuner 2024–2070 | TAB698 (per ålder och kön, även födda, döda, flyttningar), TAB694 (översikt) | Publicerad 2024-06-11, görs vart tredje år, inte officiell statistik, utan hänsyn till bostadsbyggande |

## API-anrop (PxWebApi 2)

Bas-URL: `https://statistikdatabasen.scb.se/api/v2/`. Metadata: `GET tables/TAB5557/metadata?lang=sv`. Data med POST:

```json
POST tables/TAB5557/data?lang=sv&outputFormat=json-stat2
{"selection": [
  {"variableCode": "Region", "valueCodes": ["2180"]},
  {"variableCode": "Civilstand", "valueCodes": ["SC"]},
  {"variableCode": "Alder", "valueCodes": ["0", "1", "…", "99", "100+1"]},
  {"variableCode": "Kon", "valueCodes": ["1", "2"]},
  {"variableCode": "ContentsCode", "valueCodes": ["000007ME"]},
  {"variableCode": "Tid", "valueCodes": ["2025"]}]}
```

Kontrollera koderna i metadata – de skiljer sig mellan gamla och nya tabeller (t.ex. `100+` mot `100+1`, `1+2` mot `TotSa`). API:t har en gräns för antal celler per anrop och antal anrop per tidsenhet; dela upp stora uttag. Spara tabell-id, uttagsdatum och bearbetning i specifikationen.

## Täckningsgrader (Kolada, RKA)

| Verksamhet | Nyckeltal | Anmärkning |
|---|---|---|
| Förskola | N11801 Barn 1–5 år inskrivna i förskola och pedagogisk omsorg, andel (%) | N11800 = endast förskola |
| Hemtjänst | N21704 Invånare 80+ med hemtjänst i ordinärt boende, andel (%) | Antal: N21705 |
| Särskilt boende | N23801 Invånare 80+ i särskilt boende, andel (%) | Antal: N23806 |
| Äldreomsorg samlat | N20892 Invånare 80+ i särskilt boende eller med hemtjänst, andel (%) | |

Kolada-API: `https://api.kolada.se/v3/data/kpi/N23801/municipality/2180?from_period=2015`. Saknade värden (status Missing eller Privacy) är inte noll – använd t.ex. länets eller rikets nivå som tydligt märkt alternativ. Källangivelse: "Källa: Kolada (RKA)".

## Övrigt

- **DeSO och RegSO** (SCB) för delområden – se `svenska-datakallor`.
- **Kommunens egen befolkningsprognos** – fråga efter rapporten och antagandena (bostadsbyggnadsprogram, flyttmönster, prognosår).
