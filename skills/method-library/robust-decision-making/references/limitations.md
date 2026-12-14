# Limitations of robust decision making and regret minimisation

## What the method can do

- Reveal the conditions under which a strategy fails, instead of relying on one forecast.
- Compare strategies by how many plausible futures they cope with, and at what cost.
- Turn a fixed plan into an adaptive one with signposts and triggers.
- Compare options without probabilities using minimax regret and related criteria.

## What it cannot do

- **Replace modelling.** The skill's qualitative stress test is coarser than model-based RDM; interactions are judged, not computed, and the futures are bounded by imagination.
- **Find the "right" thresholds.** Acceptable performance levels are value judgments.
- **Ignore plausibility.** Without probabilities, it still has to judge how plausible vulnerabilities are; that judgment is uncertain.
- **Guarantee robustness.** A strategy robust to the futures considered may fail in one not considered.
- **Settle disputes about values.** It can show which strategy holds up whoever is right about facts; it cannot resolve disagreement about what matters.

## Known failure modes and guards

| Failure mode | Guard in the skill |
|---|---|
| Claiming RDM was "run" without a model | Core rule 3: label as qualitative stress test |
| Best/middle/worst futures that invite choosing the middle | Step 3: distinct, challenging combinations |
| Treating extreme futures as central | Core rule 4 and calibration: judge plausibility |
| Robust = free | Core rule 5: show the cost of robustness |
| Mixing Savage, regret theory and Bezos | Core rule 6 and the comparison table in `references/method.md` |
| Regret table that flips when an option is added, unnoticed | Regret procedure step 6 |
| Manufactured vulnerabilities | Calibration: "robust across the futures considered" is a valid result |
| False precision in outcome ratings | Core rule 7: rough ratings with defined meaning |

## Evidence base

Established practice with documented applications, mainly in water, climate adaptation and infrastructure. Few comparative evaluations of whether decisions are better than with traditional analysis. Minimax regret is a formal criterion with known theoretical drawbacks (menu dependence).
