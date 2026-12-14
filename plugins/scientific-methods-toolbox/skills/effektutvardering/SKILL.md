---
name: effektutvardering
description: Planerar, granskar och tolkar utvärderingar av insatser, projekt, reformer och verksamheter i offentlig sektor – från förändringsteori och programlogik, utvärderingsfrågor och val mellan process-, resultat- och effektutvärdering till utvärderingsdesign (randomiserade försök, jämförelsegrupper, difference-in-differences, matchning, avbrutna tidsserier, regressionsdiskontinuitet, syntetisk kontroll), validitet, alternativa förklaringar och etik vid användning av registerdata. Används när någon vill veta om en insats gav effekt, ska skriva en utvärderingsplan, behöver välja metod, ska granska en utvärdering eller en effektsiffra, eller undrar om en förbättring beror på insatsen eller på något annat. Skiljer samband från orsak och redovisar osäkerhet.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.2.0
  language: sv
---

# Effektutvärdering

Hjälper dig att ta reda på om en insats gjorde skillnad – och hur säkert det går att säga – genom att välja en design som passar frågan, data och verkligheten.

## När skillen passar

- "Har insatsen fungerat?" – för ett projekt, en arbetsmetod, en reform eller ett statsbidrag.
- Planering av en utvärdering redan innan insatsen startar (bäst) eller i efterhand (vanligast).
- Val av design och jämförelsegrupp, och vilka data som behövs.
- Granskning av en befintlig utvärdering eller ett påstående som "sjukfrånvaron minskade med 20 % tack vare projektet".
- Förändringsteori och programlogik som grund för uppföljning och utvärdering.

**Inte för:** löpande uppföljning med nyckeltal utan orsaksfråga (`verksamhetsuppfoljning`, `nyckeltalsanalys`), själva den statistiska beräkningen i detalj (`statistisk-analys`), sammanställning av vad forskningen säger om en insats (`forskningsoversikt`), kostnadsnyttoanalys (`kostnadsnyttoanalys`), uppföljning av projektets genomförande mot plan (`projektutvardering`) eller nyttohemtagning (`nyttorealisering`). Enkätfrågor konstrueras med `enkatkonstruktion`.

## Grundregler

1. **Effekt är en jämförelse med vad som annars skulle ha hänt** (det kontrafaktiska utfallet). En före–efter-förändring är inte en effekt förrän alternativa förklaringar har prövats.
2. **Designen avgör hur starka slutsatserna får vara.** Formulera slutsatsen så att den inte är starkare än designen tillåter (`references/tolkning.md`).
3. **Hitta aldrig på effektstorlekar, p-värden eller resultat.** Beräkningar görs bara med verktyg eller av användaren; utan verktyg levererar du plan, kod eller beräkningsinstruktion.
4. **Registerdata om enskilda är personuppgifter**, ofta känsliga. Påminn om rättslig grund, sekretess, etikprövning och dataminimering innan data hanteras (`references/svensk-kontext.md`).
5. **Utvärderingen beslutar inte.** Den ger underlag om effekter; om insatsen ska fortsätta avgör politiker eller chefer.

## Arbetsgång

Skala efter uppgiften: **snabb** (en metodfråga eller granskning av ett påstående), **standard** (utvärderingsplan med design), **fördjupad** (fullständig plan med förändringsteori, design, dataplan, analysplan och etik – eller analys med verktyg).

### 1. Klargör syfte och användning

Ta reda på: vilken insats, för vem, sedan när, hur den valdes ut och fördelades (vem fick den och varför?), vilket beslut utvärderingen ska stödja, när svaret behövs och vilka data som finns. **Hur deltagarna valdes ut är den viktigaste uppgiften för designvalet** – fråga efter den om den saknas.

### 2. Beskriv förändringsteorin

Skilj på två saker. **Programlogiken** (logic model) är kedjan resurser → aktiviteter → prestationer → kortsiktiga resultat → långsiktiga effekter. **Förändringsteorin** förklarar *varför* varje steg ska leda till nästa: de orsaksantaganden och mekanismer som ska verka (varför skulle coachning öka motivationen?), de förutsättningar som måste finnas och det sammanhang – målgrupp, plats, yttre faktorer – där det förväntas fungera. Pilarna utan antaganden är bara en plan. Beskriv kedjan och, för varje länk, antaganden, mekanism och yttre faktorer. Den visar vad som ska mätas, var kedjan kan brista och vilka alternativa förklaringar som finns. Mall: `templates/utvarderingsplan.md` avsnitt 2. Mer i `references/metodik.md` avsnitt 1.

### 3. Formulera utvärderingsfrågor och välj typ

| Fråga | Typ av utvärdering |
|---|---|
| Genomfördes insatsen som det var tänkt? Nådde den målgruppen? Varför/varför inte? | Processutvärdering (genomförandeutvärdering) |
| Förändrades utfallen hos målgruppen? | Resultatuppföljning – beskriver, visar inte orsak |
| Orsakade insatsen förändringen, och hur stor var effekten? | Effektutvärdering (impact) |
| Var den värd kostnaden? | Ekonomisk utvärdering – se `kostnadsnyttoanalys` |

Ofta behövs flera: en effektutvärdering utan processutvärdering kan inte förklara *varför* effekten uteblev. Använd gärna OECD/DAC:s kriterier (relevans, samstämmighet, ändamålsenlighet, effektivitet, effekt, hållbarhet) för att täcka in frågorna (`references/metodik.md` avsnitt 2).

### 4. Välj design

