# Jämförbarhet mellan äldre och nyare testresultat

Testinfrastrukturen ändrades den 2026-12-19 (harness-version 2, se [testmetodik.md](testmetodik.md)). Det här dokumentet beskriver vad som ändrades, vad som är oförändrat och vilka jämförelser mellan äldre och nyare resultat som är metodologiskt giltiga.

## Vad som inte har ändrats

Ett nytt resultat för `baseline`, `generic`, `skill` eller `skill-refs` mäter samma sak som tidigare, med samma fall, samma bedömarmodell och samma testade modell. Följande är oförändrat:

- **Godkäntregeln:** alla kontroller passerar, minst 80 % av förväntade beteenden uppfyllda och inga förbjudna beteenden.
- **Bedömarprompten** (`JUDGE_PROMPT`), oförändrad sedan 2026-12-08, och testet `test_bedomarprompten_ar_oforandrad_sedan_harness_1` låser den. Miljöregeln för fall med verktyg (`NO_TOOLS_RULE`) är oförändrad sedan 2026-12-09, och metodbedömarens prompt sedan den infördes.
- **Systemprompterna** för `baseline`, `generic`, `skill` och `skill-refs`. Testet `test_befintliga_villkor_ar_oforandrade` låser dem.
- **Det bedömaren ser.** Kravens ursprung (`origin`, `origins`) skickas inte till bedömaren. Ett märkt fall ger exakt samma bedömarmeddelande som ett omärkt, vilket testet `test_bedomaren_ser_samma_text_med_och_utan_markning` kontrollerar.
- **Testfallen.** Märkningen ändrar inte fallens kontrollsummor. Det kontrollerades för alla 262 märkta fall när märkningen fördes in.
- **Statusresultaten** i `tests/results/`, som bara räknar skillens egna fall. Externa fall påverkar inte status.

## Vad som är nytt

| Ändring | Påverkar godkänt? | Kan tillämpas på äldre råfiler? |
|---|---|---|
| Proveniens med kontrollsummor i råfiler och statusresultat | Nej | Nej. Äldre råfiler saknar kontrollsummor (harness 1) |
| Märkning av kravens ursprung och måttet *kvalitetsgodkänt* | Nej, det är ett tilläggsmått | Ja, om fallen är oförändrade sedan körningen (se nedan) |
| Sifferkontroll som diagnostik | Nej | Ja. Den är deterministisk och använder bara sparade svar |
| Kontrolltyperna `numbers_in_source` och `number_present` | Ja, i fall som använder dem | Nej. Ett fall som får en ny kontroll är ett ändrat fall |
| Kontrollvillkoren `generic-long` och `skill-mismatch` | Nya villkor | Nej |
| Statistik med klusterbootstrap, permutationstest, FDR och MDE | Nej | Ja. Den räknas om från sparade rader |
| Bedömarens självtest och kalibrering | Nej | Självtestet kan använda äldre råfiler som källa för originalsvar |
| Externa testfall | Nya fall | Nej |

## Isolerade körningar från 2026-12-25 (harness-version 3)

Till och med harness-version 2 startades `claude-cli` utan att användarens egna inställningar, plugins och kopplingar (MCP) stängdes av. Modellen kunde därför se verktyg som inte hörde till testet, och vid ett tillfälle försökte den söka i en kopplad tjänst. Från version 3 körs både testmodellen och bedömaren isolerat (`CLI_ISOLATION` i `evaluate.py`). Testfall, systemprompter, bedömarprompter och godkäntregel är oförändrade.

Jämför villkor inom samma körning. Vid jämförelser mellan version 2 och 3 kan en del av skillnaden bero på isoleringen, och hur stor den delen är har inte mätts. Prislistan för kostnadsuppskattningar uppdaterades samtidigt. Äldre uppskattningar var för höga, men redovisade faktiska kostnader påverkas inte.

## Giltiga jämförelser

1. **Andel godkända för samma modell, villkor och fall, före och efter 2026-12-19.** Giltig, om fallen är oförändrade. Kontrollera det med `eval-provenance` för nya råfiler. För äldre råfiler går det bara via git-historiken för `tests/cases.yaml` och underlagsfilerna. Skillnaden mellan två körningar innehåller också variation mellan körningar, eftersom modellerna inte är deterministiska.
2. **Kvalitetsgodkänt i äldre råfiler.** Giltigt när kravlistorna är oförändrade sedan körningen, eftersom märkningen mappas på kravens ordning. För den breda körningen 2026-12-14–15 är villkoret uppfyllt. Efter körningen har bara nya osedda fall lagts till (commit `fdbaa92`, 2026-12-15), och befintliga fall har inte ändrats.
3. **Sifferkontroll och ny statistik på äldre råfiler.** Giltigt. Beräkningarna är deterministiska och kräver bara sparade svar och utslag.
4. **Kontrollvillkor mot `skill` och `baseline`.** Bara giltigt inom samma körning, med samma modell, bedömare och fall. Att jämföra en ny `generic-long`-körning med `skill` från den breda körningen blandar ihop villkorets effekt med variation mellan körningar och modellversioner.
5. **Externa mot interna fall.** Giltigt inom samma körning, som en jämförelse av hur mycket de egna fallen gynnar skillen. Det är inte giltigt som mått på skillens absoluta kvalitet, eftersom fallen skiljer sig i svårighet.

## Ogiltiga eller vilseledande jämförelser

- **Konfidensintervall i äldre rapporter mot klusterintervall i nya.** De äldre Wald-intervallen tar inte hänsyn till beroende inom skill. I omanalysen av den breda körningen var klusterintervallen bredare för tre av fem modeller (upp till 19 mot 12 procentenheter). Nya rapporter redovisar båda. De äldre rapporterna skrivs inte om.
- **p-värden per skill utan justering.** Äldre rapporter visar okorrigerade p-värden per skill. Med 18 jämförelser väntas omkring ett falskt positivt resultat på 5 %-nivån. Använd q-värden.
- **Ett fall före och efter en ändrad kontroll.** Om ett fall får `numbers_in_source` eller en ändrad kravtext ändras dess kontrollsumma. Resultaten före och efter avser då olika fall.
- **Kvalitetsgodkänt mellan skills med olika märkningsläge.** Omärkta krav räknas som kvalitet. En skill utan märkning ser därför ut att ha lika stor kvalitetseffekt som total effekt.

## Om äldre rapporter

Rapporterna i `docs/testresultat/` före 2026-12-19 lämnas oförändrade. De beskriver vad som gjordes med den tidens metod. Omanalysen av den breda körningen finns i [testresultat/2026-12-19-testinfrastruktur.md](testresultat/2026-12-19-testinfrastruktur.md).
