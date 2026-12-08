# Principer för Excel-rapporter

En Excel-rapport i offentlig sektor används ofta i flera år, av flera personer, och siffrorna hamnar i beslutsunderlag. Den ska därför vara lätt att uppdatera, lätt att granska och svår att förstöra av misstag.

## Bladstruktur

| Blad | Innehåll | Princip |
|---|---|---|
| Översikt | Listval, nyckeltalskort, två till fyra diagram | Svarar på huvudfrågan på en skärm |
| Rapportblad | En matris per mått: enheter × perioder, förändring, medel eller summa | Ett mått per blad; rubrik med mått, enhet och källa |
| Data | Rådata i långt format som Excel-tabell | Ändras bara genom att ny data klistras in |
| Om data | Källa, hämtdatum, villkor, definitioner, kvalitetsnoter och instruktioner | Ska kunna läsas av den som tar över rapporten |

Indata, beräkning och presentation hålls isär. Ingen skriver siffror direkt i rapportbladen.

## Långt format

Data i långt format (en rad per enhet, period och mått) kan filtreras, pivoteras och uppdateras utan att formler behöver skrivas om. Breda tabeller (ett år per kolumn) från Kolada, SCB eller ekonomisystemet görs om till långt format innan de läses in.

Koder (kommunkod, ansvar, verksamhet) lagras som text, så att inledande nollor behålls. Kolada-koden 0180 är inte samma sak som talet 180.

## Formler

- Använd villkorsfunktioner mot namngivna kolumner, till exempel `AVERAGEIFS(d_varde;d_kommun;$A6;d_ar;B$5)`. De tål att data sorteras och att rader läggs till.
- Använd samma formel i hela kolumnen eller raden. Avvikande formler är den vanligaste källan till fel.
- Lägg antaganden (uppräkning, mål, schablon) i egna celler med namn och förklaring, aldrig som tal inne i formler.
- Avrunda bara i presentationen (talformat), inte i beräkningen.

## Saknade värden

- Ett saknat värde är inte noll. En tom cell som räknas som 0 sänker medelvärden och ger falska förändringar.
- Låt beräkningar ge `#N/A` (`IFERROR(…;NA())`) när underlag saknas. Visa dem dämpat med villkorsstyrd formatering och förklara dem i en not.
- Förändring där ett av värdena saknas visas som "..".
- Sekretessmarkerade värden (till exempel Koladas "Privacy") redovisas som saknade med egen förklaring.

## Medelvärden och summor

- **Ovägt medelvärde** av kommuner ger varje kommun samma vikt. Det är inte samma sak som rikets värde. Skriv ut vilket det är.
- Summera bara mått som går att summera (kronor, antal), aldrig andelar eller kvoter.
- Kvoter för en grupp räknas som summa täljare delat med summa nämnare, inte som medel av kvoterna.

## Villkorsstyrd formatering

| Behov | Formatering | Förklaring i not |
|---|---|---|
| Storleksordning i senaste perioden | Datastaplar | "Stapelns längd visar värdet" |
| Mönster i en hel matris | Färgskala ljus–mörk i en nyans | Undvik röd–grön; kontrollera läsbarheten i mörka celler |
| Över eller under en referens | Fet stil och tonad bakgrund | "Fet stil: över riket samma år" |
| Riktning på förändring | Pilar | Pilen kompletterar talet och ersätter det aldrig |
| Tröskel (överskridande) | Regel med fyllning | "Rosa: mer än 50 tkr över budget" |

Värdet ska alltid stå i cellen. Färg får aldrig vara enda bäraren av information.

## Dashboard i Excel

- Ett listval överst (Data > Dataverifiering > Lista) styr nyckeltal och diagram. Formler med INDEX och MATCH hämtar det valda.
- Två till fyra nyckeltalskort: värde, enhet, period, förändring och jämförelse. Ett kort utan jämförelse säger lite.
- Diagram i ett rutnät, två i bredd, med rubriker som säger vad som visas och för vem.
- Riket eller budget visas som referens – grå eller streckad – och det valda i accentfärg.
- Principer för dashboards i allmänhet finns i `dashboarddesign`.

## Diagram

| Fråga | Diagram |
|---|---|
| Utveckling över tid | Linjediagram, högst fem linjer, referens streckad |
| Jämförelse mellan enheter | Liggande stapeldiagram sorterat, referens i grått |
| Delar av en helhet | Stapeldiagram, eller cirkeldiagram med högst fem eller sex delar |
| Två mått med olika enheter | Kombinerat diagram med två axlar – sparsamt, och med tydliga axeltitlar |
| Samband mellan två mått | Punktdiagram |

Varje diagram har rubrik, axeltitel med enhet och källrad i bladet. Y-axeln börjar på noll i stapeldiagram.

## Tillgänglighet i Excel

- Ge blad beskrivande namn och ta bort tomma blad.
- Använd Excel-tabeller med rubrikrad i stället för lösa områden.
- Undvik sammanslagna celler i data och matriser. Rubriker får gärna stå i en cell.
- Ge diagram alt-text som säger budskapet. Skriptet sätter diagrammets rubrik som alt-text. Komplettera med budskapet och de viktigaste värdena i Excel (högerklicka > Redigera alternativtext) innan filen publiceras.
- Kör Granska > Kontrollera hjälpmedel innan filen publiceras.
- En arbetsbok är sällan rätt format för publicering på webben. Publicera hellre data som CSV och resultatet som tillgänglig rapport eller tabell.
