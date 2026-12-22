# Kartspecifikationen (JSON) för `scripts/karta.py`

Innehåll
1. Minsta exempel
2. Gemensamma fält
3. Data
4. Klassning och färg
5. Fält per kartyp
6. Utdata och kontroller

Skriv en exempelspecifikation med fiktiva värden: `python scripts/karta.py --exempel > spec.json`.

## 1. Minsta exempel

```json
{
  "typ": "koroplet",
  "niva": "kommun",
  "titel": "Andelen invånare 80+ är högst i inlandet",
  "undertitel": "Andel av befolkningen 31 december 2025, procent.",
  "variabel": "Invånare 80 år och äldre",
  "enhet": "%",
  "matt": "andel",
  "kalla": "Källa: SCB, tabell …, egen beräkning.",
  "klassning": {"metod": "kvantiler", "klasser": 5},
  "inzoomning": ["stockholm", "goteborg", "malmo"],
  "data": {"0114": 4.1, "0115": 4.6, "0117": "..", "0120": null}
}
```

## 2. Gemensamma fält

| Fält | Värde | Standard |
|---|---|---|
| `typ` | `koroplet`, `smamultiplar`, `symboler`, `flode` | `koroplet` |
| `niva` | `kommun` eller `lan` | `kommun` |
| `titel`, `undertitel` | Budskap respektive mått, år, enhet | – |
| `variabel` | Rubrik i teckenförklaringen | "Värde" |
| `enhet` | T.ex. `%`, `kr`, `per 1 000 inv.` | tom |
| `legendtext` | Rad under teckenförklaringens rubrik | enhet + metod |
| `matt` | `andel`, `kvot`, `forandring`, `antal` – `antal` på koroplet ger varning och not | – |
| `kalla` | Källrad. Krävs – granskningen ger FEL utan källa | – |
| `anmarkningar` | Lista med noter under kartan | – |
| `uttryck` | Designuttryck från `skillverket_design`: `datadriven`, `institutionell`, `vetenskaplig`, `redaktionell`, `minimalistisk` m.fl. | `datadriven` |
| `format` | `staende` (640 × 900) eller `liggande` (1000 × 620, sidokolumn till vänster) | `staende`; `liggande` för små multiplar |
| `storlek` | `[bredd, höjd]` i punkter | – |
| `referens` | `{"varde": 78.9, "etikett": "Riket"}` – visas i teckenförklaringen och används av divergerande klassning | – |
| `etiketter` | Lista med koder som får namnetikett på huvudkartan | – |
| `inzoomning` | `["stockholm", "goteborg", "malmo"]`, `true` (alla tre) eller egna `{"namn": "…", "koder": [...]}` | inga |
| `etiketter_i_inzoomning` | Koder som etiketteras i inzoomningarna | huvudorten |
| `stapeldiagram` | `false` stänger av det rangordnade stapeldiagrammet som ritas för län | `true` |
| `metadata` | Fritt: URL, tabell, hämtdatum, beräkning – för spårbarhet, ritas inte | – |

## 3. Data

Värden anges på **kod**. Nycklar som inte är koder ger fel i granskningen – kör `scripts/kodmatchning.py` först.

- `data`: `{"kod": värde}`. Värde är ett tal, `".."` (skyddat), `null` (saknas), eller Kolada-likt objekt `{"value": null, "status": "Privacy"}`.
- `serier`: `{"2023": {...}, "2024": {...}}` för små multiplar.
- `data_fil` + `kodkolumn` + `vardekolumn` (eller `vardekolumner`): läs en CSV, t.ex. utfilen från kodmatchningen. Sökvägen är relativ till specifikationen.
- `normalisering`: `{"namnare": {"kod": tal}, "faktor": 1000, "enhet": "per 1 000 invånare"}` räknar värde / nämnare × faktor.

Koder som inte finns i geometrin (gamla koder, riket, Kolada-grupper) ritas inte och redovisas i utskriften.

## 4. Klassning och färg

`klassning`:

| Fält | Värde |
|---|---|
| `metod` | `kvantiler`, `lika`, `jenks`, `stdav`, `manuell`, `divergerande` |
| `klasser` | 2–7 (minskas automatiskt vid få värden) |
| `granser` | Inre gränser för `manuell`, t.ex. `[60, 70, 80, 90]` |
| `decimaler` | Visningsprecision; värdena avrundas till den före klassningen |
| `avrunda` | `false` = behåll exakta gränser |

Med `metod: divergerande` används `referens.varde` som mittpunkt.

`farg`:

| Fält | Värde |
|---|---|
| `bas` | Basfärg för sekventiell skala, t.ex. `"#1F4E79"` |
| `skala` | `sekventiell` eller `divergerande` |
| `lag`, `hog` | Ändfärger för divergerande skala |
| `farger` | Exakt lista med en färg per klass (från ljust till mörkt eller lågt till högt) |
| `metod` | `mix` (standard, dämpade ljusa steg) eller `hls` |

## 5. Fält per kartyp

**smamultiplar:** `serier` (krävs), `referens_per_serie` (`{"2023": 85.6}` visas under varje panelrubrik), `referens.etikett_kort`. Klassgränserna beräknas på alla serier tillsammans.

**symboler:** `symboler.data` (eller `data`), `symboler.max_radie` (punkter, standard 22–26), `symboler.farg`. Värden ≤ 0, saknade och skyddade värden ritas utan cirkel och redovisas i teckenförklaringen. Inzoomningar ritar cirklarna i samma skala.

**flode:** `floden` (lista med `{"fran": "1280", "till": "1281", "varde": 12345}`), `topp` (antal största flöden), `min_varde`, `max_bredd` (punkter), `utsnitt` (`{"lan": ["12"]}` eller `{"kommuner": [...]}`), `farg.bas`. Använd gärna `format: liggande` för breda utsnitt.

## 6. Utdata och kontroller

- `--out karta.svg` – vektor, öppnas och redigeras i Illustrator, Inkscape eller PowerPoint (infoga som bild, konvertera till former).
- `--out karta.html` – interaktiv, fristående.
- `--out karta.png` (`--dpi 200`) och `--out karta.pdf` – kräver matplotlib.
- `--rapport granskning.json` – sparar granskningsresultat och metadata.

Efter ritningen skriver skriptet antal områden per klass och per panel, varningar och granskningsresultat (FEL, VARNING, OK). Åtgärda alla FEL. SVG och HTML innehåller metadata som `scripts/kartgranskning.py` kan granska i efterhand.
