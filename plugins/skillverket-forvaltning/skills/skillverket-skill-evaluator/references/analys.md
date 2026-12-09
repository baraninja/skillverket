# Analys av resultat

## Läs rätt
- **Andel godkända** per villkor är huvudmåttet; betyg 1–5 är sekundära och bedömarberoende.
- **n:** 10 fall × 1 upprepning ger stor osäkerhet. En skillnad på 1–2 fall är inte belägg. Med upprepningar kan spridning skattas.
- **Grov osäkerhet:** för en andel p med n oberoende fall är standardfelet ungefär √(p(1−p)/n); vid p = 0,8 och n = 10 är det ≈ 0,13. Fall är inte helt oberoende – tolka försiktigt.
- **Per typ:** var skillen hjälper (t.ex. `saknade-verktyg`) och var den inte gör det.

## Felkällor
| Felkälla | Motåtgärd |
|---|---|
| Bedömaren favoriserar längre svar eller egen modellfamilj | Annan bedömarmodell, binära kriterier, stickprov |
| Testfall skrivna av skillens författare | Externa testfall, granskning av kriterier |
| Kontroll fäller korrekt svar (för snäv) | Läs svaret; rätta kontrollen med motivering |
| Systemprompten i `skill`-villkoret innehåller inte referensfiler | Jämför med `skill-refs` |
| Modellversion ändras över tid | Ange modell och datum; jämför inom samma körning |
| Fel/timeouts räknas som underkända | Redovisa `errors` separat; kör om endast de fallen |

## Slutsatser
Formulera som "under dessa villkor, med denna modell och bedömare, godkändes X av Y". Undvik generaliseringar till andra modeller och plattformar.
