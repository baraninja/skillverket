# Limitations of the causal reasoning review

## What the review can establish

- Whether a causal conclusion is stated more strongly than the design and analysis described can support.
- Which alternative explanations remain open, and whether the material allows them to be checked.
- Whether covariates have been adjusted for in a way that matches their causal role, given stated assumptions.
- What wording the evidence supports and what additional data or design would settle the question.

## What it cannot establish

- **Whether the effect exists.** A weak design does not show that there is no effect; a strong-looking analysis can still be wrong. The review judges the inference, not the world.
- **The true causal structure.** Which variable causes which is a subject-matter judgement. Causal diagrams make assumptions explicit; they do not test them. The reviewer's assumptions must be labelled and checked with domain experts.
- **Effect sizes and bias magnitudes.** Without data the review cannot quantify confounding or compute corrected estimates. Sensitivity indicators such as the E-value need the reported estimate and are only as good as the reported model.
- **Correctness of the statistics.** The review does not re-run analyses; use `statistisk-analys`.
- **Evaluation design.** Planning an impact evaluation is the task of `effektutvardering`.

## Known failure modes and how the skill guards against them

| Failure mode | Guard |
|---|---|
| Generic confounder lists ("there could be other factors") | Each alternative must be specific, with a reason it is plausible here and a likely direction |
| Manufactured doubt about strong designs | Core rule 5: credit randomisation and credible quasi-experiments; focus on remaining threats |
| Recommending adjustment for everything available | Core rule 3: decide by causal role; flag mediators and colliders |
| Treating Hill's viewpoints as a scoring checklist | Core rule 4 and Hill's own caveat |
| Invented numbers (effect sizes, E-values, p-values) | Core rule 6: qualitative reasoning unless inputs are in the material |
| Presenting assumed causal arrows as facts | Mark diagrams and roles as assumptions; invite correction |
| Over-correcting into euphemism ("only associated") while the text recommends action | Ask for the causal question to be stated openly with honest uncertainty |

## Evidence base

The counterfactual framework, causal diagrams and the structural definitions of confounding and selection bias are formal methods with a well-developed theory (Pearl; Hernán & Robins). Hill's viewpoints are an established framework for judgement in epidemiology. The specific review procedure in this skill is a practical application of these and has not itself been evaluated in controlled studies.
