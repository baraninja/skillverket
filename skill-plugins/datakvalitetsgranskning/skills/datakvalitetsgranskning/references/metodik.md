# Metodik för datakvalitetsgranskning

Fördjupning till SKILL.md. Läs det avsnitt som behövs.

## Innehåll

1. Kvalitetsramverk och hur de hänger ihop
2. Kontrollfrågor per dimension
3. Saknade värden och bortfall
4. Extremvärden och misstänkta värden
5. Konsistens- och rimlighetsregler
6. Jämförbarhet över tid och mellan enheter
7. Röjanderisk – första bedömning
8. Från fynd till lämplighetsbedömning

## 1. Kvalitetsramverk

Det finns två huvudperspektiv. Använd båda vid behov.

**Statistikperspektivet** (kvalitet i en statistisk produkt):
- **SCB:s kvalitetsbegrepp** för den officiella statistiken (SCB-FS 2016:17 och SCB:s handbok *Kvalitet för den officiella statistiken*) har fem huvudkomponenter: *relevans*, *tillförlitlighet*, *aktualitet och punktlighet*, *tillgänglighet och tydlighet* samt *jämförbarhet och samanvändbarhet*. Komponenterna knyter an till kvalitetskriterierna i 3 a § lagen (2001:99) om den officiella statistiken (relevans, noggrannhet, aktualitet, punktlighet, tillgänglighet och tydlighet, jämförbarhet, samstämmighet).
- **European Statistics Code of Practice** (reviderad 2017) har 16 principer i tre grupper: institutionell miljö, statistiska processer och statistisk output. Principerna för output – relevans, korrekthet och tillförlitlighet, aktualitet och punktlighet, samstämmighet och jämförbarhet, tillgänglighet och tydlighet – motsvarar i stort SCB:s komponenter.
- **ESS Quality Assurance Framework** (version 2.0, 2019) operationaliserar uppförandekoden med metoder och verktyg.

**Dataperspektivet** (kvalitet i ett dataset eller register):
- **UK Government Data Quality Framework** (Government Data Quality Hub, 2020) använder sex dimensioner från DAMA UK: *fullständighet* (completeness), *unikhet* (uniqueness), *konsistens* (consistency), *aktualitet* (timeliness), *giltighet* (validity) och *korrekthet* (accuracy). Ramverket betonar att kvalitet är "fit for purpose", att man ska känna sina användare och bedöma kvalitet i hela datalivscykeln.
- **Internationella standarder:** ISO 8000 (datakvalitet och masterdata) och ISO/IEC 25012 (datakvalitetsmodell). Nämns här bara som referens; återge inte standardtext.

| Fråga | SCB/ESS | UK DQF |
|---|---|---|
| Mäter data rätt sak för behovet? | Relevans | (Användarbehov, princip 2) |
| Är värdena rätt? | Tillförlitlighet / korrekthet | Korrekthet, giltighet |
| Finns allt? | Tillförlitlighet (täckning, bortfall) | Fullständighet, unikhet |
| Är data färska och i tid? | Aktualitet och punktlighet | Aktualitet |
| Hänger data ihop? | Jämförbarhet och samanvändbarhet | Konsistens |
| Går data att förstå och använda? | Tillgänglighet och tydlighet | (Kommunikation, princip 4) |

## 2. Kontrollfrågor per dimension

**Fullständighet**
- Finns alla förväntade enheter (290 kommuner, 21 regioner, alla enheter i verksamheten)?
- Finns alla perioder? Saknas enstaka år för vissa enheter?
- Andel saknade per variabel och per enhet. Koncentreras bortfallet till vissa enheter eller år?

**Unikhet**
- Vilken kombination av variabler ska vara unik (t.ex. kommunkod + år + kön)? Kontrollera den.
- Är dubbletter identiska (inläsningsfel) eller olika värden för samma nyckel (versionsproblem)?

**Giltighet**
- Format: kommunkoder fyra siffror med inledande nolla, länskoder två siffror, datum i ett format.
- Tillåtna värden: kategorier enligt kodlista, andelar 0–100, inga negativa antal.
- Typ: tal lagrade som text, decimalkomma kontra decimalpunkt, tusentalsavgränsare.

**Korrekthet**
- Rimlighet: storleksordning, förändring mellan år (t.ex. mer än ±30 procent), jämfört med liknande enheter.
- Jämförelse med oberoende källa: summera och jämför med publicerad total (t.ex. SCB, Kolada, årsredovisning).
- Mätfel: självrapporterade uppgifter, manuell registrering, systembyten.

**Konsistens**
- Delar summerar till totalen (kvinnor + män = totalt – men inte alltid vid röjandeskydd med störning).
- Logiska samband: antal timmar ≥ 0, utförda ≤ beviljade (om definitionen säger så), startdatum före slutdatum.
- Samma enhet har samma namn och kod i alla tabeller.

**Aktualitet och punktlighet**
- Referensperiod kontra publiceringsdatum. Är uppgifterna preliminära? Revideras de senare?
- Passar perioden frågan (t.ex. budgetbeslut 2027 på data från 2023)?

**Jämförbarhet** – se avsnitt 6.

**Täckning och bortfall**
- Övertäckning (enheter som inte borde ingå, t.ex. avlidna, utflyttade) och undertäckning (enheter som saknas, t.ex. privata utförare).
- Svarsfrekvens och objektsbortfall i enkäter; partiellt bortfall per fråga.

## 3. Saknade värden och bortfall

