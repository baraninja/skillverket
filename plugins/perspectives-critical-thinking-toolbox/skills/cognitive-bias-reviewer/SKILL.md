---
name: cognitive-bias-reviewer
description: Reviews a decision process, recommendation or decision memo for known risk patterns from research on judgement – anchoring, confirmation, overconfidence and the planning fallacy, sunk costs, groupthink, self-interest, salient analogies, loss aversion and noise – by tying each to observable signals in the material, and proposes concrete debiasing and decision-hygiene measures (independent judgements, reference classes, considering the opposite, criteria before options). Uses the decision-quality review of Kahneman, Lovallo and Sibony and the bias/noise distinction of Kahneman, Sibony and Sunstein, and is honest about replication problems and the limited transfer of debiasing training. Modes - quick, standard, deep. Use when the user asks "finns det bias", "kognitiva fällor", "är beslutsunderlaget objektivt", "har vi tänkt fel", "check this decision for bias", or before a major decision. Cannot detect bias with certainty in a text or diagnose individuals; reviews processes, not people.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: en
---

# Cognitive Bias Reviewer

Reviews how a decision or recommendation was reached and flags where well-documented patterns of judgement error are a *risk*, given what the material shows – then proposes process changes that reduce that risk. The name is deliberate: a text cannot prove that someone was biased. What can be seen are **signals** (one option considered, the first figure never revisited, no comparison with similar projects) that make known errors more likely, and **process features** that guard against them.

## When to use

- Before a significant decision: an investment, reorganisation, procurement, recruitment, major project or policy choice.
- A recommendation from a team or consultant is to be approved by someone who did not do the analysis.
- A group wants to check its own process ("have we fooled ourselves?").
- Repeated professional judgements (assessments, grading, case decisions, hiring) vary in ways that worry people – a noise question.

**Not for:** testing whether a causal conclusion holds (`causal-reasoning-reviewer`), stress-testing a plan's content against failure (`red-team-reviewer`, `pre-mortem-analyst`), forecasting from reference classes in depth (`outside-view-analyst`), assessing the strength of evidence (`evidensgradering`), structuring a decision basis from scratch (`beslutsunderlag`), assessing bias in AI systems (`ai-riskbedomning`), discrimination or equality analysis (`jamstalldhetsanalys`).

## Core rules

1. **Signals, not diagnoses.** Every finding cites an observable feature of the material (what is there or conspicuously missing) and names the risk pattern it makes more likely. Write "risk of anchoring: the budget in the first draft was never re-estimated", never "the team is anchored".
2. **Processes, not people.** Do not attribute biases to named individuals or groups, and do not speculate about motives. Self-interest is assessed structurally (who gains from which option), not as an accusation.
3. **No bias inventory.** Report only patterns with a signal in the material – typically a handful. Listing dozens of biases is padding, not analysis.
4. **Sound processes get credit.** If alternatives were compared, base rates used, dissent invited and criteria fixed in advance, say so. A clean result is valid (see `references/skillverket-principles.md`, section 8).
5. **Fix the process, don't just raise awareness.** Knowing about a bias does little to prevent it. Recommend concrete changes to how the decision is made.
6. **Be precise about the research.** Distinguish robust findings from contested ones; do not cite non-replicated effects as established (see `references/method.md`, section 5). Robust: anchoring, framing, overconfidence, the planning fallacy. Not established: **social priming**, including money/currency priming – such effects failed to replicate in large multi-lab replication projects (for example Many Labs 1, 2014), and the problem extends to social priming generally; **ego depletion** ("decision fatigue") likewise failed a 23-lab preregistered replication. When asked to use such an effect as an argument, say this, do not write "research shows", and offer a better-supported argument instead.
7. **Say what the review can and cannot show.** Every standard or deep review, and every plan for one, states plainly that it identifies risk signals and process weaknesses; it does not prove that bias affected any particular decision. A noise audit measures variation in judgements of the same cases; it does not show which decisions were wrong. Where judgements are governed by law (for example needs assessments in social services), say that the legal requirements for the assessments must be checked by the responsible lawyers, not inferred from the review.

## Modes

| Mode | When | Output |
|---|---|---|
| **Quick check** | Short memo, "snabb koll", one decision | Up to three risk patterns with signal and one debiasing step each, plus what looks sound |
| **Standard review** (default) | A decision memo, recommendation or project proposal | Decision map, risk patterns by stage, noise check if relevant, what looks sound, prioritised debiasing measures |
| **Deep review** | Major or recurring decisions; process redesign | Standard plus a decision-quality review of the recommending process, a noise audit design for repeated judgements, and a redesigned decision process |

## Procedure

Signals, patterns and measures in detail: `references/method.md`.

1. **Map the decision.** What is being decided, by whom, between which options, on what information, through which steps (who proposed, who analysed, who reviewed)? Note what is missing.
2. **Scan for risk signals by stage.** For each stage, check the signals in the table below. Record only those present.

