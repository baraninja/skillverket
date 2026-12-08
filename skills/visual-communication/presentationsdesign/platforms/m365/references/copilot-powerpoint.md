# Att styra Copilot i PowerPoint

I PowerPoint-appen körs inte skillens skript. Skillen ger i stället Copilot struktur, text och designval, och talar om för användaren vad hen behöver göra själv. Läget gäller december 2026; Copilots förmågor ändras ofta.

## Före första prompten

1. **Mall eller Brand Kit.** Be användaren öppna organisationens mall (Arkiv > Nytt > organisationens mallar) eller välja ett Brand Kit via **+ > Select brand** innan något skapas. Copilot bygger på mallens layouter och tillämpar valt kit. Skillen kan inte själv välja eller ladda en mall.
2. **Underlag.** Copilot kan skapa en presentation från ett Word-dokument. Är underlaget en rapport: gör först storyline och bildplan (`references/berattelse.md`) och använd planen som prompt, hellre än att låta Copilot sammanfatta hela rapporten.
3. **Skill.** Användaren väljer skillen via **+ > Choose skills** eller skriver @presentationsdesign.

## Promptmönster

Ge Copilot en bild eller ett avsnitt i taget. Exempel:

> Skapa en bild med rubriken "Antalet invånare över 80 år ökar med en tredjedel till 2035". Använd en layout med diagram till vänster och kort slutsats till höger. Diagrammet: stapeldiagram med värdena i tabellen nedan, markera 2035. Källrad längst ned: "Källa: [källa och år]". Högst 30 ord text utöver diagrammet.

> Gör om punktlistan på bild 4 till en SmartArt-tidslinje med fem steg. Behåll texten men korta varje steg till högst åtta ord.

> Skriv om rubrikerna på alla bilder till budskapsrubriker: hela meningar som säger slutsatsen. Ändra inga siffror.

> Korta texten på bild 6 till högst 40 ord. Flytta det som tas bort till talaranteckningarna.

Regler för prompterna:
- Ange alltid värden och källa uttryckligen – be aldrig Copilot "hitta" siffror.
- Be om diagram från en tabell i prompten eller i presentationen, och kontrollera varje värde efteråt.
- Be om en idé per bild och budskapsrubriker.

## Vad användaren gör själv

Animationer, övergångar, Designer och talaranteckningar är inte dokumenterade som Copilot-förmågor. Ge användaren stegen:

- **Talaranteckningar:** klistra in talarmanuset (som skillen skrivit) i anteckningsfältet under varje bild (Visa > Anteckningar).
- **Övergångar:** fliken Övergångar > Tona > Använd för alla. Ingen övergång i nämnd om inte annat önskas.
- **Animationer:** markera objektet > fliken Animeringar > Tona > Effektalternativ: Efter stycke.
- **Klickbar översikt:** Infoga > Zoom > Sammanfattningszoom > markera avsnittsbilderna.
- **Länkar i dagordningen:** markera texten > Infoga > Länk > Plats i det här dokumentet > välj bild.
- **Tillgänglighet:** Granska > Kontrollera tillgänglighet; åtgärda rubriker, alt-text och läsordning (markeringsfönstret).

## Granska resultatet

Copilot kan formulera om och lägga till innehåll. Gå därför igenom:
- att alla siffror och citat finns i underlaget,
- att rubrikerna fortfarande är budskap och inte har blivit allmänna,
- att mallens typsnitt och färger används (ingen fri formatering),
- att text inte understiger 18 pt.

Behöver användaren en exakt, skriptbyggd fil (inbyggda diagram från data, länkad dagordning, animationer): bygg den i Copilot Chat eller Cowork med `scripts/bygg_presentation.py` och öppna den sedan i PowerPoint.
