# Replication and reproducibility – concepts, signals and sources

## Contents

1. Four questions: reproducibility, robustness, replicability, generalisability
2. Why published findings often fail to repeat
3. Warning signs in an original study
4. Reading a replication
5. Pre-registration and Registered Reports
6. Many-analysts studies and robustness
7. A single study and a decision
8. Verified figures and quotations
9. Commonly confused or overstated claims

## 1. Four questions

The National Academies of Sciences, Engineering, and Medicine (2019, *Reproducibility and Replicability in Science*) define the two central terms as follows:

- **Reproducibility** – "obtaining consistent results using the same input data; computational steps, methods, and code; and conditions of analysis". In the report this is computational reproducibility.
- **Replicability** – "obtaining consistent results across studies aimed at answering the same scientific question, each of which has obtained its own data".

The report notes that the terms are used inconsistently across disciplines (some computational fields use them the other way round), so say which one you mean.

Two further questions are used in this skill:

- **Robustness** (analytic robustness) – does the conclusion survive other defensible analysis choices on the same data? Many-analysts studies (section 6) test this directly.
- **Generalisability** – does the finding hold for other populations, settings, times and versions of the intervention? This overlaps with external validity (`research-design-review`).

| | Same analysis | Different reasonable analysis |
|---|---|---|
| **Same data** | Reproducibility | Robustness |
| **New data, same question** | Replicability | Replicability and robustness |
| **New population or setting** | Generalisability | Generalisability |

The grid is a teaching device used in this skill; it is not a quotation from the National Academies report.

## 2. Why published findings often fail to repeat

- **Power and prior odds.** Ioannidis (2005) modelled the probability that a claimed finding is true as a function of statistical power, bias and the pre-study odds of the relationships tested. His corollaries: a finding is less likely to be true when studies are smaller, effects smaller, tested relationships more numerous and less preselected, designs, definitions, outcomes and analyses more flexible, financial and other interests and prejudices greater, and the field "hotter" with more competing teams. This is a model with assumed inputs, not a measured share of false findings.
- **Researcher degrees of freedom.** Simmons, Nelson and Simonsohn (2011) showed with simulations and a demonstration experiment that undisclosed flexibility – when to stop collecting data, which outcomes and covariates to report, which observations to exclude, which conditions to compare – can push the real false-positive rate far above the nominal 5 per cent. Together these are often called questionable research practices (QRPs); they are usually not fraud.
- **Publication bias.** If positive results are more likely to be published, published effects are inflated on average. Scheel, Schijen and Lakens (2021) found 96 per cent positive results for the first hypothesis in a random sample of standard psychology articles versus 44 per cent in published Registered Reports – consistent with bias in the standard literature, though the comparison is observational.
- **Winner's curse.** A study that just reached significance with a small sample will tend to overestimate the effect, so a replication with a smaller effect is expected even if the effect is real.

## 3. Warning signs in an original study

Each sign shifts confidence; none decides the case alone.

| Signal | What to look for | Why it matters |
|---|---|---|
| Small sample / few units | n, number of clusters (schools, municipalities), events | Low power inflates significant effects and raises the false-positive share |
| Implausibly large effect | Compare with related studies and with what the intervention could plausibly do | Large effects from light interventions often shrink |
| Multiplicity | Several outcomes, subgroups, time points, models; only some reported | Chance findings become likely |
| Flexibility | Exclusions, covariates, outcome definitions, stopping chosen after data | Inflates false positives (Simmons et al. 2011) |
| Fragile p-values | Key result just under the threshold, conclusion rests on one test | Little margin; sensitive to analysis choices |
| No pre-registration, or deviations unexplained | Registry entry, protocol, analysis plan; compare with the paper | Confirmatory and exploratory results cannot be told apart |
| Surprising finding | Contradicts prior evidence or theory | Needs more confirmation (lower prior odds) |
| Interests | Developer evaluating own product; commissioner with stake | Raises risk of bias in design and reporting |
| Unavailable data and code | No archive, no description sufficient to repeat | Reproducibility cannot be checked |

