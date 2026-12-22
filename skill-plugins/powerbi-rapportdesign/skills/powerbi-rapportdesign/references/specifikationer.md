# Rapport- och måttspecifikation

Fälten i de två JSON-specifikationerna som skripten läser. Mallar: `templates/rapportspecifikation.json` och `templates/mattspecifikation.json`. Skriv fältnamnen utan å, ä och ö som i mallarna.

## Rapportspecifikation (rapportskiss.py, pbir_skelett.py)

| Fält | Krav | Innehåll |
|---|---|---|
| `titel`, `syfte`, `malgrupp`, `uppdatering`, `datakalla` | rekommenderas | Visas i skissens sammanfattning |
| `fiktiv` | om exempel | `true` märker skissen som fiktiv |
| `profil` | valfritt | Sökväg (relativ till specifikationen) till en profil i `grafisk-profil`-format |
| `uttryck` | valfritt | Ett av de nio designuttrycken, om profil saknas |
| `sidor` | ja | Lista med sidor |
| sida: `namn`, `fraga`, `typ` | `namn` ja | `fraga` = frågan sidan besvarar; `typ: "om_data"` markerar sidan Om data |
| sida: `visuals` | ja | Lista med rutor |
| ruta: `id`, `typ` | ja | Unikt id på sidan. Typer: kort, kpi, stapel, liggande_stapel, linje, kombination, tabell, matris, karta, punkt, ring, vattenfall, berattelse, textruta, utsnitt, knapp, sidnavigering, bild, form |
| ruta: `kol`, `rad`, `bredd`, `hojd` | ja | Heltal i ett rutnät med 12 × 12 celler på sidan 1280 × 720 |
| ruta: `titel`, `matt`, `dimension` | för data | Rubrik, lista med måttnamn, dimension (t.ex. `Enhet[Namn]`) |
| ruta: `alttext` | ja utom dekor | Högst 250 tecken |
| ruta: `tabbordning` | valfritt | Annars läsordning (rad, kolumn) |
| ruta: `dekor` | valfritt | `true` = dekorativ, utan alt-text och utanför tabbordningen |
| ruta: `jamforelse`, `status_med_farg`, `status_med_symbol` | valfritt | Granskningen varnar om status bara visas med färg |
| ruta: `stil` | valfritt | `"liten"` för källrader i textrutor |

Granskningen ger **fel** för överlapp, ruta utanför sidan, okänd typ, alt-text över 250 tecken och dubbla tabbordningsnummer, och **varningar** för saknad alt-text, rubrik eller mått, fler än tio dataelement på en sida, utsnitt på olika platser, status bara med färg, sida utan fråga och saknad sida Om data.

## Måttspecifikation (dax_bibliotek.py)

| Fält | Krav | Innehåll |
|---|---|---|
| `titel`, `beskrivning`, `fiktiv` | rekommenderas | Visas i dokumentationen |
| `matttabell` | ja | Tabellen där måtten läggs, t.ex. `Mått` |
| `datum` | för tidsmått | `{"tabell": "Datum", "kolumn": "Datum", "ar": "År"}` |
| `befintliga_matt` | valfritt | Mått som redan finns i modellen och får refereras |
| `matt` | ja | Lista med mått |
| mått: `namn`, `monster` | ja | Unikt namn; mönster enligt `dax-monster.md` |
| mått: `grupp`, `beskrivning`, `format`, `riktning` | rekommenderas | `riktning`: `hog_ar_bra`, `lag_ar_bra` eller `ingen` |
| `summa`, `antal_unika`, `medel` | | `kolumn`, t.ex. `'Hemtjänst'[Utförda timmar]` |
| `antal_rader` | | `tabell` |
| `andel`, `rullande_12_kvot` | | `taljare`, `namnare` (måttnamn) |
| `foregaende_ar`, `foregaende_manad`, `forandring`, `forandring_procent`, `rullande_12`, `ackumulerat_ar` | | `matt`; förändring jämför med samma period föregående år, eller föregående månad med `jamfor: "foregaende_manad"`, och kan ha `skala` (100 för procentenheter) |
| `jamforelse` | | `matt`, `ta_bort_filter` (tabell eller lista), `filter` (DAX-villkor), t.ex. `'Område'[Områdeskod] = "0000"` för riket |
| `skillnad` | | `matt`, `mot`; valfri `skala` |
| `mal` | | `kolumn` och `aggregering` (AVERAGE, MAX, MIN, SUM), eller `varde` **och** `kalla` |
| `status` | | `matt`, `mal`, `riktning`, valfri `tolerans` med `tolerans_kalla` |
| `statustext` | | `status` (namnet på statusmåttet) |
| `alttext` | | `delar`: text och `{"matt": …, "format": …}` |
| `egen` | | `uttryck` (eget DAX) |

Skriptet stoppar vid dubbla namn, okänt mönster, saknade fält, obalanserade parenteser eller citattecken och hänvisningar till mått som inte finns. Det varnar för fasta mål, tidsmått utan datumtabell och tolerans utan källa.
