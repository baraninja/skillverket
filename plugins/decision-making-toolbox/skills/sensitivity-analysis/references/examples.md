# Sensitivity analysis – worked examples

All examples are **fictional**; figures are invented to show the calculation, not data about real organisations. Present values (PV) in million SEK (MSEK).

## 1. CBA: tornado and switching values

**Base case, new build:** PV benefits 120 (proportional to visits); PV construction cost 70; PV operating cost 30. NPV = 120 − 70 − 30 = **20**.

**Ranges (with basis to be stated by the analyst):** construction 60–85 (overruns common); operating 25–40; visits −20 % to +20 % (benefits 96–144).

| Input | NPV at low | NPV at high | Swing | Flips sign? |
|---|---|---|---|---|
| Visits (benefits) | 96 − 100 = −4 | 144 − 100 = 44 | 48 | Yes, at low |
| Construction cost | 120 − 60 − 30 = 30 | 120 − 85 − 30 = 5 | 25 | No |
| Operating cost | 120 − 70 − 25 = 25 | 120 − 70 − 40 = 10 | 15 | No |

Tornado order: visits, construction, operating.

**Switching values (NPV = 0):**
- Construction: 70 + 20 = 90 → +28.6 % from base. Outside the stated range, but within overruns sometimes seen in building projects – judge against evidence.
- Benefits (visits): 120 − 20 = 100 → −16.7 %. Inside the stated range: the conclusion is sensitive to visits.

**Scenarios:**
- Downside (construction 85, operating 40, visits −20 %): 96 − 85 − 40 = **−29**.
- Upside (60, 25, +20 %): 144 − 60 − 25 = **59**.

**Verdict:** positive NPV in the base case; sensitive mainly to visitor numbers; negative in the downside scenario. Better evidence on demand would reduce uncertainty most.

## 2. MCDA: weight sensitivity

Three options scored 0–10 (assumption: scores treated as interval scale – flag this). Weights: cost 0.5, resident benefit 0.3, feasibility 0.2.

| Option | Cost | Benefit | Feasibility | Weighted score |
|---|---|---|---|---|
| A | 8 | 4 | 6 | 4.0 + 1.2 + 1.2 = 6.4 |
| B | 5 | 8 | 6 | 2.5 + 2.4 + 1.2 = 6.1 |
| C | 6 | 6 | 9 | 3.0 + 1.8 + 1.8 = 6.6 |

Ranking: C, A, B.

**Shift weight t from cost to benefit** (cost 0.5 − t, benefit 0.3 + t, feasibility 0.2):
- A = 6.4 − 4t; B = 6.1 + 3t; C = 6.6 (unchanged, because C scores the same on cost and benefit).
- B overtakes A at t ≈ 0.043 (benefit weight ≈ 0.34).
- B overtakes C at t ≈ 0.167 (benefit weight ≈ 0.47).

**Equal weights (1/3 each):** A = 6.0, B ≈ 6.3, C = 7.0 → C, B, A.

**Verdict:** C stays first unless the benefit weight rises above about 0.47 (then B overtakes it); A and B already swap places at a benefit weight of about 0.34. Both are value questions for decision-makers, so report the thresholds rather than a single ranking.

## 3. Forecast: preschool places

Base: 2,000 children aged 1–5; take-up 90 % → 1,800 places. Existing capacity 1,850.

Ranges: children 1,850–2,200; take-up 85–95 %.

| Driver | Places at low | Places at high |
|---|---|---|
| Children | 1,850 × 0.9 = 1,665 | 2,200 × 0.9 = 1,980 |
| Take-up | 2,000 × 0.85 = 1,700 | 2,000 × 0.95 = 1,900 |

Combined: low 1,850 × 0.85 ≈ 1,573; high 2,200 × 0.95 = 2,090.

**Switching values for capacity (1,850 places):**
- Children at 90 % take-up: 1,850 ÷ 0.9 ≈ 2,056 → about +2.8 % above base.
- Take-up at 2,000 children: 1,850 ÷ 2,000 = 92.5 %.

**Verdict:** capacity is sufficient in the base case but would be exceeded with small increases in either driver – plan for the high case or a review date.