Signals that **raise** confidence: adequate size, pre-registration followed, Registered Report, open data and code, effect consistent with related work, independent replication, results reported for all pre-specified outcomes, robustness checks reported.

## 4. Reading a replication

- **Direct vs conceptual.** A direct replication repeats the methods as closely as possible; a conceptual replication tests the same idea with different methods. A failed conceptual replication says less about the original procedure.
- **Use several indicators.** The Open Science Collaboration (2015) used several: significance in the same direction, whether the original estimate lies within the replication's confidence interval, subjective assessments and pooled effect sizes. They gave different answers, which shows that "did it replicate?" has more than one reasonable answer.
- **Degree, not binary.** The National Academies report treats replication as often a matter of degree, and recommends judging results against the whole body of evidence rather than one study or one replication.
- **Appraise the replication too.** Was it adequately powered for a plausible (smaller) effect? Did population, setting, materials or implementation differ? Gilbert et al. (2016) argued that infidelity in some OSC replications and chance could explain part of the failure rate; the OSC authors replied that neither optimistic nor pessimistic conclusions were yet warranted. Use this exchange as a reminder, not to dismiss failed replications.
- **Independence.** A replication by the original team is useful but weaker evidence than an independent one.

## 5. Pre-registration and Registered Reports

- **Pre-registration** – the question, hypotheses and analysis plan are recorded before the outcomes are observed. Nosek et al. (2018) describe it as separating prediction (confirmatory) from postdiction (exploratory) so both can be interpreted correctly, and note that transparent reporting of deviations keeps it useful in imperfect cases.
- **Registered Report** – the protocol is peer-reviewed before data collection and accepted in principle regardless of results (Chambers 2013, *Cortex*). This addresses publication bias as well as analytic flexibility.
- **Check** that the registration predates the data, that the paper follows it, and that deviations are explained. A weak plan that is followed is still weak.

## 6. Many-analysts studies and robustness

Silberzahn et al. (2018) gave 29 teams (61 analysts) the same data and question (whether football referees give more red cards to dark-skinned players). Estimates ranged from 0.89 to 2.93 in odds-ratio units, with a median of 1.31; 20 teams (69 per cent) found a significant positive effect and 9 did not. The variation was not readily explained by analysts' prior beliefs or expertise. Lesson for decision-makers: when a conclusion rests on one analysis of observational data, ask how much it depends on defensible choices – and ask for alternative specifications or a second analyst.

## 7. A single study and a decision

Practical guidance for public-sector use:

- A single unreplicated study is rarely enough for a large, costly or hard-to-reverse decision. It can justify a pilot with evaluation.
- Look for a systematic review before relying on a single study (`forskningsoversikt`, `evidensgradering`).
- Consider transferability: even a replicated finding may not hold in a different welfare system, population or delivery organisation.
- When local data are used (for example a municipality's own evaluation), reproducibility and robustness checks are realistic and valuable: keep data and code, document choices, let a second analyst rerun key results.

## 8. Verified figures and quotations

Use only these, with their source:

- OSC (2015): 100 replications; 97 per cent of originals vs 36 per cent of replications statistically significant; mean replication effect about half the original; 47 per cent of original effect sizes within the replication's 95 per cent CI.
- Camerer et al. (2018): 21 social-science experiments from *Nature* and *Science* 2010–2015; between 12 and 14 replicated depending on indicator.
- Silberzahn et al. (2018): figures in section 6.
- Scheel et al. (2021): 96 vs 44 per cent positive results.
- National Academies definitions: section 1 (quoted).

Do not quote Ioannidis beyond the title and paraphrased corollaries. Do not give an overall "replication rate of science" – none exists.

## 9. Commonly confused or overstated claims

- "Most published research is false" – Ioannidis's title is a modelling argument about conditions under which this holds, not a measurement for all fields.
- "The replication crisis shows psychology is not science" – the projects show inflated and fragile findings in some literatures, and have led to reforms; they do not support blanket dismissal.
- "If p < 0.05, there is a 95 per cent chance the finding is true" – false; see section 2.
- "Replication failed, so the original authors cheated" – never infer misconduct from non-replication.
