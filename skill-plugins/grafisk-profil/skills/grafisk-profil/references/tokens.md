# Profilens fält (designtokens)

En profil är en JSON-fil. Fält som börjar med `_` är förklaringar och ignoreras av skripten. Alla färger är hexkoder med sex tecken (`#1D4E5F`). Saknas ett valfritt fält används ett neutralt standardvärde, och valideringen varnar.

## Identitet och källa

| Fält | Krävs | Betydelse |
|---|---|---|
| `name` | ja | Organisationens eller profilens namn. Används i filnamn och i temats namn. |
| `version` | – | Profilens version. |
| `fictional` | – | `true` för exempel. Stilguiden och mallarna märks då som fiktiva. |
| `description` | – | Vad profilen gäller, till exempel extern kommunikation eller rapporter. |
| `source.document`, `source.version_or_date`, `source.owner` | rekommenderas | Vilken manual värdena kommer från och vilken funktion som äger profilen. |

## Färger

| Fält | Används till | Office-tema | CSS |
|---|---|---|---|
| `colors.primary` | Rubriker, viktigaste serien, knappar | dk2 | `--color-primary` |
| `colors.secondary` | Andra serien, markeringar | folHlink | `--color-secondary` |
| `colors.accent` | Små markeringar och ikoner. Sällan text. | – (ingår ofta i paletten) | `--color-accent` |
| `colors.text` | Brödtext | dk1 | `--color-text` |
| `colors.muted` | Källor, fotnoter, axeltext | – | `--color-muted` |
| `colors.background` | Sidbakgrund | lt1 | `--color-background` |
| `colors.panel` | Faktarutor, kort, tonade tabellrader | lt2 | `--color-panel` |
| `colors.link` | Länkar | hlink | `--color-link` |
| `palette` | Kategoriska diagramfärger i användningsordning, 4–8 st | accent1–6 | `--palette-1…n` |
| `sequential_base` | Basfärg för ljus-till-mörk skala (kartor, värmekartor) | – | `--seq-1…7` |
| `diverging.low/mid/high` | Avvikelse från referensvärde | – | `--div-1…7` |

`--color-on-primary` räknas fram som den av text och bakgrund som har bäst kontrast mot primärfärgen.

## Typsnitt

| Fält | Betydelse |
|---|---|
| `fonts.heading`, `fonts.body` | Typsnitt i Office. Skrivs till temats rubrik- och brödtextteckensnitt och till formatmallarna. |
| `fonts.web`, `fonts.web_heading` | CSS-stackar som slutar med en generisk familj (`sans-serif`, `serif`). |
| `fonts.fallbacks.heading`, `fonts.fallbacks.body` | Systemtypsnitt som används när profilens typsnitt saknas hos mottagaren. |

Office byter tyst ut ett typsnitt som saknas. Ange därför alltid reservtypsnitt, och tala om för användaren att egna typsnitt måste vara installerade eller inbäddade (om licensen tillåter det).

## Skala, rutnät och logotyp

| Fält | Betydelse |
|---|---|
| `type_scale.document` | Punktstorlekar för Word: title, h1, h2, h3, body, small. Används av `dokumentdesign`. |
| `type_scale.slides` | Punktstorlekar för 16:9-presentationer: display, h1, h2, body, small. |
| `type_scale.web` | Pixelstorlekar för webb. I CSS blir de rem (px/16). |
| `grid` | columns, margin_mm, gutter_mm, baseline_pt. |
| `logo` | Bara regler: placement, clear_space, min_width_mm, variants, rules. `file` ska vara null – skripten bäddar aldrig in logotyper. |

## Ton och diagram

| Fält | Betydelse |
|---|---|
| `tone.voice`, `tone.use`, `tone.avoid` | Tonalitet. Visas i stilguiden och i profilkontrollens checklista. |
| `charts.gridlines`, `charts.axis` | Färger för rutnät och axlar. |
| `charts.font_size_pt` | Teckenstorlek i diagram. |
| `charts.highlight` | Vilken färg som lyfter fram det viktiga (till exempel "primary"). |
| `charts.context_series` | Grå färg för serier som bara ger sammanhang. |
| `charts.direct_labels`, `charts.source_line` | Direkta etiketter i stället för teckenförklaring och källrad under diagrammet. |
| `do`, `dont` | Korta regler som visas i stilguiden. |
| `_oppna_fragor` | Frågor till profilägaren om värden som saknas i manualen. |

## Hur andra skills använder profilen

- `skillverket_design.theme(uttryck, profil)` ersätter uttryckets accentfärg (primary), andrafärg (secondary), text, dämpad text, bakgrund, panel, typsnitt och palett med profilens värden. Det gäller alla visuella skills som använder den gemensamma modulen.
- `dokumentdesign`: `bygg_dokument.py --profil profil.json` sätter formatmallar, tema och typografisk skala.
- `excel-rapport`: `bygg_excel.py --profil profil.json` sätter färger, typsnitt och diagrampalett.
- matplotlib: `plt.style.use("<namn>.mplstyle")`, eller läs `<namn>-matplotlib.json` och `rcParams.update(...)`.
- Webb: länka `<namn>-tokens.css` och använd variablerna.
