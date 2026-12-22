# Metodik för prognoser

Fördjupning till SKILL.md. Huvudkälla för tidsseriemetoderna är Hyndman & Athanasopoulos, *Forecasting: Principles and Practice* (3:e uppl., fritt tillgänglig online). Sammanfattningen nedan är egen.

Innehåll: 1. Referensprognoser – 2. Trend – 3. Exponentiell utjämning – 4. ARIMA – 5. Kohort-komponentmetoden – 6. Nyttjandegrad – 7. Bedömning och scenarier – 8. Intervall – 9. Träffsäkerhet – 10. Kod

## 1. Referensprognoser (benchmarks)
| Metod | Prognos | När som referens |
|---|---|---|
| Naiv | Senaste observerade värdet | Serier utan tydlig trend eller säsong |
| Säsongsnaiv | Värdet samma period föregående år | Månads- och kvartalsdata med säsong |
| Medelvärde | Historiskt medelvärde | Stabila serier som fluktuerar kring en nivå |
| Drift | Linjen mellan första och sista värdet förlängd | Serier med trend |

En metod som inte slår relevant referens på historiska data bör inte användas, hur sofistikerad den än är.

## 2. Trendframskrivning
- Linjär trend är enkel men blir ofta orimlig långt fram (negativa värden, obegränsad tillväxt).
- Dämpad trend (trenden avtar över horisonten) ger i regel bättre långsiktiga prognoser.
- Logaritmera vid procentuell tillväxt. Var försiktig med polynomtrender – de exploderar utanför data.

## 3. Exponentiell utjämning (ETS)
- Viktat medelvärde där nyare observationer väger tyngre. Varianter med nivå, trend (ev. dämpad) och säsong, additiv eller multiplikativ.
- ETS-ramverket ger både punktprognos och prognosintervall och väljer modell med informationskriterium (AICc).
- Bra standardval för många administrativa månadsserier.

## 4. ARIMA
- Modellerar autokorrelation i (differentierade) serier: AR (beroende av egna tidigare värden), I (differentiering för att få stationäritet), MA (beroende av tidigare prognosfel). Säsongs-ARIMA för säsong.
- ARIMA med förklarande variabler (regression med ARIMA-fel) när kända drivkrafter finns – men då behövs prognoser för drivkrafterna.
- ETS och ARIMA överlappar; ingen är generellt bättre. Välj med utvärdering på testdata.
- Kräver normalt längre serier (gärna flera säsongscykler).

## 5. Kohort-komponentmetoden (befolkningsprognoser)
1. Startbefolkning per ettårsklass och kön.
2. Åldra befolkningen ett år.
3. Dra bort döda (åldersspecifika dödsrisker).
4. Lägg till födda (åldersspecifika fruktsamhetstal × kvinnor i fertil ålder).
5. Lägg till in- och utflyttade (inrikes och utrikes), per ålder och kön.
6. Upprepa för varje prognosår.

Lokalt avgörs utvecklingen ofta mest av flyttningar, som i sin tur styrs av bostadsbyggande. Kommunala prognoser bygger därför på ett bostadsbyggnadsprogram – det är ett centralt antagande att stämma av med samhällsbyggnad. Små områden ger stor slumpvariation; prognoser för enskilda skolområden är osäkra.

## 6. Nyttjandegrad – från befolkning till behov
Behov = befolkning i åldersgrupp × nyttjandegrad (t.ex. andel 1–5-åringar i förskola, andel 80+ med hemtjänst). Nyttjandegraden kan förändras av beslut (avgifter, biståndsbedömning), utbud och hälsoutveckling. Redovisa antagandet om nyttjandegrad separat och pröva alternativ.

## 7. Bedömning och scenarier
- **Bedömningsmässig justering:** dokumentera modellvärde, justering och skäl. Forskning om prognosjusteringar (bl.a. studier av Fildes och medförfattare; allmän kunskap, inte kontrollerad mot källan här) tyder på att justeringar baserade på konkret information om kommande händelser kan förbättra prognoser, medan justeringar utan sådan grund ofta försämrar dem (optimism, förankring).
- **Scenarier:** använd när osäkerheten inte är statistisk (ny lagstiftning, stora etableringar). Ge scenarierna namn och antaganden, inte bara "låg/hög". Undvik att presentera mittscenariot som prognos om inget sannolikhetsresonemang gjorts.
- **Konsensus eller sammanvägning:** ett medelvärde av flera rimliga metoder är ofta mer träffsäkert än enskilda metoder.

## 8. Prognosintervall
- Ett 80 %-intervall ska innehålla utfallet i ungefär 8 av 10 fall om modellen stämmer.
- Modellbaserade intervall underskattar ofta osäkerheten (modellosäkerhet och strukturbrott ingår inte). Komplettera med historiska prognosfel: hur stora var felen för tidigare prognoser med samma horisont?
- Osäkerheten växer med horisonten – visa det (band som vidgas).

## 9. Träffsäkerhet
| Mått | Definition (i ord) | Brister |
|---|---|---|
| MAE | Medelvärdet av absoluta fel | Skalberoende; kan inte jämföras mellan serier |
| RMSE | Roten ur medelkvadratfel | Skalberoende; straffar stora fel hårt |
| MAPE | Medelvärdet av absoluta procentuella fel | Odefinierad vid utfall noll, mycket stor vid utfall nära noll, asymmetrisk; missvisande för små tal |
| MASE | MAE delat med referensprognosens MAE på träningsdata | Värde under 1 = bättre än referensen; kräver referensval |
| Bias (medelfel) | Medelvärde av fel med tecken | Visar systematisk över- eller underskattning |

**Backtesting med rullande ursprung:** gör upprepade prognoser från olika startpunkter i historiken och mät felen per horisont. Ger realistisk bild av träffsäkerheten för just den horisont som beslutet gäller.

## 10. Kod (bara om verktyg finns)
- statsmodels: `ExponentialSmoothing` eller `ETSModel` för ETS, `SARIMAX` för (säsongs-)ARIMA. Kontrollera aktuell dokumentation innan du skriver kod.
- Redovisa alltid: data som använts, test-/träningsdelning, referensprognos, mått, intervall.
- Kalkylblad: Excel har `PROGNOS.ETS` (FORECAST.ETS) och `PROGNOS.ETS.KONFINT` – användbart för enkla serier, men utvärdera mot naiv referens.
