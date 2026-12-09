# Datamodell, radnivåsäkerhet, publicering och prestanda

Översikt för steg 4. Skillen bygger inga modeller eller behörigheter – den hjälper att ställa rätt krav och granska. Uppgifterna om Microsofts funktioner kommer från Microsoft Learn (kontrollerade 2026-12-08, se `kallor.md`).

## Innehåll

1. Stjärnschema
2. Datumtabell och jämförelsedata
3. Radnivåsäkerhet (RLS)
4. Publicering och delning
5. Prestanda

## 1. Stjärnschema

Microsoft rekommenderar att modellens tabeller är antingen **dimensionstabeller** (för filtrering och gruppering, till exempel Datum, Enhet, Område, Insats) eller **faktatabeller** (för summering, till exempel Hemtjänst med timmar per brukare och månad). Faktatabeller ska ha en konsekvent granularitet.

Exempel för hemtjänstuppföljning (fiktivt):

```
Datum ─┐            ┌─ Enhet
       ├─ Hemtjänst ┤
Område ┘  (fakta)   └─ Insatstyp
Datum ── Kontinuitet (fakta) ── Enhet
Datum ── Brukarundersökning (fakta, ett värde per område och år) ── Område
Mål (en rad per enhet och år)
```

- Relationer en-till-många från dimension till fakta, enkelriktade.
- Dölj nyckelkolumner och kolumner som bara ska summeras via mått.
- Beskrivande namn och beskrivningar på tabeller, kolumner och mått (Microsoft, optimeringsguiden) – beskrivningarna syns i datapanelen och hjälper även Copilot.
- Rollspelande datum (beslutsdatum, verkställighetsdatum) löses med en datumtabell per roll eller med inaktiva relationer och USERELATIONSHIP.

## 2. Datumtabell och jämförelsedata

- En rad per dag, inga luckor, markerad som datumtabell, med kolumner för år, månad (sorteringskolumn), kvartal och tertial om verksamheten följer upp per tertial.
- Jämförelsedata från Kolada eller SCB läggs som egna faktatabeller med område och år. Ange källa, hämtdatum och nyckeltalets id i tabellbeskrivningen och på sidan Om data.
- Blanda inte egna verksamhetsdata och nationell statistik med olika definitioner i samma mått utan att säga det.

## 3. Radnivåsäkerhet (RLS)

Enligt Microsoft Learn:
- Roller och DAX-filter definieras i **Power BI Desktop** (Modellering > Hantera roller). Medlemmar läggs till i **Power BI-tjänsten** (semantisk modell > Säkerhet). Rollen provas med **Testa som roll**.
- RLS begränsar bara användare med rollen **Visningsprogram** (Viewer). Administratörer, medlemmar och deltagare i arbetsytan ser all data.
- **Dynamisk RLS** använder `USERPRINCIPALNAME()` och en mappningstabell (användare → enhet). Mappningstabellen är i sig personuppgifter och ska hanteras därefter.
- RLS begränsar rader, inte kolumner (för kolumner finns objektnivåsäkerhet). Microsoft 365-grupper kan inte läggas till i roller.

AI-verkstadens råd:
- Utgå från behovet: behöver chefer bara se sin enhet, eller är aggregerade värden för alla enheter offentliga ändå? Fler roller ger mer förvaltning.
- RLS skyddar **inte** mot att små tal röjer enskilda. Skydda små tal i modellen eller källan (`rojanderiskbedomning`).
- Testa varje roll med en riktig användare med rollen Visningsprogram, inte bara med Testa som roll.
- Dokumentera roller, filter och ansvarig i rapportens förvaltningsdokumentation.

## 4. Publicering och delning

- Publicera till en arbetsyta och dela via en **app** till målgruppen. Ge läsare rollen Visningsprogram.
- **Publicera på webben** gör rapporten offentlig för alla med länken och ska bara användas för data som får vara offentliga – aldrig för interna eller personrelaterade data. Kontrollera organisationens regler; administratören kan stänga av funktionen.
- En rapport som en offentlig aktör publicerar på sin webbplats omfattas av DOS-lagen och ska ingå i tillgänglighetsredogörelsen.
- Schemalagd uppdatering kräver ofta en gateway för lokala källor. Visa "senast uppdaterad" på varje sida.
- Exporter till PowerPoint och PDF: kontrollera att alt-texter följer med och att mörka teman fungerar i utskrift.

## 5. Prestanda

Enligt Microsofts optimeringsguide:
- Begränsa antalet visuella element per sida och använd detaljgenomgång eller knappbeskrivningssidor för detaljer.
- Använd snäva filter, till exempel Top N i stora tabeller.
- Använd **Prestandaanalys** (Optimera > Prestandaanalys) för att se vilka visuella element som tar tid, och öppna deras DAX-fråga i DAX-frågevyn.

AI-verkstadens råd: importläge för uppföljningsdata som uppdateras månadsvis, aggregera i källan till den granularitet rapporten behöver, och undvik beräknade kolumner som kan göras i Power Query eller källan.
