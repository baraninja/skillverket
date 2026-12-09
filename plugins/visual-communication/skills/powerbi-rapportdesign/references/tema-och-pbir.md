# Rapporttema och PBIR-skelett

Fördjupning för steg 5–6. Fältnamnen är kontrollerade mot Microsoft Learn (rapportteman, 2026-12-08) och mot Microsofts JSON-schema för rapportteman, version 2.160 (github.com/microsoft/powerbi-desktop-samples, mappen "Report Theme JSON Schema").

## Innehåll

1. Vad ett tema styr – och inte
2. Hur profilen eller uttrycket översätts
3. Kontroller
4. Importera temat
5. PBIR-skelett (experimentellt)

## 1. Vad ett tema styr – och inte

Ett tema är en JSON-fil. Bara `name` är obligatoriskt; allt annat ärvs från bastemat. Schemat tillåter inga okända fält på toppnivå – Power BI avvisar temat om något fält inte känns igen.

| Del | Fält | Används till |
|---|---|---|
| Temafärger | `dataColors` | Serier i diagram, i ordning |
| | `good`, `neutral`, `bad` | Status, villkorsstyrd formatering och vattenfall. Kan returneras från DAX-mått (Fältvärde). |
| | `minimum`, `center`, `maximum`, `null` | Färgskalor i villkorsstyrd formatering och kartor |
| Strukturfärger | `foreground`, `firstLevelElements` | Huvudtext, etiketter |
| | `secondLevelElements` | Sekundär text, axelrubriker |
| | `thirdLevelElements` | Stödlinjer, avgränsare |
| | `fourthLevelElements` | Dämpade element |
| | `background`, `secondaryBackground` | Bakgrund på visuella element, kontroller |
| | `tableAccent` | Tabellens och matrisens accent |
| | `hyperlink`, `visitedHyperlink` | Länkar |
| Textklasser | `textClasses` med `callout`, `title`, `header`, `label`, `largeTitle`, `lightLabel`, `smallLightLabel` m.fl. | `fontFace`, `fontSize` (8–60), `fontWeight`, `color` |
| Formatering | `visualStyles` → visualtyp → `"*"` → kort → lista med egenskaper | Standardvärden per visuellt element, t.ex. rubrik, kant, markörer |

**Temat styr inte:** villkorsstyrd formatering (Microsoft: kan inte läggas i ett tema), alt-text, tabbordning, sidstorlek per sida eller visuella element som redan formaterats manuellt (de behåller sin formatering tills de återställs till standard).

## 2. Hur profilen eller uttrycket översätts

`pbi_tema.py` läser antingen en profil i `grafisk-profil`-format eller ett av AI-verkstadens nio designuttryck.

- **dataColors:** profilens `palette` om den finns, annars accentfärgerna kompletterade med Okabe–Ito-färger som har minst 3:1 kontrast mot bakgrunden och skiljer sig tydligt från de tidigare (ΔE ≥ 20).
- **Text och struktur:** profilens textfärg för första nivån, dämpad text för andra nivån, ljusa nyanser för stödlinjer.
- **good/neutral/bad:** grön, ockra och röd som justeras till minst 3:1 mot bakgrunden. De är förväxlingsbara vid nedsatt färgseende – därför statustext med symbol.
- **Färgskala:** profilens `diverging` eller en sekventiell skala från profilens basfärg.
- **Typsnitt:** profilens typsnitt. Om typsnittet inte är ett vanligt Windows- eller Power BI-typsnitt varnar skriptet – ett typsnitt som saknas hos läsaren ersätts.
- **visualStyles:** radbrytning i rubriker, ingen skugga, markörer och linjebredd 2 i linjediagram, prickade stödlinjer.
- **Fiktiva profiler** får tillägget "(fiktiv)" i namnet.

Ändra inte profilens färger i temat utan att profilägaren beslutar. Om en profilfärg har för låg kontrast: använd den för ytor och inte för text eller tunna linjer, och redovisa varningen.

## 3. Kontroller

- **Struktur:** fältnamn på toppnivå, textklasser och egenskaper, färgformat (#RGB, #RRGGBB, #RRGGBBAA), teckenstorlek 8–60. Görs alltid, utan extra paket.
- **Hela schemat:** med `--schema reportThemeSchema-2.160.json` och Python-biblioteket jsonschema. Ladda ner schemat från Microsofts repo (mappen "Report Theme JSON Schema" i powerbi-desktop-samples). Skriptet hämtar inget självt.
- **Kontrast:** text mot bakgrund minst 4,5:1, dataColors och statusfärger minst 3:1 mot bakgrunden, och de sex första dataColors kontrolleras för förväxling vid nedsatt färgseende.

## 4. Importera temat

Power BI Desktop: **Visa > Teman > Bläddra efter teman**, välj filen. Kontrollera sedan en sida med alla typer av visuella element, i normalt läge och med Windows högkontrastläge. I Power BI-tjänsten kan teman också väljas i redigeringsläget.

Gör ett tema per profil och version, och förvalta det tillsammans med profilen. Namnge filen med version, till exempel `exempelkommun-2026-1.json`.

## 5. PBIR-skelett (experimentellt)

**Vad PBIR är:** Power BI Desktop kan spara en rapport som projekt (PBIP). Rapporten lagras då som en mapp med JSON-filer i formatet PBIR. Enligt Microsoft Learn (kontrollerat 2026-12-08) är PBIP och PBIR allmänt tillgängliga, PBIR är standardformatet för rapporter, formatet är publikt dokumenterat och varje fil har ett publikt JSON-schema (github.com/microsoft/json-schemas, `fabric/item/report/definition`).

**Vad skriptet gör:** `pbir_skelett.py` läser samma rapportspecifikation som skissen och skriver mappen `<Namn>.Report`:
- `definition.pbir` med hänvisning till den semantiska modellen (relativ sökväg `byPath` eller `byConnection`)
- `definition/version.json`, `definition/report.json` med temat registrerat som anpassat tema i `StaticResources/RegisteredResources`
- `definition/pages/pages.json`, en `page.json` per sida (1280 × 720, Anpassa till sida)
- en `visual.json` per ruta: en textruta med platshållartext (avsedd typ, mått, dimension), position, alt-text och tabbordning

**Vad som är kontrollerat:** filerna validerar mot schemana report 3.3.0, page 2.1.0, visualContainer 2.13.0, pagesMetadata 1.1.0, versionMetadata 1.0.0 och definitionProperties 2.0.0 (AI-verkstadens test, 2026-12-08).

**Vad som inte är kontrollerat – därför experimentellt:**
- Skelettet har inte öppnats i Power BI Desktop (kräver Windows).
- Innehållet i en textrutas `objects` (stycken och textformat) beskrivs inte av schemat. Om Power BI Desktop inte visar platshållartexten är rutans position, alt-text och tabbordning ändå användbara.
- Rapporten kräver en befintlig semantisk modell. Spara modellen som PBIP bredvid rapportmappen, eller ange `--anslutning`.
- Microsoft anger att externa ändringar som bryter mot schemat ger blockerande fel vid inläsning, och att Power BI Desktop måste startas om för att se externa ändringar (eller använda förhandsfunktionen för att läsa in dem).

**Så används det:** skapa ett PBIP-projekt med modellen i Power BI Desktop, stäng Desktop, lägg skelettets `.Report`-mapp bredvid modellmappen, och öppna projektet eller `definition.pbir`. Ersätt platshållarna med riktiga visuella element. Ta alltid en kopia först. Använd inte skelettet på en befintlig rapport – det skriver bara nya mappar.
