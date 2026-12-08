# Metodik för statistisk analys

Fördjupning till SKILL.md. Läs det avsnitt som behövs.

## Innehåll

1. Beskrivande statistik och spridning
2. Konfidensintervall
3. Effektstorlekar
4. p-värden och statistisk signifikans
5. Gruppjämförelser
6. Samband och korrelation
7. Regression: linjär, logistisk och Poisson
8. Tidsserier
9. Multipla jämförelser
10. Antagandekontroller
11. Korrelation och kausalitet
12. Visualisering
13. Kodexempel (Python och R)

## 1. Beskrivande statistik och spridning

| Mått | När | Kommentar |
|---|---|---|
| Medelvärde, standardavvikelse | Någorlunda symmetrisk fördelning | Känsligt för extremvärden |
| Median, kvartiler (IQR) | Sned fördelning (inkomster, kostnader, väntetider) | Ange gärna båda medel och median |
| Min, max, percentiler | Spännvidd, extremvärden | P10/P90 är stabilare än min/max |
| Antal och andel | Kategoriska variabler | Ange alltid nämnaren |
| Variationskoefficient | Jämföra spridning mellan mått med olika nivå | Std/medel |

Vid vägda data (t.ex. enkäter med viktning) ska vikterna användas i alla skattningar.

## 2. Konfidensintervall

Ett 95-procentigt konfidensintervall är ett intervall som, om studien upprepades många gånger, skulle innehålla det sanna värdet i 95 procent av fallen. Det beskriver osäkerhet från slump (urval eller slumpvariation) – inte systematiska fel som bortfall eller mätfel.

| Mått | Metod |
|---|---|
| Medelvärde | t-fördelning: medel ± t × SE |
| Andel | Wilson-intervall (bättre än normalapproximation vid små n eller andelar nära 0/100 %) |
| Skillnad i andelar | Newcombe eller normalapproximation vid stora n |
| Antal/kvot (rate) | Exakt Poisson-intervall (via chi-två) |
| Median | Bootstrap eller rangbaserat |
| Regressionskoefficient | Från modellen; robusta standardfel vid heteroskedasticitet |

## 3. Effektstorlekar

Redovisa alltid storleken på skillnaden eller sambandet – helst i verksamhetens egna enheter.

| Situation | Mått |
|---|---|
| Två medelvärden | Medelvärdesskillnad (i kronor, dagar, poäng); standardiserat: Cohens d / Hedges g |
| Två andelar | Skillnad i procentenheter; relativ risk; oddskvot (förklara att oddskvot ≠ relativ risk när utfallet är vanligt) |
| Kvoter | Kvotkvot (rate ratio); skillnad per 1 000 eller 100 000 invånare |
| Samband | Korrelationskoefficient; regressionskoefficient per meningsfull enhet |
| Andel förklarad variation | R² (säger inget om orsak eller om modellen är rätt) |

Tumregler för "liten, medel, stor" (t.ex. Cohens d 0,2/0,5/0,8) ska användas försiktigt. Praktisk betydelse avgörs av verksamheten.

## 4. p-värden och statistisk signifikans

American Statistical Association (ASA) formulerade 2016 sex principer (Wasserstein & Lazar 2016), här sammanfattade med egna ord:
1. p-värden kan visa hur väl data stämmer med en angiven statistisk modell.
2. Ett p-värde mäter inte sannolikheten att hypotesen är sann eller att resultatet beror på slumpen.
3. Slutsatser och beslut bör inte grundas enbart på om p-värdet passerar en gräns.
4. Korrekt slutsatsdragning kräver full rapportering och öppenhet (alla test, alla analysval).
5. Ett p-värde eller statistisk signifikans mäter inte storleken eller betydelsen av en effekt.
6. Ett p-värde ensamt är inte ett bra mått på belägg för en modell eller hypotes.

Uppföljande artiklar (Wasserstein, Schirm & Lazar 2019) föreslår att man slutar använda "statistiskt signifikant" som dikotomt begrepp och i stället redovisar effekter och osäkerhet.

**I praktiken:**
- Redovisa exakta p-värden (p = 0,03) i stället för p < 0,05, tillsammans med effekt och KI.
- "Ej signifikant" betyder inte "ingen skillnad". Beskriv vad KI rymmer.
- Stora material ger signifikanta men triviala skillnader; små material missar viktiga skillnader.
- Bestäm analysen i förväg för att undvika att leta efter signifikans (p-hacking).

## 5. Gruppjämförelser

