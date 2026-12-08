# Kvalitetskriterier – checklista före leverans

Gå igenom listan innan du lämnar en utvärderingsplan eller resultatrapport. Åtgärda eller redovisa varje punkt som inte är uppfylld.

## Ärlighet och spårbarhet
- [ ] Inga resultat, siffror eller citat från testkörningar är påhittade. Det som inte har körts är märkt som plan eller mall.
- [ ] Det framgår vem som kört testerna, när, med vilken modellversion, systemprompt, temperatur och kunskapskälla.
- [ ] Leverantörens egna uppgifter är skilda från oberoende testresultat.

## Design
- [ ] Användningsfall och beslutet som utvärderingen ska stödja är beskrivna.
- [ ] Godkännandekriterier och stoppkriterier är satta före resultaten.
- [ ] Minst en baslinje finns, eller det står uttryckligen att jämförelse saknas.
- [ ] Testmängden innehåller typiska fall, kantfall, fientliga fall, fall utanför syftet och – där det är relevant – gruppvarianter.
- [ ] Facit är framtaget eller godkänt av verksamhetsexperter.
- [ ] En del av testmängden är hemlig för utvecklare och leverantör.
- [ ] Testdata är syntetiska eller rättsligt bedömda.

## Bedömning
- [ ] Bedömningsmetod är vald per dimension och motiverad.
- [ ] Mänsklig bedömning är blindad och rubriken har kalibrerats.
- [ ] Samstämmighet mellan bedömare är redovisad.
- [ ] Om LLM som domare används: kalibrerad mot människor, positionsbyte vid parvis jämförelse, annan modellfamilj än den som testas.
- [ ] Verktygsanvändning är bedömd utifrån loggar och miljöns tillstånd.

## Statistik
- [ ] Varje andel har n och osäkerhetsintervall.
- [ ] Testfall har körts flera gånger och spridningen är redovisad.
- [ ] Jämförelser mellan versioner är parvisa på samma fall.
- [ ] Gruppskillnader redovisas med n per grupp och med försiktighet.
- [ ] "Inga fel hittades" är inte formulerat som "felfri" eller "säker".

## Rapport
- [ ] Sammanfattningen kan läsas fristående av en beslutsfattare.
- [ ] Det som inte har testats står lika tydligt som det som har testats.
- [ ] Rättsliga hänvisningar har kontrolldatum.
- [ ] Mänsklig granskning anges konkret per roll.
- [ ] Rapporten innehåller ingen rekommendation formulerad som ett beslut.
