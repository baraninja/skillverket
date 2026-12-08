# Metodik för processkartläggning

Fördjupning till SKILL.md. Läs det avsnitt som behövs för steget du arbetar med.

## Innehåll

1. Begrepp
2. Avgränsning och SIPOC
3. Simbanor och flödesbeskrivning
4. Roller och ansvar – RACI
5. Tidsmått och flödeseffektivitet
6. Överlämningar, flaskhalsar, dubbelarbete och beroenden
7. Värdekategorier och slöseri
8. Förbättringsarbete och lean – med forskningens reservationer
9. BPMN 2.0 som valfri notation
10. Mermaid för simbanor

## 1. Begrepp

| Begrepp | Betydelse i skillen |
|---|---|
| Process | Återkommande kedja av aktiviteter som förädlar ett behov eller ett ärende till ett resultat för en mottagare. |
| Processägare | Den roll som ansvarar för att processen fungerar över enhetsgränser. Finns ofta inte formellt i offentlig sektor – notera det. |
| Aktivitet | Ett arbetsmoment, formulerat som verb + objekt ("Kontrollera fullständighet"). |
| Beslutspunkt | Ett vägval med två eller flera utfall ("Komplett? ja/nej"). Skilj på arbetsbeslut och formella beslut i ärendet. |
| Överlämning | När arbetet eller ärendet går från en roll, enhet eller organisation till en annan. |
| Ledtid | Tiden från processens start till slut för ett ärende, som mottagaren upplever den. |
| Bearbetningstid | Den tid någon faktiskt arbetar med ärendet. |
| Väntetid | Ledtid minus bearbetningstid: köer, liggtid, väntan på komplettering, sammanträden. |
| Genomflöde | Antal ärenden som avslutas per tidsenhet. |

## 2. Avgränsning och SIPOC

SIPOC (Suppliers, Inputs, Process, Outputs, Customers) är ett etablerat verktyg från kvalitets- och förbättringsarbete för att avgränsa en process på övergripande nivå innan detaljkartläggning. På svenska: leverantörer, insatsvaror/underlag, process, resultat, kunder/mottagare.

Arbetsordning som fungerar i workshop:
1. Namnge processen och dess syfte i en mening.
2. Bestäm start- och sluthändelse.
3. Beskriv processen i 4–7 huvudsteg (P).
4. Resultat (O) – vad som lämnar processen. Mottagare (C) – vem som får det och vad som är värde för dem.
5. Underlag (I) – vad som behövs för att starta och genomföra. Leverantörer (S) – vem som levererar underlaget.
6. Lägg till krav från mottagare och regelverk (t.ex. tidsfrister, formkrav).

Vanliga fel: för många huvudsteg; mottagare som bara är interna (nämnden) när den egentliga mottagaren är invånaren; att glömma "osynliga" leverantörer som andra myndigheter eller e-tjänster.

## 3. Simbanor och flödesbeskrivning

En simbana (swimlane) visar aktiviteterna i den ordning de sker, uppdelade per roll eller enhet. Den gör överlämningar och väntan synliga.

Regler:
- En bana per roll eller enhet (inte per person). Ta med mottagaren och externa parter som egna banor.
- Ett steg = en aktivitet. Numrera stegen.
- Beslutspunkter skrivs som frågor med utfall och vart varje utfall leder.
- Återflöden (komplettering, retur) ska synas – de förklarar ofta långa ledtider.
- Börja med huvudflödet ("lyckliga vägen"), lägg sedan till de vanligaste avvikelserna. Försök inte rita alla undantag.

**Tabellformat** (huvudformat, fungerar överallt): kolumnerna Steg, Roll/bana, Aktivitet, In, Ut, System/informationskälla, Beslut/utfall, Nästa steg, Tid (bearbetning/väntan), Källa för tiden, Kommentar. Se `templates/simbana.md`.

## 4. Roller och ansvar – RACI

RACI är etablerad praxis för att tydliggöra ansvar per aktivitet eller beslut:
- **R – Responsible (utför):** gör arbetet.
- **A – Accountable (ansvarar):** står för resultatet och godkänner. Exakt en per aktivitet.
- **C – Consulted (konsulteras):** ger synpunkter innan; tvåvägskommunikation.
- **I – Informed (informeras):** får veta efteråt; envägskommunikation.

