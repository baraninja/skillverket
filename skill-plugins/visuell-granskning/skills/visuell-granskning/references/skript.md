# Skripten i visuell-granskning

Alla skript har `--help`, skriver svenska meddelanden, gör inga nätverksanrop och skriver bara till filer som anges. De använder Pythons standardbibliotek, python-pptx (pptx) och python-docx (docx). `skillverket_design.py` och `pptx_forhandsvisning.py` är delade filer från Skillverket.

## Innehåll
1. granska_pptx.py
2. granska_svg.py
3. siffror.py
4. kontrast.py
5. pptx_forhandsvisning.py
6. JSON-format för fynd
7. Gränsvärden – krav eller rekommendation
8. Kända begränsningar

## 1. granska_pptx.py

`python scripts/granska_pptx.py deck.pptx [--json R.json] [--md R.md] [--html R.html] [--forhandsvisning MAPP] [--png] [--profil P.json] [--kalla U.csv] [--min-pt 12] [--max-ord 90] [--radlangd 90] [--tolerans 2] [--linjering 6]`

| Område | Kontroll | Prioritet |
|---|---|---|
| Geometri | Uppskattade textytor som överlappar (andel av den mindre ytan) | kritiskt > 25 %, annars viktigt |
| | Text som troligen inte ryms i rutan (uppskattad höjd mot rutans) | viktigt |
| | Autopassning som krympt texten under 85 % | viktigt |
| | Element delvis utanför bilden (utfallande bakgrundsytor undantas) / helt utanför | viktigt / förbättring |
| | Nästan lika vänster- eller överkanter (1–6 pt skillnad) | förbättring |
| | Text ovanpå diagram/tabell/bild (sidfot och bildnummer undantas) | förbättring |
| Typografi | Text under `--min-pt` (under 8 pt: kritiskt) | viktigt |
| | Fler än 2 (3) typsnitt, fler än 7 storlekar, versaler i stycken med minst fyra ord, radlängd | förbättring/viktigt |
| Textmängd | Ord per bild över `--max-ord` (över 65 % av gränsen: förbättring), fler än 6 punkter | viktigt / förbättring |
| Kontrast | Text mot underliggande fyllning (formens egen, underliggande form, layout/mall, bakgrund). Temafärger och lumMod/lumOff/tint/shade löses upp | kritiskt < 3:1, annars viktigt |
| Tillgänglighet | Saknad/tom rubrik i rubrikplatshållaren, saknad eller generisk alt-text (filnamn), rubrik inte först i läsordningen, läsordning ≠ visuell ordning, tabell utan rubrikrad, dubblerade rubriker | viktigt / förbättring |
| Konsekvens | Rubrikposition som avviker 1,5–30 pt från vanligaste positionen inom samma layout, olika rubrikstorlekar | förbättring |
| Diagram | Stapel-/ytdiagram vars värdeaxel inte börjar på 0 | kritiskt |
| | Cirkeldiagram i procent som inte summerar till 100 % (±1,5 procentenheter) | kritiskt |
| | 3D, cirkeldiagram med fler än 6 delar, bara färg + förklaring, seriefärger som kan förväxlas (ΔE < 12 efter simulering), låg kontrast mot vitt, ingen rubrik, ingen källrad på bilden | viktigt / förbättring |
| Profil | Typsnitt och färger utanför `--profil` (neutrala gråtoner undantas) | viktigt / förbättring |
| Siffror | Alla tal i text, tabeller och diagramcacher med plats och sammanhang; med `--kalla` jämförelse (se siffror.py) | kritiskt (avviker) / viktigt (utan källa) |

`--html` ger en fristående rapport där förhandsvisningen av varje bild visas bredvid dess fynd.

## 2. granska_svg.py

`python scripts/granska_svg.py fil.svg [--json] [--md] [--html] [--min-px 12] [--visningsbredd PX] [--tolerans 1] [--palett ...] [--profil ...] [--kalla ...]`

- Textrutor uppskattas från teckenstorlek, typsnittsklass och text-anchor; transformer (translate, scale, rotate, matrix) och enkla CSS-regler (`.klass`, `tagg`, `style=`) följs.
- Överlapp under 8 % av den mindre textytan ignoreras (marginal för uppskattningsfel).
- Kontrast mot den översta tidigare fyllda formen (rect, circle, ellipse, polygon, sluten path) som täcker textens mittpunkt, annars rotens bakgrund (standard vit).
- Trunkerad axel: hittar högerjusterade numeriska etiketter i stigande ordning (y-axel) och staplar vars underkant ligger vid den lägsta etiketten; om den etiketten inte är 0 rapporteras kritiskt.
- `--visningsbredd` anger den bredd grafiken faktiskt visas i (t.ex. 600 px i en rapport) så att teckenstorleken bedöms rätt.
- `--html` visar grafiken med streckade markeringar och fynd-id.

## 3. siffror.py

`python scripts/siffror.py fil [--kalla U.csv|U.json] [--tolerans T] [--json R.json] [--med-artal]`

