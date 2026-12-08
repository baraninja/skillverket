# Kvalitetskriterier för avancerade diagram

Gå igenom listan innan diagrammet lämnas över. Skriptets integritetskontroller täcker en del automatiskt – de övriga kräver att du tittar på bilden.

## Data och integritet

- [ ] Alla värden kommer från underlaget eller en angiven källa med tabell-id eller nyckeltal och hämtdatum. Inga värden är uppskattade eller ifyllda.
- [ ] Saknade värden visas som saknade (glapp, skraffering, ".."), aldrig som noll.
- [ ] Delar summerar till helheten (sankey, treemap, vattenfall) – eller skillnaden redovisas som restpost eller i fotnoten.
- [ ] Staplar, ytor och vattenfall börjar på noll. Linjediagram med utsnitt av axeln säger det i bilden.
- [ ] Andelar är beräknade på rätt bas (pyramid: hela befolkningen; andelar per grupp anges tydligt).
- [ ] Osäkerhet som finns i underlaget visas (intervall, band, felmarginal) och dess typ förklaras.
- [ ] Prognoser och scenarier är märkta som beräkningar, med antaganden och bandtyp.
- [ ] Tidsseriebrott, ändrade definitioner och glapp (till exempel ingen mätning ett år) står i fotnoten.
- [ ] Löpande eller fasta priser anges för ekonomiska serier.
- [ ] Skriptets anmärkningar är åtgärdade eller förklarade.

## Budskap

- [ ] Rubriken säger budskapet och stöds av data – kontrollera påståenden om "flest", "ökat", "sedan" mot värdena.
- [ ] Underrubriken anger vad som mäts, var, när och i vilken enhet.
- [ ] Det som budskapet gäller är framhävt (markering, färg, annotering); övrigt är nedtonat.
- [ ] Diagramformen är den enklaste som bär budskapet.
- [ ] Rangordningar och små skillnader tolkas inte bortom osäkerheten.

## Design

- [ ] Etiketter, annoteringar och förklaringar krockar inte och är läsbara (minst cirka 11 px i skärmformat).
- [ ] Direktetiketter i stället för förklaringsruta där det går.
- [ ] Färger: högst 6–8 kategorier, färgblindsäker palett, kontrast minst 3:1 för grafik och 4,5:1 för text.
- [ ] Svensk sifferformatering: mellanslag för tusental, decimalkomma, äkta minustecken, "%" med mellanslag.
- [ ] Rimligt antal decimaler, samma i diagram och tabell.
- [ ] Källraden finns i bilden.
- [ ] Ingen verklig organisations logotyp eller grafiska profil används utan att det är organisationens eget material.

## Tillgänglighet och format

- [ ] Alt-text som säger budskapet.
- [ ] HTML: tangentbordsnavigering, datatabell och CSV fungerar; animering startar inte av sig själv.
- [ ] Rätt format för kanalen: SVG eller PDF för tryck, PNG för bildspel och e-post, HTML för webben.
- [ ] Bilden har tittats på efter rendering – inte bara koden.

## Vanliga fel att leta efter

| Fel | Åtgärd |
|---|---|
| Rubriken säger "minskat varje år" men ett år ökar | Ändra rubriken efter data |
| Sankeynod som inte balanserar | Lägg till restpost eller kontrollera brutto/netto |
| Negativ post i treemap | Redovisa i fotnot eller använd stapeldiagram |
| Pyramid med andelar per kön | Räkna om till andel av hela befolkningen |
| Prognoslinje utan band | Lägg till intervall eller skriv att osäkerheten inte är kvantifierad |
| Scenariospann beskrivet som "sannolikt intervall" | Använd `bandtyp: scenario` och rätt formulering |
| För många serier i samma färgfamilj | Markera några, tona ned övriga, eller småmultiplar |
