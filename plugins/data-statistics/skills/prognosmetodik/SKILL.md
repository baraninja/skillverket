---
name: prognosmetodik
description: Metodstöd för prognoser och framskrivningar i offentlig sektor – syfte och tidshorisont, enkla referensprognoser, trendframskrivning, exponentiell utjämning, ARIMA, befolkningsprognoser (kohort-komponentmetoden), bedömningsmässiga justeringar, scenarier kontra prognos, prognosintervall, utvärdering av träffsäkerhet (MAE, MAPE och deras brister) och dokumentation av antaganden. Används när någon ska göra eller granska en prognos över elever, barn i förskola, äldre, ärenden, kostnader, skatteintäkter eller befolkning, undrar hur säker en prognos är, eller ska använda SCB:s, kommunens eller SKR:s prognoser i planering och budget. Kan ge kod (statsmodels) men redovisar aldrig prognosvärden som beräknade om ingen beräkning har gjorts.
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.0
  language: sv
---

# Prognosmetodik

Hjälper dig att göra, granska och kommunicera prognoser som är så enkla som möjligt, så träffsäkra som underlaget medger och ärliga om osäkerheten.

## När skillen passar

- Prognos för planering: elever per skola, barn i förskola, äldre med behov av omsorg, ärendeinflöde, kostnader, personalbehov.
- Granskning av en befintlig prognos (kommunens befolkningsprognos, en konsults lokalbehovsprognos, en budgetprognos).
- Val mellan metoder och utvärdering av hur träffsäkra tidigare prognoser har varit.
- Formulering av antaganden, scenarier och osäkerhet i ett beslutsunderlag.

**Inte för:** analys av orsakssamband eller effekter (`effektutvardering`, `statistisk-analys`), kvalitativa framtidsscenarier och omvärldsanalys (`scenarioanalys`, `omvarldsanalys`), demografisk analys i bredare mening (`demografisk-analys`), budgetarbete i övrigt (`budgetanalys`) eller känslighetsanalys av investeringskalkyler (`kanslighetsanalys`).

## Grundregler

1. **Syfte och beslut styr metoden.** Fråga vilket beslut prognosen ska stödja, vilken horisont och vilken detaljnivå som behövs. En lokalplan på tio år kräver andra metoder än ett månadsflöde av ärenden.
2. **Börja med en enkel referensprognos.** En naiv prognos (senaste värdet, eller samma period förra året) är jämförelsenormen. En mer avancerad metod ska visa att den slår referensen på historiska data.
3. **Ingen prognos utan osäkerhet.** Redovisa prognosintervall eller scenarier, och säg hur de är framtagna. Undvik falsk precision: avrunda efter vad osäkerheten bär.
4. **Prognos, framskrivning och scenario är olika saker.** En prognos är den bedömt mest sannolika utvecklingen. En framskrivning visar vad som händer om antagandena håller. Ett scenario är en möjlig utveckling för att pröva beslut. Säg vilken det är.
5. **Räkna inte i huvudet.** Prognosvärden redovisas bara om de faktiskt har beräknats med verktyg i sessionen eller finns i underlaget. Utan verktyg: beskriv metoden, ge kod eller kalkylbladsformler och märk dem "inte körda".
6. **Antaganden ska synas.** Varje antagande ska kunna ifrågasättas av en beslutsfattare.

## Arbetsgång

Skala efter uppgiften. En fråga som "hur säker är vår elevprognos?" kan besvaras med några kontrollfrågor; en ny prognosmodell kräver hela arbetsgången.

### 1. Klargör syfte, horisont och mått
Beslut, mottagare, horisont (månader, år, decennier), geografisk nivå, mått (antal, kostnad), frekvens för uppdatering och vad ett fel kostar (är överskattning eller underskattning värst?).

### 2. Granska data
Tidsseriens längd, brott (nya definitioner, kommunsammanslagningar, systembyten), extremvärden (pandemiåren), säsong, nivåskiften. Kontrollera att historiken mäter samma sak hela vägen. Se `datakvalitetsgranskning` vid behov.

### 3. Välj metod

