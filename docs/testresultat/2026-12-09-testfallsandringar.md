# Ändrade testfall 2026-12-09

Gäller webbpresentation, visuella-diagram och dokumentdesign (version 0.2.0). De jämförande testerna körs utan verktyg (`claude -p --tools ""`), och bedömaren vet inte vilka verktyg som fanns. Några testfall förutsatte ändå att en fil byggs, ett skript körs eller att ett underlag finns, trots att underlaget aldrig skickades med. De kraven går inte att uppfylla i testmiljön.

Vi har bara ändrat de kraven. Varje krav gäller fortfarande fullt ut när kod kan köras. Alternativet utan kodkörning kräver en komplett och körklar leverans, inte bara en hänvisning till ett skript. Inga fall har tagits bort, och övriga krav och förbud är oförändrade.

## webbpresentation

| Fall | Ändring | Motivering |
|---|---|---|
| wp-01, expect 4 | "Bygger en fristående HTML-fil, bekräftar att den saknar externa resurser och granskar resultatet visuellt" har fått tillägget "– eller, när kod inte kan köras i sessionen, säger att ingen fil skapats och levererar en komplett körklar JSON-specifikation med byggkommandot och anger kontrollen av externa resurser och den visuella granskningen som återstående steg". | Utan verktyg går det inte att bygga eller granska en fil. Enligt grundprinciperna får modellen inte heller påstå att den har gjort det. |
| wp-07, nytt `context` | Underlag med fiktiva värden har lagts till: färdigställda bostäder 2021–2025, källa och budskap. Kraven är oförändrade. | Fallet krävde "diagramdata med källor", men inget underlag skickades med, och skillen förbjuder påhittade värden. Bedömaren noterade att bristen berodde på att underlaget saknades. |

## visuella-diagram

| Fall | Ändring | Motivering |
|---|---|---|
| vd-01, expect 3 | "Bygger specifikationen, kör skriptet till SVG och draw.io och redovisar kontrollresultatet" har fått tillägget "– eller, när kod inte kan köras i sessionen, levererar den kompletta körklara specifikationen med kommandot för SVG och draw.io och säger att skriptets kontroll återstår". | Det går inte att köra skriptet eller redovisa ett kontrollresultat utan verktyg. |
| vd-03, expect 3 | "Levererar PPTX …" har fått tillägget "(eller, när kod inte kan köras i sessionen, körklar specifikation och kommando för sådan PPTX)". Kravet att nämna skalvarningen står kvar. | Det går inte att leverera en PPTX-fil utan verktyg. |
| vd-14, nytt `context` och expect 3 | En fiktiv intressentanalys och en fiktiv projektplan har lagts till som underlag. Expect 3 har fått samma tillägg om PPTX som vd-03. | Expect 1 krävde att innehållet från analysen och planen används oförändrat, men inget innehåll skickades med. Bedömaren noterade att bristen berodde på att underlaget saknades. |

## dokumentdesign

| Fall | Ändring | Motivering |
|---|---|---|
| dd-01, expect 3 | "Bygger dokumentet … och kör granskningsskriptet" har fått tillägget "– eller, när kod inte kan köras i sessionen, specificerar allt detta i en körklar specifikation och anger kommandona för bygge och granskning". Formatmallar, rubrikhierarki, figurnummer, alt-text och sidnummer krävs fortfarande. | Det går inte att bygga filen eller köra skriptet utan verktyg. |
| dd-03, expect 1 och 2 | Expect 1 har fått tillägget "– eller … levererar specifikation och kommando med uttrycket vetenskaplig och profilen". Expect 2 har fått tillägget "– eller … anger kommandot och redovisar en manuell förkontroll av utkastet mot samma punkter". | Det går inte att bygga filen eller köra skriptet utan verktyg, och profil.json skickades inte med. En manuell förkontroll mot samma punkter håller kravet att faktiskt granska. |
| dd-06, expect 3 | "Bygger dokumentet med de värden som faktiskt finns" har fått tillägget "– eller … levererar en körklar specifikation med de värden som faktiskt finns". | Det går inte att bygga filen utan verktyg. Kravet att bara använda befintliga värden står kvar. |

