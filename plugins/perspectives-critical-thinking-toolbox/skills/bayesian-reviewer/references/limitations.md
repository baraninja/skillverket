# Limitations of Bayesian updating

## What the method can do

- Show how much a piece of evidence should change an assessment, given stated inputs.
- Make base rates and false positives visible, in numbers non-specialists can follow.
- Identify which unknown input matters most for the conclusion.

## What it cannot do

- **Produce good inputs.** The result is only as good as the base rate and likelihoods. With guessed inputs, it gives a structured guess – labelled as such.
- **Settle the reference class.** Which comparison group the base rate comes from is a judgement; different reasonable choices give different answers.
- **Decide about individuals.** A probability for a group does not establish what is true of one person. In the public sector, decisions about individuals require individual assessment and legal grounds.
- **Establish causes.** P(H | E) is about association with evidence, not about what caused what.
- **Replace statistical analysis.** For data sets and models, use `statistisk-analys`.

## Evidence base

Formal method (probability theory). Empirical research shows base-rate neglect in many tasks (its extent is debated) and that natural frequencies improve Bayesian reasoning, though most people still struggle.

## Known failure modes and how the skill guards against them

| Failure mode | Guard |
|---|---|
| False precision from guessed inputs | Core rule 3: ranges and orders of magnitude; round to input quality |
| Hidden assumptions | Core rule 4: "assumption:" labels; sources for base rates |
| Inverse confusion (accuracy = chance a flag is right) | Natural-frequency tree always shown |
| Double counting dependent evidence | Procedure step 6: dependence check |
| Treating a flag as a verdict on a person | Core rule 6; absolute false-positive counts and consequences stated |
| Overcorrecting authors who handled base rates correctly | Core rule 7; calibration |
| Lecturing on Bayes for a simple question | Quick mode: three-line tree |
