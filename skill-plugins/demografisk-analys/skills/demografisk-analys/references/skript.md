# Skripten – specifikationer, kommandon och utdata

## Innehåll

1. Gemensamt
2. komponenter.py
3. struktur.py
4. framskrivning.py
5. behov.py
6. Diagram via avancerade-diagram

## 1. Gemensamt

- Kör från skillens mapp: `python scripts/<skript>.py spec.json --out fil.xlsx --out fil.png`. Ändelsen styr formatet: `.xlsx` (openpyxl), `.csv` (semikolon, decimalkomma, UTF-8 med BOM för svensk Excel), `.png`/`.pdf` (matplotlib).
- `--kontroll` räknar och skriver ut sammanfattning och varningar utan att skriva filer. `--help` visar alla flaggor.
- Felkod 2 = fel i specifikationen (meddelandet säger vad som saknas).
- Befolkning anges per kön som listor: `{"man": [...], "kvinnor": [...]}` med 101 värden (0, 1, …, 99, 100+) eller femårsklasser (0–4, …, öppen sista klass).
- `designuttryck` (standard `institutionell`) väljer färger och typsnitt från `skillverket_design`.
- Lägg `kalla` (källrad i diagrammet) och `datakalla` (tabell-id, hämtdatum, bearbetning) i varje specifikation.

## 2. komponenter.py

```json
{"omrade": "Exempelkommun", "titel": "…", "kalla": "Källa: SCB …",
 "data": {"ar": [2020, 2021, …], "folkmangd": […], "fodda": […], "doda": […],
          "inrikes_inflyttning": […], "inrikes_utflyttning": […], "invandring": […], "utvandring": […],
          "justering": […]},
 "perioder": [{"namn": "2011–2020", "fran": 2011, "till": 2020}],
 "vattenfall_period": {"fran": 2015, "till": 2025}}
```

Folkmängd avser 31 december; första året används bara som utgångsläge. `null` = saknat värde (året hoppas över). Utdata: tabell per år (komponenter, tal per 1 000, oförklarad rest), perioder, kontroller; diagram med staplade komponenter och folkökningen som punkt. `--diagramspec MAPP` skriver `vattenfall.json`.

## 3. struktur.py

```json
{"omrade": "…", "aldersindelning": 1, "basar": 2025,
 "befolkning": {"2025": {"man": […], "kvinnor": […], "typ": "utfall"},
                "2035": {"man": […], "kvinnor": […], "typ": "framskrivning", "kalla": "SCB:s regionala framskrivning 2024"}},
 "aldersgrupper": [{"namn": "0–5 år", "fran": 0, "till": 5}, {"namn": "80 år och äldre", "fran": 80, "till": null}],
 "forsorjning": {"unga_till": 19, "aldre_fran": 65},
 "publicerad": {"namn": "SCB TAB4642", "total": {"2025": 76.8}, "unga": {…}, "aldre": {…}},
 "jamforelse_kvot": {"namn": "Riket", "total": {"2025": 77.0}}}
```

`typ` är obligatorisk per år. Åldersgrupper måste följa klassgränserna. Utdata: åldersgrupper, index (basår = 100), försörjningskvot, medelålder, andel 80+, kontroll mot publicerade värden; diagram med försörjningskvot (publicerad serie och framskrivning skrafferad) och index per åldersgrupp. `--diagramspec` skriver `befolkningspyramid.json`.

## 4. framskrivning.py