- Läser pptx (text, tabeller, diagramvärden, anteckningar), docx (stycken, tabeller), svg, html, md och txt.
- Känner igen tusentalsavgränsare med mellanslag (även hårt och smalt), decimalkomma, tecken (+, −, ±) och enheter: %, procent, procentenheter/p.e., ‰, kr, tkr, mnkr, mdkr, tusen, miljoner, miljarder, st, personer, dagar, timmar. Värdena normaliseras (1,2 mnkr = 1 200 000 kr).
- Årtal (1900–2099 utan enhet) och datum (ÅÅÅÅ-MM-DD) jämförs inte. Punkt som decimaltecken och komma som kan vara engelsk tusentalsavgränsare flaggas.
- Underlaget: `etikett;varde;enhet;tolerans;kalla;nyckelord` (nyckelord separeras med `|`). Utan tolerans gäller 0,5 % relativt, minst 0,05.
- Status: *stämmer*, *stämmer (värdet hittat utan nyckelord)*, *avviker* (nyckelordet finns men talet intill skiljer sig), *hittas inte*, samt listan *utan_kalla*.

## 4. kontrast.py

`python scripts/kontrast.py "#fg:#bg" … [--palett "#a,#b"] [--bakgrund "#FFFFFF"] [--profil P.json | --uttryck institutionell] [--min-de 12] [--json R.json]`

- WCAG 2.2: text 4,5:1 (stor text 3:1), AAA 7:1 (4,5:1), grafiska objekt 3:1 (1.4.11).
- Palett: kontrast mot bakgrund, förväxlingsrisk vid protanopi, deuteranopi och tritanopi (simulering enligt Machado m.fl. 2009 i linjärt RGB, färgskillnad ΔE i Lab via `skillverket_design.confusable_pairs`), färger som är svåra att skilja även vid normalt färgseende och par med nästan samma ljushet (problem i gråskala/utskrift).

## 5. pptx_forhandsvisning.py

`python scripts/pptx_forhandsvisning.py deck.pptx --out MAPP [--png] [--skala 2] [--bilder 1,3-5] [--utan-markering]`

Ritar en SVG per bild (slide-01.svg …), ett kontaktark (index.html) med anteckningar och en sammanfattning (forhandsvisning.json med varningar per bild). `--png` använder lokal headless Chrome (miljövariabeln SKILLVERKET_CHROME eller standardsökvägen). Återger bakgrund, temafärger, former (även grupper, rotation och spegling), linjer med pilar, text med arv från layout och mall, punktlistor, bilder (med beskärning), tabeller och diagram (stapel, linje, yta, cirkel, ring, punkt) ur diagrammets cachade värden. SmartArt, OLE, effekter och animationer återges inte och räknas som varningar. Märkt "Förhandsvisning (approximativ) – inte PowerPoints egen rendering".

## 6. JSON-format för fynd

```json
{"id": "F003", "prioritet": "kritiskt", "kategori": "diagram", "bild": 3, "element": "Diagram nöjdhet",
 "problem": "Värdeaxeln börjar på 89 i ett stapeldiagram (trunkerad axel).",
 "atgard": "Låt axeln börja på noll …", "kriterium": "UK Analysis Function: Data visualisation: charts",
 "matvarde": {"axel_min": 89}}
```

Rapporten har också `sammanfattning` (antal per prioritet), `bilder` (ord, punkter, rubrik per bild) och `siffror`. Lägg till egna fynd från visuell inspektion med samma fält och `"kontroll": "visuell"`.

## 7. Gränsvärden – krav eller rekommendation

| Gräns | Typ | Källa |
|---|---|---|
| Kontrast text 4,5:1, stor text 3:1, grafik 3:1 | Krav (AA) | WCAG 2.2 1.4.3, 1.4.11 |
| Information inte enbart med färg | Krav (A) | WCAG 2.2 1.4.1 |
| Alt-text för informativa bilder | Krav (A) | WCAG 2.2 1.1.1 |
| Meningsfull läsordning | Krav (A) | WCAG 2.2 1.3.2 |
| Stapelaxel börjar på noll | Rekommendation | UK Analysis Function, diagramvägledning |
| Minst 12 pt, brödtext 18 pt, högst ca 90 ord och 6 punkter per bild, 60–80 tecken per rad, högst två typsnitt | Skillverkets rekommendation | Etablerad praxis; justera med flaggor |
| ΔE ≥ 12 mellan kategorifärger efter simulering | Skillverkets tumregel | Simulering enligt Machado m.fl. 2009 |

## 8. Kända begränsningar

- Textmått är uppskattade. I CLI mäts med lokala typsnittsfiler om Pillow finns; annars används en genomsnittlig teckenbredd. Överlapp och "ryms inte" kan därför ge falska larm – bekräfta i renderingen.
- Kontrast beräknas mot fyllda ytor, inte mot fotografier eller toningar (toningar ersätts av medelfärg). Text på bild rapporteras som "kontrollera visuellt".
- Läsordning jämförs med rad-för-rad- och spalt-för-spalt-ordning (båda godtas); sidfot, datum och bildnummer räknas inte. Andra avsiktliga ordningar kan ge falska larm.
- Diagramkontrollerna läser diagrammets cachade värden; länkade Excel-data som ändrats efter senaste uppdatering syns inte.
- Skripten kan inte bedöma budskap, relevans, bildspråk, tonläge eller om ett diagram besvarar sin rubrik – det kräver visuell inspektion och mänsklig bedömning.
