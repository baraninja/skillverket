# ADR-0006: Statisk webbplats utan ramverk

**Status:** Beslutad 2026-12-08

## Beslut
Webbplatsen genereras av `tooling/skillverket/website.py` som ren HTML. Den använder en CSS-fil och en JavaScript-fil för sökning och filtrering. Katalogdatat bäddas in i sidan. Det finns inga npm-beroenden och ingen server.

## Alternativ som förkastades
Statiska sajtgeneratorer som Astro, Eleventy och Hugo ger bättre ergonomi men lägger till byggberoenden och uppdateringsbehov. Volymen motiverar det inte i dag. Beslutet kan omprövas om webbplatsen växer kraftigt, eftersom registret är oförändrat.

## Konsekvenser
+ Minimal underhållsbörda. Fungerar offline och utan JavaScript.
− Sidmallarna ligger i Python-kod.
