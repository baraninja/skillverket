# Områdesextrakt och kartspecifikation

Innehåll
1. Områdesextraktet
2. Minsta specifikation
3. Fält
4. Utdata och granskning

## 1. Områdesextraktet

`scripts/deso_extrakt.py` skriver en JSON-fil i GeoJSON-struktur (koordinater i SWEREF 99 TM, meter):

```json
{"type": "FeatureCollection",
 "skillverket": {"format": "skillverket-omradesextrakt-1", "niva": "deso", "indelning": "DeSO 2025",
         "version": "2025_v2", "referensdatum": "20250101", "kalla": "SCB …",
         "forenkling_m": 12, "avrundning_m": 1, "antal": 159},
 "features": [{"type": "Feature",
   "properties": {"kod": "0380C1010", "niva": "deso", "kommun": "0380", "lan": "03", "typ": "C",
                  "regso": "0380R034", "regsonamn": "Uppsala centrum", "yta_km2": 0.41},
   "geometry": {"type": "MultiPolygon", "coordinates": […]}}]}
```

RegSO-extrakt har `namn` i stället för `typ`/`regso`. Filen kan öppnas i QGIS (ange EPSG:3006). Andra indata än SCB:s GeoPackage: GeoJSON med fälten `desokod`/`regsokod`/`kod` (WGS 84 räknas om automatiskt).

Flaggor: `--kommun` (kan upprepas), `--lan`, `--regso` (RegSO-namn till DeSO), `--tolerans` (meter, 0 = ingen förenkling), `--kalla`.

## 2. Minsta specifikation

```json
{
  "typ": "koroplet",
  "extrakt": "uppsala-deso-2025.json",
  "titel": "Andelen med eftergymnasial utbildning är högst i de centrala och södra stadsdelarna",
  "undertitel": "Andel av befolkningen 25–65 år, 2025. Procent.",
  "variabel": "Eftergymnasial utbildning", "enhet": "%", "matt": "andel",
  "kalla": "Källa: SCB, tabell TAB6534, hämtad 2026-12-08; egen beräkning.",
  "klassning": {"metod": "kvantiler", "klasser": 5},
  "inzoomning": {"typ": "centralort"},
  "data": {"0380A0010_DeSO2025": 63.2, "0380C1010_DeSO2025": ".."}
}
```

## 3. Fält

| Fält | Värde | Standard |
|---|---|---|
| `typ` | `koroplet` eller `oversikt` | `koroplet` |
| `extrakt` | Sökväg till områdesextraktet (relativ till specifikationen) | – |
| `kicker`, `titel`, `undertitel` | Överrad, budskap, mått/population/år/enhet | – |
| `variabel`, `enhet`, `legendtext` | Teckenförklaringens rubrik, enhet och underrad | – |
| `matt` | `andel`, `kvot`, `forandring`, `antal` (antal ger varning) | – |
| `kalla`, `anmarkningar` | Källrad (krävs) och noter | – |
| `data` | `{kod: värde}`; värde är tal, `".."` (skyddat), `null` (saknas) eller `{"value": …, "status": "Privacy"}` | – |
| `data_fil`, `kodkolumn`, `vardekolumn` | CSV i stället för `data` | `kod`, `varde` |
| `bas`, `taljare` | Nämnare och täljare per kod – för röjandeprövning och spårbarhet | – |
| `rojandeskydd` | `{"min_bas", "min_antal", "beskrivning", "total_publiceras"}` – se `references/rojande-sma-omraden.md` | – |
| `egna_data` | `true` för kommunens egna data (varning om regel saknas) | `false` |
| `klassning` | `metod` (`kvantiler`, `jenks`, `lika`, `stdav`, `manuell`, `divergerande`), `klasser`, `granser`, `decimaler` | kvantiler, 5 |
| `farg` | `bas` (sekventiell), `ljusast` (0–1), `lag`/`hog` (divergerande), `farger` (lista) | blå |
| `referens` | `{"varde": 61.1, "etikett": "Uppsala kommun"}` | – |
| `inzoomning` | `{"typ": "centralort"}` (DeSO kategori C), `{"koder": […]}`, `{"bbox": [x0, y0, x1, y1], "namn": "…"}` eller `false` | ingen |
| `gransniva` | Grupp för mörkare inre gränser, t.ex. `regso` | `regso` för DeSO |
| `etiketter` | `regso` = RegSO-namn i inzoomningen | inga |
| `kontext` | Visa omgivande kommuner | `true` |
| `registerrubrik` | Rubrik för registret i översiktskartan | "Områden" |
| `uttryck` | Designuttryck i `skillverket_design` | `datadriven` |
| `storlek` | `[bredd, höjd]` i punkter | `[1200, 840]` |
| `metadata` | Fritt: tabell, URL, hämtdatum, beräkning | – |

## 4. Utdata och granskning

`--out` med `.svg`, `.html` (verktygstips, tangentbordsfokus, datatabell), `.png` eller `.pdf`. `--rapport` sparar granskning och metadata som JSON. Skriptet skriver ut klasser med antal, granskning (FEL/VARNING/OK) och alt-text, och avslutar med felkod 1 om något FEL finns.
