# Metodik för demografisk analys

## Innehåll

1. Balansekvationen och komponentuppdelning
2. Mått på åldersstruktur
3. Kohortkomponentmodellen steg för steg
4. Skatta antagandena
5. Små befolkningar
6. Ettårs- eller femårsklasser
7. Scenarier och känslighetsanalys
8. Osäkerhet och validering
9. Jämföra med SCB:s framskrivningar

## 1. Balansekvationen och komponentuppdelning

Folkmängden vid årets slut är folkmängden vid årets början plus födda minus döda plus inflyttade minus utflyttade:

    P(t) − P(t−1) = födda − döda + inrikes inflyttade − inrikes utflyttade + invandrade − utvandrade (+ justering)

- **Födelseöverskott** = födda − döda (negativt = födelseunderskott).
- **Inrikes flyttnetto** = inflyttade från andra kommuner − utflyttade till andra kommuner.
- **Utrikes flyttnetto** (invandringsöverskott) = invandrade − utvandrade.
- **Justeringspost**: SCB:s korrigeringar som inte är händelser under året. Från referensår 2025 tillför SCB dessutom slumpmässigt röjandeskydd, så summan av delar kan avvika något från totalen. Redovisa resten öppet.

Gör så här: räkna komponenterna per år, summera per period (t.ex. tioårsperioder) och redovisa årsgenomsnitt. Uttryck gärna i promille av medelfolkmängden (medel av årets början och slut) för jämförelse mellan kommuner. Under ungefär 50 födda eller döda per år ska enskilda år inte tolkas – använd perioder.

## 2. Mått på åldersstruktur

- **Demografisk försörjningskvot** (SCB:s definition): (antal 0–19 år + antal 65 år och äldre) per 100 personer i åldern 20–64 år. Delas i unga (0–19) och äldre (65+). Värdet 100 betyder lika många utanför som i arbetsför ålder. Kvoten är demografisk – den säger inget om vem som faktiskt arbetar. Ange alltid åldersgränserna; andra källor använder andra (t.ex. 15–64).
- **Andelar och index**: andel per åldersgrupp, index med basår = 100 för att jämföra gruppernas utveckling.
- **Medelålder**: beräknas med klassmitt (ettårsklasser: ålder + 0,5).
- **Befolkningspyramid**: andel av hela befolkningen per åldersgrupp och kön; jämför två år med staplar och kontur (`avancerade-diagram`).

## 3. Kohortkomponentmodellen steg för steg

Modellen följer varje årskull (kohort) från år till år. Skillens modell (`scripts/demografi_karna.py`) gör så här per kön och år:

1. **Åldra och överlev.** De som var `a−1` år vid årets början och når åldern `a` under året:
   `P(a, t) = P(a−1, t−1) · (1 − q(a) − u(a) − v(a)) + I(a) + M(a)`
   där q är dödsrisk, u risk att flytta till annan kommun, v risk att utvandra, I inrikes inflyttade och M invandrade (antal). Den öppna klassen (100+) samlar P(99) och P(100+).
2. **Födda.** `B(t) = Σ f(a) · (W(a, t−1) + W(a, t)) / 2` – fruktsamhetstal per kvinna och år gånger medelfolkmängden kvinnor i åldern a (moderns ålder uppnådd under året). Fördelas på pojkar och flickor med observerad andel.
3. **Nyfödda.** `P(0, t) = B_kön · (1 − q(0) − u(0) − v(0)) + I(0) + M(0)`.
4. **Upprepa** för varje år. Kontrollera att folkökningen varje år är exakt födda − döda + inflyttade − utflyttade (skriptets balanskontroll).

Varför in- och utflyttning hanteras olika: utflyttning beror på hur många som bor i kommunen (risk), medan inflyttning bestäms av förhållanden utanför (antal per år). Att använda nettoflyttning som risk kan ge orimliga resultat när befolkningen ändras kraftigt.

Åldern avser genomgående ålder uppnådd under året (= ålder 31 december), som i SCB:s tabeller över döda, flyttningar och födda efter moderns ålder. Nämnaren för risker är kohorten vid årets början. Med dessa definitioner återskapar modellen ett år exakt om antagandena skattas på just det året (enhetstestet visar det).

## 4. Skatta antagandena

- **Pool flera år** (normalt fem): summera händelser och exponering över åren och dividera. Det dämpar slumpen bättre än medel av årliga kvoter.
- **Dödlighet**:
  - `egen` – kommunens dödsrisker per ålder och kön. Kräver tusentals dödsfall.
  - `referens_smr` – referensens (län eller riket) dödsrisker gånger kommunens standardiserade dödlighetskvot (SMR = observerade döda / förväntade döda med referensens risker). Rekommenderas för de flesta kommuner.
  - `referens` – referensens risker utan justering.
