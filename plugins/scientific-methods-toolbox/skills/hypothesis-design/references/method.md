# Hypothesis design – method, criteria and sources

## Contents

1. What the method is
2. Origin and theoretical basis
3. Criteria for a good hypothesis
4. Statistical form: null, alternative, direction
5. Confirmatory vs exploratory: HARKing and the forking paths
6. Preregistration and analysis plans
7. Worked example (fictional)
8. Sources and quotations

## 1. What the method is

Hypothesis design turns an expectation into a claim that observation can contradict, and records when and how it was fixed. It is established research practice rather than a single named technique. It sits before design choice (`research-design-review`), measurement (`measurement-validity`) and analysis (`statistisk-analys`).

## 2. Origin and theoretical basis

- **Falsifiability (Popper).** In *Logik der Forschung* (1934) and *The Logic of Scientific Discovery* (1959), Karl Popper proposed that what marks an empirical claim is that possible observations could contradict it. Universal claims cannot be verified by any finite set of observations but can be contradicted by one; a hypothesis that rules out more possible outcomes has more empirical content and is more testable. Paraphrased – no direct quotation is used here.
- **Auxiliary assumptions.** Hypotheses are tested together with assumptions about instruments, samples and background conditions (the Duhem–Quine point). A failed prediction tells you that *something* in the bundle is wrong. Writing the auxiliaries down is what makes a negative result interpretable.
- **Strong inference (Platt 1964).** Set up alternative hypotheses, design a test whose possible outcomes exclude one or more of them, carry it out, repeat. In applied work this becomes: for each hypothesis, ask what rival explanation predicts the same thing, and look for an observation on which they differ.
- **HARKing (Kerr 1998).** Presenting a hypothesis formed after seeing the results as if it had been formed before.
- **Researcher degrees of freedom (Simmons, Nelson & Simonsohn 2011).** Undisclosed flexibility – choice of outcomes, covariates, exclusions, when to stop collecting data – can push the real false-positive rate far above the nominal 5 %.
- **Confirmatory vs exploratory (Wagenmakers et al. 2012) and preregistration (Nosek et al. 2018).** Only analyses specified before the data were seen are confirmatory; preregistration makes the distinction visible.

The method's link to `popper-reviewer`: the same falsifiability criterion, used *prospectively* (designing claims) here and *critically* (testing someone's claims) there.

## 3. Criteria for a good hypothesis

| Criterion | Test question | Typical failure |
|---|---|---|
| Testable / falsifiable | Which possible outcome would count against it? | "The programme will contribute to a better situation" – nothing could contradict it |
| Operationalised | How is each concept measured, for whom, when, compared with what? | "Trust will increase" with no measure or baseline |
| Directional where theory allows | Up or down? | "There will be a difference" when theory predicts a direction |
| Sized | What is the smallest effect that would matter? | Any statistically detectable change treated as success |
| Grounded | Why expect this? | No rationale – a guess dressed as a hypothesis |
| Specific about population and scope | Which units, which setting? | Claim about "citizens" tested on app users |
| Rivals named | What else would produce the same outcome? | Before–after change attributed to the intervention by default |
| Fixed in time | When was it written, and where is that recorded? | Hypotheses section written after the analysis |

A hypothesis does not have to be quantitative. "Caseworkers who received the training will describe the new assessment form as easier to use than those who did not" is testable with interview data if the comparison and the counter-outcome are stated.

## 4. Statistical form: null, alternative, direction

- **H0 (null)**: the reference statement the test is computed under, usually "no difference" or "no association". It is not the researcher's belief.
- **H1 (alternative)**: what the test is meant to detect – two-sided ("a difference") or one-sided ("an increase"). A one-sided test needs a reason fixed in advance; switching to one-sided after seeing the data is a forking path.
- **Significance level, power, smallest important effect.** Power depends on the smallest effect worth detecting and the number of units. In a single municipality, a region or a small programme, power for realistic effects is often low; say so and consider estimation with intervals, pooling across years or units, or a descriptive goal instead.
- **Non-significance ≠ no effect.** Report the estimate and its interval. Equivalence testing is the tool for showing that an effect is smaller than a stated bound.
- **Estimation instead of testing.** Many applied questions are better framed as "how large is the change, with what uncertainty?" The hypothesis then concerns direction and the decision threshold, and the analysis reports an interval.

Do not compute power, sample size or p-values without a tool; if you have no tool, explain which inputs the user needs (smallest important effect, variability, number of units, significance level).

## 5. Confirmatory vs exploratory: HARKing and the forking paths

Exploration is how new hypotheses are found, and it is valuable. The problem is presenting exploration as confirmation. Signals in a report:

- Hypotheses that match the results suspiciously well, with no plan or registration to compare against.
- Primary outcome in the results differs from the one in the protocol or plan.
- Many outcomes, subgroups or model variants, with only the significant ones reported.
- Subgroup findings ("the effect was only found among women over 50") presented as if expected.
- Exclusion rules or covariates that are not explained, or that change between sections.

These are signals, not proof. Report the specific passage and say what would settle it (the plan, the registration, the full list of analyses).

## 6. Preregistration and analysis plans

A preregistration is a time-stamped record – for example on a public registry or in an internal dated document – of hypotheses, outcomes, design, sample, exclusions and analyses, made before the data are seen. In the public sector a dated analysis plan agreed with the commissioner serves the same purpose and also supports transparency. Pre-existing register data can still be preregistered if the analyst has not yet looked at the relevant outcomes; say what was known in advance.

Deviations are allowed. Report them with a reason, and present both the planned and the changed analysis when it matters. Use `templates/analysis-plan.md`.

## 7. Worked example (fictional)

*Goal in a regional project plan:* "The new triage model will improve accessibility in primary care."

1. Question type: causal/comparative.
2. Expectation: patients reach the right level of care faster.
3. Operationalisation (proposal): share of contacts given an assessment within the regional target time; measured monthly at the six participating health centres; comparison with the twelve months before and with non-participating centres.
4. Direction and size: increase; the steering group sets the smallest important change (e.g. 5 percentage points) before data are seen.
5. Counts against it: no increase beyond normal monthly variation, or an increase also seen in non-participating centres. Auxiliaries: recording practice unchanged; no concurrent staffing change.
6. Statistical form: H0 – no difference in change between participating and other centres; H1 – larger increase in participating centres (two-sided test, since the model could also slow things down).
7. Rivals: seasonal demand, a new booking system introduced at the same time, selective recording.
8. Plan: one confirmatory hypothesis; patient experience and staff workload are exploratory.

## 8. Sources and quotations

No direct quotations are used in this skill. Popper's ideas circulate as slogans ("a theory that explains everything explains nothing" and similar); present them as paraphrases, never as quotations, unless you can cite the exact passage and edition. Sources: Popper (1959), Platt (1964), Kerr (1998), Simmons, Nelson & Simonsohn (2011), Wagenmakers et al. (2012), Nosek et al. (2018) – see `references/sources.md`.