| Situation | Metodfamilj | Kommentar |
|---|---|---|
| Kort serie, liten volym, få datapunkter | Naiv, medelvärde, enkel trend | Mer avancerade modeller överanpassar. |
| Månads- eller veckodata med säsong | Säsongsnaiv, exponentiell utjämning (ETS), säsongs-ARIMA | Pröva mot säsongsnaiv referens. |
| Tydlig långsiktig trend | Trend med dämpning, ETS med dämpad trend | Linjär trend långt fram överdriver ofta. |
| Befolkning per ålder | Kohort-komponentmetoden | Födda, döda, flyttningar per ålder och kön; bostadsbyggande styr lokala inflyttningar. |
| Behov som drivs av befolkning (elever, äldreomsorg) | Befolkningsprognos × nyttjandegrad per åldersgrupp | Nyttjandegrad kan ändras av beslut och utbud. |
| Förklarande variabler kända i förväg | Regression eller ARIMA med förklarande variabler | Kräver prognoser även för förklaringsvariablerna. |
| Strukturbrott, nya regler, ingen historik | Bedömning, analogier, scenarier | Dokumentera vem som bedömt och på vilka grunder. |

Fördjupning: `references/metodik.md`.

### 4. Skatta och utvärdera
- Dela historiken: skatta på tidig del, pröva på senare del, gärna med rullande ursprung (backtesting).
- Jämför mot referensprognosen med MAE eller RMSE, och skalfria mått som MASE när serier ska jämföras. Använd MAPE med försiktighet (odefinierad vid noll, asymmetrisk, missvisande vid små tal).
- Granska residualer: kvarstår mönster eller säsong?

### 5. Justera med omdöme – öppet
Bedömningsmässiga justeringar (kända beslut, nya bostadsområden, regeländringar) är legitima men ska redovisas separat: modellvärde, justering, motivering, vem som beslutat.

### 6. Redovisa osäkerhet och scenarier
Prognosintervall (t.ex. 80 och 95 %) eller namngivna scenarier (låg, huvud, hög) med olika antaganden. Säg att intervallen bara fångar osäkerhet som modellen känner till, inte strukturbrott.

### 7. Dokumentera och följ upp
Använd `templates/prognosdokumentation.md`. Planera uppföljning: jämför utfall med prognos varje år och redovisa träffsäkerheten öppet.

## Kod (kapacitetsnivå 3)

- **Med kodverktyg:** använd t.ex. statsmodels (ETS, ARIMA/SARIMAX) och redovisa kod, data, utvärdering mot referensprognos och intervall. Säg vad som körts.
- **Utan kodverktyg:** beskriv metod och ge kod eller kalkylbladsformler märkta "inte körda". Gör inga räkneexempel med påhittade data utan att märka dem som påhittade.

## Leverans

1. Syfte, horisont och vilken typ av resultat (prognos, framskrivning, scenario).
2. Data och brister.
3. Metod med motivering och jämförelse med referensprognos.
4. Resultat med intervall eller scenarier, avrundat rimligt.
5. Antaganden och justeringar.
6. Träffsäkerhet historiskt (om möjligt) och plan för uppföljning.
7. Vad beslutsfattaren bör tänka på (t.ex. att planera för ett intervall, inte en punkt).

## Kvalitetskontroll och mänsklig granskning

Gå igenom `references/kvalitetskriterier.md`. Ange att (1) prognosen granskas av någon med statistisk eller demografisk kompetens innan den används i budget eller lokalplanering, (2) antaganden om planerat bostadsbyggande, politiska beslut och verksamhetsförändringar stäms av med berörda förvaltningar, (3) beslutsfattare informeras om osäkerheten och alternativen, (4) prognosen följs upp mot utfall.

## Referensfiler

- `references/metodik.md` – referensprognoser, trend, ETS, ARIMA, kohort-komponent, intervall, träffsäkerhetsmått, backtesting. Läs vid steg 3–6.
- `references/svensk-kontext.md` – SCB:s befolkningsframskrivning, kommunala befolkningsprognoser, SKR:s skatteunderlagsprognoser, KI och regeringen.
- `references/kvalitetskriterier.md` – checklista före leverans och vid granskning av andras prognoser.
- `references/begransningar.md` – vad AI-stödet inte ska göra.
- `templates/prognosdokumentation.md` – mall för dokumentation av prognos och antaganden.
- `examples/exempel.md` – exempel: prognos för antal förskolebarn i en kommundel.
- `references/kallor.md` – metodkällor.
- `references/ai-verkstaden-principer.md` – gemensamma principer. Gäller alltid.
