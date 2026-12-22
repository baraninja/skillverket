# Specifikation för bygg_presentation.py

Specifikationen är en JSON-fil. Fält som börjar med `_` (till exempel `_kalla`, `_att_gora`) ignoreras av skriptet och används för anteckningar om källor och arbete som återstår.

```bash
python scripts/bygg_presentation.py spec.json --out presentation.pptx [--uttryck X] [--profil profil.json] [--motion ingen|subtil|uttrycksfull]
python scripts/bygg_presentation.py --layouter
```

## Presentationsnivå

| Fält | Betydelse |
|---|---|
| `titel` | Presentationens titel (filens egenskaper) |
| `forfattare`, `amne` | Filens egenskaper (valfritt) |
| `uttryck` | Designuttryck, t.ex. `institutionell` (standard), `cinematisk` |
| `profil` | Sökväg till grafisk profil (JSON) relativt specifikationen, eller inbäddat objekt |
| `typsnitt` | `{"rubrik": "…", "brod": "…"}` – ersätter uttryckets typsnitt |
| `motion` | `ingen`, `subtil` eller `uttrycksfull` (annars uttryckets standard) |
| `overgang` | Standardövergång: `tona`, `skjut`, `torka`, `dela`, `klipp`, `ingen` |
| `sidfot` | Text i sidfoten på alla innehållsbilder |
| `bildnummer` | `true` (standard) eller `false` |
| `bilder` | Lista med bilder (obligatorisk) |

## Gemensamma fält per bild

| Fält | Betydelse |
|---|---|
| `layout` | En av layouterna nedan |
| `rubrik` | Budskapsrubrik (blir bildens rubrikplatshållare) |
| `overrubrik` | Kort etikett ovanför rubriken (t.ex. "Utveckling 2000–2024") |
| `kalla` | Källrad längst ned till vänster |
| `anteckningar` eller `talarmanus` | Talaranteckningar (text eller lista med stycken) |
| `id` | Mål för länkar från dagordningen |
| `overgang` | Övergång för just den här bilden |
| `animation` | `true`, `false`, `"tona"` eller `"visa"` |
| `animation_start` | `"klick"` (standard) eller `"auto"` |
| `bakgrund` | Bakgrundsfärg (hex) för bilden |

## Layouter och fält

- `titel`: `rubrik`, `underrubrik`, `organisation`, `datum`
- `agenda`: `rubrik`, `punkter` – text eller `{"text": "…", "mal": "<id>"}`
- `avsnitt`: `id`, `nummer`, `rubrik`, `ingress`
- `punkter`: `rubrik`, `punkter` (högst 6), `numrerad`, `slutsats`, `slutsats_etikett`
- `stort-tal`: `rubrik`, `tal` (text, t.ex. "10 587 710"), `etikett`, `kontext`
- `nyckeltal`: `rubrik`, `tal`: `[{"varde": "…", "etikett": "…", "forandring": "…", "riktning": "upp|ned"}]` (2–4)
- `jamforelse`: `rubrik`, `vanster` och `hoger` (`{"rubrik": "…", "punkter": [...]}`), `slutsats`
- `tidslinje`: `rubrik`, `steg`: `[{"tid": "…", "text": "…"}]` (3–6), `markera_sista`
- `process`: `rubrik`, `steg`: `[{"rubrik": "…", "text": "…"}]` (3–5)
- `citat`: `rubrik`, `citat`, `avsandare` – bara verkliga citat med källa
- `bild-text`: `rubrik`, `bild` (sökväg), `alt`, `punkter` eller `text`, `bild_sida` (`vanster`/`hoger`)
- `diagram`: `rubrik`, `diagram`, `slutsats`, `slutsats_etikett`
- `tabell`: `rubrik`, `kolumner`, `rader`, `fet_forsta_kolumn`, `slutsats`
- `kort`: `rubrik`, `kort`: `[{"ikon": "…", "rubrik": "…", "text": "…"}]` (2–4)
- `sammanfattning`: `rubrik`, `budskap` (2–4)
- `beslut`: `rubrik`, `ingress`, `punkter` (att-satser), `kontakt`
- `avslutning`: `rubrik`, `text`, `kontakt`

## Diagram

```json
"diagram": {
  "typ": "stapel",
  "kategorier": ["Alternativ A", "Alternativ B", "Alternativ C"],
  "serier": [{"namn": "Kostnad, mnkr (fiktiva värden)", "varden": [4.2, 3.6, 5.1]}],
  "enhet": "Miljoner kronor",
  "decimaler": 1,
  "markera": "Alternativ B",
  "alt": "Valfri egen alt-text"
}
```

| Fält | Betydelse |
|---|---|
| `typ` | `stapel`, `liggande`, `staplad`, `linje`, `cirkel`, `ring` |
| `kategorier`, `serier` | Kategorier och serier med `namn` och `varden` (null = saknas) |
| `enhet` | Axeltitel |
| `decimaler`, `axel_decimaler` | Decimaler i etiketter och på axeln |
| `procent` | `true` om värdena är procent (22,7) – visas med procenttecken |
| `visa_andel` | Cirkel/ring: visa andel i stället för värde |
| `min`, `max` | Axelns gränser (bara när noll inte är meningsfullt, t.ex. linjediagram) |
| `markera` | Kategori (eller lista) som får accentfärg; övriga får kontextfärg |
| `dataetiketter` | `true`/`false` (standard: på när det är få punkter) |
| `alt` | Egen alt-text; annars skrivs en automatiskt med högsta och lägsta värde |

Diagrammen är inbyggda PowerPoint-diagram med data i en inbäddad arbetsbok – mottagaren kan redigera dem (Diagramdesign > Redigera data).

## Arbetsgång med specifikationen

1. Skriv bildplanen först (rubrik, layout, innehåll, källa per bild).
2. Översätt den till JSON; lägg källor och obesvarade frågor i `_kalla` och `_att_gora`.
3. Bygg, läs varningarna, rendera och justera texten – inte teckenstorleken – när något inte ryms.
