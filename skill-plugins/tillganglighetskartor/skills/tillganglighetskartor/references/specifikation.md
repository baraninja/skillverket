# Specifikationen för `scripts/tillganglighetskarta.py`

## Exempel

```json
{
  "kicker": "Östersunds kommun · förskolor 2025",
  "titel": "De flesta små barn bor inom en kilometer fågelvägen från en förskola",
  "undertitel": "Avstånd fågelvägen till närmaste förskola. Barn 0–4 år, 2025.",
  "omrade": {"extrakt": "ostersund-deso-2025.json"},
  "service": {"fil": "forskolor.json", "etikett": "Förskola", "kalla": "SCB, öppna geodata Förskolor 2025, CC0."},
  "befolkning": {"rutor_fil": "rutor.json", "kolumn": "ald0_4", "enhet_text": "barn 0–4 år"},
  "metod": "euklidisk",
  "band": [500, 1000, 2000, 5000],
  "inzoomning": {"typ": "centralort", "namn": "Östersunds tätort"},
  "kalla": "Källa: SCB, öppna geodata (CC0), hämtade 2026-12-08; egen beräkning."
}
```

## Fält

| Fält | Värde |
|---|---|
| `omrade.extrakt` | Områdesextrakt (JSON, t.ex. från `deso-regso-kartor`) – kommunens yta, klippning och DeSO-befolkning |
| `service.fil` | JSON med `punkter`, CSV med `e,n` eller `lat,lon` (även GTFS `stops.txt`) eller GeoJSON med punkter |
| `service.punkter` | Lista: `[E, N]`, `{"lat": …, "lon": …}` eller `{"namn": …, "lage": [E, N]}` |
| `service.etikett`, `service.kalla` | Namn i teckenförklaringen och källa |
| `befolkning.rutor_fil` | JSON med `kolumner` och `rutor` (`[e, n, värde, …]`); `kolumn` väljer värdet |
| `befolkning.rutor` | Lista `[E, N, antal]` direkt i specifikationen |
| `befolkning.omraden` | `{kod: antal}` per område i extraktet; `metod` `yta` (punktnät, `upplosning_m`) eller `punkt` |
| `befolkning.enhet_text`, `ruta_text`, `kalla` | Text för målgruppen, rutstorleken och källan |
| `metod` | `euklidisk` eller `natverk` |
| `omvagsfaktor`, `omvagsfaktor_kalla` | Faktor på fågelvägen och dess motivering |
| `natverk` | `fil` (GeoJSON-linjer), `hastighet_kmh`, `hastighet_egenskap`, `anslutning_kmh`, `max_anslutning_m` (1000), `forfining_m` (50), `kalla` (krävs, med licens) |
| `band` / `band_min` | Gränser i meter respektive minuter (minuter kräver nätverk) |
| `upplosning_m` | Rutnät för nätverkszoner (standard 100) |
| `inzoomning` | `{"typ": "centralort"}` eller `{"bbox": [x0, y0, x1, y1], "namn": …}` |
| `extra_lager` | Lista `{fil, etikett, farg, bredd_m}` – t.ex. vatten eller barriärer från användarens data |
| `farg` | `mork`, `ljus` eller `farger` (en per zon, närmast först) |
| `kontext` | `false` döljer omgivande kommuner (t.ex. för fiktiva exempel) |
| `max_radie` | Största befolkningscirkel i punkter |
| `kicker`, `titel`, `undertitel`, `rubrik_huvudkarta`, `kalla`, `anmarkningar`, `uttryck`, `storlek` | Text och utseende |

## Utdata

- `--out` `.svg`, `.html` (verktygstips på befolkningsrutorna och datatabell), `.png`, `.pdf`.
- `--tabell` CSV per befolkningsenhet (ruta eller område): befolkning, befolkningsviktat medel och max.
- `--rapport` JSON med täckning per gräns, median, 90:e percentil och granskning.
- `scripts/avstand.py` kan köras fristående och skriver kostnad per befolkningspunkt.