Kontroller: varje rad har exakt ett A; inget steg saknar R; roller med många A kan vara flaskhalsar; många C fördröjer.

Offentlig sektor: A för ett formellt beslut i ett ärende är den som har beslutanderätten enligt lag eller delegationsordning (nämnden eller delegaten) – inte automatiskt chefen. RACI ersätter inte delegationsordningen; den ska stämma med den.

## 5. Tidsmått och flödeseffektivitet

**Flödeseffektivitet** = summa bearbetningstid / ledtid. Begreppet har populariserats av Modig och Åhlström, som skiljer flödeseffektivitet (fokus på mottagarens ärende) från resurseffektivitet (fokus på att resurserna är fullt utnyttjade). Hög resursbeläggning ger ofta köer och längre ledtider.

Exempel: ett ärende har 3 timmar bearbetningstid och 30 kalenderdagars ledtid. Räknat i arbetstimmar (30 kalenderdagar ≈ 21 arbetsdagar × 8 h = 168 h) blir flödeseffektiviteten cirka 2 procent. Ange alltid vilken tidsenhet som använts – kalendertid och arbetstid ger olika resultat.

Mätråd:
- Använd ärendesystemets tidsstämplar för ledtid när det går (registrering → beslut → expediering). Redovisa median och spridning (t.ex. 75:e och 90:e percentilen), inte bara medelvärde – fördelningen är nästan alltid skev.
- Bearbetningstid är svårare att mäta. Uppskatta i intervaller med utförarna ("15–30 minuter") och märk som uppskattning, eller gör tidsmätning under en avgränsad period.
- Skilj väntan som organisationen styr (kö, sammanträdescykel) från väntan som beror på andra (sökandens komplettering, remissinstans) och lagstadgade tider (t.ex. tid för kommunicering eller överklagande).
- Little's lag (genomsnittlig ledtid ≈ genomsnittligt antal ärenden i arbete / genomflöde) kan användas för att resonera om köer när systemet är någorlunda stabilt. Använd det som grov uppskattning, inte som exakt beräkning.

Räkna inte ut flödeseffektivitet, percentiler eller andra mått utan underliggande data. Utan kodexekvering och data: beskriv hur måtten tas fram.

## 6. Överlämningar, flaskhalsar, dubbelarbete och beroenden

| Fenomen | Tecken | Frågor att ställa |
|---|---|---|
| Överlämning | Ärendet byter bana; information skickas vidare | Vad tappas? Behöver mottagaren fråga igen? Hur vet man att ärendet har kommit fram? |
| Flaskhals | Köer framför ett visst steg eller en viss roll; en person som "alla väntar på" | Är det kapacitet, kompetens, behörighet, beslutsnivå eller sammanträdescykel? |
| Dubbelarbete | Samma uppgift registreras i flera system; samma kontroll görs av flera | Varför finns båda? Är någon av dem rättsligt eller säkerhetsmässigt motiverad? |
| Omtag/återflöde | Kompletteringar, returer, rättelser | Varför är underlaget ofullständigt vid start? Går e-tjänst eller vägledning att förbättra? |
| Beroende | Steg som väntar på annan process, system eller aktör | Vem äger beroendet? Finns överenskommelse om tider? |

Flytta inte bara flaskhalsen: om ett steg snabbas upp utan att nästa steg har kapacitet, växer kön där i stället.

## 7. Värdekategorier och slöseri

Använd tre kategorier i offentlig sektor:
1. **Värdeskapande för mottagaren** – steg som mottagaren skulle "vilja betala för" om det var en tjänst.
2. **Nödvändigt men inte värdeskapande för mottagaren** – rättsliga krav, kontroll, dokumentation, arkivering, uppföljning, rättssäkerhet. Ska göras så effektivt som möjligt men inte tas bort.
3. **Icke värdeskapande** – onödig väntan, omtag, dubbelregistrering, sökande efter information, onödiga transporter av handlingar.

Leantraditionens slöserityper (överproduktion, väntan, transport, överbearbetning, lager, rörelse, fel och outnyttjad kompetens) kan användas som checklista men behöver översättas till tjänste- och ärendeverksamhet. Märk inte rättssäkerhetssteg som slöseri.

