# Behovsberäkning för verksamheter

Grundformeln är enkel: **behov = befolkning i målgruppen × täckningsgrad**. Det svåra är att välja rätt målgrupp och täckningsgrad och att säga vad resultatet inte betyder.

## Vad resultatet betyder

Behovet visar vad demografin ensam innebär om täckningsgraden är den antagna. Det är ett underlag för planering, inte ett beslut om platser. Täckningsgraden påverkas av regler, avgifter, biståndsbedömning, utbud, hälsa och efterfrågan – och kan ändras av politiska beslut. Redovisa därför minst ett alternativ.

## Per verksamhet

| Verksamhet | Målgrupp | Täckningsgrad | Fallgropar |
|---|---|---|---|
| Förskola | 1–5 år (ibland per ettårsklass 1, 2, …, 5) | Andel inskrivna (Kolada N11801 eller egen statistik) | Ettåringar har lägre andel än 3–5-åringar; använd täckningsgrad per ålder när åldersstrukturen ändras. Inskrivna ≠ närvarande. Barn i annan kommun och fristående huvudmän påverkar platserna i kommunens regi |
| Förskoleklass och grundskola | 6–15 år | Skolplikt – i praktiken alla folkbokförda | Elever per skola beror på skolval, fristående huvudmän och pendling över kommungräns. Fördela på skolområden först efter att kommuntotalen stämmer |
| Gymnasieskola | 16–18 (19) år | Andel som går i gymnasiet | Stor in- och utpendling; huvudmannaskap och programval styr |
| Hemtjänst | 65+ eller 80+ | Andel med hemtjänst (N21704 för 80+) | Täckningsgraden har sjunkit i många kommuner; timmar per brukare kan vara viktigare än antal |
| Särskilt boende | 80+ (ibland 65+) | Andel i särskilt boende (N23801) | Utbudet styr nyttjandet; kö och biståndsbedömning syns inte i andelen. Kontrollera trend och politiska mål |
| LSS och annat | Hela åldersspann | Andel med insats | Små tal – redovisa antal och intervall |

## Välj täckningsgrad

1. **Utgå från senaste utfall** med källa och år (Kolada eller verksamhetens statistik). Saknas värdet: säg det och använd länets eller rikets nivå som märkt alternativ.
2. **Pröva alternativ**: rikets nivå, jämförbara kommuners nivå, eller en trend (märkt som känslighetsanalys). Förläng inte trender mekaniskt – en trend som går mot noll är inte rimlig.
3. **Per ålder** när målgruppens åldersstruktur förändras (t.ex. fler 90+ inom 80+). Skriptet tar `{"per_alder": {...}}`.
4. **Stäm av mot utfall**: beräknat behov basåret ska ligga nära faktiskt antal. Avvikelser beror ofta på definitioner (folkbokförda eller inskrivna, egen regi eller alla huvudmän, mättidpunkt).

## Från behov till platser och kostnader

- Platser = behov / beläggningsgrad; avdelningar = platser / platser per avdelning. Ange antagandena.
- Kostnad = behov × kostnad per plats eller brukare – lämna till `budgetanalys` eller `kostnadsanalys` och ange prisnivå.
- Lokalplanering kräver geografi (skolområden, närhet) och kapacitet per enhet – demografin är ett av flera underlag.

## Redovisning

Visa behov basår och slutår per verksamhet, förändring i antal och procent, spridningen mellan befolkningsscenarierna och effekten av alternativ täckningsgrad. Rubriken ska säga vad som händer ("fler över 80 med omsorgsbehov"), inte bara "behovsprognos".