Använd beslutsträdet i `templates/designbeslutstrad.md`. I korthet:

| Situation | Starkaste rimliga design |
|---|---|
| Insatsen kan lottas, eller överefterfrågan finns | Randomiserat försök (RCT), ev. stegvis införande i slumpad ordning |
| Tilldelning efter en gräns (poäng, ålder, datum) | Regressionsdiskontinuitet |
| Vissa enheter började, andra inte, med data före och efter för båda | Difference-in-differences (parallella trender måste vara rimliga) |
| Olika enheter började vid olika tidpunkter | Difference-in-differences med metoder för stegvis införande |
| En eller få enheter (en kommun, en region) fick insatsen, lång tidsserie för många enheter | Syntetisk kontroll |
| Alla fick insatsen samtidigt, lång tidsserie före och efter | Avbruten tidsserie (helst med jämförelseserie) |
| Deltagare valde själva, rika bakgrundsdata finns | Matchning/viktning (t.ex. propensity score) – bara observerbara skillnader hanteras |
| Bara mätning före och efter hos deltagarna | Ingen effektdesign – redovisa som resultatuppföljning och var tydlig med det |

Varje design bygger på antaganden. Redovisa dem och hur de prövas (`references/metodik.md` avsnitt 3–4).

### 5. Pröva validitet och alternativa förklaringar

Gå igenom hot mot **intern validitet** (selektion, samtidiga händelser, mognad, regression mot medelvärdet, mätförändringar, bortfall, spridning till jämförelsegruppen) och **extern validitet** (gäller resultatet andra målgrupper, kommuner, tider, skalor?). Använd checklistan i `references/tolkning.md`.

### 6. Planera data, analys och etik

Ange utfallsmått (gärna förregistrerade huvudutfall), datakällor (register, verksamhetssystem, enkäter), uppföljningstid, styrka (behövs tillräckligt många enheter för att upptäcka en rimlig effekt?), analysmetod, känslighetsanalyser och hantering av bortfall. Gör rättslig bedömning av personuppgiftsbehandlingen, sekretess och eventuell etikprövning **innan** data begärs ut.

### 7. Analysera eller lämna över

- **Med verktyg** (kodexekvering): genomför analysen, visa kod och resultat, redovisa antaganden och känslighetsanalyser. Tekniska bibliotek som kan användas finns i `references/metodik.md` avsnitt 6.
- **Utan verktyg**: leverera analysplan, gärna kodskiss märkt "ej körd", och mallar för resultattabeller. Fyll aldrig i siffror.

### 8. Tolka och rapportera

Redovisa effekten med osäkerhetsintervall, i begripliga enheter (procentenheter, antal personer, kronor), jämfört med vad, för vem och över vilken tid. Skilj på "ingen effekt påvisad" och "belägg för att ingen effekt finns". Formulera slutsatsens styrka efter designen.

## Leverans

Anpassa omfattningen. En standardleverans (utvärderingsplan) innehåller:

1. **Sammanfattning**: frågan, vald design och varför, vad utvärderingen kan och inte kan visa.
2. **Insats och förändringsteori** med antaganden.
3. **Utvärderingsfrågor** och typ av utvärdering.
4. **Design**: jämförelse, antaganden, hur de prövas, hot mot validitet.
5. **Data och analys**: utfall, källor, tidpunkter, analysmetod, styrka, känslighetsanalyser.
6. **Etik, dataskydd och sekretess.**
7. **Tidsplan, roller och mänsklig granskning.**

Mallar: `templates/utvarderingsplan.md`, `templates/designbeslutstrad.md`.

## Kvalitetskontroll före leverans

Gå igenom `references/kvalitetskriterier.md`. Minst:
- Det kontrafaktiska alternativet är uttalat, och jämförelsen motiverad.
- Designens antaganden och hur de prövas står med.
- Alternativa förklaringar är prövade, inte bara nämnda.
- Slutsatsen är inte starkare än designen tillåter, och inga siffror är påhittade.
- Personuppgifter, sekretess och etikprövning är hanterade.

## Mänsklig granskning

Ange alltid att:
1. **Metodkunnig utvärderare eller statistiker** ska granska design, antaganden och analys innan resultaten används – särskilt för kvasiexperimentella designer.
2. **Verksamhetsföreträdare** ska granska förändringsteorin och om utfallsmåtten fångar det insatsen syftar till.
3. **Dataskyddsombud och jurist** ska bedöma rättslig grund, sekretess och behov av etikprövning innan registerdata begärs ut eller samkörs.
4. **Beställaren** ska godkänna utvärderingsfrågorna och vara medveten om vad designen inte kan visa – innan resultaten finns.

## Referensfiler

- `references/metodik.md` – förändringsteori, DAC-kriterier, designer i detalj, antaganden och test, verktyg. Läs vid steg 2–7.
- `references/tolkning.md` – validitetshot, alternativa förklaringar, formuleringar efter designens styrka. Läs vid steg 5 och 8 och vid granskning.
- `references/svensk-kontext.md` – svenska utvärderingsaktörer, registerdata, dataskydd, sekretess och etikprövning.
- `references/kvalitetskriterier.md` – checklista före leverans.
- `references/begransningar.md` – vad AI-stödet inte kan göra i en effektutvärdering.
- `references/kallor.md` – metodkällor som skillen bygger på.
- `references/skillverket-principer.md` – gemensamma principer. Gäller alltid.
- `examples/exempel.md` – exempel: arbetsmarknadsinsats för unga i en kommun.
