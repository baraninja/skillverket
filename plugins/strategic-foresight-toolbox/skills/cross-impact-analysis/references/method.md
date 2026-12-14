# Cross-impact analysis – origin, variants and procedure

## Contents

1. Origin
2. Three variants
3. Defining factors
4. Rating scale and questions
5. Reading the matrix
6. Indirect influence
7. Consistency of combinations
8. The probabilistic variant – only with supplied estimates
9. Sources and what not to claim

## 1. Origin

- **Gordon and Helmer, 1966.** Theodore J. Gordon and Olaf Helmer developed the cross-impact method, first as a game called *Future* for Kaiser Aluminum and Chemical. The underlying question, as Gordon later put it, was whether forecasting could be based on perceptions of how future events may interact (Gordon, "Cross-Impact Method", *Futures Research Methodology* v3.0, 2009; secondary accounts).
- **Gordon and Hayward, 1968.** First journal account of computer experiments with the cross-impact matrix (*Futures* 1(2):100–116).
- **Structural analysis and MICMAC.** In France, Michel Godet and colleagues (LIPSOR, CNAM) developed structural analysis: a matrix of direct influences between system variables, analysed with MICMAC to classify variables by influence and dependence, including indirect effects (Godet 2000, *Technological Forecasting and Social Change* 65(1)). MICMAC is also the name of the associated software.
- **Cross-impact balances (CIB).** Wolfgang Weimer-Jehle (2006, *TFSC* 73(4)) developed a qualitative approach using ordinal judgements of promoting and restraining influences between descriptor states to identify internally consistent scenarios.
- Intelligence analysis also uses a simple cross-impact matrix as a structured analytic technique (Heuer & Pherson 2011).

## 2. Three variants

| Variant | Elements | Judgement | Output | This skill |
|---|---|---|---|---|
| Probabilistic (Gordon–Helmer) | Events | Initial and conditional probabilities | Adjusted probabilities, simulated sequences | Only with user-supplied estimates; flagged |
| Structural analysis (Godet, MICMAC) | System variables | Ordinal direct influence (typically 0–3) | Influence–dependence map, indirect influence ranking | Default reading |
| Cross-impact balances (Weimer-Jehle) | Descriptors, each with alternative states | Ordinal promoting/restraining influence between states | Internally consistent combinations (scenarios) | Consistency checks |

## 3. Defining factors

- Each factor is a variable or a development with a direction: "share of residents over 80 (rising)", not "demography".
- Factors are distinct (no overlap), at a comparable level of abstraction and relevant to the question.
- 6–12 factors per matrix in a standard analysis. The number of judgements is n(n–1): 10 factors = 90, 15 = 210.
- Record where each factor comes from. If you suggest a missing factor, label it "suggested – to check".

## 4. Rating scale and questions

Default scale (ordinal):

| Rating | Meaning |
|---|---|
| 0 | No meaningful direct influence |
| 1 | Weak influence |
| 2 | Moderate influence |
| 3 | Strong influence |
| + / – | Promotes / restrains the column factor in its defined direction |
| ? | Low confidence – disputed or poorly understood |

Question per cell: "If [row] develops as defined, does that directly change [column]? Which way, how strongly, through which mechanism?" Rate **direct** influence only; indirect routes are read later. Write one line of reasoning for every non-zero cell.

In workshops, have participants rate individually first, then compare. Record disagreements instead of averaging them away; a disputed cell is information.

## 5. Reading the matrix

- **Influence** of a factor = sum of absolute ratings in its row. **Dependence** = sum of absolute ratings in its column.
- Plot or list factors on influence (vertical) against dependence (horizontal). Use medians or thirds as boundaries.

| Position | Name | Meaning | Typical use |
|---|---|---|---|
| High influence, low dependence | Driver | Shapes the system, hard to shape | Scenario axes if also uncertain; context to monitor |
| High influence, high dependence | Relay | Transmits change; lever but unstable | Act on or watch closely |
| Low influence, high dependence | Dependent | Outcome of the system | Indicators of where the system is heading |
| Low on both | Autonomous | Weakly connected | Often set aside; check it is not mis-specified |

Treat sums as a sorting device for ordinal judgements. Do not report averages to decimals or rank factors whose totals differ by one or two points as if the difference mattered.

## 6. Indirect influence

A factor can matter mostly through others. Two ways to show this:

- **Reasoned chains (default):** name the strongest two-step chains, e.g. "digitalisation of administration (+3) → working environment in care (–2) → sickness absence".
- **Matrix powers (with a code tool):** squaring or cubing the absolute-value matrix and re-summing rows and columns approximates indirect influence; this is the logic of MICMAC's indirect classification. Report changes in rank between direct and indirect readings, not the raw numbers, and say the computation was done on ordinal judgements.

## 7. Consistency of combinations

For scenario work, each scenario is a combination of factor states (for example "electricity price: low", "hydrogen expansion: rapid"). For each pair of states in a combination, ask whether one strongly restrains the other. A combination with strong internal restraints is implausible as stated; either revise it or explain what would make it hold. This is the core idea of cross-impact balances, applied qualitatively.

## 8. The probabilistic variant – only with supplied estimates

The original method asks for an initial probability of each event and conditional probabilities given that each other event occurs, then adjusts them through simulation. Pitfalls documented in the literature: the number of judgements grows quickly; conditional estimates easily become mutually inconsistent (violating basic probability rules); results depend entirely on the participants' estimates; and non-event variables (conditions, trends) fit poorly. Use this variant only when the user supplies estimates and asks for it, check that each conditional estimate is compatible with the initial probabilities, and label all outputs as derived from judgements.

## 9. Sources and what not to claim

- Do not quote Gordon, Helmer or Godet verbatim; their texts were not available for verbatim checking. Paraphrase with reference.
- Do not say MICMAC is required, free open-source software, or the method itself. It is one program within one school; its licence terms must be checked by the user.
- Do not present outputs as forecasts. Cross-impact analysis organises judgements about possible developments.
