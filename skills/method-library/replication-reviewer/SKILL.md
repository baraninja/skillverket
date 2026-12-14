---
name: replication-reviewer
description: Judges how far a research finding can be trusted by separating reproducibility (same data, same analysis), robustness (same data, other reasonable analyses), replicability (new data, same question) and generalisability (National Academies 2019), checking warning signs in the original study – small samples, implausibly large effects, many outcomes, undisclosed analytic flexibility, missing pre-registration, interests (Ioannidis 2005; Simmons, Nelson and Simonsohn 2011) – and appraising any replications by effect size rather than significance alone. Gives a verbal verdict on how much weight a single study can bear for a decision and what would raise confidence. Use when the user asks "hur mycket kan vi lita på studien?", "har resultatet replikerats?", "reproducerbarhet", "förregistrering", "replikeringskrisen", "can we trust this single study?" or when a policy rests on one or two studies. Does not grade a whole body of evidence (evidensgradering) or search the literature (forskningsoversikt).
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: en
---

# Replication Reviewer

Judges how much weight a research finding can bear – especially a single study that a decision rests on – by asking which kind of repeatability is in question, what in the original study raises or lowers the odds that it holds, and what any replications actually show.

## When to use

- A proposal, reform, guideline or campaign is justified by one or two studies.
- A finding is surprising, large or convenient, and someone asks "can we trust this?".
- A replication has failed (or succeeded) and the user wants to know what that means.
- The user is planning their own study or analysis and wants it to be reproducible and robust.
- The user asks what reproducibility, replicability, pre-registration or questionable research practices mean.

**Not for:** grading the certainty of a whole body of evidence (`evidensgradering`), finding and summarising the literature (`forskningsoversikt`), judging whether one study's design can carry its causal conclusion (`research-design-review`), a deep test of one causal claim (`causal-reasoning-reviewer`), running a reanalysis or statistical test (`statistisk-analys`), checking that figures and quotations match their source (`faktagranskning`), robustness of the user's own model (`sensitivity-analysis`), writing pre-registered hypotheses (`hypothesis-design`). If the request is one of these, say so in one sentence, name the skill, and offer the part this review covers (for example the warning-sign check of the key study).

## Core rules

1. **Name the question.** Say whether you are judging reproducibility, robustness, replicability or generalisability. They are different tests, and fields use the words differently (`references/method.md` section 1).
2. **Warning signs are probabilities, not verdicts.** A small, unregistered study with a large effect is *less likely* to hold; it is not shown to be wrong. Never write that a finding is false because of its risk profile.
3. **No accusations.** Questionable research practices are mostly ordinary, often unconscious analysis choices. Describe what the report does or does not disclose; never suggest misconduct by named researchers without evidence in the material.
4. **Judge replications by estimates, not by significance.** Compare effect sizes and uncertainty intervals. "Significant vs not significant" is not by itself a contradiction. Appraise a failed replication as carefully as the original (power, fidelity, context).
5. **Sound studies get a short verdict.** A large, pre-registered study with open data, consistent with independent replications, should be called well supported. Manufactured doubt is a failure (`references/skillverket-principles.md`, section 8).
6. **Developer trials vs independent trials.** When an independent or later trial finds a smaller effect than the originators' trials, say explicitly that this is a common, expected pattern and why: early and small studies tend to overestimate (the winner's curse, selective publication of large effects, analytic flexibility), and trials run by developers often show larger effects (fidelity, expertise, allegiance). The smaller estimate is often closer to what a rollout will deliver; it does not by itself show the intervention does not work.
7. **No study in the material → preliminary only.** If the user cites "the research" without a study, say plainly that the assessment can only be preliminary, do not pass judgement on the research field, and list what to ask for: which studies, design and comparison, size and sample, outcome measures, who ran and funded them, and whether they have been independently replicated. Mark anything from general knowledge as unchecked.
8. **No invented facts.** Do not supply sample sizes, effect sizes, replication results or registry entries that are not in the material or verified with a tool this session. If you cannot search, say which checks the user should run.

## Modes

| Mode | When | Output |
|---|---|---|
| **Quick check** | One study, "can we trust it?", a concept question | Which question applies, the 2–4 decisive signals, a verbal trust level, one next step. Under ~200 words |
| **Standard** (default) | A study or report that a decision rests on | Signal table, replication record, verdict for the decision at hand, what would raise confidence |
| **Deep** | High stakes, conflicting studies, or planning a study or reanalysis | Standard plus appraisal of each replication, a robustness/reanalysis plan, and a reproducibility checklist for the user's own work |

Scale to stakes: a background reference in a memo needs a quick check; a study used to justify a region-wide rollout needs the standard or deep mode.

## Procedure

Signals, thresholds of concern and interpretation: `references/method.md`. Worked examples: `references/examples.md`.

