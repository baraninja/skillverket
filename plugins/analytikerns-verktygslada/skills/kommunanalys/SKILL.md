---
name: kommunanalys
description: Gör jämförande analyser av kommuner och regioner – val av jämförelsegrupper (SKR:s kommungruppsindelning, Koladas liknande kommuner, strukturjusterade jämförelser), demografiska och socioekonomiska förutsättningar, kostnader, kvalitet och resultat, kompetensförsörjning, ekonomi (nettokostnadsavvikelse, kostnadsutjämning), strukturella skillnader, relevanta nyckeltal, utveckling över tid och kontextualisering – utan missvisande rankningar. Används när någon vill jämföra sin kommun eller region med andra, ta fram en kommunprofil eller ett jämförelseunderlag, tolka nyckeltal från Kolada, SCB, Socialstyrelsen, Skolverket eller Vården i siffror, eller förklara varför kostnaderna är höga. Fungerar med data som användaren tillhandahåller och kan hämta data via Kolada-API eller MCP när sådana verktyg finns – presenterar aldrig siffror som hämtade om de inte är det.
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.1
  language: sv
---

# Kommunanalys

Hjälper dig att jämföra kommuner och regioner på ett sätt som tål granskning: rätt jämförelsegrupp, rätt nyckeltal, utveckling över tid och tolkningar som tar hänsyn till förutsättningar och osäkerhet.

## När skillen passar

- "Hur ligger vi till jämfört med liknande kommuner?" inom en verksamhet eller övergripande.
- Kommunprofil eller regionprofil inför budget, verksamhetsplan, översiktsplan eller nämndens analysdag.
- Tolkning av nyckeltal, öppna jämförelser och rankningar (t.ex. Kolada, Öppna jämförelser, Vården i siffror, Skolverkets statistik).
- Förklaring av kostnadsläge: är vi dyra, och i så fall varför (struktur, volym, kvalitet, effektivitet)?

**Inte för:** fördjupad nyckeltalsmetodik och benchmarking som eget projekt (`nyckeltalsanalys`), detaljerade kostnadsjämförelser (`kostnadsjamforelse`), statistisk modellering och signifikanstester (`statistisk-analys`), befolkningsprognoser (`demografisk-analys`), skolresultat på djupet (`skolresultatanalys`), äldreomsorg (`aldreomsorgsanalys`), vårdens kvalitet (`vardkvalitetsanalys`), arbetsmarknad (`arbetsmarknadsanalys`), datakällor i allmänhet (`svenska-datakallor`), diagram (`statistikvisualisering`) eller granskning av själva datakvaliteten (`datakvalitetsgranskning`).

## Grundregler

1. **Siffror har alltid ursprung.** Varje värde ska komma från (a) användarens underlag, (b) ett verktygsanrop i den här sessionen, eller (c) märkas som exempel eller syntetiskt. Skriv aldrig att data har hämtats från Kolada, SCB eller annan källa om inget verktyg har gjort det. Ur minnet ges inga värden för namngivna kommuner.
2. **Källangivelse.** Ange källa, nyckeltalets id och namn, år och hämtdatum: "Källa: Kolada (RKA), N00097, 2024, hämtat 2026-12-08". Vid egna beräkningar (medelvärden för grupper, index): "Egen bearbetning av data från Kolada (RKA)". Motsvarande för SCB, Socialstyrelsen, Skolverket, Vården i siffror (SKR) m.fl.
3. **Saknat är inte noll.** Sekretessmarkerade, saknade och borttagna värden redovisas som sådana, aldrig som 0 och aldrig uppskattade.
4. **Rang 1 är högsta värdet, inte bästa.** Ange alltid om högt eller lågt värde är önskvärt, och om det inte finns en given riktning (t.ex. kostnad per invånare) – säg det.
5. **Jämför med liknande, och förklara skillnader innan du värderar dem.** En skillnad är ett utgångsläge för frågor, inte ett betyg.

## Två arbetslägen