- **Fruktsamhet**: `egen` (kommunens tal) eller `referens_skalad` (referensens åldersmönster skalat så att det ger kommunens observerade antal födda). Summerad fruktsamhet = summan av fruktsamhetstalen.
- **Flyttningar**: utflyttnings- och utvandringsrisker och inflyttade/invandrade antal per ålder och kön. Utjämna över åldrar med glidande medelvärde (3 eller 5 år) när talen är små; summan bevaras.
- **Förändring över tid**: håll antagandena konstanta i grundfallet och låt scenarierna ändra dem, eller ange tidsbanor (t.ex. dödsrisker som sjunker 20 % till 2040). Motivera varje bana; skriv om den är ett eget antagande eller hämtad från SCB.

Välj skattningsår med omsorg: år med tillfälligt hög invandring, pandemiår eller stora bostadsprojekt kan ge ett missvisande grundfall. Redovisa valet.

## 5. Små befolkningar

- Under ungefär 10 000 invånare blir egna dödsrisker och fruktsamhetstal per ålder slumpartade. Använd referens_smr och referens_skalad.
- Utjämna flyttningar över fem åldrar; pröva gärna fler skattningsår.
- Redovisa antal snarare än procent för grupper under ungefär 100 personer, och breda scenarier.
- Delområden (DeSO, RegSO, skolområden) är ännu känsligare: flyttningar mellan områden inom kommunen och enskilda bostadsprojekt dominerar. Låt summan av delområdena stämma med kommunens framskrivning.

## 6. Ettårs- eller femårsklasser

Ettårsklasser är standard när data finns. Femårsklasser (steg om fem år) används när data bara finns grupperat. Skriptet räknar då med årliga risker upphöjda till fem och antal gånger fem; inflyttade och nyfödda under steget får genomsnittlig kvarvarotid. Det är en approximation: på demodata avvek femårsvarianten upp till cirka 1 % i total folkmängd efter 15 år jämfört med ettårsvarianten. Redovisa det när femårsklasser används.

## 7. Scenarier och känslighetsanalys

- **Namngivna scenarier** med tydlig innebörd: "Färre inflyttare (−5 %)", "Låg invandring (−30 %)", "Bostadsbyggande enligt plan (+150 personer per år från 2027)". Undvik bara "låg/hög".
- **Känslighetsanalys**: ändra ett antagande i taget för att visa vad som betyder mest. För kommuner är det nästan alltid flyttningarna; för antalet äldre dödligheten; för antalet barn fruktsamheten och inflyttningen av barnfamiljer.
- **Bostadsbyggande**: lägg extra inflyttning som scenario med inflyttarnas åldersprofil. Ett nytt bostadsområde ger inte bara inflyttade – en del flyttar inom kommunen. Stäm av med samhällsbyggnad.
- Skriv aldrig att mittscenariot är "mest sannolikt" om inget sannolikhetsresonemang gjorts.

## 8. Osäkerhet och validering

- Osäkerheten växer med horisonten och är större ju mindre området är. För en kommun är horisonter över 10–15 år främst illustrativa.
- **Validera bakåt**: kör modellen från ett tidigare år med antaganden skattade före det året och jämför med utfallet (backtest). Det ger ett ärligt mått på träffsäkerheten (se `prognosmetodik`).
- **Rimlighetskontroll**: jämför framskrivna födda, döda och flyttnetto första året med de senaste årens utfall. Stora hopp tyder på fel i antagandena eller i startbefolkningen.
- Statistiska prognosintervall kräver stokastiska modeller och lång historik; skillen använder scenarier och säger det.

## 9. Jämföra med SCB:s framskrivningar

- **Riksframskrivningen** (årlig) kan inte brytas ned till kommuner. Jämför den med index: växer kommunens 80+ snabbare eller långsammare än rikets?
- **SCB:s regionala framskrivning** (län och kommuner, senast 2024) bygger på observerad utveckling under nio år och tar inte hänsyn till planerat bostadsbyggande. Den är inte officiell statistik. Jämför totaler och åldersgrupper; notera att dess startår är äldre än utfallet.
- **Kommunens egen prognos** bygger ofta på bostadsbyggnadsprogram. Skillnader mot en trendbaserad framskrivning visar hur mycket planerna betyder – det är information, inte fel.
