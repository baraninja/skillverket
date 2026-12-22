# Kvalitetskriterier för kartor

Gå igenom listan innan kartan lämnas över. Punkter markerade (S) kontrolleras av `scripts/kartgranskning.py`; övriga kräver att du tittar på kartan.

## Data och koder
- [ ] Kodmatchningen är körd och redovisad: matchade, omatchade, dubbletter, saknade områden. (S delvis)
- [ ] Inga rader är matchade på gissning; tvetydiga namn är avgjorda av användaren.
- [ ] Värdena är kopplade på kod. (S)
- [ ] Rätt nivå (kommun/län), rätt år, rätt population (t.ex. hemkommun eller skolkommun).
- [ ] Kod- och indelningsändringar är hanterade vid jämförelser över tid.
- [ ] Riket och andra aggregat är borttagna från ytorna men används som referens där det passar.

## Mått och klassning
- [ ] Koropleten visar andel, kvot, per invånare eller förändring – inte absoluta tal utan varning. (S)
- [ ] Klassindelningen är vald efter syfte och motiverad i metodnoten.
- [ ] Klasserna täcker hela dataomfånget och inga värden hamnar utanför. (S)
- [ ] 4–6 klasser (högst 7), inga oavsiktligt tomma klasser. (S)
- [ ] Samma klassgränser i alla paneler vid jämförelser över tid. (S för små multiplar)
- [ ] Divergerande skala bara kring ett meningsfullt referensvärde.

## Saknade och skyddade värden
- [ ] Skyddade värden har egen markering och egen post i teckenförklaringen. (S)
- [ ] Saknade värden har egen markering och egen post. (S)
- [ ] Inga skyddade eller saknade värden har fått en klassfärg eller ersatts med uppskattningar. (S)
- [ ] Röjanderisk är bedömd om data bygger på få individer (`rojanderiskbedomning`).

## Kartbild
- [ ] Alla 290 kommuner eller 21 län är ritade. (S)
- [ ] Rubriken säger budskapet; underrubriken mått, enhet och år.
- [ ] Teckenförklaringen har variabel, enhet, klasser i svensk sifferformat och antal per klass. (S för antal klasser)
- [ ] Inzoomningar för storstadsområdena när små kommuner bär budskapet; rutorna är markerade på huvudkartan.
- [ ] Etiketter krockar inte och är få.
- [ ] Källa med tabell eller nyckeltal och år, "Egen beräkning" vid omräkning. (S)
- [ ] Gränskälla och projektion (SWEREF 99 TM) anges. (S)
- [ ] Noter om metodförbehåll (få svarande, tidsseriebrott, röjandeskydd).

## Tillgänglighet
- [ ] Klasserna går att skilja i gråskala och vid nedsatt färgseende (inga röd–gröna par).
- [ ] Text har minst 4,5:1 i kontrast; inget budskap bärs av färg enbart.
- [ ] Alt-text eller datatabell finns (inbyggt i SVG och HTML; skriv alt-text för PNG i PowerPoint och Word).
- [ ] HTML-kartan går att använda med tangentbord och har datatabell.

## Geografisk datakvalitet
- [ ] Gränserna är paketets SCB-gränser eller en annan verifierad källa – inga handritade eller genererade gränser.
- [ ] Kartan används inte för mätning, avstånd eller adressbestämning.
- [ ] Historiska jämförelser före 2003 eller länskartor före 2007 är markerade som osäkra eller görs med rätt årgång.
