# Specifikation – utbildningsmodul.py

Läs när du skriver JSON-specifikationen (steg 4). `python scripts/utbildningsmodul.py --exempel` skriver ut ett komplett exempel.

## Innehåll

1. Modulens fält
2. Märkning i text
3. Blocktyper
4. Utdata och kontroller

## 1. Modulens fält

| Fält | Krav | Beskrivning |
|---|---|---|
| `titel` | krav | Modulens namn |
| `undertitel`, `malgrupp`, `tid_min`, `version`, `utgivare` | valfria | Visas i sidhuvudet |
| `uttryck` | valfritt | Designuttryck ur `skillverket_design` (standard `pedagogisk`) |
| `sprak` | valfritt | Språkkod för `lang` (standard `sv`) |
| `larandemal` | rekommenderat | Lista; visas i första avsnittet |
| `avsnitt` | krav | Lista med `{id, rubrik, innehall: [block]}` |
| `ordlista` | valfritt | `{term, forklaring}` – blir ett eget avsnitt |
| `kallor` | rekommenderat | `{id, titel, utgivare, url, kontrollerad}` |
| `granskad` | valfritt | `{av, datum}` – utan den visas utkastbanderollen |
| `spara_framsteg` | valfritt | `true` sparar framsteg i webbläsarens localStorage (standard `false`) |
| `slutord` | valfritt | Text i sista avsnittet |

## 2. Märkning i text

| Märkning | Resultat |
|---|---|
| `**fet**` | Fetstil |
| `[[term]]` eller `[[visad text\|term]]` | Länk till ordlistan |
| `[källa:id]` | Numrerad hänvisning till källlistan |
| Tom rad | Nytt stycke |

All annan text escapas – HTML i specifikationen visas som text.

## 3. Blocktyper

| `typ` | Fält |
|---|---|
| `text` | `text` |
| `lista` | `punkter` |
| `faktaruta` | `rubrik`, `text` |
| `exempel` | `rubrik`, `fore`, `efter`, `kommentar` |
| `fraga` | `fraga`, `alternativ` (`{text, ratt, aterkoppling}`), `forklaring`, `flerval` |
| `scenario` | `rubrik`, `intro`, `start`, `noder` |

Scenariots `noder` är ett objekt där nyckeln är nodens id:

```json
"n1": {"text": "Vad gör du?", "val": [{"text": "Alternativ A", "till": "n2"}]},
"n2": {"slut": true, "utfall": "bra", "text": "Förklaring av utfallet."}
```

`utfall` är `bra`, `mindre-bra` eller `neutral` och visas både med text och färg.

## 4. Utdata och kontroller

| Flagga | Resultat |
|---|---|
| `--html` | Modulen som en fil, utan externa resurser |
| `--md` | Textversion med frågor, scenario som numrerad text och facit |
| `--rapport` | Kontrollrapport: antal avsnitt, frågor och scenarier, LIX per avsnitt, temats kontrast och manuella kontroller |

Skriptet **stoppar** vid saknad titel eller avsnitt, okänd blocktyp, fråga utan rätt svar eller med färre än två alternativ, flera rätta svar utan `flerval`, okänd källa, scenarier med okända, onåbara eller ändlösa steg och personnummer. Det **varnar** för saknad förklaring eller återkoppling, termer som saknas i ordlistan, hög LIX, saknade källor och ogranskad modul.