```json
{"omrade": "…", "startar": 2025, "slutar": 2040, "aldersindelning": 1,
 "underlag": {"ar": [2021, …, 2025],
              "befolkning": {"2020": {"man": […], "kvinnor": […]}, …, "2025": {…}},
              "totaler": {"2025": {"man": 52110, "kvinnor": 52000}},
              "doda": {"2021": {"man": […], "kvinnor": […]}, …},
              "fodda": {"2021": {"moderns_alder_fran": 15, "antal": [35 värden 15–49], "okand": 0, "pojkar": 470, "flickor": 440}, …},
              "inrikes_inflyttning": {…}, "inrikes_utflyttning": {…}, "invandring": {…}, "utvandring": {…}},
 "referens": {"ar": […], "befolkning": {…}, "doda": {…}, "fodda": {…}},
 "skattning": {"dodlighet": "referens_smr", "fruktsamhet": "egen", "utjamning": 3},
 "scenarier": [{"namn": "Huvudalternativ", "bas": true, "dodlighet": {"2025": 1.0, "2040": 0.8}, "beskrivning": "…"},
               {"namn": "Färre inflyttare", "inrikes_inflyttning": 0.95},
               {"namn": "Bostadsbyggande", "extra_inflyttning": {"2027": 150, "2028": 150}}],
 "aldersgrupper": […],
 "historik": {"ar": […], "folkmangd": […]},
 "jamforelser": [{"namn": "SCB:s regionala framskrivning 2024", "kortnamn": "SCB regional 2024", "befolkning": {"2025": {…}, "2040": {…}}},
                 {"namn": "Riket, SCB 2026", "befolkning": {…}, "endast_index": true}]}
```

- Underlaget behöver folkmängd året före första skattningsåret (nämnare). Händelser avser ålder uppnådd under året.
- Scenarienycklar (tal eller tidsbana `{år: värde}` med linjär interpolation): `fruktsamhet`, `tfr` (målnivå för summerad fruktsamhet), `dodlighet`, `inrikes_inflyttning`, `invandring`, `inrikes_utflyttning`, `utvandring` (faktorer) och `extra_inflyttning` (personer per år, fördelade som inrikes inflyttare).
- I stället för `underlag` kan färdiga `antaganden` och `startbefolkning` anges (samma struktur som skriptet skriver till Excel).
- `aldersindelning: 5` aggregerar till femårsklasser och framskriver i femårssteg (slutår måste ligga hela femårssteg från startår).
- Utdata xlsx: Sammanfattning, Åldersgrupper (med försörjningskvot), Komponenter, Antaganden per ålder, Per ålder, Jämförelse, Kontroller. CSV i lång form (`scenario;ar;kon;alder;antal;typ`) som `behov.py` kan läsa. Diagram: folkmängd med historik, scenarier och jämförelse samt förändring per åldersgrupp mot SCB. `--diagramspec` skriver `befolkningspyramid.json` och `scenarier.json`.

## 5. behov.py

```json
{"befolkning": {"framskrivning": "framskrivning.json", "scenarier": ["Huvudalternativ", "Färre inflyttare"]},
 "verksamheter": [
   {"namn": "Förskola", "aldrar": [1, 5], "tackningsgrad": 0.886, "enhet": "barn", "kalla": "Kolada N11801, 2025",
    "alternativ": [{"namn": "Rikets nivå", "tackningsgrad": 0.873}], "utfall": {"2025": 4480}},
   {"namn": "Särskilt boende 80+", "aldrar": [80, null], "tackningsgrad": {"2025": 0.13, "2040": 0.113}},
   {"namn": "Förskola per ålder", "aldrar": [1, 5], "tackningsgrad": {"per_alder": {"1": 0.75, "2": 0.9, "3": 0.93, "4": 0.94, "5": 0.94}}}]}
```

Befolkningen kan också vara `{"csv": "befolkning.csv"}` (från framskrivning.py) eller `{"ar": {"2025": {"man": […], "kvinnor": […]}}}`. Täckningsgrad anges som andel 0–1. Första scenariot är huvudlinjen; övriga visas som band. Utdata: sammanfattning och per år i xlsx/csv, småmultiplar i png/pdf.

## 6. Diagram via avancerade-diagram

`--diagramspec` skriver specifikationer i `avancerade-diagram`s format (befolkningspyramid, scenarier, vattenfall). Kör dem med den skillens `scripts/diagram.py` för SVG, interaktiv HTML eller PDF. Kontrollera rubriken – den föreslagna rubriken är neutral och bör skrivas om till budskapet.
