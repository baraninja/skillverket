# Format och tryck

Läs när du väljer produkt och format (steg 2) och när trycksaken ska till ett tryckeri. Uppgifterna om tryckteknik är allmänna branschbegrepp; **tryckeriets egna krav gäller alltid före det som står här**.

## Innehåll

1. Produkter och format
2. Utfall, skärmärken och säkerhetsmarginal
3. Folder med rullfals
4. Roll-up
5. Färg: RGB, CMYK och PDF/X
6. Typsnitt och PDF
7. Beställning hos tryckeri
8. Kontorsutskrift

## 1. Produkter och format

| Produkt | Standardformat | Andra format | Typisk användning |
|---|---|---|---|
| `affisch` | A3 stående | A4, A2, A1, A0, egen storlek (`"500x700mm"`), `"liggande": true` | Anslagstavlor, entréer, skyltfönster |
| `flygblad` | A5, fram- och baksida | A6, DL (99 × 210 mm) | Utdelning, brevlådor, disk |
| `rollup` | 850 × 2000 mm | `rollup-1000` (1000 × 2000 mm) | Mässor, entréer, evenemang |
| `folder` | A4 tredelad (rullfals) | – | Informationsfolder i ställ |

## 2. Utfall, skärmärken och säkerhetsmarginal

- **Utfall** är extra yta utanför slutformatet som skärs bort. Färgfält och bilder som går ut till kanten måste fortsätta ut i utfallet, annars kan en vit kant synas. Skriptet använder 3 mm som standard (`utfall_mm`), vilket är vanligt för små format; roll-ups och storformat kräver ofta mer.
- **Skärmärken** visar var arket ska skäras och placeras utanför utfallet. Vissa tryckerier vill ha dem, andra inte – fråga.
- **Säkerhetsmarginal:** text och logotyp hålls minst några millimeter innanför slutformatet. Skriptets marginaler är proportionella mot formatet (minst 8 mm).
- Tryck-PDF:en har **TrimBox** (slutformat) och **BleedBox** (slutformat plus utfall) satta, så att tryckeriets program kan läsa formatet.

## 3. Folder med rullfals

En A4 (297 × 210 mm liggande) falsas två gånger så att en panel viks in. Den infällda panelen måste vara något smalare för att inte stuka i falsen. Skriptet använder:

| Sida | Paneler från vänster | Falsar |
|---|---|---|
| Utsida | infälld (97 mm) · baksida (100 mm) · framsida (100 mm) | 97 och 197 mm |
| Insida | 100 mm · 100 mm · 97 mm | 100 och 200 mm |

Falsmärken ritas i utfallet. Panelbredderna är vanliga men inte universella – tryckeriet kan vilja ha andra mått beroende på papperstjocklek.

## 4. Roll-up

- Nedersta delen döljs ofta av kassetten och syns dåligt i ögonhöjd. Skriptet lägger en **fotzon** (standard 200 mm, `fotzon_mm`) där bara färg och kontaktrad hamnar och varnar om innehåll hamnar där.
- Viktigaste budskapet i övre halvan – i ögonhöjd för en stående person.
- Be om tryckeriets mall: utfall, fotzon och eventuell överkant för upphängning varierar mellan stativ.

## 5. Färg: RGB, CMYK och PDF/X

- Skärmar visar färg i **RGB**. Tryck sker oftast med fyra färger, **CMYK**. Konverteringen görs med en färgprofil som beror på tryckmetod och papper.
- Skriptets PDF är **RGB utan utdataprofil**. Den är alltså **inte PDF/X** (den standardfamilj som tryckerier ofta efterfrågar). Det är ett medvetet val: korrekt konvertering kräver profilen från tryckeriet.
- Tryckrapporten visar en **grov, profillös CMYK-omräkning** av färgerna. Den används bara för att hitta riskfärger – mycket mättade blå, gröna och orange RGB-färger kan bli mattare i tryck – och ska inte skickas som tryckvärden.
- Gör så här: skicka PDF:en och be tryckeriet konvertera med sin profil och ta fram korrektur. Om organisationens grafiska profil anger CMYK- eller Pantone-värden ska tryckeriet använda dem.
- Svart text sätts som RGB-svart och kan bli fyrfärgssvart vid konvertering. Det fungerar för stor text men kan ge suddiga kanter i liten text – be tryckeriet sätta text i ren svart (K).

## 6. Typsnitt och PDF

- Typsnitten bäddas in (TrueType) och tryckrapporten listar vilka som bäddats in. Saknas det önskade typsnittet på datorn används närmaste ersättare (Arial, Helvetica, Liberation Sans eller DejaVu Sans) – kontrollera listan.
- Kontrollera att organisationens licens för typsnittet tillåter inbäddning.
- Tryck-PDF:en är inte en tillgänglighetsanpassad PDF (PDF/UA). Lägg i stället ut textversionen digitalt.

## 7. Beställning hos tryckeri

Fråga eller ange: format och upplaga, papper (vikt och yta), en- eller dubbelsidigt, falsning, utfall och märken, färgprofil, korrektur, leveransdatum. Skicka tryck-PDF:en och tryckrapporten.

## 8. Kontorsutskrift

Använd skärm-PDF:en (`--pdf-skarm`, utan utfall och märken). Kontorsskrivare har en kant som inte går att skriva ut – färgfält till kanten får en vit ram. Skriv ut i **faktisk storlek**.
