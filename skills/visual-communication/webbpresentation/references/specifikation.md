# Specifikation för bygg_webbpresentation.py

```bash
python scripts/bygg_webbpresentation.py spec.json --out fil.html [--uttryck X] [--profil profil.json] [--motion ingen|subtil|uttrycksfull]
```

Fält som börjar med `_` ignoreras (använd `_kalla` för källanteckningar). Text får innehålla `**fet**` och `*kursiv*`; övrig HTML escapas.

## Gemensamt

| Fält | Betydelse |
|---|---|
| `titel` | Sidans titel |
| `lage` | `bildspel` (standard) eller `scrollytelling` |
| `uttryck` | Designuttryck (standard `cinematisk`) |
| `motion` | `ingen`, `subtil`, `uttrycksfull` |
| `profil` | Grafisk profil (sökväg relativt specifikationen eller objekt) |
| `sprak` | Sidans språk (standard `sv`) |

## Bildspel: `bilder`

Gemensamma fält per bild: `layout`, `rubrik`, `overrubrik`, `kalla`, `anteckningar` (talarvyn), `fragment` (visa delar ett i taget).

| Layout | Fält |
|---|---|
| `titel` | `rubrik`, `underrubrik`, `organisation`, `datum`, `bild` + `alt` (bakgrundsbild, valfri) |
| `avsnitt` | `nummer`, `rubrik`, `ingress` |
| `punkter` | `rubrik`, `punkter` |
| `stort-tal` | `rubrik`, `tal` (visad text), `varde` (tal för räknaren), `decimaler`, `prefix`, `suffix`, `etikett`, `kontext` |
| `nyckeltal` | `rubrik`, `tal`: `[{"varde": "+45 %", "varde_tal": 45, "prefix": "+", "suffix": " %", "etikett": "…", "forandring": "…"}]` (högst 4) |
| `diagram` | `rubrik`, `diagram` (se nedan), `slutsats`, `slutsats_etikett` |
| `citat` | `citat`, `avsandare`, `rubrik` (för skärmläsare) |
| `jamforelse` | `rubrik`, `vanster`/`hoger` (`{"rubrik", "punkter"}`), `slutsats` |
| `tidslinje` | `rubrik`, `steg`: `[{"tid", "text"}]` (högst 6) |
| `process` | `rubrik`, `steg`: `[{"rubrik", "text"}]` (högst 5) |
| `bild` | `rubrik`, `bild`, `alt`, `text` – helbild med bildtext |
| `sammanfattning` | `rubrik`, `budskap` |
| `avslutning` | `rubrik`, `text`, `kontakt` |

Bilder (`bild`) läses från disk relativt specifikationen och bäddas in som data-URI. Ange alltid `alt` för bilder som bär information.

## Scrollytelling: `avsnitt`

Toppnivå: `titel`, `ingress`, `byline`, `bild` + `alt` (valfri bakgrund i inledningen), `kallor` (lista, visas sist).

| `typ` | Fält |
|---|---|
| `text` | `rubrik`, `text` (sträng eller lista med stycken) |
| `stort-tal` | `tal`, `varde`, `decimaler`, `etikett`, `kalla` |
| `helbild` | `bild`, `alt`, `text` |
| `scrolly` | `rubrik`, `diagram`, `kalla`, `steg`: `[{"text": "…", "grafik": {"visa", "markera", "notering", "rubrik", "beskrivning"}}]` |

## Diagram

```json
{
  "typ": "linje",
  "titel": "Folkmängd i Sverige, miljoner",
  "kategorier": ["2000", "2010", "2020"],
  "serier": [{"namn": "Folkmängd", "varden": [8.88, 9.42, 10.38]}],
  "decimaler": 2, "axel_decimaler": 1, "enhet_kort": "mn",
  "min": 8, "max": 11,
  "markera": ["2020"],
  "notering": {"kategori": "2010", "text": "…"}
}
```

| Fält | Betydelse |
|---|---|
| `typ` | `stapel`, `liggande`, `linje` |
| `titel` | Diagrammets titel (SVG-titel och tabellrubrik) |
| `kategorier`, `serier` | Kategorier och serier med `namn` och `varden` (null = saknas) |
| `decimaler`, `axel_decimaler`, `enhet_kort` | Talformat (svenskt) och enhet efter värdet |
| `min`, `max` | Axelns gränser (staplar börjar alltid på noll om inget annat anges) |
| `markera` | Kategorier i accentfärg; övriga i kontextfärg |
| `notering` | Streckad linje och text vid en kategori |
| `dataetiketter` | `true`/`false` (standard: på när det är få staplar och de ryms) |

Diagrammen ritas som SVG med titel, beskrivning och en dold datatabell med alla värden.
