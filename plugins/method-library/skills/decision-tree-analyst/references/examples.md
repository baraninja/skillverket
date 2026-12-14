# Worked examples (fictional)

All figures below are invented for illustration and labelled as assumptions. They do not describe any real organisation.

## 1. Quick check: "Do we need another survey?" (value of information)

**Situation.** A municipality's culture committee has postponed a decision to extend library opening hours twice. A third visitor survey is proposed.

**Analysis (quick-check mode).**

- Choice today: extend opening hours in two branches on a trial basis.
- Uncertainty the survey would reduce: how many additional visitors the extended hours attract.
- Would any plausible result change the choice? Both previous surveys showed demand; a new one could change the *number of branches* but not the decision to trial. A trial with counting of visits gives better information than a survey of stated intentions.
- Verdict: the survey is unlikely to change the decision; its value for this decision is low. Suggest deciding on a one-year trial with visit counts and a review date. (If the committee needs the survey for other reasons, such as consultation, that is a separate question.)

## 2. Standard: staged decision with a threshold

**Situation.** A region considers a remote-monitoring service for patients with heart failure. Options: full roll-out, a pilot in one hospital, status quo.

```text
[D] Remote monitoring
├─ Full roll-out (cost ≈ 20, assumption)
│   └─ (C) Effect on readmissions
│       ├─ meaningful (p ≈ 0.4–0.6, estimate from published trials – to be checked) → net ≈ +30
│       └─ negligible (p ≈ 0.4–0.6)                                               → net ≈ −20
├─ Pilot (cost ≈ 3), then decide
│   ├─ pilot positive → roll out later → net ≈ +22
│   └─ pilot negative → stop           → net ≈ −3
└─ Status quo → 0
```

Units: SEK million over five years (assumption). Comparison at p = 0.5:

| Option | Expected value | Best | Worst | Note |
|---|---|---|---|---|
| Full roll-out | ≈ +5 | +30 | −20 | Large downside |
| Pilot first | ≈ +10 | +22 | −3 | Delays benefit by about a year |
| Status quo | 0 | 0 | 0 | Patients forgo possible benefit |

Threshold: full roll-out beats the pilot only if p(meaningful effect) exceeds roughly 0.7 (with these assumptions). The plausible range (0.4–0.6) lies below that, so the pilot is the robust choice. Caveats: the pilot is small and may mislead (it is imperfect information); clinicians should review the effect estimates; patient benefit beyond readmissions is not valued here and should be weighed separately.

## 3. Sound material: the user's analysis holds

**Situation.** A user presents a two-option tree with sourced probabilities, a sensitivity analysis and a clear statement that the choice holds unless costs rise by more than 50 per cent.

**Good response.** Confirm that the structure, fold-back and threshold are correct; note one optional improvement (for example, show the worst case next to the expected value); do not add branches or criticism that do not change the conclusion.
