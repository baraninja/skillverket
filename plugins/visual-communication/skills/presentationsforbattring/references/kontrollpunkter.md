# Kontrollpunkter

Tabellen visar vad `scripts/analysera_pptx.py` kontrollerar och hur det prioriteras. Samma punkter används vid manuell granskning.

**Prioritet 1** – åtgärda före användning (hindrar förståelse eller tillgänglighet).
**Prioritet 2** – läsbarhet och struktur.
**Prioritet 3** – enhetlighet och form.

## Per bild

| Kod | Kontroll | Gräns | Prioritet |
|---|---|---|---|
| `rubrik-saknas` | Bilden saknar rubrik (rubrikplatshållare) | – | 1 |
| `alt-text` | Bild eller diagram utan alt-text, eller med ett filnamn som alt-text ("image.png") | – | 1 |
| `kontrast` | Text mot enfärgad bakgrund under WCAG 2.2-kravet | 4,5:1; stor text (≥ 18 pt eller ≥ 14 pt fet) 3:1 | 1 |
| `utanfor` | Form helt eller delvis utanför bilden | – | 1 |
| `liten-text` | Text under minsta storlek | < 12 pt: 1; < 18 pt brödtext: 2; sidfot < 10 pt: 2 | 1–2 |
| `textmangd` | Antal ord på bilden | > 100: 1; > 60: 2 | 1–2 |
| `malltext` | Kvarvarande malltext ("Klicka för att lägga till …", "Lorem ipsum", "TODO") | – | 1 |
| `amnesrubrik` | Rubriken är ett ämne, inte ett budskap ("Bakgrund", "Frågor?") | Heuristik | 2 |
| `lang-rubrik` | Rubrik över 16 ord | – | 3 |
| `punktvagg` | Många punkter | ≥ 7 | 2 |
| `punktdjup` | Punktnivåer | ≥ 3 nivåer | 2 |
| `overlapp` | Textrutor som överlappar varandra | > 5 % av ytan | 2 |
| `lasordning` | Rubriken läses inte först, eller läsordningen avviker kraftigt från den visuella | – | 2 |
| `autopassning` | PowerPoint krymper texten automatiskt (Anpassa text) | – | 2 |
| `typsnitt` | Fler än två typsnitt på bilden | > 2 | 3 |
| `farger` | Fler än fyra textfärger på bilden | > 4 | 3 |
| `dubblerad-rubrik` | Samma rubrik på flera bilder | – | 3 |
| `dold` | Dold bild (följer med filen) | – | 3 |

## Hela presentationen

| Kod | Kontroll | Prioritet |
|---|---|---|
| `typsnitt` | Fler än tre typsnitt totalt | 3 |
| `format` | Inte 16:9 (4:3 ger svarta kanter på moderna skärmar) | 3 |
| `anteckningar` | Talaranteckningar finns – påminnelse om att de följer med filen och kan bli allmän handling | 2 |

## Måste granskas manuellt

- Text inuti bilder och skärmdumpar (läses inte av analysen).
- Kontrast mot foton, övertoningar och mönster.
- Om rubriken faktiskt säger det bilden visar, och om rubrikkedjan berättar historien.
- Om diagrammen är rätt valda, korrekt skalade och har källa.
- Om färg ensam bär information.
- Animationer och övergångar: syfte, tempo och om presentationen fungerar utan dem.
- Länkar: att länktexten säger vart den leder och att länkarna fungerar.
- Språk: klarspråk, förkortningar och facktermer.

## Automatiska rättningar (forbattra_pptx.py)

| Rättning | Hur | Stäng av med |
|---|---|---|
| Teckenstorlek | Höjer text under `--min-pt` (12) och brödtext under `--brodtext-pt` (t.ex. 18) | – |
| Typsnitt | Ensar till temats rubrik- och brödtypsnitt eller `--typsnitt` | `--behall-typsnitt` |
| Position | Flyttar in former som ligger utanför bilden | – |
| Kontrast | Blandar textfärgen mot mörkt eller ljust tills kravet nås, så att kulören behålls så långt det går | `--ingen-kontrast` |
| Tomma platshållare | Tar bort tomma platshållare utom rubriker | `--behall-platshallare` |
| Alt-text | Markerar saknad alt-text med "[ALT-TEXT SAKNAS]" | (bara med `--markera-alt`) |

Rättningarna ändrar aldrig innehåll, ordning eller budskap. Skriv riktiga alt-texter själv – skriptet kan bara markera var de saknas.