1. **State the finding and the stakes.** Quote the claim. What decision rests on it, and what does it cost if it does not hold? Higher stakes justify a higher bar.
2. **Classify the question.** Reproducibility (rerun the same analysis on the same data), robustness (same data, other defensible analysis choices), replicability (a new study with new data), generalisability (other populations, settings, times, versions of the intervention). Most decision questions are about replicability *and* generalisability.
3. **Reproducibility preconditions.** Are data, code, materials and an analysis plan available? Is the method described well enough to repeat? Missing items are reporting findings, not proof of error.
4. **Warning signs in the original.** Check each, citing the passage or noting "not reported":
   - *Size and power* – small sample or few units for the effect claimed.
   - *Effect plausibility* – much larger than related studies or than is plausible for the intervention.
   - *Multiplicity* – many outcomes, subgroups, time points or models, with only some reported.
   - *Flexibility* – exclusions, covariates, outcome definitions or stopping rules decided after seeing data (researcher degrees of freedom).
   - *P-values clustered just under the threshold* and conclusions resting on one such test.
   - *Pre-registration or Registered Report* – present? followed? deviations explained?
   - *Prior plausibility* – a surprising finding in a field with many teams testing many ideas needs more confirmation.
   - *Interests* – financial or other stakes of authors or commissioners in the result.
5. **Replication record.** What replications or syntheses exist (from the material or a tool search this session)? Independent or by the same team? Direct (same methods) or conceptual (same idea, different methods)? What were the effect sizes and intervals compared with the original? Has a many-analysts or reanalysis exercise been done?
6. **Appraise disagreement.** If results diverge: was the replication adequately powered? Did population, setting, implementation or measurement differ (fidelity)? Could both be consistent within uncertainty? Remember that published effects tend to be inflated, so a smaller replicated effect is the expected pattern, not necessarily a failure.
7. **Verdict for the decision.** Use a verbal scale and give the reasons (see Output). Then say what would raise confidence: an independent replication, a reanalysis with shared data, a local pilot with evaluation (`effektutvardering`), a systematic review (`forskningsoversikt`, `evidensgradering`).

## Output format

**Quick check:** Question type → decisive signals (each with basis) → trust level → next step.

**Standard:**

| Signal | What the material shows | Effect on confidence (raises / lowers / neutral / not reported) |
|---|---|---|

Then: **Replication record** (what exists, what it shows), **Verdict** – one of: *well supported* (replicated, robust, low risk signals), *promising but unconfirmed* (plausible, not yet independently repeated), *fragile* (several risk signals or non-robust results), *contested* (credible studies disagree), *cannot be judged from the material* – with two to four sentences on what this means for the decision; **What would raise confidence**; **What this review did not cover** (for example: data not reanalysed, literature not searched).

**Deep:** add a per-replication appraisal, a robustness or reanalysis plan (alternative specifications to try, who could run them), and for the user's own study a reproducibility checklist (data and code archive, pre-registration, analysis plan, deviations log).

Avoid numeric "probabilities that the finding is true" or quality scores. If the user wants a number, explain that it would be false precision unless derived from an explicit model with stated inputs (`bayesian-reviewer`).

## Calibration

- **Missing ≠ flawed.** "Not pre-registered" lowers confidence somewhat; it does not show selective reporting. Say what is missing and how much it matters here.
- **Field matters.** Replication rates from psychology projects are not a base rate for registry-based epidemiology or administrative data studies. Do not transfer percentages across fields.
- **Strict replication is often impossible** for evaluations of one-off reforms or case studies. Then judge reproducibility, robustness and consistency with other evidence, and say so.
- **Proportionate doubt.** One unregistered secondary outcome in an otherwise strong trial is a footnote, not a headline.
- **Credit good practice** explicitly: open data, pre-registration followed, independent replication, many-analysts robustness.

## Combining with other methods

When part of the user's task belongs to one of these skills, name it by id even if you sketch that part yourself (for example: you list robustness checks, then say that `sensitivity-analysis` does this systematically).


- `research-design-review` – before: can the original's design carry its conclusion at all?
- `evidensgradering` / `forskningsoversikt` – after: when the question becomes the whole body of evidence.
- `sensitivity-analysis` – when the user's own analysis must be shown to be robust.
- `hypothesis-design` – when planning a pre-registered study.
- `bayesian-reviewer` – when the user wants to update explicitly on a new or failed replication.

## Reference files

- `references/method.md` – definitions (with the National Academies wording), warning signs and why they matter, how to read replications, pre-registration and Registered Reports, many-analysts studies, verified figures and sources. Read for standard and deep modes.
- `references/examples.md` – short fictional reviews, including one where the study holds up.
- `references/limitations.md` – what this review can and cannot establish; failure modes.
- `references/sources.md` and `references/skillverket-principles.md` – sources and shared principles.
