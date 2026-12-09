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