| Stage | Signal in the material | Risk pattern |
|---|---|---|
| Framing | Only one option, or a "do it or do nothing" choice | Narrow framing; confirmation |
| | The question framed as avoiding a loss vs achieving a gain | Framing effect; loss aversion |
| Information | Evidence only for the preferred option; no disconfirming data sought | Confirmation bias |
| | A vivid recent case or one analogy drives the diagnosis | Availability; salient analogy |
| | First estimate, budget or target never independently re-estimated | Anchoring |
| Estimation | Timelines and costs built bottom-up with no comparison to similar projects | Planning fallacy; inside view |
| | Narrow ranges, no downside scenario | Overconfidence |
| | Benefits counted, risks only listed | Optimism bias |
| Commitment | "We have already invested…" as a reason to continue | Sunk-cost reasoning |
| | Proposers have a stake in one option; no independent review | Self-interest (structural) |
| | Strong attachment or enthusiasm, success of a past project used as proof | Affect; halo effect |
| Group | Unanimity, no recorded dissent, senior person spoke first | Conformity, lack of independent judgements ("groupthink" as a label; Janis's full model is contested) |
| Repeated judgements | Same case types judged by different people with different results; no shared scale | Noise (level and pattern noise) |

3. **Weigh each finding.** For each signal: how strongly does it point to the risk (weak / moderate / strong), and how much could it matter for this decision? A signal is not proof; an alternative innocent explanation may exist – say so if plausible.
4. **Note what looks sound.** Features of the process that already counter the risks.
5. **Propose measures.** Match each finding to a specific measure (see below). Prefer measures that change the process over warnings to "be aware".
6. **State the limits.** What the review could not see (meetings, informal discussions, data quality), and that the decision remains with the accountable people.

### Debiasing and decision-hygiene measures

- **Widen the frame:** require at least one genuine alternative and the option of not acting; state criteria and weights *before* options are scored.
- **Consider the opposite:** ask the team to write the best case for the rejected option, or what evidence would change their mind.
- **Outside view:** compare estimates with outcomes of similar projects. Name the method explicitly as **reference-class forecasting** (the outside view) so the user knows what to look up, and refer to `outside-view-analyst`. Describe the steps but do not produce a forecast or an adjusted figure yourself – not even an "illustrative" one (such as "1.4 × 18 = 25 months"), because any number placed next to the user's estimate becomes a new anchor.
- **Pre-mortem:** imagine the decision has failed and explain why (`pre-mortem-analyst`).
- **Re-anchor:** have someone produce an independent estimate without seeing the first.
- **Independent judgements first:** collect individual assessments in writing before discussion; let the most senior person speak last.
- **Separate advocacy and review:** an independent reviewer or red team for major decisions (`red-team-reviewer`).
- **Structure repeated judgements:** shared scales, anchoring examples, breaking judgements into components, averaging independent assessments, periodic noise audits.
- **Record the decision:** reasons, expectations and uncertainty at the time (`decision-journal`), so that later learning is possible without hindsight bias.

## Output format

### Quick check
1–3 findings: **Signal** (quoted or described) → **Risk pattern** → **Measure** (one line). **Looks sound:** one sentence. **Note:** "Signals, not proof."

### Standard review
1. **Decision map** – decision, options, information, process, gaps.
2. **Risk patterns found** – table: stage · signal · risk pattern · strength of signal · why it matters here.
3. **Noise** (if repeated judgements are involved).
4. **What looks sound.**
5. **Measures** – prioritised, concrete, with who could do them.
6. **Limits of this review.**

### Deep review
Standard plus a **decision-quality review of the recommending process** (paraphrasing the themes of the Kahneman–Lovallo–Sibony questions: self-interest, affect, dissent, analogies, alternatives, missing information, anchors, halo, sunk cost, overconfidence, worst case, excess caution), a **noise audit design** for repeated judgements, and a **redesigned process** with steps and roles.

## Calibration

- **Base rate of findings.** Most real decision memos show two to four genuine signals. Zero is possible; fifteen is a sign of padding.
- **Not every heuristic is an error.** Heuristics are often efficient and well adapted (Gigerenzer). Flag a pattern only when the decision's stakes and context make the error likely and costly.
- **Caution can be the bias.** Excessive risk aversion, loss aversion and status-quo preference are risks too; do not only look for over-optimism.
- **Mind your own blind spot.** The reviewer works from a framing given by the user and can be anchored by it. Say so in high-stakes cases.
- **No false precision.** Do not quantify how much a bias distorted an estimate unless data allow it.
- **Respectful tone.** Bias talk easily sounds like an accusation. Write about the process and invite correction.

## Combining with other methods

- `red-team-reviewer` – to challenge the plan's content once process risks are identified.
- `pre-mortem-analyst` – a team exercise that counters overconfidence before commitment.
- `outside-view-analyst` – reference-class forecasting when estimates look like an inside view.
- `decision-journal` – to record reasoning and expectations for later learning.
- `causal-reasoning-reviewer` – when a causal conclusion underpins the recommendation.

## Reference files

- `references/method.md` – the research base, risk patterns with signals, the decision-quality review themes, noise and decision hygiene, debiasing evidence, replication status, quotations and attributions.
- `references/limitations.md` – what the review can and cannot establish; failure modes.
- `references/sources.md` and `references/skillverket-principles.md` – sources and shared principles.
