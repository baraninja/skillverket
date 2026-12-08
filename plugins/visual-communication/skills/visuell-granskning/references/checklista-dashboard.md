# Checklista: dashboards

Gäller Power BI, Excel-dashboards och HTML-dashboards. Prioritet: K = kritiskt, V = viktigt, F = förbättring. Fördjupning i utformning: `dashboarddesign`.

## Syfte och hierarki
- [ ] Det framgår vem dashboarden är för och vilka frågor/beslut den stöder. (V) Källa: `uk-af-building-dashboards`.
- [ ] De viktigaste nyckeltalen ligger överst till vänster; detaljer längre ned eller på undersidor. (F)
- [ ] Högst ca 5–9 visuella element per vy; varje element besvarar en fråga. (F) AI-verkstadens rekommendation.
- [ ] Nyckeltalskort visar jämförelse (mål, föregående period, riket) och riktning med text eller symbol – inte bara färg. (V)

## Data och korrekthet
- [ ] Datum för senaste uppdatering och dataperiod syns. (V)
- [ ] Källa och definition för varje nyckeltal är åtkomliga (info-ikon, metodsida). (V)
- [ ] Siffror i kort, diagram och tabeller är konsistenta för samma filterval. (K)
- [ ] Filter och urval syns tydligt (vilket år, vilken enhet); standardvalet är rimligt. (V)
- [ ] Diagrammen följer `references/checklista-diagram.md` (nollpunkt, skala, färg). (K/V)
- [ ] Saknade och skyddade värden visas som sådana, inte som noll. (K)

## Layout och konsekvens
- [ ] Grid med jämna marginaler och avstånd; element linjerade. (F)
- [ ] Samma färg betyder samma sak i alla vyer; samma format för samma mått. (V)
- [ ] Rubriker på alla visualiseringar; enheter angivna. (V)

## Tillgänglighet och användbarhet
- [ ] Kontrast enligt WCAG 2.2 (text 4,5:1, grafik och kontroller 3:1). (V)
- [ ] Går att använda med tangentbord; fokus syns; tabbordningen är logisk. (V) WCAG 2.2 2.1.1, 2.4.3, 2.4.7.
- [ ] Alternativ text för visualiseringar och möjlighet att visa data som tabell. (V)
- [ ] Fungerar vid 200 % zoom och på mindre skärm (omflöde). (V) 1.4.4, 1.4.10.
- [ ] Rörelse och automatisk uppdatering kan pausas; respekterar minskad rörelse. (V) 2.2.2.

## Test
- [ ] Testad med representativa användare och uppgifter. (V) Källa: `uk-af-testing-dashboards`.
- [ ] Prestanda: vyer laddar inom rimlig tid med verklig datamängd. (F)

## Källor
- `uk-af-building-dashboards`, `uk-af-testing-dashboards`, `uk-af-data-visualisation-charts`, `wcag-2-2`.
