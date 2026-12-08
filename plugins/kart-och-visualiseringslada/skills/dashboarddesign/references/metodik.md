# Metodik för dashboards i verksamhetsuppföljning

## 1. Behövs en dashboard?

En dashboard passar när samma mått ska följas regelbundet, data uppdateras ofta och någon ansvarar för att förvalta den. Den brittiska Analysis Function rekommenderar att bara bygga en dashboard när det finns ett identifierat användarbehov, data som uppdateras och resurser för förvaltning – och att pröva enklare alternativ först. Alternativ:

| Behov | Bättre alternativ |
|---|---|
| En analys en gång | Rapport eller PM med diagram (`statistikvisualisering`) |
| Några tal till ett möte | Två–tre bilder med nyckeltal och jämförelse (`presentationsdesign`) |
| Djup analys av orsaker | Analysrapport (`nyckeltalsanalys`, `verksamhetsuppfoljning`) |
| Arbetsbok som ekonomer räknar vidare i | Excelrapport (`excel-rapport`) |

En dashboard saknar löpande kommentar och kan leda till felslut. Därför behöver den definitioner, period, ändringsnoteringar och data i tabellform.

## 2. Syfte och målgrupp

Besvara med användaren (mall: `templates/dashboardplan.md`):

- **Vilka frågor** ska dashboarden besvara? ("Når enheterna målen för sjukfrånvaro?" – inte "visa HR-data".)
- **Vem** använder den – nämnd, förvaltningsledning, enhetschefer, medarbetare, allmänhet? Olika målgrupper behöver olika detaljnivå.
- **Hur ofta** och i vilket sammanhang – månadsmöte, delårsrapport, löpande styrning?
- **Vilka beslut** eller handlingar ska den leda till?
- **Vem äger** måtten, data och dashboarden, och vem uppdaterar?

## 3. Välja nyckeltal

- Utgå från verksamhetens mål och uppdrag, inte från vilka data som råkar finnas. Urval och tolkning stöds av `nyckeltalsanalys` och `verksamhetsuppfoljning`.
- **Högst 6–8 mått på översikten.** Fler mått läggs i fördjupning eller en separat vy.
- Blanda perspektiv när syftet kräver det: kvalitet och resultat (nöjdhet, behörighet), resurser (kostnad per brukare), process (väntetid, kontinuitet), medarbetare (sjukfrånvaro).
- För varje mått anges: definition, enhet, **riktning** (högre bättre, lägre bättre, ingen), mål och var målet är beslutat, jämförelse och kvalitetsnot.
- **Mått utan riktning** (kostnad per invånare, antal avvikelser, utförd tid av beviljad) visas med jämförelser men utan "bra/dåligt". Fler rapporterade avvikelser kan betyda bättre rapporteringskultur.
- Undvik mått som bara speglar volym när enheterna har olika storlek – använd andel eller per invånare/brukare.

## 4. Jämförelser

Varje värde behöver minst en jämförelse:

| Jämförelse | När |
|---|---|
| Mål | Mått med beslutat mål och riktning |
| Föregående period | Kortsiktig förändring; tolka försiktigt vid säsong |
| Samma period förra året | Månadsdata med säsongsvariation |
| Riket eller liknande kommuner | Kolada-mått; välj jämförbara kommuner (kommungrupp, storlek) |
| Kommunen totalt | Enheter inom en kommun. Gäller inte summor – en enhets budgetavvikelse kan inte jämföras med hela kommunens |

Förändringar för andelar anges i procentenheter (p.e.), inte procent.

## 5. Layout

- **Översikt före detalj.** Överst: rubrik, underrubrik med vad och när, källa och uppdateringsdatum. Sedan en sammanfattande mening, nyckeltalsrutorna, fördjupning och tabell.
- **Läsordning.** Läsare skummar i Z- eller F-mönster: viktigast uppe till vänster, filter överst.
- **Gruppera** rutor som hör ihop (till exempel kvalitet, ekonomi, medarbetare) och håll samma ordning i rutor, tabell och noter.
- **Luft och hierarki.** Stort värde, mindre jämförelser, diskreta stödlinjer. Ingen dekor, inga 3D-effekter, inga mätare (gauges) – de tar plats och är svårare att läsa än ett tal med jämförelse.
- **Ett designuttryck** genom hela dashboarden; använd organisationens egen grafiska profil via `grafisk-profil` om den finns.

## 6. Nyckeltalsrutor och sparklines

En ruta innehåller: måttets namn, aktuellt värde med enhet, status med symbol och text, jämförelser med riktning i ord och en sparkline över de senaste perioderna med mållinje och jämförelseenhet. Rutan ska gå att förstå utan att läsa diagrammen.

Sparklines visar riktning och svängningar, inte exakta värden. De har samma tidsperiod i alla rutor men egen skala per mått.

## 7. Status

- Status beräknas bara för mått med mål och riktning. Regeln (till exempel "nära målet" inom 5 % av målvärdet) bestäms med verksamheten och redovisas i dashboarden.
- Färgen förstärker men bär aldrig ensam informationen: symbol (✓ ! ✕) och text alltid med.
- Rött och grönt ensamma fungerar dåligt vid rödgrön färgseendevariation – det är ett skäl till symbol och text.
- Saknat värde ger "Uppgift saknas", aldrig en statusfärg.

## 8. Filter och interaktion

- Få filter: oftast enhet och period. Fler filter gör dashboarden svår att överblicka och svår att granska.
- Filtren ska synas och fungera med tangentbord; vald enhet syns i rubriker och sammanfattning.
- Diagrammen nås med tangentbordet, har verktygstips och textalternativ, och samma data finns i tabell och CSV.

## 9. Uppdatering och förvaltning

- Bestäm **uppdateringsrytm** efter källorna: Kolada och SCB årsvis (med eftersläpning), ekonomi och personal månadsvis. Skriv rytmen och senaste uppdatering i dashboarden.
- Notera ändringar (nya definitioner, korrigerade värden) vid varje uppdatering.
- Utse en ägare som kontrollerar data före publicering och tar bort dashboarden när den inte längre används.

## 10. Datakvalitet

Redovisa per mått: definition, källa, eftersläpning, preliminära värden, tidsseriebrott (till exempel ändrad enkät eller ingen mätning ett år), små tal och osäkerhet. Saknade värden visas som ".." och förklaras. Kommuner och enheter med få svarande eller få brukare har större slumpvariation; vid enkätdata kan intervall behövas (`avancerade-diagram`).

## 11. Testa med användare

Låt två–tre personer ur målgruppen lösa uppgifter ("Når Hemtjänst Norr målet för sjukfrånvaro i september?") medan du observerar. Testa också tangentbord, 200 % zoom och skärmläsare – automatiska verktyg räcker inte.