| Data | Två grupper | Fler grupper | Parade data (före–efter samma enheter) |
|---|---|---|---|
| Kontinuerlig, ungefär normal | Welchs t-test | Variansanalys / regression | Parat t-test |
| Kontinuerlig, sned eller små n | Mann–Whitney | Kruskal–Wallis | Wilcoxons teckenrangtest |
| Andelar | Chi-två, z-test för andelar; Fisher vid små förväntade antal (< 5) | Chi-två | McNemars test |
| Antal per befolkning | Poissontest / kvotkvot | Poissonregression | – |

Welchs t-test är att föredra framför Students t-test eftersom det inte kräver lika varians.

## 6. Samband och korrelation

- **Pearson** mäter linjärt samband; känslig för extremvärden.
- **Spearman** mäter monotont samband; robust.
- Visa alltid spridningsdiagrammet – samma korrelation kan dölja helt olika mönster.
- **Ekologiskt felslut:** samband på kommunnivå gäller inte nödvändigtvis för individer. Att kommuner med hög andel äldre har höga kostnader säger inget om enskilda äldres kostnader.

## 7. Regression

### Linjär regression
- Koefficienten = förväntad förändring i utfallet när förklaringsvariabeln ökar en enhet, **givet att övriga variabler i modellen hålls konstanta**.
- Kategoriska variabler kodas mot en referenskategori – ange vilken.
- Kontrollera residualer (linjäritet, lika varians, extremvärden och inflytelserika observationer, t.ex. Cooks avstånd).
- Använd robusta standardfel (HC3) vid olika varians; klusterrobusta standardfel när observationer är grupperade (elever i skolor).
- Många förklaringsvariabler och få observationer (t.ex. 290 kommuner, 30 variabler) ger överanpassning. En grov tumregel är minst 10–20 observationer per skattad parameter.

### Logistisk regression
- För binära utfall (ja/nej). Koefficienter är log-odds; exponentiera till **oddskvoter**.
- Oddskvoter överskattar relativa risker när utfallet är vanligt (> 10–20 %). Redovisa gärna även förväntade sannolikheter eller genomsnittliga marginaleffekter (procentenheter).
- Få händelser per variabel ger instabila skattningar.

### Poisson och negativ binomial
- För antal (t.ex. antal fallolyckor per kommun). Använd befolkningen som offset (log av befolkning) för att modellera kvoter.
- Kontrollera överspridning (varians > medel); använd då negativ binomial eller robusta standardfel.

### Tolka med försiktighet
- En koefficient är inte en effekt i orsaksmening utan design (se avsnitt 11).
- Justering för en variabel som ligger på orsakskedjan (mediator) eller som påverkas av både orsak och utfall (kolliderare) kan ge felaktiga slutsatser.
- Redovisa modellen fullt ut: utfall, variabler, antal observationer, metod för standardfel.

## 8. Tidsserier

- Plotta serien först. Leta efter trend, säsong, nivåskiften och tidsseriebrott (definitionsändringar).
- Förändring mellan två år är känslig för slump; använd flera år, glidande medel eller trendlinje.
- Linjär trend: regression av värdet på år. Var försiktig med autokorrelation (närliggande år liknar varandra) – standardfelen blir för små.
- Index (basår = 100) underlättar jämförelse av utveckling mellan kommuner med olika nivå.
- Löpande priser kontra fasta priser: justera kostnadsserier för pris- och löneutveckling (t.ex. SKR:s prisindex för kommunal verksamhet) när reala jämförelser behövs.
- Prognoser: `prognosmetodik`.

## 9. Multipla jämförelser

| Situation | Hantering |
|---|---|
| Få förbestämda huvudtest | Ingen eller Holm-justering |
| Många test där varje falskt fynd är kostsamt | Bonferroni eller Holm (kontrollerar familjevis felrisk) |
| Många test, utforskande (många nyckeltal, många kommuner) | Benjamini–Hochberg (kontrollerar andelen falska fynd, FDR) |
| Undergruppsanalyser | Förbestäm; testa interaktion i stället för separata test per grupp |

Redovisa alltid hur många test som gjorts. Vid 20 oberoende test med 5 % gräns förväntas ungefär ett "signifikant" resultat enbart av slump.

## 10. Antagandekontroller

