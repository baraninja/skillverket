# Specifikation för diagram.py

Diagrammet beskrivs i en JSON-fil. Skriptet räknar ut layouten (lager, simbanor, träd, rutnät, tidsaxel), drar kopplingar ortogonalt runt figurerna, ritar teckenförklaring, rubrik och källa och kontrollerar överlapp. Kör `python scripts/diagram.py --exempel <typ>` för en startfil per typ.

## Gemensamma fält

| Fält | Krav | Beskrivning |
|---|---|---|
| `typ` | ja | `flode`, `simbana`, `hierarki`, `beslutstrad`, `matris`, `ekosystem`, `kundresa`, `tjanstekarta`, `orsakslopp`, `gantt`, `fardplan`, `beroenden`, `raci`. |
| `titel` | ja | Rubrik. Säg vad diagrammet visar och gärna läget ("nuläge", "förslag", "beslutad 2027-03-01"). |
| `underrubrik` | nej | Avgränsning, organisation, version. |
| `kalla` | ja | Underlag: kartläggning, workshop, beslut, dokument med datum. Fiktiva exempel märks som fiktiva. Utan källa avbryts körningen, utom med `--utkast`. |
| `fotnot` | nej | Avgränsningar och förenklingar. |
| `uttryck`, `profil` | nej | Designuttryck och grafisk profil (samma som i `grafisk-profil`). |
| `textstorlek` | nej | Punkter, standard 10,5. |
| `nodbredd` | nej | Standardbredd för figurer, standard 150 pt. |
| `streckad_betyder` | nej | Förklaringstext för streckade kopplingar. |
| `alt_text` | nej | Egen alt-text; annars skrivs en från innehållet. |

## Figurtyper (`typ` på noder i flöde, simbana, beroenden och beslutsträd)

`start`, `slut` (rundad stav), `aktivitet` (standard, rundad rektangel), `beslut` (romb), `dokument`, `data` (parallellogram), `system` (cylinder), `delprocess` (dubbla kanter), `extern` (streckad), `handelse` och `vantan` (cirkel), `milstolpe` (sexhörning). Använda typer förklaras automatiskt i teckenförklaringen.

## Per diagramtyp

**flode** och **beroenden** – `noder`: `id`, `text`, `typ`, `beskrivning`. `kanter`: `fran`, `till`, `text` (t.ex. "Ja"/"Nej"), `stil: "streckad"`. `riktning`: `TB` (uppifrån, standard för flöde) eller `LR` (vänster till höger, standard för beroenden). Cykler hanteras: återkopplingar dras runt diagrammet.

**simbana** – `banor`: `id`, `namn` (roll eller enhet, inte personnamn). `noder` som i flöde plus `bana` och valfritt `kolumn` (heltal, låser steget i en kolumn). `kanter` som i flöde. Stegen placeras i kolumner efter flödets ordning; kopplingar mellan banor dras i kanaler mellan kolumnerna.

**hierarki** (organisationsschema) – `noder`: `id`, `text`, `over` (överordnad nods id; roten saknar `over`), `beskrivning`, `typ: "stab"` (streckad ram), `grupp` (färgad kategori med förklaring). `stapla_lov` (standard 4): enheter utan underenheter staplas lodrätt när de är minst så många. Använd funktioner och roller, inte personnamn, om inte organisationen själv publicerar namnen.

**beslutstrad** – `noder`: `id`, `text`, `fran` (föregående nod), `svar` (etikett på kopplingen, t.ex. "Ja"). Noder utan barn blir utfall.

**matris** (makt/intresse eller annan 2 × 2) – `poster`: `text`, `x`, `y` (tal på skalan), `grupp`. `axlar`: `{"x": "Intresse", "y": "Inflytande"}`. `kvadranter`: fyra texter i ordningen övre vänster, övre höger, nedre vänster, nedre höger. `skala` (standard `[0, 10]`). `anmarkning` ersätter standardnoten om att placeringen inte är en rangordning.

**ekosystem** – `centrum`: `{"text": …}`. `ringar`: namn inifrån och ut. `aktorer`: `text`, `ring` (index), `kategori`, `id`. `relationer`: `fran`, `till` (aktörs-id eller `centrum`), `text`, `stil`.

**kundresa** – `persona`: `{"namn": "…"}` (fiktiv persona, inte en verklig person). `faser`: `namn`, `handlingar`, `kontaktpunkter`, `tankar`, `kansla` (−2 till +2, från underlaget), `smartpunkter`, `mojligheter`. Rader utan innehåll utelämnas.

**tjanstekarta** (service blueprint) – `steg`: `namn`, `bevis`, `kund`, `frontstage`, `backstage`, `stod`. `floden`: `fran`, `till` med id i formen `rad-stegnummer` (`kund-2`, `backstage-3`), `text`, `stil`. Kundens handlingar kopplas i följd automatiskt.

**orsakslopp** – `variabler`: `id`, `text` (mätbar storhet utan riktning: "Arbetsbelastning", inte "Ökad arbetsbelastning"). `samband`: `fran`, `till`, `polaritet` (`+` eller `-`), `fordrojning: true`, `bojning`. `loopar`: `id` (R1, B1), `typ` (`R` förstärkande, `B` balanserande), `noder`, `text`, valfritt `x`, `y`.

**gantt** – `aktiviteter`: `id`, `text`, `start`, `slut` (ÅÅÅÅ-MM-DD, ÅÅÅÅ-MM eller ÅÅÅÅ-K1), `grupp`, `ansvar` (roll), `beroende` (lista med id), `milstolpe: true`. `milstolpar`: `text`, `datum` (lodräta beslutspunkter). `skala`: `vecka`, `manad` eller `kvartal` (väljs annars efter periodens längd; veckor med ISO-veckonummer). `idag`: lägesdatum – ritas bara om det anges.

**fardplan** – `spar`: lista med spårnamn. `poster`: `text`, `spar`, `start`, `slut` (gärna kvartal: `2027-K1`), `status: "planerad"` (streckad, ljusare). Överlappande poster i samma spår läggs på egna rader.

**raci** – `roller`: lista. `aktiviteter`: `text`, `tilldelning`: `{"Roll": "A"}` (R, A, C, I eller kombinationer som "AR"). Skriptet varnar om en aktivitet inte har exakt ett A eller saknar R.

## Utdata

- `--out fil.svg` – vektorbild med rubrik, teckenförklaring, källa, alt-text och dold beskrivning.
- `--drawio fil.drawio` – redigerbart i diagrams.net/draw.io: figurer med kopplade kopplingar och simbanor som behållare.
- `--mermaid fil.mmd` – Mermaid-text för flöde, simbana (som grupper), hierarki, beslutsträd, beroenden, orsakslopp och ekosystem (flowchart), matris (quadrantChart), kundresa (journey), gantt och färdplan (gantt). Tjänstekarta och RACI saknar motsvarighet.
- `--pptx fil.pptx` – PowerPoint med redigerbara former, textrutor och kopplingslinjer som sitter fast i figurerna. `--pptx-format 16:9` (standard) skalar in diagrammet på en vanlig bild och varnar om texten blir för liten; `exakt` ger en bild i diagrammets storlek.
- Utskriften listar antal figurer och kopplingar, Mermaid-begränsningar och kontrollresultat: överlappande etiketter eller figurer, kopplingar genom figurer och text som inte får plats.
