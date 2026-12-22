# Tillgänglighet i Power BI-rapporter

Fördjupning för steg 6–7. Funktionerna beskrivs enligt Microsoft Learn, "Design Power BI reports for accessibility" (kontrollerad 2026-12-08). Kraven kommer från DOS-lagen (2018:1937), EN 301 549 och WCAG 2.2.

## Innehåll

1. Krav
2. Funktioner i Power BI
3. Checklista före publicering
4. Det Power BI inte löser

## 1. Krav

Rapporter som en offentlig aktör publicerar på webben eller i intranät omfattas av DOS-lagen och ska ingå i tillgänglighetsredogörelsen. Kraven bygger på EN 301 549, som hänvisar till WCAG. Även interna rapporter ska kunna användas av medarbetare med funktionsnedsättning.

## 2. Funktioner i Power BI

| Funktion | Var | Tänk på |
|---|---|---|
| **Alt-text** | Format > Allmänt > Alt-text | Högst 250 tecken. Beskriv slutsatsen, inte diagramtypen. Kan göras dynamisk med ett DAX-mått (villkorsstyrd formatering, knappen fx). |
| **Tabbordning** | Visa > Markering > Tabbordning | Följ läsordningen. Dölj dekorativa former och bilder i tabbordningen. |
| **Rubriker** | Rubrik på varje visuellt element | Skärmläsare läser rubrik, typ och alt-text. Rubriken ska säga vad elementet visar. |
| **Högkontrast** | Automatiskt i Power BI Desktop med Windows högkontrastläge; i tjänsten Visa > Högkontrastfärger i redigeringsläget | Provas efter att temat är klart. |
| **Visa som tabell** | Alt+Skift+F11 | Skärmläsarvänlig datatabell för ett visuellt element. Gör ändå en tabellsida eller nedladdning för den som behöver data. |
| **Markörer** | Linjediagram > Markörer | Olika form per serie så att färg inte är enda skillnaden. |
| **Tooltips** | – | Skärmläsare läser inte rapportknappbeskrivningar. Lägg aldrig viktig information bara där. |

Microsofts checklista anger bland annat kontrast minst 4,5:1 för text, att färg inte är enda informationsbärare, markörer i linje- och punktdiagram, och att rapporter provas med tangentbord och skärmläsare.

## 3. Checklista före publicering

- [ ] Varje visuellt element som bär information har rubrik och alt-text (högst 250 tecken, slutsats och tidsperiod).
- [ ] Nyckeltalskort har dynamisk alt-text med aktuellt värde, jämförelse och status.
- [ ] Tabbordningen följer läsordningen på varje sida; dekor är dold.
- [ ] Text har minst 4,5:1 kontrast, grafiska element minst 3:1 (temakontrollen).
- [ ] Status visas med symbol och ord, inte bara färg. Serier skiljs med markörer eller direktetiketter.
- [ ] Rapporten fungerar i Windows högkontrastläge.
- [ ] Inga viktiga uppgifter finns bara i tooltips eller bakom klick.
- [ ] Sidan Om data finns med definitioner, källor och kontakt.
- [ ] Rapporten är provad med bara tangentbord och med skärmläsare (till exempel NVDA eller Skärmläsaren i Windows).
- [ ] Data finns också som tabell eller nedladdning.
- [ ] Språket i rubriker och texter är klarspråk; förkortningar förklaras.

## 4. Det Power BI inte löser

- Interaktiva diagram är svåra att använda med skärmläsare även med alt-text. Publicera därför också en tillgänglig tabell eller en textsammanfattning.
- Publicering i en webbsida via inbäddning eller Publicera på webben ärver webbsidans tillgänglighet. Prova den publicerade sidan, inte bara rapporten.
- En fullständig granskning av den publicerade rapporten görs med `tillganglighetsgranskning`.
