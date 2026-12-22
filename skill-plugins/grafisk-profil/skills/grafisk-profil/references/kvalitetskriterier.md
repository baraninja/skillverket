# Kvalitetskriterier för grafisk profil

**[S]** betyder att skriptet kontrollerar punkten, **[M]** att den kräver manuell kontroll.

## Profilen

- [M] Varje värde kommer från organisationens egen manual eller från användaren. Inga hexkoder är gissade ur bilder eller minne.
- [S] `source` är ifylld: manual, version eller datum och ägande funktion.
- [M] Saknade värden är null och finns som frågor i `_oppna_fragor`.
- [S] Alla färger är giltiga hexkoder med sex tecken, och obligatoriska fält finns.
- [S] Text, dämpad text och länkfärg klarar 4,5:1 mot bakgrunden. Det som bara klarar 3:1 är begränsat till stor text.
- [S] Accentfärg och palett klarar 3:1 mot bakgrunden för grafiska objekt, eller så är begränsningen förklarad och dokumenterad i `dont`.
- [S] Paletten har 4–8 färger, och inga par förväxlas vid deuteranopi eller protanopi. Annars finns en plan med etiketter och mönster.
- [S] Typsnitt har reservtypsnitt, och webbstackarna slutar med en generisk familj.
- [S] `logo.file` är null, och frizon och placering är beskrivna.
- [M] Profilen är inte en kopia av en annan organisations profil, och den antyder inte samarbete med eller godkännande från någon annan.
- [M] Exempelprofiler är märkta `fictional: true`.

## Exporterna

- [M] Stilguiden är renderad och granskad. Färgrutorna stämmer med manualen, kontrasttabellen är begriplig, och typsnitten visas rätt (eller reservtypsnittet är förklarat).
- [S] PowerPoint- och Word-mallarnas tema har profilens färger och typsnitt. Kör `profilkontroll.py` på mallarna – resultatet ska vara 0 avvikelser.
- [M] Formatmallarna i Word följer typografiska skalan och språket är svenska.
- [M] Diagram ritade med matplotlib-stilen har profilens palett, rutnät och axelfärg.
- [M] Mottagarna har typsnitten installerade, eller så är reservtypsnitten acceptabla.

## Profilkontroll av befintligt material

- [S] Färger utanför profilen och nästan rätta färger är listade med plats (tema, formatmall, bild, form, diagram).
- [S] Typsnitt utanför profilen är listade.
- [S] Temats färger och teckensnitt jämförs med profilen.
- [M] Den manuella checklistan är genomgången: logotyp och frizon, att logotypen är organisationens egen och oförvrängd, bildspråk, tonalitet och att färg inte är enda bäraren av information.
- [M] Avvikelser som är avsiktliga (till exempel färger i infogade fotografier eller en partners logotyp) är bedömda och inte automatiskt rättade.
