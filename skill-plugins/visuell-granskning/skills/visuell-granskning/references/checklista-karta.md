# Checklista: tematiska kartor

Gäller koropletkartor, symbolkartor och flödeskartor över kommuner, län, DeSO/RegSO. Prioritet: K = kritiskt, V = viktigt, F = förbättring. Skillen `kartvisualisering` har egna skript för kodmatchning, klassindelning och kartgranskning – använd dem för kartor som produceras där.

## Data och geografi
- [ ] Alla områden är matchade på kod (inte namn); omatchade och sammanslagna/delade kommuner är hanterade och redovisade. (K)
- [ ] Gränserna gäller samma år som data (kommunindelning, DeSO-version). (V)
- [ ] Värden är normaliserade när områdena skiljer sig i storlek: andel, per 1 000 invånare eller per km² – inte absoluta tal i en koroplet. (K)
- [ ] Saknade och skyddade (sekretessmarkerade) värden har en egen, neutral symbol och står i teckenförklaringen – de visas aldrig som noll eller lägsta klass. (K)
- [ ] Små områden med få personer är kontrollerade för röjanderisk (`rojanderiskbedomning`). (V)

## Klassindelning och färgskala
- [ ] Klassindelningsmetoden passar fördelningen och är angiven (kvantiler, jämna intervall, naturliga brytpunkter, egna gränser). (V)
- [ ] Antal klasser är rimligt (ofta 4–6). (F)
- [ ] Klassgränserna är runda, icke-överlappande och täcker alla värden ("10,0–14,9", inte "10–15" och "15–20"). (V)
- [ ] Sekventiell skala för värden med en riktning; divergerande bara kring ett meningsfullt mittvärde (t.ex. riket eller 0). (V) Källa: `harrower-brewer-2003`.
- [ ] Ljushetssteg är tydliga och fungerar vid nedsatt färgseende och i gråskala. (V)
- [ ] Mörkast = mest (eller tydligt angivet annars). (F)

## Kartelement
- [ ] Rubrik med budskap; underrubrik med mått, enhet, period. (V)
- [ ] Teckenförklaring med enhet, klassgränser, saknade/skyddade värden. (V)
- [ ] Källa för data och för gränser (t.ex. SCB, Lantmäteriet), år. (V) Källa: `lantmateriet-kommun-lan-rike`.
- [ ] Projektion lämplig för Sverige (SWEREF 99 TM) – inte Web Mercator för ytjämförelser. (F)
- [ ] Ortnamn/etiketter läsbara och inte överlappande; små områden (t.ex. storstadskommuner) går att se, eventuellt med inzoomning. (V)
- [ ] Skalstock eller norrpil bara när det tillför något. (F)

## Tillgänglighet och tolkning
- [ ] Alt-text beskriver mönstret (var värdena är höga/låga) och hänvisar till tabell. (V)
- [ ] Tabell med alla områdens värden finns som alternativ. (V)
- [ ] Text på kartan minst 4,5:1 mot underliggande färg; gränslinjer syns mot alla klassfärger. (V)
- [ ] Kartan överdriver inte stora glesa områden: överväg kartogram, punktkarta eller stapeldiagram som komplement. (F)

## Källor
- `harrower-brewer-2003` (färgskalor för kartor), `lantmateriet-kommun-lan-rike`, `scb-digitala-granser`, `wcag-2-2`, `scb-rojandekontroll-handbok`.