| Antagande | Kontroll | Om det bryts |
|---|---|---|
| Oberoende | Hur data samlats in; grupperingar | Klusterrobusta standardfel, flernivåmodell |
| Normalfördelning (små n) | Histogram, QQ-plot | Icke-parametriskt test, transformering, bootstrap |
| Lika varians | Residualdiagram | Welch, robusta standardfel |
| Linjäritet | Spridnings- och residualdiagram | Transformering, splines, kategorisering |
| Inga avgörande extremvärden | Lådagram, Cooks avstånd | Analys med och utan; robust metod |
| Tillräckligt antal | Förväntade antal per cell, händelser per variabel | Exakta test, färre variabler |

Formella normalitetstest (t.ex. Shapiro–Wilk) är ofta missvisande: i stora material blir de signifikanta för små avvikelser, i små material saknar de styrka. Använd diagram.

## 11. Korrelation och kausalitet

Ett samband kan bero på: orsak X → Y, omvänd orsak Y → X, gemensam bakomliggande faktor (förväxling), urvalseffekter, slump eller artefakter i mätningen. Kausala slutsatser kräver design som randomisering, naturliga experiment eller kvasiexperimentella metoder (skillnad-i-skillnader, regressionsdiskontinuitet) med uttalade antaganden. Det hanteras i `effektutvardering`.

Bra formuleringar: "hänger samman med", "är vanligare bland", "kan bero på flera faktorer, bland annat …".

## 12. Visualisering

| Syfte | Diagram |
|---|---|
| Utveckling över tid | Linjediagram |
| Jämföra kategorier | Liggande eller stående stapel (start på noll) |
| Fördelning | Histogram, lådagram, punktdiagram |
| Samband | Spridningsdiagram (gärna med trendlinje och osäkerhetsband) |
| Kommuner av olika storlek | Trattdiagram med kontrollgränser |
| Osäkerhet | Felstaplar eller band med angiven KI-nivå |

Märk axlar och enheter, ange källa och period, undvik 3D, tårtdiagram med många delar och dubbla y-axlar. Mer: `statistikvisualisering`.

## 13. Kodexempel

Exemplen visar arbetssättet. Kör dem på riktiga data och redovisa utdata – återge aldrig resultat som inte har körts.

### Python

```python
import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.formula.api as smf
from statsmodels.stats.multitest import multipletests
from statsmodels.stats.proportion import proportion_confint

df = pd.read_csv("data.csv", sep=";", decimal=",")

# Beskrivande statistik per grupp
print(df.groupby("grupp")["varde"].describe())

# Welchs t-test och medelvärdesskillnad
a = df.loc[df.grupp == "A", "varde"].dropna()
b = df.loc[df.grupp == "B", "varde"].dropna()
print(stats.ttest_ind(a, b, equal_var=False))
print("Skillnad:", a.mean() - b.mean())

# Andel med Wilson-intervall
print(proportion_confint(count=37, nobs=120, alpha=0.05, method="wilson"))

# Exakt 95 % KI för en kvot (antal händelser / befolkning)
def poisson_ki(antal, befolkning, per=1000):
    nedre = stats.chi2.ppf(0.025, 2 * antal) / 2 if antal > 0 else 0.0
    ovre = stats.chi2.ppf(0.975, 2 * (antal + 1)) / 2
    return antal / befolkning * per, nedre / befolkning * per, ovre / befolkning * per

# Linjär regression med robusta standardfel
ols = smf.ols("kostnad ~ andel_80plus + C(kommungrupp)", data=df).fit(cov_type="HC3")
print(ols.summary())

# Logistisk regression med oddskvoter och KI
logit = smf.logit("utfall ~ alder + C(kon)", data=df).fit()
print(np.exp(logit.params), np.exp(logit.conf_int()))

# Poissonregression med befolkning som offset
import statsmodels.api as sm
pois = smf.glm("antal ~ C(kommun)", data=df, family=sm.families.Poisson(),
               offset=np.log(df["befolkning"])).fit()

# Justering för multipla test
avvisa, p_just, _, _ = multipletests([0.01, 0.04, 0.03, 0.20], method="fdr_bh")
```

### R

R-exemplen är inte provkörda i AI-verkstadens test; kontrollera mot aktuell R-dokumentation.

```r
df <- read.csv2("data.csv")                   # semikolon och decimalkomma
t.test(varde ~ grupp, data = df)              # Welch som standard
prop.test(37, 120)                            # andel med KI
poisson.test(23, T = 4120)                    # exakt KI för kvot
m <- lm(kostnad ~ andel_80plus + kommungrupp, data = df)
summary(m)
g <- glm(utfall ~ alder + kon, family = binomial, data = df)
exp(cbind(OR = coef(g), confint(g)))
p.adjust(c(0.01, 0.04, 0.03, 0.20), method = "BH")
```