| Mekanism | Betydelse | Konsekvens för analys |
|---|---|---|
| MCAR – Missing Completely At Random | Bortfallet är oberoende av alla variabler | Fullständiga fall ger väntevärdesriktiga skattningar, men lägre precision |
| MAR – Missing At Random | Bortfallet beror på observerade variabler (t.ex. ålder) | Fullständiga fall kan bli snedvridna; viktning eller multipel imputation med de observerade variablerna kan minska problemet |
| MNAR – Missing Not At Random | Bortfallet beror på det saknade värdet självt | Inga standardmetoder löser problemet; gör känslighetsanalyser och redovisa osäkerheten |

Begreppen kommer från Rubin och beskrivs utförligt i van Buuren, *Flexible Imputation of Missing Data*.

Praktiska steg:
1. Kartlägg vad markeringar betyder ("..", "-", tomt, 0) – läs metadata.
2. Beskriv bortfallets omfattning per variabel, enhet och period.
3. Jämför enheter med och utan bortfall på observerade variabler. Skillnader talar emot MCAR.
4. Resonera om mekanismen utifrån insamlingen (vem svarar inte, och varför?).
5. Föreslå hantering och redovisa den: exkludera, viktning, imputation (med statistiker), eller avstå från slutsatser.

Imputera aldrig själv utan verktyg och utan att redovisa metoden. Ersätt aldrig saknade värden med noll eller medelvärde utan att säga det och motivera.

## 4. Extremvärden och misstänkta värden

- **Identifiera:** kvartilavstånd (värden utanför kvartil ± 1,5 eller 3 × IQR), jämförelse med föregående år och liknande enheter, rimlighetsgränser från sakkunskap.
- **Misstänkta värden:** felkoder (99, 999, −9), standardvärden från system (1900-01-01), avrundade värden som avviker i mönster, tappade decimaler (28,4 → 284).
- **Pröva orsaken:** verkligt extremt värde (liten kommun med en dyr placering), registreringsfel, enhetsfel (kronor kontra tusentals kronor), definitionsskillnad.
- **Hantera:** rätta i samråd med dataägaren, markera, redovisa analys med och utan värdet. Ta aldrig bort enbart för att värdet är extremt.
- Små kommuner har naturligt större variation – se `statistisk-analys` för slumpvariation i små tal.

## 5. Konsistens- och rimlighetsregler

Formulera regler som kan prövas, gärna tillsammans med verksamheten:

| Regel | Exempel |
|---|---|
| Intervall | 0 ≤ andel ≤ 100 |
| Summering | Summa per stadsdel = kommuntotal |
| Logik | Antal brukare > 0 om kostnad > 0 |
| Förändring | Förändring mot föregående år inom ±30 % annars kontroll |
| Referens | Kommunkod finns i SCB:s kodlista för aktuellt år |
| Unikhet | En rad per kommunkod och år |

## 6. Jämförbarhet över tid och mellan enheter

**Över tid – tidsseriebrott uppstår vid:**
- Klassificeringsbyten (SNI, SSYK, utbildningsnomenklatur SUN, verksamhetsindelningar i räkenskapssammandraget).
- Ändrade definitioner eller beräkningar av nyckeltal.
- Ändrad insamlingsmetod (enkät till register, systembyte, ny enkätfråga).
- Ändrad kommun- eller regionindelning och organisationsförändringar.
- Ändrat röjandeskydd (t.ex. övergång till störningsmetod).
Hantering: markera brottet i diagram och tabeller, använd omräknade serier om producenten har tagit fram sådana, jämför bara inom samma definition, eller beskriv förändringen i ord.

**Mellan enheter:**
- Samma definition men olika registreringspraxis.
- Olika organisering (egen regi, privata utförare, kommunalförbund) som påverkar vad som ingår.
- Olika befolkningsstruktur – jämför med standardiserade mått där det behövs (se `statistisk-analys`).
- Olika storlek – små enheter har större slumpvariation.

## 7. Röjanderisk – första bedömning

En granskning ska flagga risker, inte göra den formella röjandekontrollen.
- **Små celler:** tabeller med få individer per cell (en vanlig tumregel är färre än 3–5, men gränsen bestäms av den statistikansvariga och statistikområdet).
- **Dominans:** en enhet står för nästan hela cellvärdet (t.ex. en arbetsgivare i en bransch i en kommun).
- **Differensröjande:** två publicerade tabeller kan tillsammans avslöja en liten cell.
- **Mikrodata:** ovanliga kombinationer av bakgrundsvariabler kan identifiera personer även utan namn.
- **Publicerad statistik med störning:** SCB använder Cell Key Method för viss registerbaserad statistik. Då kan delar inte summeras exakt till totalen, och egna summeringar får större osäkerhet.
För formell kontroll: SCB:s *Handbok i statistisk röjandekontroll* och `rojanderiskbedomning`.

## 8. Från fynd till lämplighetsbedömning

1. Lista fynden och bedöm **påverkan på just analysfrågan** (hög, medel, låg).
2. Fråga: kan felet ändra slutsatsen (rangordning, riktning, storleksordning)?
3. Kan bristen åtgärdas före analys? Kan den hanteras genom att begränsa frågan (t.ex. jämföra färre år eller bara större kommuner)?
4. Väg samman till en av de tre bedömningarna (lämpliga, lämpliga med förbehåll, inte lämpliga) och motivera.
5. Ange vad som skulle ändra bedömningen (t.ex. "om dataägaren bekräftar att 2025 års definition är densamma").
