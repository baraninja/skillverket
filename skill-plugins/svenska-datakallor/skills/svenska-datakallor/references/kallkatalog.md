# Källkatalog – svenska offentliga datakällor

Läget 2026-12-08. Uppgifter märkta **(kontrollera)** har inte verifierats mot källan i dag och ska bekräftas innan de används. "OS" = officiell statistik enligt lagen (2001:99); vilka myndigheter som är statistikansvariga och för vad framgår av bilagan till förordningen (2001:100), som ändras ofta.

Innehåll: SCB – Kolada – Socialstyrelsen – Vården i siffror – Skolverket – Folkhälsomyndigheten – Försäkringskassan – Arbetsförmedlingen – Brå och Polisen – Valmyndigheten – CSN – MCF – dataportal.se

## SCB – Statistiska centralbyrån
- **Innehåll:** befolkning, hushåll, utbildning, arbetsmarknad (bl.a. AKU, RAMS/BAS), inkomster, priser, nationalräkenskaper, offentlig ekonomi (räkenskapssammandrag för kommuner och regioner), boende, miljö, val (deltagandeundersökningar). Befolkningsframskrivningar för riket (årligen; senast *Sveriges framtida befolkning 2026–2070*, april 2026).
- **Nivå:** riket, län, kommun; vissa tabeller på regionala statistikområden (RegSO) och demografiska statistikområden (DeSO).
- **Åtkomst:** Statistikdatabasen; API PxWebApi 2 (sedan oktober 2025). Version 1 av API:t fungerar till årsskiftet 2026/2027 enligt SCB – äldre skript måste skrivas om.
- **OS:** ja, för stora delar.
- **Fallgropar:** registerstatistik har fast mätdag (ofta 31 december) och publiceras med eftersläpning; urvalsundersökningar (t.ex. AKU) har osäkerhet som växer kraftigt på kommunnivå; SCB använder störningsmetoden Cell Key Method i viss registerstatistik, så delar summerar inte alltid exakt till totaler.

## Kolada – RKA
- **Innehåll:** drygt 6 000 nyckeltal för kommuner och regioner, sammanställda från SCB, Socialstyrelsen, Skolverket, SKR med flera, samt enhetsdata (t.ex. skolor, särskilda boenden). Färdiga jämförelsegrupper ("Liknande kommuner" per område, SKR:s kommungrupper).
- **Nivå:** kommun, region, riket, vissa enheter.
- **Åtkomst:** kolada.se, API v3 (v2 är avvecklat 2026). Fri användning, källangivelse "Källa: Kolada"; egen bearbetning anges som egen.
- **OS:** Kolada är inte statistikproducent – nyckeltalen ärver status från ursprungskällan.
- **Fallgropar:** definitioner ändras mellan år; nyckeltal kan tas bort; värden kan revideras; "N"-nyckeltal (kommun/region) och "U"-nyckeltal (främst enhetsnivå) skiljer sig. Läs alltid nyckeltalsbeskrivningen.

## Socialstyrelsen
- **Innehåll:** statistikdatabas med hälso- och sjukvård, tandvård, socialtjänst (bl.a. ekonomiskt bistånd, insatser till äldre, LSS, barn och unga), dödsorsaker, läkemedel. Öppna jämförelser för socialtjänst och vård. Hälsodataregister (patientregistret m.fl.) för forskning efter sekretessprövning.
- **Nivå:** riket, län/region, kommun (beroende på område).
- **OS:** ja, för många områden.
- **Fallgropar:** små tal maskeras på kommunnivå; registren har olika täckning (t.ex. primärvård ingår inte i patientregistret på samma sätt som slutenvård) **(kontrollera för aktuell variabel)**; Öppna jämförelser bygger delvis på kommunernas egna enkätsvar.

## Vården i siffror – SKR
- **Innehåll:** indikatorer för hälso- och sjukvård från kvalitetsregister, patientenkäter och andra källor, per region, sjukhus och vårdcentral.
- **OS:** nej (samlar delvis OS-data, men tjänsten är SKR:s).
- **Fallgropar:** indikatorer har olika önskvärd riktning, och en del saknar riktning; maskerade värden är inte noll; täckningsgraden i kvalitetsregister varierar mellan regioner.