Värde i offentlig sektor är inte bara mottagarens upplevelse: också likabehandling, rättssäkerhet, legitimitet och demokratisk styrning. Mottagare kan vara ofrivilliga (t.ex. tillsyn) – då är värdet en korrekt och begriplig process snarare än ett önskat utfall.

## 8. Förbättringsarbete och lean – med forskningens reservationer

**Arbetssätt som fungerar som utgångspunkt:**
- Små, prövbara förändringar med uppföljning (PDSA: planera, gör, studera, agera).
- Mät före och efter med samma mått och samma ärendetyper. Var försiktig med att tillskriva förändringen effekt om andra saker också ändrats (volym, bemanning, regelverk).
- Involvera utförarna i analysen och utformningen.

**Vad forskningen säger om lean i offentlig sektor (sammanfattat):**
- Radnor, Holweg och Waring (2012) studerade lean i engelsk hälso- och sjukvård och fann att arbetet ofta bestod av enskilda verktyg och snabba förbättringsevenemang med små, lokala produktivitetsvinster, och att centrala antaganden i lean (vem som definierar värde, hur efterfrågan styr) passar dåligt i kapacitetsstyrd offentlig verksamhet.
- Radnor och Osborne (2013) argumenterar att lean i offentliga tjänster ofta fokuserat på verktyg och interna effektiviseringar snarare än på medborgarens värde och tjänstelogik, och behöver anpassas för att ge varaktiga resultat.

Konsekvenser för hur skillen formulerar sig:
- Skriv "kan bidra till", "har i vissa studier visat", aldrig "lean ger X procent kortare handläggningstider".
- Lyft risker: intensifiering av arbetet, verktygsfokus utan helhetssyn, att effekter inte håller över tid, att mätetal styr mot fel saker.
- Lyft förutsättningar: ledningens uthållighet, medarbetarnas delaktighet, att förbättringen kopplas till mottagarens behov och verksamhetens uppdrag.

## 9. BPMN 2.0 som valfri notation

BPMN (Business Process Model and Notation) version 2.0.2 är en standard från Object Management Group (även ISO/IEC 19510:2013). Den passar när processen ska dokumenteras formellt, utbytas mellan verktyg eller ligga till grund för IT-utveckling och automatisering. För verksamhetsdialog räcker oftast en simbana i tabellform.

Grundelement (beskrivna med egna ord):
- **Händelser** (cirklar): start, mellanliggande (t.ex. vänta på svar, tidsgräns) och slut.
- **Aktiviteter** (rundade rektanglar): uppgifter och delprocesser.
- **Gateways** (romber): exklusiva vägval (en väg), parallella (alla vägar) och inkluderande (en eller flera).
- **Flöden**: sekvensflöde inom en organisation, meddelandeflöde mellan organisationer (pooler).
- **Pooler och banor**: pool = deltagare (organisation), bana = roll inom deltagaren.
- **Dataobjekt och datalager**: information som används eller skapas.

Om användaren vill ha BPMN: beskriv modellen i text eller tabell med BPMN-begrepp och föreslå att den ritas i ett BPMN-verktyg. Generera inte BPMN-XML utan att användaren uttryckligen ber om det och kan validera den i ett verktyg.

## 10. Mermaid för simbanor

Mermaid är ett textbaserat diagramspråk. En simbana kan approximeras med `flowchart LR` och en `subgraph` per roll. Rendering kräver ett verktyg som stöder Mermaid; i övriga miljöer visas bara koden. Mermaid har ingen egentlig simbanetyp – banorna är grupperingar och layouten kan bli rörig vid många korsande pilar.

Råd:
- Använd korta nod-id:n (A1, B2) och etiketter inom citattecken om de innehåller specialtecken.
- Beslutspunkter med `{"Komplett?"}` och utfall som pilar med text: `-->|Nej|`.
- Håll diagrammet till huvudflödet; lägg avvikelser i tabellen.
- Undvik å, ä, ö i nod-id:n (men de fungerar i etiketter).
- Testa inte påstått: säg att koden inte är renderad om du inte har kunnat rendera den.
