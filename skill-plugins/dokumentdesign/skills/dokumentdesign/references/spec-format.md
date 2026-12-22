# Specifikationsformat för bygg_dokument.py

Skriptet läser en JSON-specifikation eller ett Markdown-utkast. Båda ger samma dokument. Markdown passar när texten redan finns och bara ska få form. JSON passar när dokumentet har nyckeltal, beslutsruta, diagram med data eller exakta kolumnbredder.

## JSON – toppnivå

```json
{
  "meta": {...},
  "design": {...},
  "notes": {"1": "Notens text."},
  "blocks": [ {...}, {...} ]
}
```

### meta

| Fält | Betydelse |
|---|---|
| `title` | Dokumentets titel. Skrivs till omslag, sidfot och dokumentegenskapen Titel. Krävs. |
| `subtitle` | Underrubrik på omslaget. |
| `document_type` | Till exempel Beslutsunderlag, Rapport, Kortrapport. Står över titeln och i sidhuvudet. |
| `organisation` | Organisation och förvaltning. Står på omslaget och i sidhuvudet. |
| `author`, `keywords` | Dokumentegenskaper. `keywords` kan vara lista eller kommaseparerad text. |
| `reference` | Diarienummer. Står i sidhuvudet som "Dnr …". |
| `date`, `version`, `contact` | Omslagets uppgiftstabell. |
| `fictional` | `true` ger en tydlig markering "Fiktivt exempel" på omslaget. Använd för alla exempel och demonstrationer. |

### design

| Fält | Standard | Betydelse |
|---|---|---|
| `expression` | institutionell | institutionell, redaktionell, vetenskaplig, pedagogisk, minimalistisk eller datadriven. |
| `cover` | true | Omslag på första sidan (utan sidhuvud och sidfot). |
| `toc` | false | Innehållsförteckning efter omslaget (fält som uppdateras i Word). |
| `numbered_headings` | true | Numrerade rubriker 1, 1.1, 1.1.1. |
| `margin_mm` | enligt uttryck | Vänster- och högermarginal. |
| `profile` | – | Sökväg till en grafisk profil (JSON, se skillen grafisk-profil). Samma som `--profil`. |
| `template` | – | Sökväg till organisationens mall (.dotx eller .docx). Samma som `--mall`. |

### Noter

Skriv `[^1]` i löptext och lägg texten i `notes`. Noterna samlas som slutnoter under rubriken "Noter" med länkar fram och tillbaka. (python-docx saknar stöd för riktiga fotnoter. Vill organisationen ha fotnoter kan de konverteras i Word.)

### Inline-formatering

`**fetstil**`, `*kursiv*`, `[länktext](https://adress)` och `[^n]` fungerar i stycken, listor, rutor och källrader. Skriv länktexter som säger vart länken leder.

## Blocktyper

| `type` | Fält | Kommentar |
|---|---|---|
| `heading` | `level` (1–3), `text` | Hoppa inte över nivåer. |
| `paragraph` | `text`, valfritt `style` | `style` ska vara en befintlig formatmall. |
| `list` | `items`, `ordered` | Punktlista eller numrerad lista. |
| `faktaruta` | `title`, `text`, `items` | Tonad ruta med rubrik. För definitioner, metod och "så har underlaget tagits fram". |
| `beslutsruta` | `title` (standard "Förslag till beslut"), `intro`, `items` | Ram i accentfärg. `items` är att-satserna, ordagrant från användaren. |
| `nyckeltal` | `title`, `items` [{`value`, `label`}], `source` | Två till fyra tal i rad. `value` är text, så att enhet och format syns som användaren vill. |
| `tabell` | `caption`, `columns`, `rows`, `source`, `note`, `decimals`, `col_widths_cm`, `total_row`, `description` | Numeriska kolumner högerställs. `null` visas som "..". Rubrikraden upprepas på varje sida. |
| `diagram` | `chart` (column, bar, line), `caption`, `categories`, `series` [{`name`, `values`}], `unit`, `decimals`, `highlight`, `y_title`, `height_cm`, `width_cm`, `source`, `alt`, `data_table`, `category_label` | Ritas med matplotlib. Värdeetiketter skrivs direkt i stapeldiagram. `highlight` färgar en kategori och gråtonar resten. Utan `alt` skrivs en alt-text automatiskt från data. `data_table: true` lägger till en tabell med samma data. |
| `bild` | `path`, `alt`, `caption`, `source`, `width_cm`, `decorative` | Sökvägen är relativ till specifikationen. `decorative: true` markerar en rent dekorativ bild (ingen alt-text behövs). |
| `citat` | `text`, `source` | Framhävt citat. |
| `innehall` | `title` | Innehållsförteckning på valfri plats. |
| `sidbrytning` | – | Använd sparsamt. Rubrik 1 får inte automatisk sidbrytning. |

## Markdown-utkast

```markdown
---
title: Kostnaden för hemtjänsten
document_type: Kortrapport
organisation: Exempelkommun
date: 2026-12-08
expression: vetenskaplig
cover: ja
toc: nej
---

# Sammanfattning

Löptext med **fetstil** och en not.[^1]

:::faktaruta Om nyckeltalen
Inledande mening.
- Punkt ett
- Punkt två
:::

Tabell: Kostnad per hemtjänsttagare, tusen kronor
| Kommun | 2019 | 2025 |
|---|---|---|
| A-stad | 274 | 411 |
Källa: Kolada (RKA), N21006.

![Alt-text som beskriver budskapet](figur.png "Figurtext")

```diagram
{"chart": "bar", "caption": "…", "categories": ["A", "B"], "series": [{"name": "2025", "values": [1, 2]}], "source": "…"}
```

> Citatets text. -- Källa

[^1]: Notens text.
```

- Front matter tar alla `meta`-fält samt `expression`, `cover`, `toc`, `numbered_headings`, `profile` och `template`.
- `#`, `##` och `###` blir Rubrik 1–3.
- En rad `Tabell: …` direkt före en tabell blir tabellrubrik. En rad `Källa: …` direkt efter blir källrad.
- Ett kodblock märkt `diagram` innehåller ett diagramblock i JSON.

## Organisationens mall

Med `--mall` (eller `design.template`) öppnas mallen som grund. Mallens innehåll tas bort, men formatmallar, tema, marginaler, sidhuvud och sidfot behålls. Saknade formatmallar som skillen behöver läggs till: Faktaruta, Beslutsruta, Källa, Nyckeltal, tabellformatmallen "Skillverket Tabell" med flera. Om mallens sidhuvud eller sidfot har text lämnas de orörda.

## Exempel

`python scripts/bygg_dokument.py --exempel` skriver en liten fullständig specifikation att utgå från.
