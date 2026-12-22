# Specifikationen – fält per diagramtyp

Specifikationen är en JSON-fil. Gemensamma fält ligger på toppnivå och diagramtypens data under `data`. Kör `python scripts/diagram.py spec.json --kontroll` för att validera.

## Gemensamma fält

| Fält | Krav | Beskrivning |
|---|---|---|
| `typ` | ja | `sankey`, `treemap`, `heatmap`, `kalender`, `befolkningspyramid`, `solfjader`, `scenarier`, `intervall`, `slope`, `smamultiplar`, `beeswarm`, `bump`, `vattenfall`, `linje` |
| `titel` | ja | Budskapet i en mening |
| `underrubrik` | rekommenderas | Vad som mäts, var, när och i vilken enhet |
| `kalla` | ja | "Källa: SCB, Folkmängd (TAB5890), egen bearbetning." Saknas den blir det en anmärkning |
| `fotnot` | nej | Definitioner, brott, osäkerhet, saknade värden |
| `designuttryck` | nej | `institutionell`, `minimalistisk`, `vetenskaplig`, `redaktionell`, `pedagogisk`, `illustrativ`, `kreativ`, `datadriven` (standard), `cinematisk` (mörk) |
| `profil` | nej | Grafisk profil (färger, typsnitt, palett) från `grafisk-profil`. Använd aldrig en verklig organisations profil utan att den är organisationens egen |
| `format` | nej | `decimaler`, `delare` (t.ex. 1000000 för miljoner), `suffix` (" %", " mnkr"), `prefix` |
| `bredd`, `hojd` | nej | Storlek i pixlar; varje typ har en standard |
| `alt_text` | nej | Ersätter den genererade alt-texten |
| `animera` | nej | `true` ger diskret inledande rörelse i SVG/HTML (bara om användaren inte valt reducerad rörelse) |
| `filnamn` | nej | Namn på CSV-filen som laddas ner från HTML |

Sifferformat: mellanslag som tusentalsavgränsare, decimalkomma, äkta minustecken. `"format": {"decimaler": 1, "delare": 1000, "suffix": " mdkr"}` visar 736 446 (mnkr) som "736,4 mdkr".

## Per diagramtyp

### sankey
```json
"data": {
  "noder": [{"id": "skatt", "namn": "Skatter och statsbidrag", "grupp": "fin"}, {"id": "tot", "namn": "Bruttokostnad", "farg": "#44505C"}],
  "floden": [{"fran": "skatt", "till": "tot", "varde": 736446}],
  "lankfarg": "auto", "nodbredd": 18, "mellanrum": 14, "tolerans": 0.005
}
```
Kolumner beräknas från flödenas riktning. `grupp` ger samma färg; största gruppen får första färgen. `lankfarg`: `auto` (första ledet färgas efter källnoden, övriga efter målnoden), `fran` (alltid källnoden) eller `till` (alltid målnoden).

### treemap
```json
"data": {
  "summa": 736446,
  "noder": [{"namn": "Pedagogisk verksamhet", "summa": 330000,
             "barn": [{"namn": "Grundskola", "varde": 150000}, {"namn": "Förskola", "varde": 90000}]}],
  "restpost": false, "restpost_namn": "Övrigt"
}
```
En nivå: `noder` med `varde`. Två nivåer: `barn`. `summa` per grupp och totalt kontrolleras. Är delarna mindre än gruppens summa ritas skillnaden som en egen ruta (`restpost_namn`, standard "Övrigt"); `restpost: false` stänger av det.

### heatmap
```json
"data": {
  "rader": ["Januari", "Februari"], "kolumner": [2024, 2025],
  "varden": [[9822, 9411], [8456, null]],
  "klasser": 7, "brytpunkter": null, "skala": "sekventiell", "mitt": null,
  "visa_varden": false, "rad_titel": "Månad", "skala_titel": "Antal döda",
  "annoteringar": [{"rad": "April", "kolumn": 2020, "text": "Covid-19"}]
}
```
`null` = saknat värde (skrafferad cell). `skala: divergerande` med `mitt` (t.ex. rikets värde). `brytpunkter` ersätter automatiska klassgränser.

### kalender
```json
"data": {"ar": 2025, "dagar": {"2025-01-02": 107, "2025-03-12": null}, "klasser": 6, "skala_titel": "Ärenden per dag"}
```

### befolkningspyramid
```json
"data": {
  "matt": "andel",
  "aldersgrupper": ["0–4", "5–9", "…", "100+"],
  "serier": [
    {"namn": "2025", "man": [267980, …], "kvinnor": [254300, …], "typ": "utfall"},
    {"namn": "2040", "man": […], "kvinnor": […], "typ": "overlay"}
  ],
  "vanster_namn": "Män", "hoger_namn": "Kvinnor"
}
```
Ange antal; `matt: andel` räknar andel av hela befolkningen. Om andelar anges (`andel_man`, `andel_kvinnor`) tillsammans med antal kontrolleras att de stämmer. `typ: overlay` ritas som kontur. Animering: `bildrutor` – en lista med `{namn, man, kvinnor}` – ger reglage och uppspelning i HTML; statiska format visar första rutan.

