# Decision tree analysis and value of information – method

## Contents

1. Origin and status
2. Building blocks
3. Fold-back
4. Risk attitude: when expected value is not enough
5. Sensitivity and break-even thresholds
6. Value of information (EVPI, EVSI)
7. Public-sector framing: is the extra investigation worth it?
8. Eliciting rough probabilities
9. Attributions

## 1. Origin and status

Decision analysis applies decision theory (expected utility, Bayesian probability) to real decisions. Ronald A. Howard is credited with coining the term in a 1966 conference paper ("Decision Analysis: Applied Decision Theory"); Howard Raiffa's *Decision Analysis: Introductory Lectures on Choices under Uncertainty* (1968) was the first comprehensive textbook. Howard's "Information Value Theory" (IEEE Transactions on Systems Science and Cybernetics, 1966) set out how to value information before obtaining it. Clemen and Reilly's *Making Hard Decisions* is a widely used modern text; it stresses that the purpose of decision analysis is insight, not a mechanical answer.

Evidence class: **formal method**. The logic is correct given its assumptions; in practice the question is whether the structure, probabilities and values are adequate.

## 2. Building blocks

| Element | Symbol in text trees | Rule |
|---|---|---|
| Decision node | [D] | A choice the decision-maker controls. Branches are options. |
| Chance node | (C) | An uncertain event. Branches are mutually exclusive, collectively exhaustive outcomes; probabilities sum to 1. |
| Outcome | → value | The consequence at the end of a path, in one unit. |

Text-tree convention used in the skill:

```text
[D] Introduce tool
├─ Roll out everywhere
│   └─ (C) Uptake
│       ├─ high (p ≈ 0.5, assumption) → +8
│       └─ low  (p ≈ 0.5)              → −6
├─ Pilot in one unit first
│   └─ (C) Pilot shows uptake
│       ├─ yes (p ≈ 0.5) → [D] roll out → +6   (later, smaller gain)
│       └─ no  (p ≈ 0.5) → [D] stop     → −1   (pilot cost)
└─ Do nothing → 0
```

Values in the example are in an arbitrary unit (for example SEK million net over five years) and are illustrative.

## 3. Fold-back

Work from the outcomes towards the root:

- Chance node: EV = Σ pᵢ × vᵢ.
- Decision node: take the branch with the best EV (or best by the chosen criterion).

Example above: Roll out: 0.5 × 8 + 0.5 × (−6) = +1. Pilot: 0.5 × 6 + 0.5 × (−1) = +2.5. Do nothing: 0. The pilot is preferred, and it also avoids the worst outcome (−6). With judgment-based inputs, report "pilot ≈ +2 to +3, roll-out ≈ +1, but roll-out has a −6 downside" – not "2.50 vs 1.00".

## 4. Risk attitude: when expected value is not enough

Maximising expected **value** is equivalent to maximising expected **utility** only if the decision-maker is risk-neutral. That is a reasonable approximation when the stakes are small relative to the organisation's resources and similar decisions are repeated many times. It is not reasonable when:

- a bad outcome is large relative to the budget (a municipality that cannot absorb the loss);
- outcomes involve life, health, safety or rights;
- the outcome is irreversible (see `reversibility-analyst`);
- the decision is one-off and cannot be averaged out.

Practical handling without a formal utility function: report EV, the spread and the worst case for each option; ask whether the worst case is acceptable; consider whether a lower-EV option that caps the downside is preferable. Formal utility functions (Raiffa; Clemen & Reilly) are a deep-mode topic and need the decision-maker's own preferences – never assume them.

## 5. Sensitivity and break-even thresholds

One-way sensitivity: vary one input across its plausible range, holding others fixed, and see whether the preferred option changes.

Break-even: solve for the value at which two options have equal EV. In the example both options depend on the same uptake probability p (the pilot succeeds when uptake is high). Roll-out: 8p − 6(1 − p) = 14p − 6. Pilot: 6p − 1(1 − p) = 7p − 1. Roll-out beats the pilot when 14p − 6 > 7p − 1, that is when p > about 0.7. If the plausible range for p is 0.3–0.6, the pilot is robust; if it is 0.6–0.9, the uptake probability is the crux and the place where information has value. Note that the pilot is itself a way of buying information – which is why it does well here.

Report thresholds in words: "Rolling out directly only pays off if we believe the chance of high uptake is above roughly 70 per cent."

## 6. Value of information (EVPI, EVSI)

**Core idea.** Information is valuable only if it can change the decision. Its value is the expected improvement in the decision.

**EVPI** (expected value of perfect information) for an uncertainty:

EVPI = E[value of the best option chosen *after* learning the outcome] − value of the best option chosen *now*.

Example: if we knew uptake in advance, we would roll out when uptake is high (+8) and do nothing when it is low (0): 0.5 × 8 + 0.5 × 0 = 4. Best now = 2.5. EVPI ≈ 1.5. No investigation of uptake, however good, can be worth more than about 1.5 units.

**EVSI** (expected value of sample information) applies to real, imperfect information (a pilot, a survey, a feasibility study). It is always ≤ EVPI. A rough, honest approach without full Bayesian computation: ask how reliable the investigation is (how often would it point the wrong way?) and scale down accordingly, labelled as an estimate. A formal EVSI needs a probabilistic model (see Fenwick et al. 2020 and the companion ISPOR report on computation).

**Expected net benefit of an investigation** = EVSI − cost of the investigation − cost of delay.

**Quick qualitative test (quick-check mode):**

1. What would you choose today?
2. Name a plausible result of the investigation that would make you choose differently.
3. If you cannot name one → the investigation does not inform this decision.
4. If you can → how likely is it, and how much better would the decision then be? Compare with cost and delay.

## 7. Public-sector framing: is the extra investigation worth it?

- **Delay is a cost, often borne by others.** Waiting times, unmet needs, continued risks, staff time. Name who bears it.
- **Alternatives to investigating first:** decide on a first stage; decide with a follow-up and a review date; build in an exit or adjustment clause; run the pilot as part of the roll-out.
- **Information can have value beyond this decision:** learning for future decisions, accountability to elected bodies, transparency, equal treatment, legal certainty. Report these separately; VOI does not measure them.
- **Legal duties come first.** Requirements to investigate a matter to the extent its nature requires (in Sweden, the Administrative Procedure Act, förvaltningslagen 23 §), or mandatory impact assessments, are constraints, not options in the tree. Flag them and refer to the relevant legal function; do not give legal advice.
- **"Pending better evidence" as avoidance.** Repeated postponement with a low VOI may signal that the issue is a value conflict, not an information gap. Say so carefully and suggest making the value choice explicit.

## 8. Eliciting rough probabilities

- Start from a reference class ("of similar IT roll-outs we know of, how many reached high use?") before adjusting for specifics.
- Ask for a range (low – high) rather than a point.
- Watch for overconfidence (ranges too narrow) and anchoring on the first number mentioned – both documented in judgment research (Tversky & Kahneman 1974).
- If two people's probabilities differ, check whether the difference crosses the break-even threshold. If not, the disagreement does not matter for the decision.

## 9. Attributions

No direct quotations from Howard, Raiffa or Clemen are used in this skill. Paraphrase their ideas with references (see `references/sources.md`). Do not attribute aphorisms about decisions to them.
