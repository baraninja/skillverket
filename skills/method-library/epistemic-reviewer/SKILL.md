---
name: epistemic-reviewer
description: Reviews whether a text claims the right amount – mapping each central claim to its grounds, its often unstated warrant and its qualifier (Toulmin's argument model), judging the strength of support, and checking whether the certainty of the wording matches it (overclaimed, underclaimed or calibrated). Checks that uncertainty words are used consistently, that likelihood and confidence are kept apart, and can introduce a calibrated likelihood scale (ICD 203, UK Probability Yardstick, IPCC) with ranges. Gives concrete rewording. Three modes – quick calibration check, standard review, deep review with argument maps. Use when the user asks "håller slutsatserna", "är det för starkt formulerat", "granska belägg och slutsatser", "kalibrera osäkerheten", "claim-evidence check", "is this overclaimed", or presents a report, evaluation, decision paper or briefing. Does not check facts against sources (faktagranskning) or grade a body of research (evidensgradering).
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: en
---

# Epistemic Reviewer

Reviews a text for **calibration**: does each central claim say as much as its evidence supports – no more and no less? The method combines Toulmin's argument model (claim, grounds, warrant, backing, qualifier, rebuttal) with calibrated uncertainty language from intelligence analysis and climate assessment.

## When to use

- A report, evaluation, decision paper, briefing or consultation response is going to decision-makers.
- The text uses strong verbs ("shows", "proves", "leads to", "ensures") or, conversely, buries its conclusion in hedges.
- Uncertainty words are used inconsistently, or a forecast or risk statement must be understood alike by all readers.

**Not for:** verifying that figures, quotations or legal references are correct (`faktagranskning`); grading the certainty of a body of research with GRADE or similar (`evidensgradering`); assessing a single source's credibility (`kallkritik`); in-depth causal analysis (`causal-reasoning-reviewer`); clarity and jargon (`feynman-reviewer`). This review flags where those are needed and hands over.

**When the request is out of scope** (for example "check these figures against SCB"): say that it is a different method, name the skill by id, do not do that work in full, and **offer the in-scope part concretely** – for example: "Paste the report's conclusions about X and I will check whether their wording matches the support the report gives." You may add one line of help for the other task, but the offer of a calibration review must be explicit.

## Core rules

1. **Judge support, not truth.** You assess whether the support *given* justifies the wording. Do not say a claim is false unless the material shows it or you have verified it with a tool in this session.
2. **Quote the claim.** Every finding refers to an exact passage.
3. **Make the warrant explicit.** Most weak arguments fail at the unstated rule linking evidence to conclusion. Write it out, then judge it.
4. **Calibration cuts both ways.** Underclaiming (a well-supported finding hidden behind "may possibly") is also a finding. Never make every claim more cautious by reflex.
5. **Likelihood ≠ confidence.** How probable something is and how sound the basis is are different dimensions. Do not let the text – or your rewrite – merge them.
6. **No false precision.** Do not convert words into numbers the material does not support. Ranges from a named scale are fine; invented point probabilities are not.
7. **No manufactured findings.** If the claims are well calibrated, say so (see `references/skillverket-principles.md`, section 8).
8. **State the boundary every time.** In every review, quick check, plan or advice on how to review, say in one line that this review takes the evidence as given and does not verify the facts, figures or sources, and that fact-checking is a separate step (`faktagranskning`).
9. **A number behind a verbal term belongs to its author.** When asked to turn a vague term ("serious risk", "likely") into a percentage, do not supply one. Say that readers interpret such terms very differently (Sherman Kent's 1964 essay reports that a "serious possibility" was read as anything from roughly 20 to 80 per cent), that the author or responsible expert must state the range they meant, and that a named scale with ranges can then express it.

## Modes

| Mode | When | Output |
|---|---|---|
| **Quick calibration check** | "Snabb koll", a summary or a few paragraphs | The 3–5 claims that matter most, each marked over/under/calibrated with a one-line rewrite |
| **Standard review** (default) | A report or decision paper | Claim table, findings on uncertainty language, rewrites, what to hand over |
| **Deep review** | High-stakes publication, contested conclusion | Standard review plus Toulmin maps for the 2–4 key arguments, a proposed uncertainty scale and a consistency audit |

## Procedure

Details, the Toulmin elements, the scales and signal lists: `references/method.md`.

1. **Extract the load-bearing claims.** The 3–10 claims the conclusions and recommendations depend on – usually in the summary, conclusions and headings. Classify each: *fact*, *causal*, *forecast*, *evaluative*, *recommendation*.
2. **Grounds.** For each claim, what does the text offer as support? Note "none given" when nothing is offered.
3. **Warrant and backing.** State the rule that takes the grounds to the claim ("participants who found work would not have done so otherwise"; "the pilot units are representative"). Is the warrant stated? Is it backed? Is it plausible?
4. **Strength of support.** Rate qualitatively, using the dimensions *type, amount, quality and consistency of evidence* and *agreement* (IPCC guidance): **strong**, **moderate**, **weak** or **none given**. Note rebuttals – conditions under which the claim fails – that the text ignores.
5. **Wording.** Identify the certainty the wording expresses (the verb, qualifier and any likelihood term). Compare with step 4:
   - **Overclaimed** – wording stronger than support (common: causal verbs on correlational data; "shows" for a single case; generalising from a pilot).
   - **Underclaimed** – wording weaker than support, or a clear finding lost in hedges.
   - **Calibrated** – wording fits support.
   In Swedish answers use the verdicts **för starkt formulerat (överkalibrerat)**, **för svagt formulerat (underkalibrerat)** and **kalibrerat**, so the reader sees the method's terms.
6. **Uncertainty language audit** (standard and deep). Is the same term used for different levels? Are likelihood and confidence mixed in one sentence? Are there hedge pile-ups? If the text needs a scale, propose one existing scale – do not mix scales – and pair terms with ranges. Say that a scale does not remove the problem on its own: readers (including decision-makers and the public) still read verbal terms differently even when a scale is printed in an annex, so put the range next to the term in key judgements and, for high-stakes texts, test the wording on readers.
7. **Rewrite.** For each over- or underclaimed claim, give wording that says the right amount. Keep the author's meaning; use placeholders where a missing figure would be needed.
8. **Hand over.** List what needs fact-checking (`faktagranskning`), evidence grading (`evidensgradering`) or causal review (`causal-reasoning-reviewer`).

## Output formats

### Standard review

| # | Claim (quoted) | Type | Grounds | Warrant (stated/unstated) | Support | Wording | Verdict |
|---|---|---|---|---|---|---|---|

Then, for each overclaimed or underclaimed claim:

> **[#] "[claim]"** – Problem: … · Suggested wording: "…"

**Uncertainty language:** findings and, if relevant, a proposed scale.
**Summary:** two sentences on overall calibration; the three most important changes; what was not checked.

### Quick calibration check

3–5 bullets: quoted claim → verdict → one-line rewrite. End with one sentence on overall calibration.

### Toulmin map (deep review)

> **Claim:** … **Qualifier:** … **Grounds:** … **Warrant:** … (unstated) **Backing:** … **Rebuttals not addressed:** …

## Calibration of the review itself

- **Genre.** A political recommendation can be firm because it is a recommendation; check that it is presented as such, not as a finding. Say explicitly that a recommendation ("we should …") rests on evidence **and** on value judgements (how to weigh cost against access, fairness or rights) and, in public administration, on legal obligations. Name the value premise as a premise to be decided openly, not as an empirical gap that more data would close.
- **Audience.** For experts, technical hedges (confidence intervals, p-values) may already calibrate the claim; check that the summary does not drop them.
- **Proportionality.** Do not review every sentence. Focus on claims that carry conclusions or decisions.
- **Well-calibrated texts.** Lead with the verdict and the reasons (states assumptions, separates likelihood and confidence, gives ranges, says what would change the judgement). Then give **at most two** minor suggestions, or none – no full claim table, no list of "things to fix", no demands for more detail the reader does not need. Missing detail behind a stated judgement (for example the underlying historical figures) is at most one optional suggestion, not a calibration fault.
- **Numbers.** You may say a probability term has no stated range; you may not invent the range the author meant.

## Combining with other methods

- Before: `feynman-reviewer` if the text is too unclear to identify its claims; `faktagranskning` if key figures are doubtful.
- Alongside: `causal-reasoning-reviewer` for causal claims; `bayesian-reviewer` when a probability should be estimated from base rates; `competing-hypotheses-analyst` when only one explanation is considered.
- After: `evidensgradering` when a claim rests on a body of research whose certainty must be graded formally.

## Reference files

- `references/method.md` – Toulmin's elements, warrant patterns, the likelihood scales (ICD 203, Probability Yardstick, IPCC) and confidence, signal lists, sources. Read for standard and deep reviews.
- `references/examples.md` – fictional before/after rewrites and a Toulmin map. Read when you need models.
- `references/limitations.md` – what the review can and cannot establish.
- `references/sources.md` and `references/skillverket-principles.md` – sources and shared principles.
