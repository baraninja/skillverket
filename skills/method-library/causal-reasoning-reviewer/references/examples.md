# Causal reasoning review – worked patterns

All examples are **fictional**. Places, figures and programmes are invented to illustrate the pattern and are not data about real organisations. Some passages are in Swedish because many users review Swedish public-sector texts.

## 1. Before-after with an extreme starting point (regression to the mean)

**Claim:** "De fem skolor som hade lägst måluppfyllelse 2023 fick extra läsresurser. 2024 hade alla fem förbättrat resultaten. Satsningen fungerar."

**Review:** The schools were chosen *because* their results were extreme. Results vary from year to year; extreme years tend to be followed by less extreme ones even without intervention. Also check secular trend (did all schools improve?) and cohort change (different pupils).

**Calibrated wording:** "Resultaten förbättrades på de fem skolorna efter satsningen. Eftersom skolorna valdes ut för att de hade lägst resultat kan en del av förbättringen vara regression mot medelvärdet. En jämförelse med skolor som hade liknande låga resultat utan satsning skulle visa mer."

## 2. Adjusting for a mediator

**Claim:** "After adjusting for sick leave, working full time had no association with staff turnover. Full-time work therefore does not reduce turnover."

**Review:** If full-time work affects turnover partly *through* sick leave (full-time → workload → sick leave → leaving), sick leave is a mediator. Adjusting for it removes that part of the effect. The analysis answers a question about the direct effect, not about whether full-time work reduces turnover overall. (Assumption: the causal order is as described; confirm with HR data on timing.)

**Fix:** Report the unadjusted-for-mediator estimate as the total effect, adjusted only for confounders (e.g. age, workplace, occupation). Use `statistisk-analys` to re-run.

## 3. Selection creating a spurious association (collider)

**Claim:** "Among people who attended the job-coaching programme, those with more education found work *more slowly*. Education seems to hinder re-employment in this group."

**Review:** Entry into the programme may depend both on education (low-educated people are referred more readily) and on difficulty finding work (highly educated people enter only if they have other barriers). Selecting on programme entry can create a negative association between education and re-employment that does not exist in the population.

**Calibrated wording:** "Within the programme, more education was associated with slower re-employment. Because participants were selected on factors related to both education and employment chances, this does not show that education hinders re-employment."

## 4. Sound design – do not manufacture doubt

**Claim:** "In a randomised trial in 12 health centres, patients offered SMS reminders missed fewer appointments than patients in the control group."

**Review:** Randomisation handles confounding in expectation. Remaining questions are about attrition, whether the outcome was recorded the same way in both arms, chance (12 centres – was randomisation by patient or by centre, and was the analysis appropriate?) and generalisability. Do not list confounders.

## 5. Table 2 fallacy

**Claim:** "Our model of absence shows the effect of the new rota (–1.2 days), and also that age (+0.3 days per decade) and part-time work (–0.8 days) affect absence."

**Review:** The model was built to estimate the effect of the rota. The age and part-time coefficients are adjusted for different things and are not estimates of their causal effects. Report only the rota estimate as causal, or build separate models for the other questions.
