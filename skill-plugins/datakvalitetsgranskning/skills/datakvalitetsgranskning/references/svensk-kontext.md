# Svensk kontext för datakvalitet

## Officiell statistik

- **Lagen (2001:99) om den officiella statistiken** anger att officiell statistik ska vara objektiv och allmänt tillgänglig. 3 a § räknar upp kvalitetskriterier: relevans, noggrannhet, aktualitet, punktlighet, tillgänglighet och tydlighet, jämförbarhet och samstämmighet.
- **Förordningen (2001:100) om den officiella statistiken** anger vilka myndigheter som är statistikansvariga och för vilka områden. Individbaserad statistik ska som huvudregel redovisas efter kön (14 §).
- **SCB-FS 2016:17** och SCB:s handbok *Kvalitet för den officiella statistiken* beskriver kvalitetsbegreppet med fem komponenter: relevans; tillförlitlighet; aktualitet och punktlighet; tillgänglighet och tydlighet; jämförbarhet och samanvändbarhet. Varje officiell statistikprodukt ska ha en **kvalitetsdeklaration** – läs den innan statistiken används.
- **Statistiksekretess** gäller för uppgifter om enskilda som lämnats för statistik (24 kap. 8 § offentlighets- och sekretesslagen, 2009:400).

Kvalitetskraven gäller officiell statistik. Kommunens egna data, verksamhetssystem och nyckeltal omfattas inte formellt, men begreppen är användbara även där.

## Kolada

- Kolada drivs av **RKA – Rådet för främjande av kommunala analyser** och samlar nyckeltal för kommuner och regioner från bl.a. SCB, Socialstyrelsen, Skolverket och egna insamlingar.
- **Läs nyckeltalets definition** för varje år. Definitioner, datakällor och beräkningssätt ändras ibland, vilket kan ge brott i tidsserier.
- **Saknade värden** kan bero på att uppgift saknas eller på sekretess (för få individer). Det är aldrig samma sak som noll.
- Vissa nyckeltal är flerårsmedel eller avser läsår i stället för kalenderår.
- Kommungrupper (SKR:s kommungruppsindelning, senast reviderad 2023) har ändrats över tid. Jämförelser "med liknande kommuner" över många år kan därför bygga på olika gruppindelningar.

## Klassificeringar och koder

| Klassificering | Ändring att se upp med |
|---|---|
| Kommunkoder | Fyra siffror, de två första anger län (0180 = Stockholm). Inledande nolla tappas lätt i Excel. Kommunindelningen har varit oförändrad sedan Knivsta bildades 2003 (utbrutet ur Uppsala kommun), men äldre serier kan påverkas. |
| Länskoder och regioner | Landstingen heter regioner sedan 2019–2020; vissa regioner har tagit över regional utveckling vid olika tidpunkter. |
| SNI (näringsgren) | SNI 2025 ersätter SNI 2007 och bygger på NACE Rev. 2.1. SCB:s statistik går över till SNI 2025 med start 2026. Branschserier över övergången är inte direkt jämförbara. |
| SSYK (yrke) | SSYK 2012 ersatte SSYK 96; yrkesstatistik enligt SSYK 2012 från registerår 2014. |
| SUN (utbildning) | SUN 2020 ersatte SUN 2000 – kontrollera vilken version som använts. |
| Verksamhetsindelning (räkenskapssammandraget) | Ändras ibland; kostnader kan flyttas mellan verksamheter. |

Kontrollera alltid aktuell version hos SCB, eftersom klassificeringar uppdateras.

## Röjandeskydd

- SCB:s *Handbok i statistisk röjandekontroll* (2015) beskriver risker (små celler, dominans, länkade tabeller) och skyddsmetoder (undertryckning, sammanslagning, störning).
- SCB använder **Cell Key Method (CKM)** för viss registerbaserad statistik. Små slumpmässiga avvikelser läggs till; delar summerar därför inte alltid till totalen och procent summerar inte alltid till 100. Egna summeringar av många celler ökar osäkerheten.
- Kommunala jämförelser av små verksamheter (t.ex. ett fåtal brukare) kan röja enskilda även utan namn.

## Typiska svenska datakällor och kvalitetsfrågor

| Källa | Vanliga kvalitetsfrågor |
|---|---|
| Kolada | Definitionsändringar, sekretessmarkeringar, kommunernas inrapportering |
| SCB:s statistikdatabas | Preliminära kontra slutliga uppgifter, CKM, klassificeringsbyten |
| Räkenskapssammandraget (kommunernas ekonomi) | Olika redovisningspraxis mellan kommuner, verksamhetsindelning |
| Verksamhetssystem (t.ex. för hemtjänst, skola) | Registreringspraxis, systembyten, manuella fält |
| Egna enkäter | Bortfall, självselektion, frågeformulering |
| Socialstyrelsens register och Öppna jämförelser | Täckning, eftersläpning, indikatorförändringar |

För att hitta och välja källor: `svenska-datakallor`.
