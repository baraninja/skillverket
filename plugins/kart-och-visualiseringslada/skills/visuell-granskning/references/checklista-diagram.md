# Checklista: diagram och tabeller

Gäller diagram i presentationer, rapporter, dashboards och på webben (pptx-diagram, SVG, PNG, Excel). Prioritet: K = kritiskt, V = viktigt, F = förbättring. Fördjupning i diagramval och utformning: `statistikvisualisering`, `avancerade-diagram`.

## Statistisk korrekthet (granska först)
- [ ] Stapel- och ytdiagram har värdeaxel som börjar på noll. Linjediagram får börja på annat värde om det är tydligt markerat. (K)
- [ ] Axelskalan är linjär och jämn; logaritmisk skala är uttryckligen angiven. Tidsaxeln har lika avstånd mellan lika långa perioder (saknade år syns). (K)
- [ ] Delar av en helhet (cirkel, staplad 100 %) summerar till 100 % – avvikelse bara p.g.a. avrundning och i så fall kommenterad. (K)
- [ ] Siffror i diagram, etiketter, rubrik och brödtext är samma och stämmer med källan. (K)
- [ ] Jämförelser är jämförbara: samma period, definition, population; per invånare eller andel när storlekar skiljer. (K/V)
- [ ] Två värdeaxlar (dubbla y-axlar) används inte, eller är mycket tydligt motiverade och märkta. (V)
- [ ] Ytor och symboler är proportionella mot värdet (ingen 3D, inga uppskalade ikoner i två dimensioner). (K/V)
- [ ] Osäkerhet visas när den finns och är relevant (konfidensintervall, felmarginal, prognosintervall, preliminära värden markerade). (V) Källa: `uk-af-communicating-uncertainty`.
- [ ] Små tal om personer är kontrollerade för röjanderisk (`rojanderiskbedomning`). (V)

## Diagramval
- [ ] Diagramtypen passar budskapet: jämförelse (liggande stapel, sorterad), utveckling (linje), fördelning (histogram, låda), sammansättning (staplad stapel; cirkel bara för 2–5 delar), samband (punkt). (V/F)
- [ ] Många serier: småmultiplar eller markerad serie mot grå bakgrundsserier i stället för spagettidiagram. (F)
- [ ] Kategorier sorteras meningsfullt (efter värde eller naturlig ordning). (F)

## Text och etiketter
- [ ] Rubriken säger budskapet; underrubriken anger mått, enhet, population, geografi och period. (V)
- [ ] Axlar har enhet; etiketter är läsbara (minst 12 px/9 pt på skärm, gärna större) och överlappar inte. (V)
- [ ] Direktetiketter vid linjer/staplar i stället för förklaring när det går. (F)
- [ ] Svensk sifferformatering och samma antal decimaler inom diagrammet. (V)
- [ ] Källa (producent, tabell/nyckeltal, år eller uttagsdatum) och eventuella fotnoter står under diagrammet. (V)

## Färg
- [ ] Kategorifärger går att skilja vid nedsatt färgseende (t.ex. Okabe–Ito; kontrollera med `kontrast.py --palett`). Undvik rött/grönt som enda skillnad. (V) Källa: `okabe-ito-2008-cud`, `uk-af-colours-in-charts`.
- [ ] Datafärger har minst 3:1 mot bakgrunden (WCAG 2.2 1.4.11). (V)
- [ ] Färg används med mening: accentfärg för det viktiga, grått för jämförelse; sekventiell skala för ordnade värden, divergerande bara kring ett meningsfullt mittvärde. (F)
- [ ] Information förmedlas inte enbart med färg (1.4.1). (V)
- [ ] Rutnät och axlar är diskreta (ljust grå) och konkurrerar inte med data. (F)

## Tillgänglighet
- [ ] Alt-text återger huvudbudskapet och trenden, inte bara diagramtypen. (V)
- [ ] Datatabell finns i anslutning (eller länkad) för diagram med många värden. (V)
- [ ] SVG på webben har `<title>`, `<desc>`, `role="img"` och aria-etikett. (V)
- [ ] Diagrammet går att förstå i gråskala (t.ex. utskrift). (F)

## Tabeller
- [ ] Rubrikrad markerad; tal högerställda med samma antal decimaler; enhet i kolumnrubrik. (V)
- [ ] Summor och delsummor stämmer; tomma celler förklarade (".." = uppgift saknas, "–" = noll eller ej tillämpligt enligt teckenförklaring). (K/V)
- [ ] Lagom täthet: diskreta linjer, zebra-rader bara vid breda tabeller. (F)

## Källor
- UK Analysis Function: Data visualisation: charts och colours (`uk-af-data-visualisation-charts`, `uk-af-colours-in-charts`, `uk-analysis-function-guidance`).
- WCAG 2.2: 1.1.1, 1.4.1, 1.4.3, 1.4.11 (`wcag-2-2`).
- Okabe & Ito, Color Universal Design (`okabe-ito-2008-cud`); simulering av färgseende enligt Machado m.fl. 2009 (`machado-2009-cvd-simulation`).