### linje
```json
"data": {
  "x": [2000, 2001, …], "y_noll": false, "y_titel": "Antal", "x_titel": null,
  "serier": [{"namn": "Födda", "varden": […], "markera": true, "lo": […], "hi": […], "intervall_namn": "80 % prognosintervall"}],
  "prognos_fran": 2025,
  "perioder": [{"fran": 2020, "till": 2021, "text": "Pandemin"}],
  "annoteringar": [{"x": 2021, "serie": "Födda", "text": "2021: 114 263 födda", "placering": "ovan"}]
}
```
`null` i `varden` ger glapp. Efter `prognos_fran` blir linjen streckad.

### scenarier
```json
"data": {
  "x": […], "historik": {"namn": "Utfall", "varden": […]},
  "scenarier": [{"namn": "Huvudalternativ", "bas": true, "varden": […]}, {"namn": "Hög invandring", "varden": […]}],
  "antaganden": "Alternativen skiljer sig bara i antagandet om invandring.",
  "y_titel": "Miljoner personer"
}
```

### solfjader
```json
"data": {
  "x": […], "historik": […], "historik_namn": "Utfall", "prognos": […], "prognos_namn": "Huvudalternativ",
  "bandtyp": "scenario",
  "band": [{"namn": "Alla alternativ", "lo": […], "hi": […], "beskrivning": "…"}, {"namn": "Låg–hög fruktsamhet", "lo": […], "hi": […]}],
  "jamforelse": [{"namn": "Framskrivning 2026", "varden": […]}],
  "y_noll": false, "y_titel": "Miljoner personer"
}
```
Banden anges från yttre till inre. `bandtyp`: `sannolikhet`, `scenario` eller `illustrativ`.

### intervall
```json
"data": {
  "kategorier": ["Uppsala", "Linköping"],
  "serier": [{"namn": "2025", "varden": [63.0, 68.1], "lo": [60.2, 65.0], "hi": [65.8, 71.2], "intervall_namn": "95 % konfidensintervall"}],
  "referens": {"namn": "Riket", "varde": 66.7}, "markera": ["Linköping"], "sortera": true, "x_noll": false, "x_titel": "Andel (%)"
}
```

### slope
```json
"data": {"perioder": ["2019", "2025"], "rader": [{"namn": "Uppsala", "fran": 86, "till": 83.7, "markera": true}], "y_noll": false}
```

### smamultiplar
```json
"data": {"x": […], "kolumner": 3, "paneler": [{"namn": "Uppsala", "varden": […]}], "referens": {"namn": "Riket", "varden": […]}, "y_noll": false}
```

### beeswarm
```json
"data": {
  "punkter": [{"namn": "Ale", "varde": 85.8, "grupp": "Pendlingskommun"}],
  "markera": ["Uppsala"], "referens": {"namn": "Riket", "varde": 85.0},
  "x_titel": "Andel nöjda (%)", "x_noll": false, "farg_per_grupp": false
}
```
Med `grupp` ritas en rad per grupp med egen median.

### bump
```json
"data": {"perioder": [2018, …], "rangordning": "fallande", "rang1_betyder": "högst kostnad",
         "serier": [{"namn": "Uppsala", "varden": […], "markera": true}]}
```
Ange värden – rangen beräknas (`rangordning: fallande` ger rang 1 till högsta värdet, `stigande` till lägsta). Färdiga rangtal kan anges i `rang` per serie.

### vattenfall
```json
"data": {
  "y_titel": "mnkr",
  "steg": [{"namn": "Budgeterat resultat", "typ": "start", "varde": 42.0},
           {"namn": "Skatteintäkter", "varde": 18.5},
           {"namn": "Försörjningsstöd", "varde": -12.0},
           {"namn": "Årets resultat", "typ": "summa", "varde": 48.5}],
  "okning_namn": "Ökning", "minskning_namn": "Minskning", "summa_namn": "Utgångsläge och summa"
}
```
`typ`: `start`, `andring` (standard) eller `summa`. Angivna summor kontrolleras mot stegen.

## Kommandoraden

| Flagga | Betydelse |
|---|---|
| `--out FIL` | Utfil; ändelsen (.svg, .html, .png, .pdf) styr formatet. Kan upprepas |
| `--kontroll` | Validera och kör integritetskontroller utan att skriva filer |
| `--alt` | Skriv ut alt-texten |
| `--typer` | Lista diagramtyperna |
| `--skala` | Upplösningsfaktor för PNG (standard 2) |
| `--strikt` | Avsluta med felkod 1 om kontrollerna ger anmärkningar |

Felkoder: 2 = fel i specifikationen, 3 = matplotlib saknas för PNG/PDF.
