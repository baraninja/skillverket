# Specifikationsformat för bygg_excel.py

Specifikationen är en JSON-fil. Sökvägen till CSV-filen är relativ till specifikationen. Två fullständiga exempel finns i skillens testmapp: en Kolada-uppföljning och en fiktiv budgetuppföljning.

## Toppnivå

| Fält | Betydelse |
|---|---|
| `title`, `subtitle` | Arbetsbokens titel. Skrivs i dokumentegenskaperna och på Om data. |
| `expression` | Designuttryck: datadriven (standard), institutionell, redaktionell, vetenskaplig, pedagogisk eller minimalistisk. |
| `profile` | Sökväg till en grafisk profil (samma som `--profil`). |
| `fictional` | `true` märker arbetsboken som fiktiv på Om data. |
| `organisation`, `keywords` | Dokumentegenskaper. |
| `source` | `name`, `url`, `retrieved` (datum), `terms` (villkor) och `citation` (källrad på varje blad). |
| `data` | Datakällan, se nedan. |
| `sheets` | Lista med rapportblad (matriser). |
| `dashboard` | Översiktsbladet (valfritt). |
| `definitions` | Lista med `{term, definition, source}`. |
| `quality_notes` | Lista med kvalitetsnoter: tidsseriebrott, saknade värden, avvikelser och aggregering. |

## data

Data ska vara i **långt format**: en rad per enhet, period och mått.

| Fält | Betydelse |
|---|---|
| `csv` | CSV-fil med rubrikrad. |
| `sep`, `decimal`, `encoding` | Standard `,`, `.` och `utf-8-sig`. För svensk Excel-export: `;` och `,`. |
| `types` | Typ per kolumn: `text`, `int` eller `number`. Koder (kommunkoder) ska vara `text` så att inledande nollor behålls. |
| `formats` | Talformat per kolumn i databladet (se talformat nedan). |
| `sheet`, `table`, `table_style` | Bladets namn, tabellens namn (utan mellanslag) och tabellformat. |
| `names` | Namngivna områden för kolumner, till exempel `{"d_varde": "Värde"}`. |

Tomma celler blir saknade värden. De räknas aldrig som noll.

## sheets – rapportblad

| Fält | Betydelse |
|---|---|
| `name`, `title`, `subtitle` | Bladnamn (högst 31 tecken), rubrik och underrubrik med mått och källa. |
| `rows` | `{field, label, order}` – kolumnen för rader, rubrik och valfri ordning. |
| `columns` | `{field, order, last}` – kolumnen för perioder. `last: 5` visar bara de fem sista perioderna. |
| `value` | Värdekolumnen. |
| `filters` | Villkor, till exempel `{"Nyckeltal-id": "N21006"}` eller `{"Typ": "Utfall"}`. |
| `agg` | `average` (standard; AVERAGEIFS) eller `sum` (SUMIFS). |
| `formula` | Härlett blad: formel mellan andra matriser, till exempel `"{Utfall}-{Budget}"`. Matriserna måste ha samma rader och kolumner i samma ordning. |
| `number_format` | Talformat, se nedan. |
| `change` | `["prev"]` (mot föregående period), `["first"]` (mot första), båda eller `[]`. |
| `change_type` | `relativ` (procent, standard) eller `absolut` (samma enhet, till exempel procentenheter). |
| `total_column`, `total_label` | Summakolumn efter perioderna (AGGREGATE, ignorerar #N/A). |
| `average_row`, `average_label` | Rad med ovägt medelvärde (standard på). Jämförelseraden räknas inte med. |
| `compare_row` | Raden som är referens, till exempel "Riket". Visas grå i stapeldiagram och används av `compare_highlight`. |
| `conditional` | Villkorsstyrd formatering: `type` (`data_bar` på senaste perioden, `color_scale`), `compare_highlight` (fet och tonad när värdet ligger över jämförelseraden), `rule` (`{operator, value, fill}`, till exempel greaterThan 50) och `icons_on_change` (pilar i förändringskolumnerna, standard på). |
| `notes` | Noter under tabellen. Förklara alltid villkorsstyrd formatering här. |
| `col_width` | Kolumnbredd för perioderna. |
| `chart` | Diagram på bladet: `type` (line, column, bar, pie), `title`, `y_title`, `rows` (urval för linje och stapel), `column` (`latest`, `total` eller en period, för bar och pie). |

## dashboard

| Fält | Betydelse |
|---|---|
| `name`, `title`, `subtitle` | Bladets namn och rubriker. Dashboarden läggs först i arbetsboken. |
| `selector` | `{matrix, label, default}` – listval över matrisens rader. Styr nyckeltal och diagramserier med `row: "selected"`. |
| `compare_row` | Referensrad för nyckeltalens jämförelse. |
| `kpis` | Lista med `{label, matrix, row, column, format}`. `row` är som standard det valda. `column` är `latest` (standard), `total` eller en period. Kortet visar värdet, förändringen mot föregående period och skillnaden mot referensraden. |
| `charts` | Lista med diagram (se nedan). Placeras två i bredd. |

### Diagramtyper på dashboarden

| `type` | Fält |
|---|---|
| `line`, `column` | `series` [{`matrix`, `row`}] där `row` är `"selected"` eller ett radnamn, `y_title`. |
| `combo` | `bars` och `lines` (som series), `y_title`, `y2_title` – staplar och linje med var sin axel. Använd bara när måtten har olika enheter och båda behövs. |
| `bar`, `pie` | `matrix`, `column` (`latest`, `total` eller en period). Cirkeldiagram bara för delar av en helhet med högst fem eller sex delar. |
| `scatter` | `x` {`matrix`}, `y` {`matrix`}, `x_title`, `y_title`, `series_title` – senaste perioden för alla rader. |

Diagramdata för listvalet ligger i en hjälptabell längst ned på dashboarden.

## Talformat

| Namn | Format | Exempel |
|---|---|---|
| `heltal` | `#,##0` | 12 345 |
| `tal1`, `tal2` | en eller två decimaler | 12 345,6 |
| `procent` | `0.0 %` (värdet är en andel 0–1) | 12,3 % |
| `andel` | `0.0` (värdet är redan i procent) | 12,3 |
| `kr` | `#,##0 "kr"` | 12 345 kr |
| `forandring` | pil, tecken och procent | ▲ +3,2 % |

Ett eget format kan anges direkt, till exempel `"+#,##0;-#,##0;0"`. Formaten skrivs i Excels neutrala syntax, och Excel visar dem med svenska tecken (mellanslag och decimalkomma) när språket är svenska.

## Namngivna områden

Skriptet skapar `d_*` för datakolumnerna (enligt `names`), `m_<blad>_rader`, `m_<blad>_varden` (inklusive summakolumnen, om den finns) och `m_<blad>_ar` för varje matris, och `val_urval` för listvalet. Bladnamn med mellanslag eller tecken som inte är tillåtna i namn skrivs om, till exempel `m_Tackning_80__varden` för bladet "Täckning 80+". Använd dem i egna formler: `=INDEX(m_Kostnad_varden;MATCH("Uppsala";m_Kostnad_rader;0);7)`.