## Skolverket
- **Innehåll:** elever, personal, betyg och provresultat, behörighet, kostnader, förskola, fritidshem, vuxenutbildning. Uppgifter per huvudman och skolenhet. Äldre gränssnittet SIRIS har ersatts av Skolverkets statistiksök **(kontrollera aktuellt namn och webbadress)**.
- **Nivå:** riket, kommun, huvudman, skolenhet.
- **OS:** ja, för stora delar.
- **Fallgropar:** små skolor och grupper sekretessmarkeras; betyg påverkas av betygssättningspraxis; elever folkbokförda i kommunen kontra elever i kommunens skolor; fristående huvudmän ingår eller inte beroende på mått.

## Folkhälsomyndigheten
- **Innehåll:** Folkhälsodata (statistikportal), nationella folkhälsoenkäten Hälsa på lika villkor, smittskyddsstatistik, ANDT, Skolbarns hälsovanor.
- **Nivå:** riket, län; kommun för vissa mått, ofta sammanslagna år för att få tillräckligt underlag.
- **Fallgropar:** enkätdata har urvalsosäkerhet och bortfall; kommunvärden kan vara osäkra eller saknas.

## Försäkringskassan
- **Innehåll:** sjukpenning, sjuk- och aktivitetsersättning, föräldrapenning, vab, bostadsbidrag, assistansersättning m.m. Öppen statistik på riks-, läns- och för vissa dataset kommunnivå.
- **Fallgropar:** skilj på antal ärenden, antal mottagare och utbetalda dagar/belopp; sjukpenningtal är ett särskilt definierat mått (dagar per försäkrad) **(kontrollera aktuell definition)**.

## Arbetsförmedlingen
- **Innehåll:** inskrivna arbetslösa, deltagare i program, nyanmälda lediga platser; månadsstatistik på kommunnivå. Platsannonser via öppna data (JobTech).
- **Fallgropar:** "Inskrivna arbetslösa" är administrativ statistik och skiljer sig från arbetslöshet i SCB:s AKU (urvalsundersökning enligt ILO-definition). Regeländringar och ändrade arbetssätt kan ge brott i serierna. Om statistiken är officiell statistik: **(kontrollera i förordningen (2001:100))**.

## Brå och Polisen
- **Brå:** anmälda brott, handlagda brott, personer lagförda (OS), Nationella trygghetsundersökningen (NTU, urvalsundersökning om utsatthet och otrygghet). Nivå: riket, län, kommun, för storstäder vissa stadsdelar.
- **Fallgropar:** anmälda brott speglar anmälningsbenägenhet och polisens arbetssätt, inte bara faktisk brottslighet; kodningsregler har ändrats över tid.
- **Polisen:** öppna data om publicerade händelser (händelsenotiser) – inte statistik och inte heltäckande.

## Valmyndigheten
- **Innehåll:** valresultat (riksdag, region, kommun, EU), valdeltagande, mandat, valdistrikt.
- **Fallgropar:** preliminär räkning, slutlig räkning och fastställt resultat är olika saker; valdistrikt ritas om mellan val; procent av giltiga röster kontra av röstberättigade.

## CSN
- **Innehåll:** studiemedel, studiehjälp, studiestartsstöd, omställningsstudiestöd, återbetalning och studieskulder (OS) på kommun- och länsnivå.
- **Fallgropar:** redovisningsperiod (kalenderår, halvår, läsår); utbetalningar kontra beviljade ansökningar.

## MCF – Myndigheten för civilt försvar (f.d. MSB)
- **Innehåll:** statistik om räddningstjänstens insatser, bränder och olyckor **(kontrollera nuvarande namn på statistiktjänsten efter namnbytet 2026-01-01)**.
- **Fallgropar:** insatsrapporternas kvalitet varierar mellan räddningstjänster; msb.se-länkar omdirigeras till mcf.se.

## dataportal.se
- **Innehåll:** nationell katalog över öppna och delade data, API:er och specifikationer. Förvaltas av Digg; från 2027-01-01 av Digitaliseringsmyndigheten (sammanslagning Digg–PTS).
- **Användning:** sök datamängder som inte är statistik (t.ex. register, geodata, kollektivtrafik). Licens anges per datamängd.

## Andra källor att känna till
Eurostat och OECD för internationella jämförelser (se `internationell-jamforelse`), Lantmäteriet (geodata), Trafikanalys, Konjunkturinstitutet (prognoser), Ekonomifakta (inte myndighet – kontrollera ursprungskälla), länsstyrelserna, regionernas egna statistikportaler, SKR:s statistik om personal och ekonomi.