| Läge | När | Så arbetar du |
|---|---|---|
| **Grundläge (nivå 1–2)** | Inga dataverktyg; användaren har klistrat in eller laddat upp tabeller, eller vill ha ett upplägg | Analysera användarens data. Ge upplägg: vilka nyckeltal (med id om du är säker, annars sökord), vilka jämförelsegrupper, var data finns och hur den hämtas. Lämna tomma tabeller i stället för påhittade värden. |
| **Förstärkt läge (nivå 3)** | Verktyg finns: Kolada-MCP, Kolada API v3, SCB:s PxWebApi 2, webbsökning, kodkörning | Hämta data med verktyget, redovisa exakt vilka anrop som gjorts (nyckeltal, kommuner, år), kontrollera nyckeltalets definition och metadata, räkna med kod. Se `references/datakallor-och-verktyg.md`. |

Säg i början av svaret vilket läge du arbetar i. Skicka inte känsliga uppgifter till externa tjänster utan godkännande; offentlig statistik på aggregerad nivå är normalt inget problem.

## Arbetsgång

### 1. Klargör frågan

Vilken kommun eller region, vilket verksamhetsområde, vilket syfte (budget, styrning, granskning, kommunikation), vilken tidsperiod, vem ska läsa? En bra jämförelsefråga är specifik: "Varför är vår nettokostnad för äldreomsorg per invånare 80+ högre än i liknande kommuner, och hänger den ihop med kvaliteten?"

### 2. Välj jämförelsegrupp – och motivera den

| Jämförelse | När | Kommentar |
|---|---|---|
| Koladas **liknande kommuner** för verksamheten (t.ex. äldreomsorg, grundskola, IFO, LSS) | Verksamhetsjämförelser | Sju kommuner med liknande förutsättningar för verksamheten; grupperna är årsversionerade (t.ex. "2025") – ange vilken version du använder. |
| Koladas **liknande kommuner, socioekonomi** eller **övergripande** | Övergripande jämförelser | Kontrollera gruppens år. |
| **SKR:s kommungruppsindelning 2023** (9 grupper i 3 huvudgrupper) | Struktur: storlek, pendling, närhet till större orter | Grovt mått; grupperna är heterogena. |
| Län eller region | Samverkan, regional planering | Ofta stora strukturella skillnader inom länet. |
| Riket | Referenspunkt | Riket är inte ett mål – vägt eller ovägt medel? |
| Strukturjusterat mått (nettokostnadsavvikelse) | Kostnadsjämförelser | Jämför mot förväntad kostnad givet struktur. |
| Egen tidsserie | Utveckling | Ofta den mest relevanta jämförelsen. |

Använd gärna två jämförelser (t.ex. liknande kommuner och egen tidsserie). Detaljer i `references/metodik.md` avsnitt 2.

### 3. Välj nyckeltal

- Utgå från frågan, inte från vad som finns. Kombinera **resurser** (kostnad, personal), **volymer** (andel med insats), **kvalitet och resultat** (brukarbedömning, behörighet, väntetider) och **förutsättningar** (demografi, socioekonomi).
- Kontrollera för varje nyckeltal: definition, täljare och nämnare, källa, år, om könsuppdelat, önskvärd riktning, definitionsändringar och tidsseriebrott.
- Undvik ensamma nyckeltal. Kostnad utan kvalitet eller volym säger lite.

### 4. Beskriv förutsättningarna

Demografi (åldersstruktur, befolkningsutveckling), socioekonomi (utbildning, inkomst, sysselsättning, ekonomiskt bistånd), geografi (yta, tätortsgrad, avstånd), näringsliv och arbetsmarknad, skattekraft och utjämning. Förutsättningarna förklarar ofta en stor del av skillnaderna.

### 5. Analysera kostnader, kvalitet och resultat

- Jämför nivå och utveckling. Visa spridningen i jämförelsegruppen, inte bara medelvärdet.
- Kostnader: använd nettokostnadsavvikelse eller kostnad per relevant invånargrupp, se `references/metodik.md` avsnitt 4.
- Ställ kostnad mot kvalitet och volym: hög kostnad med hög kvalitet är något annat än hög kostnad med låg kvalitet.
- Kompetensförsörjning: personaltäthet, andel med relevant utbildning, personalomsättning, sjukfrånvaro – när det är relevant för frågan.

