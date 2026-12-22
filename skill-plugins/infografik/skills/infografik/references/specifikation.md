# Specifikation för bygg_infografik.py

Infografiken beskrivs i en JSON-fil. Skriptet placerar modulerna i ett rutnät med 12 kolumner, bryter text, räknar ut höjder och skriver SVG och/eller PPTX med redigerbara former. Varje siffra i bilden kommer från specifikationen – skriptet räknar aldrig fram egna tal utöver avrundning och skalning.

Kör `python scripts/bygg_infografik.py --exempel` för en startfil och `--ikoner` för ikonlistan.

## Huvudfält

| Fält | Krav | Beskrivning |
|---|---|---|
| `titel` | ja | Rubrik som säger budskapet, t.ex. "Bostadsbyggandet har halverats på två år". |
| `underrubrik` | nej | Vad som visas: mått, område, period. |
| `overrubrik` | nej | Kort etikett ovanför rubriken (serie, avdelning). |
| `kalla` | ja | Källa med tabell eller dokument och hämtdatum. Utan källa avbryts körningen, utom med `--utkast` (då märks bilden UTKAST). |
| `fotnot` | nej | Beräkningar, avrundningar, definitioner. |
| `avsandare` | nej | Organisation eller enhet i sidfoten. |
| `format` | nej | `bild` eller `16:9` (960 × 540 pt), `kvadrat`, `a4-staende`, `a4-liggande`, `a3-staende`, `a3-liggande`, `lang` (flödande höjd). Standard `a4-staende`. |
| `uttryck` | nej | Designuttryck från `skillverket_design`: `institutionell`, `minimalistisk`, `vetenskaplig`, `redaktionell`, `pedagogisk`, `illustrativ`, `kreativ`, `datadriven`, `cinematisk`. |
| `profil` | nej | Grafisk profil i samma format som skillen `grafisk-profil`: `{"name": "…", "colors": {"primary": "#hex", "secondary": "#hex", "text": "#hex", "background": "#hex"}, "fonts": {"heading": "…", "body": "…"}}` eller en sökväg till en sådan JSON-fil. Kontrasten kontrolleras. |
| `rubrikstil` | nej | `band` ger rubriken på färgat fält. |
| `moduler` | ja | Lista med moduler (se nedan). |
| `berakningar`, `data_url`, `hamtat` | nej | Dokumentation av härledda tal och datakällor. Visas inte i bilden men följer med filen – använd dem alltid när ett tal är beräknat. |

## Gemensamt för moduler

| Fält | Beskrivning |
|---|---|
| `typ` | Modultyp. |
| `bredd` | Kolumner av 12 (standard 12). Moduler läggs i rader tills 12 kolumner är fyllda. |
| `ny_rad` | `true` tvingar ny rad. |
| `rubrik` | Modulens rubrik. |
| `kort` | `false` tar bort kortbakgrunden. |
| `farg` | Färg för modulen (hex eller `accent`, `accent2`, `ink`, `muted`). |
| `alt_text` | Egen alt-text. Annars skrivs en automatiskt från innehållet. |

## Modultyper

**hero** – ett stort tal. `varde` (tal), `enhet`, `etikett`, `overrubrik`, `kontext` (jämförelse i en mening), `ikon`, `stil` (`accent` ger färgat kort, annat värde ger ljust kort), `storlek` (skalfaktor).

**nyckeltal** – flera tal i kort. `poster`: lista med `varde`, `enhet`, `etikett`, `ikon`, `forandring` (t.ex. "+1,2 %"), `riktning` (`upp`, `ned`, `neutral` – bara pil, ingen värdering), `farg`. `per_rad` styr antal per rad, `kort_lista: true` ger kompakt lista.

**piktogram** – "3 av 10". Ange `antal` och `av` (heltal) eller `andel` (procent; avrundas till närmaste av `av` och skriver en avrundningsnot – ändra med `avrundning_text`). `ikon` (standard `person`), `etikett`, `stor_text` (ersätter "3 av 10").

**jamforelse** – två eller tre kolumner sida vid sida. `kolumner`: `rubrik`, `ikon`, `etikett`, `enhet`, `punkter` (lista), `farg`. `mitt` ger text i mitten, t.ex. "jämfört med".

**tidslinje** – `handelser`: `datum`, `rubrik`, `text`, `markerad`. `riktning`: `vagrat` eller `lodrat`. `proportionell: true` placerar händelserna efter datum (ÅÅÅÅ-MM-DD, ÅÅÅÅ-MM eller ÅÅÅÅ). `pil: false` tar bort pilen.

**process** – numrerade steg. `steg`: `rubrik`, `text`, `ikon`. `riktning` väljs automatiskt efter bredd.

**stapel** – `data`: `etikett`, `varde`. `riktning`: `vagrat` (standard) eller `lodrat`. `enhet`, `enhet_vid_varde` (visa enheten efter varje värde), `markera` (etiketter som lyfts fram), `sortera: true` (största först), `kompakt: true` (10 000 och mer skrivs "55 tusen", "1,2 miljoner"), `decimaler`, `hojd`, `stapelhojd`.

**linje** – `data` med `x`, `y` för en serie eller `serier`: `namn`, `farg`, `data`. `enhet`, `y_fran_noll` (standard `true`; `false` skriver en not om bruten axel), `axel_decimaler`, `kompakt`, `hojd`.

**isometrisk** – isometriska staplar eller kubtorn för få värden. `stil`: `staplar` eller `kuber`; `enhet_per_kub` (t.ex. 5000) med förklaring i bilden; `data`, `enhet`, `markera`, `hojd`. Används för illustrativa översikter, aldrig när exakta jämförelser är huvudsaken.

**citat** – `text`, `avsandare` (roll, inte namn på privatperson), `ikon`.

**text** – `text` och/eller `punkter`.

**rubrik** – mellanrubrik över hela bredden.

**kolumn** – staplar flera moduler ovanpå varandra i en kolumn: `moduler`.

## Utdata

- `--out fil.svg` eller `--out fil.pptx`; `--pptx` och `--svg` skriver båda.
- PPTX: en bild med redigerbara former och textrutor, grupperade per modul med alt-text. Talaranteckningarna innehåller alt-text, datatabeller och källa. Formatet `bild` ger exakt 16:9; övriga format får bildytan i sitt eget mått.
- `--beskrivning fil.md`: alt-text och datatabeller som text, för tillgänglighet och granskning.
- Skriptet skriver ut varningar för text som inte får plats, överlapp, låg kontrast och innehåll som spräcker ett fast format. Åtgärda alla varningar innan leverans.
