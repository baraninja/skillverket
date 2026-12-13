# Bayesian updating – theorem, natural frequencies and pitfalls

## Contents

1. What the method is
2. Bayes' theorem in three forms
3. Natural frequencies
4. Likelihood ratio and diagnosticity
5. Base-rate neglect – and its critics
6. Several pieces of evidence: independence
7. Order-of-magnitude reasoning when data are missing
8. Signals in reports
9. Attributions
10. Sources

## 1. What the method is

A way of revising a probability judgement in the light of evidence. Classified as a **formal method**: Bayes' theorem follows from the axioms of probability and is exact given its inputs. Everything that can go wrong lies in the inputs – the base rate, the likelihoods and their independence – and in how the result is communicated.

## 2. Bayes' theorem in three forms

**Probability form:** P(H | E) = P(E | H) · P(H) / P(E), where P(E) = P(E | H) · P(H) + P(E | not-H) · P(not-H).

**Odds form (easiest to reason with):** posterior odds = prior odds × likelihood ratio, where the likelihood ratio LR = P(E | H) / P(E | not-H).

**Frequency form (easiest to communicate):** see section 3.

History: Thomas Bayes's essay was published posthumously by Richard Price (*Philosophical Transactions* 53, 1763, pp. 370–418). The general modern form is due mainly to Laplace.

## 3. Natural frequencies

Gerd Gigerenzer and Ulrich Hoffrage (*Psychological Review* 102(4), 1995) showed that Bayesian inference is computationally simpler – and more often done correctly – when the information is given as natural frequencies (counts from one population) rather than as conditional probabilities. A meta-analysis (McDowell & Jacobs, *Psychological Bulletin* 143(12), 2017) confirmed the advantage but also that most people still fail with natural frequencies; in the pooled studies about a quarter of participants (roughly 24 %) answered correctly with natural frequencies, against roughly 4 % with probabilities. So: natural frequencies help, but present the tree explicitly rather than expecting readers to compute it.

**Template (fictional numbers):**

```
1,000 cases
├── 20 have H (base rate 2 %)
│   ├── 18 flagged (hit rate 90 %)
│   └──  2 missed
└── 980 do not have H
    ├──  98 flagged (false-positive rate 10 %)
    └── 882 not flagged
Flagged: 18 + 98 = 116, of which 18 have H → about 1 in 6
```

Choose the group size so that the smallest branch is at least about 1 (use 10,000 for very rare conditions).

## 4. Likelihood ratio and diagnosticity

- LR = how many times more probable the evidence is if H is true than if it is false.
- LR ≈ 1: evidence does not discriminate – it barely moves the assessment, however "typical" it seems.
- Size of updates: an LR of 2, 10 or 100 multiplies the prior odds by that factor. Published verbal scales (for example Kass & Raftery 1995) differ, so describe the update in numbers and its practical consequence rather than with an adjective.
- The question to ask of every piece of evidence: **"How often would we see this if H were false?"** This is the same idea as *diagnosticity* in `competing-hypotheses-analyst`.

## 5. Base-rate neglect – and its critics

- Daniel Kahneman and Amos Tversky (*Psychological Review* 80(4), 1973) gave participants personality sketches said to be drawn from a group of engineers and lawyers, with base rates of 70/30 or 30/70. Judgements followed how representative the sketch was and largely ignored the base rate.
- Jonathan Koehler (*Behavioral and Brain Sciences* 19(1), 1996) argued the fallacy has been overstated: people often use base rates, depending on how the task is structured, and real-world base rates are frequently ambiguous or unstable. Choosing the reference class is itself a judgement.
- Practical lesson: always make the base rate explicit and discuss whether it fits; do not assume the author neglected it.

## 6. Several pieces of evidence: independence

Updating step by step multiplies likelihood ratios only if the pieces of evidence are **conditionally independent**. Signals of dependence: same source reported through several channels; several indicators that measure the same underlying thing; a second test triggered by and sharing errors with the first. Treat dependent evidence as one item, or give the combination a smaller combined LR – and say so.

## 7. Order-of-magnitude reasoning when data are missing

When no reliable data exist:

1. **Bracket the base rate** by orders of magnitude: is it nearer 1 in 10, 1 in 100 or 1 in 1,000? Use whatever anchors exist (similar cases, national figures, expert ranges) and label them.
2. **Decompose** (Fermi-style): break the quantity into parts that are easier to estimate, and multiply. Skilled forecasters start from an outside-view base rate and then adjust for the specifics, updating in small steps (Tetlock & Gardner, *Superforecasting*, 2015).
3. **Run the update at both ends** of the bracket. If the conclusion is the same at both ends, it is robust; if it flips, the base rate is the key unknown – and the most valuable thing to find out.
4. **Report as a range** with the bracket stated. Never convert a bracket into a single precise figure.

## 8. Signals in reports

- **Inverse confusion:** "The test is 95 % accurate, so a positive result means 95 % chance" – confuses P(E | H) with P(H | E).
- **Missing base rate:** an indicator's hit rate reported without the prevalence.
- **Relative risk only:** "doubles the risk" without the absolute baseline.
- **Typicality as proof:** "the profile matches" – without asking how many innocent cases match too.
- **Double counting:** several reports from one source treated as corroboration.
- **False precision:** posterior probabilities with decimals from guessed inputs.
- **Prosecutor's-fallacy pattern:** "the chance of this evidence if innocent is tiny, so the chance of innocence is tiny" – ignores the base rate and the alternatives.

## 9. Attributions

- Do not attribute "Extraordinary claims require extraordinary evidence" to Bayes or Laplace as a quotation; it is associated with Carl Sagan and earlier writers. The idea can be explained in Bayesian terms (a low prior needs a high likelihood ratio).
- Do not quote Bayes's essay from memory; paraphrase.

## 10. Sources

Bayes 1763; Kahneman & Tversky 1973; Koehler 1996; Gigerenzer & Hoffrage 1995; McDowell & Jacobs 2017; Tetlock & Gardner 2015. See `references/sources.md`.
