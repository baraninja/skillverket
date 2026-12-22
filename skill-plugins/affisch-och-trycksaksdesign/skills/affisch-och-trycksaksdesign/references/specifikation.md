# Specifikation – trycksak.py

Läs när du skriver JSON-specifikationen (steg 3). `python scripts/trycksak.py --exempel` skriver ut ett komplett exempel.

## Innehåll

1. Fält på toppnivå
2. Innehåll
3. Folderns paneler
4. Utdata och kontroller

## 1. Fält på toppnivå

| Fält | Standard | Beskrivning |
|---|---|---|
| `produkt` | `affisch` | `affisch`, `flygblad`, `rollup` eller `folder` |
| `format` | per produkt | `A0`–`A6`, `DL`, `rollup-850`, `rollup-1000` eller t.ex. `"500x700mm"` |
| `liggande` | `false` | Liggande format (affisch) |
| `utfall_mm` | `3` | Utfall på alla sidor (0–20) |
| `skarmarken` | `true` | Skär- och falsmärken i tryck-PDF:en |
| `uttryck` | `redaktionell` | Designuttryck ur `skillverket_design`; `--profil` ersätter färger och typsnitt |
| `rubriktypsnitt`, `brodtypsnitt` | temats | Ersätter typsnitt (måste finnas på datorn) |
| `lasavstand_m` | – | `{"rubrik": 4, "fakta": 2, "brodtext": 1, "qr": 0.5}` – mål för tryckrapporten |
| `fotzon_mm`, `visa_fotzon` | `200`, `true` | Roll-up: höjd på fotzonen och om en streckad hjälplinje ritas |

## 2. Innehåll (`innehall`)

| Fält | Krav | Beskrivning |
|---|---|---|
| `rubrik` | krav | 3–8 ord; varning över 70 tecken |
| `avsandare` | krav | Vem som står bakom |
| `etikett` | valfritt | Kort kategori ovanför rubriken |
| `underrubrik` | valfritt | En mening |
| `nar`, `var` | valfritt | Visas stort med etiketterna "När" och "Var" |
| `brodtext`, `punkter` | valfritt | Varning över 60 ord på affisch och roll-up |
| `uppmaning` | valfritt | Knappliknande fält; bakgrunden mörkas tills kontrasten räcker |
| `qr` | valfritt | `{"url": "https://…", "text": "Läs mer", "visa_adress": true, "niva": "M"}` |
| `kontakt` | valfritt | Rad i sidfoten |
| `bak_rubrik` | valfritt | Flygbladets baksida |
| `sprakversioner` | valfritt | `[{"sprak": "English", "kod": "en", "text": "…"}]` |

## 3. Folderns paneler (`innehall.paneler`)

| Nyckel | Plats | Fält |
|---|---|---|
| framsida | utsida höger | Byggs av `etikett`, `rubrik`, `underrubrik`, `uppmaning` |
| `kontakt` | utsida mitten (baksida) | Lista med rader; QR och avsändare läggs till |
| `infalld` | utsida vänster (97 mm) | `rubrik`, `text`, `punkter`, `faktaruta` |
| `insida_1`, `insida_2`, `insida_3` | insida | `rubrik`, `text`, `punkter`, `faktaruta` |

## 4. Utdata och kontroller

| Flagga | Resultat |
|---|---|
| `--pdf` | Tryck-PDF med utfall, märken, TrimBox och BleedBox, inbäddade typsnitt |
| `--pdf-skarm` | Slutformat utan utfall och märken (granskning, e-post, kontorsutskrift) |
| `--png`, `--svg` | Förhandsvisning respektive vektorfil av första sidan |
| `--pptx` | Redigerbar PowerPoint, en bild per sida |
| `--rapport` | Tryckrapport: format, typsnitt, läsavstånd, kontrast, färgrisker, QR och checklista |
| `--text` | Textversion i Markdown |
| `--profil` | Grafisk profil i JSON (se `grafisk-profil`) |

Skriptet **stoppar** vid okänd produkt, saknad rubrik eller avsändare, orimligt utfall och personnummer. Det **varnar** för lång rubrik och brödtext, QR-adress utan https eller med lång adress, text som inte ryms, innehåll i roll-upens fotzon och höger-till-vänster-skrift.
