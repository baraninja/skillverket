# Limitations of sensitivity analysis

## What it can show

- Which uncertain assumptions drive the result, and how much.
- How far an assumption may be wrong before the conclusion changes (switching values).
- Whether a conclusion survives coherent combinations of adverse assumptions, and – with global methods – interactions between them.

## What it cannot show

- **Whether the model is right.** Missing effects, double counting or a wrong causal model are not revealed by varying inputs. Review the model with `kostnadsnyttoanalys` or `research-design-review`.
- **Probabilities it was not given.** Scenarios and switching values do not say how likely an outcome is; Monte Carlo results are only as good as the assumed distributions.
- **Answers under deep uncertainty.** When ranges cannot be defended, use `robust-decision-making` or `scenarioanalys`.
- **Value questions.** Weights and the discount rate are often choices, not unknown facts. The analysis can show their effect, not settle them.

## Known failure modes and guards

| Failure mode | Guard in the skill |
|---|---|
| OAT only, presented as proof of robustness | Core rule 4; scenarios or global analysis, or the limitation stated |
| Arbitrary ±10 % ranges | Core rule 2: ranges need reasons; step 3 |
| Ranges narrowed to make a result look robust | Core rule 2 |
| Invented simulation results or indices | Core rule 3: compute only with a tool |
| False precision | Calibration: round to what inputs support |
| Manufactured uncertainty in a robust result | Calibration: robust results reported as robust |
| Value choices hidden as technical uncertainty | Core rule 5 |

## Evidence base

A formal method: correct given the model and assumed ranges or distributions. Required practice in appraisal guidance (e.g. HM Treasury Green Book 2026). Meta-research (Saltelli et al. 2019) documents widespread poor practice; there is no evidence that any particular sensitivity method improves decisions as such.
