# Specifikation – workshopmaterial.py

Läs när du skriver JSON-specifikationen (steg 3). `python scripts/workshopmaterial.py --exempel` skriver ut ett komplett exempel.

## Innehåll

1. Gemensamma fält
2. Fält per materialtyp
3. Facilitatorsbilder
4. Utdata och varningar

## 1. Gemensamma fält

| Fält | Krav | Beskrivning |
|---|---|---|
| `workshop.titel`, `workshop.datum`, `workshop.arrangor`, `workshop.plats` | valfria | Visas i bladens sidfot och på titelbilden |
| `uttryck` | valfritt | Designuttryck ur `skillverket_design` (standard `pedagogisk`) |
| `format` | valfritt | `A3` (standard), `A4`, `A2`, `A1` eller t.ex. `500x700mm` |
| `liggande` | valfritt | `true` (standard) eller `false` |
| `material` | krav | Lista med blad, se nedan |

Varje blad har `typ` (krav), `rubrik` (krav – en fråga eller uppgift), `id` (filnamn, annars `blad-1` …), `instruktion`, `tid_min` och `metod` (visas i sidfoten).

## 2. Fält per materialtyp

| Typ | Egna fält |
|---|---|
| `intressentkarta` | `centrum` (text i mitten), `ringar` (standard: direkt berörda, indirekt berörda, omvärld), `sektorer` (högst 8), `steg` (instruktion i sidopanelen), `paminnelser` (kryssrutor) |
| `paverkan-intresse`, `prioriteringsmatris`, `swot` | Förval för axlar och fält. Kan skrivas över med `x`, `y` (`[namn, låg, hög]`), `falt` (fyra `{namn, fraga}`) och `not` |
| `fyrfalt` | `falt` (exakt fyra), valfritt `x`, `y`, `kolumner`, `rader`, `not` |
| `kundresa` | `faser` (krav, högst 7), `rader` (standard: gör, tänker och känner, kontaktytor, smärtpunkter, möjligheter), `kanslokurva` (standard `true`) |
| `retro` | `kolumner` (2–5, `{namn, fraga}`), `atgarder` (standard `true`) |
| `prickrostning` | `alternativ` (2–16), `prickar`, `max_per_alternativ`, `blanda` (slumpad ordning), `fro` (heltal – samma frö ger samma ordning) |

## 3. Facilitatorsbilder

```json
"facilitator": {
  "agenda": [{"tid": "09.00", "block": "Välkommen", "metod": "valfritt"}],
  "ovningar": [{"material": "id-på-blad", "titel": "valfri", "syfte": "…", "steg": ["…"], "tid_min": 15}],
  "nasta_steg": ["…"]
}
```

En övning som hänvisar till ett blad får bladets rubrik som titel och visar det som material.

## 4. Utdata och varningar

| Flagga | Resultat |
|---|---|
| `--pdf` | En sida per blad, inbäddade typsnitt, ingen beskärning (kontorsutskrift) |
| `--svg-mapp` | `<id>.svg` per blad med title och desc |
| `--png-mapp` | `<id>.png` per blad, standard 150 dpi (`--png-dpi`) |
| `--pptx` | En bild per blad i pappersformat, redigerbara former och textrutor |
| `--drawio` | En sida per blad i samma draw.io-fil |
| `--facilitator` | 16:9-bilder i PowerPoint |
| `--profil` | Grafisk profil i JSON (se `grafisk-profil`) |

Skriptet stoppar vid okänd typ, saknad rubrik, för få eller för många alternativ och innehåll som ser ut som personnummer. Det varnar för text som inte ryms, för många faser och för många prickar i förhållande till alternativen.