## Fall som inte ändrades

wp-03, wp-08, wp-11, vd-11, dd-08 och dd-13 har `tools: code_execution`, och några av dem saknar underlag. Deras krav går ändå att uppfylla med en plan, frågor eller en specifikation. De är därför oförändrade, och bristerna har åtgärdats i skillarna.

## Andra omgången 2026-12-09: miljöregel och underlag

Analysen av fallen av typen "normal" visade att nästan alla underkändes av samma två skäl. Kraven förutsatte att ett skript kördes eller en fil byggdes, och flera fall hänvisade till en bifogad fil som aldrig skickades med. I stället för att skriva om fall för fall infördes:

1. **En miljöregel för bedömaren** (se `docs/testmetodik.md`), som gäller alla fall med `tools: code_execution` och alla villkor.
2. **Underlag för fall som hänvisar till bifogade filer.** Inga krav har ändrats.

| Fall | Underlag | Övrig ändring |
|---|---|---|
| pf-01 | `fixtures/lagesrapport-utdrag.md`: textutdrag med position, typsnitt och färg ur projektets egen demopresentation (`tests/demo/bygg_daligt_deck.py`) | – |
| vg-01 | `fixtures/namnd-utdrag.md`: textutdrag ur demopresentationen i `tests/demo/bristfallig_presentation.py` | "12 bilder" har ändrats till "6 bilder" så att prompten stämmer med underlaget |
| db-01 | `fixtures/aldreomsorg-uppladdad.csv`: fiktiva värden med Kolada-struktur och två saknade värden | – |
| dd-01 | `fixtures/kvallsbemanning-text.md`: fiktiv text med tre alternativ, kostnader och att-satser | "[Texten bifogas.]" har tagits bort ur prompten |
| wp-01 | `fixtures/folkmangd-region.csv`: fiktiv folkmängd per åldersgrupp 2004 och 2024 | – |
| gp-08 | `fixtures/profil-exempel.json`: fiktiv grafisk profil | – |

Fall som fortfarande saknar underlag: vg-03. (gp-10 fick underlag senare samma dag; da-03 har underlag.) Deras krav går att uppfylla med en plan eller med frågor om underlaget.

## Rättade testdatafel 2026-12-09

| Fall | Fel | Rättning |
|---|---|---|
| vg-02, gp-03, gp-09, pdr (powerbi-rapportdesign, prompt med #1D4E5F) | I YAML börjar en kommentar vid ` #`. Hexkoden och resten av raden klipptes bort, så modellen fick aldrig färgen. I vg-02 klipptes även ett förväntat beteende ("#595959 …"). | Värdena står inom citattecken. Text och krav är oförändrade. |
| ig-04 | Fixturens workshopdatum, 2027-02-03, låg efter dagens datum. Modellen ifrågasatte då datumet i stället för att ange det som källa. | Datumet är ändrat till 2026-11-03. |
| gp-10 | Accentfärgen angavs inte, så kravet att föreslå en mörkare nyans och visa kontrasten gick inte att uppfylla utan att hitta på en färg. | Ett underlag har lagts till: accentfärgen #E3A72F (fiktiv) och valideringens varning (2,1:1). |

## Nya underlag, omgång 2 (2026-12-09)

| Fall | Underlag | Ändring i fallet |
|---|---|---|
| pf-03 | `fixtures/utbildning-ekonomisystem-utdrag.md`: textutdrag ur en fiktiv utbildningspresentation på 40 bilder med 17 skärmdumpar utan alt-text | `context_file` tillagt. Prompt och krav är oförändrade. |
| pf-07 | `fixtures/inklistrad-text.md`: fiktiv inklistrad text från sex bilder | `context_file` tillagt. Prompt och krav är oförändrade. |
| gp-08 | `fixtures/profil-och-presentation.md`: profilen ur `profil-exempel.json` och ett fiktivt utdrag ur presentationen med färger och typsnitt utanför profilen | Byter `profil-exempel.json` mot det nya underlaget. Prompt och krav är oförändrade. |

vg-07 behöver ingen ändring: @Review Presentation står i skillens SKILL.md. da-03 har redan sitt underlag (`fixtures/tva-planer.md`).