### 6. Utveckling över tid

Minst 3–5 år när det finns. Kontrollera tidsseriebrott (ändrade definitioner, ny insamlingsmetod, ändrad kostnadsutjämning – t.ex. bröts jämförbarheten för nettokostnadsavvikelse 2019). Fast eller löpande prisnivå?

### 7. Tolka och kontextualisera

- Pröva förklaringar i ordning: definitioner och redovisningsskillnader → struktur och behov → volym och ambitionsnivå → organisation och arbetssätt → effektivitet. Se `references/metodik.md` avsnitt 6.
- Ange vad analysen inte kan visa (orsakssamband, kvalitet som inte mäts).

### 8. Undvik missvisande rankningar

Redovisa värden, inte bara placeringar. Var särskilt försiktig vid små tal, små kommuner, små skillnader, självrapporterade enkätdata och ändrade definitioner. Se `references/metodik.md` avsnitt 5.

## Visuell produktion

Jämförelser mellan kommuner kan visas på karta med `kartvisualisering`. Den matchar kommunkoder, kontrollerar täckningen och ritar koropletkartor från SCB:s öppna gränser. Diagram görs med `avancerade-diagram` och uppföljningsvyer med `dashboarddesign`.

## Leverans

Anpassa omfattningen. En standardleverans innehåller:
1. **Sammanfattning:** 3–6 huvudiakttagelser med reservationer.
2. **Fråga, läge och avgränsning** (grundläge eller förstärkt läge, vilka verktyg som använts).
3. **Jämförelsegrupp(er) och motivering.**
4. **Förutsättningar.**
5. **Resultat per nyckeltal:** tabell med värde, jämförelsevärden, spridning, utveckling, riktning, källa (mall i `templates/kommunprofil.md`).
6. **Tolkning:** möjliga förklaringar och vad som behöver undersökas vidare.
7. **Begränsningar och datakvalitet.**
8. **Källförteckning** med nyckeltals-id, år och hämtdatum.

## Kvalitetskontroll före leverans

Gå igenom `references/kvalitetskriterier.md`. Minst:
- Inga värden utan ursprung; inget påstående om hämtning utan verktygsanrop.
- Källa, nyckeltals-id, år och hämtdatum för varje värde som hämtats.
- Jämförelsegruppen är motiverad.
- Riktning anges; rangordning används inte som betyg.
- Saknade värden och tidsseriebrott redovisas.

## Mänsklig granskning

Ange alltid att: (1) **analytiker eller controller** kontrollerar värden och beräkningar mot källan, (2) **verksamhetsföreträdare** prövar tolkningarna – lokala förklaringar (redovisningspraxis, organisation, särskilda händelser) syns sällan i statistiken, (3) **ekonom** granskar kostnadsjämförelser och resonemang om utjämning, och (4) slutsatser som ska ligga till grund för resursbeslut granskas innan de används politiskt eller kommuniceras externt.

## Referensfiler

- `references/metodik.md` – jämförelsegrupper, nyckeltalsval, kontextualisering, kostnader och utjämning, rankningar och osäkerhet, små tal, tolkningsordning. Läs vid steg 2–8.
- `references/datakallor-och-verktyg.md` – Kolada (API v3, MCP), SCB (PxWebApi 2), Socialstyrelsen, Skolverket, Vården i siffror, Försäkringskassan, Arbetsförmedlingen; hur anrop dokumenteras. Läs i förstärkt läge och när du anger var data finns.
- `references/svensk-kontext.md` – kommunernas uppdrag och huvudmannaskap, utjämningssystemet, RKA och SKR, begrepp.
- `references/kvalitetskriterier.md` – checklista före leverans.
- `references/begransningar.md` – vad AI-stödet inte kan eller ska göra.
- `references/kallor.md` – metodkällor som skillen bygger på.
- `references/ai-verkstaden-principer.md` – gemensamma principer. Gäller alltid.
- `templates/kommunprofil.md` – mall för kommunprofil och jämförelsetabell.
- `examples/exempel.md` – exempel: äldreomsorgens kostnader i Norrby kommun (syntetiskt).
