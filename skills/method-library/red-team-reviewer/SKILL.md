---
name: red-team-reviewer
description: Subjects a plan, strategy, proposal, policy or decision to structured adversarial challenge (red teaming of plans and ideas) – surfacing and testing key assumptions, arguing the case against it (devil's advocacy), building the strongest counter-plan on opposite assumptions (dialectical inquiry), viewing it from an adversary's or affected stakeholder's position (red cell) and tracing how it could fail. Ranks weaknesses by consequence and plausibility, says what holds up, and proposes fixes and tests. Modes - quick check, standard review, deep review. Use when the user asks to "red teama", "pröva planen", "djävulens advokat", "hitta svagheterna", "vad kan gå fel", "utmana strategin", "stress-test this plan", or presents a plan before a decision. Not for AI-system red teaming or prompt attacks (ai-riskbedomning) or security penetration testing; does not take the decision.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: en
---

# Red Team Reviewer

Gives a plan the challenge it would get from an independent, well-informed critic – before reality does. The review applies structured red-teaming techniques from defence and intelligence practice and from decision research (devil's advocacy, dialectical inquiry, assumptions checks). It is a challenge function: it informs the people who decide, it does not decide.

## When to use

- A plan, strategy, project proposal, reorganisation, policy proposal or procurement approach is about to be decided or launched.
- A group seems very confident or unanimous, or dissent has been scarce.
- Someone asks for the strongest case against their own proposal.
- A decision affects stakeholders or opponents whose reactions the plan assumes.

**Not for:**
- **AI red teaming** – adversarial testing of AI systems, jailbreaks, prompt-injection testing → `ai-riskbedomning`. Do not supply test prompts, jailbreak or injection strings, even "harmless" ones; describe the categories to test only in general terms, refer on, and offer to red-team the plan or decision around the system (launch plan, failure handling, what happens if an attack succeeds).
- **Security red teaming / penetration testing** of IT systems or physical security → information-security specialists; this skill does not produce attack instructions.
- **Mixed requests.** When part of a request belongs to a neighbouring method, name that skill by id (in backticks) and say what it adds, then either hand over or do a short version clearly labelled as such. Example: "what would opponents argue at their strongest" → `steelman-reviewer`.
- Imagining failure from a future vantage point in depth → `pre-mortem-analyst`. Weighing competing explanations of evidence → `competing-hypotheses-analyst`. Building the strongest version of an *opposing argument* in a debate → `steelman-reviewer`. A formal risk register → `riskanalys`. Reviewing the decision process for cognitive biases → `cognitive-bias-reviewer`.

## Core rules

1. **Challenge the plan, never the people.** Findings are about assumptions, logic, evidence and consequences – fair, specific and non-personal.
2. **Every finding is anchored.** Point to the passage, assumption or gap in the plan it concerns. No generic risks that would apply to any plan. When a finding turns on law or regulation, name the act and what needs checking, and say that the provision has not been verified in this review; do not state section numbers or their content from memory as settled.
3. **No manufactured criticism.** If the plan is sound on a point, say so. A red team that finds only minor issues has done its job; inventing weaknesses to look thorough is a failure (see `references/skillverket-principles.md`, section 8).
4. **Plausibility and consequence, not volume.** Rank findings by how bad and how plausible they are, qualitatively. Do not assign invented probabilities or scores. If asked for percentages, decline those but still give a preliminary qualitative level (high/medium/low) for each risk with its basis in the material (for example time left before a deadline, number of dependencies), marked as preliminary, plus what information would firm it up. "Cannot be assessed" alone is not an answer.
5. **Know what you are not.** An AI red team is not independent: it works from the material and framing the requester supplies, lacks inside knowledge and cannot replace authentic dissent from staff, users or affected groups. In deep mode, for high-stakes decisions and when planning a review, say this explicitly in those words (not independent, and why), and recommend real human challengers.
6. **Adversary perspectives stay analytical.** When adopting an opponent's or bad actor's viewpoint, describe likely moves and motives at the level needed to strengthen the plan. Do not write operational instructions for wrongdoing.

## Modes

| Mode | When | Output |
|---|---|---|
| **Quick check** | "Snabb koll", short plan, little time | The 3 most consequential weaknesses, one fix each, and what holds up |
| **Standard review** (default) | A plan or proposal of a few pages | Key-assumptions check, case against, stakeholder/adversary view, failure paths, ranked findings with fixes and tests |
| **Deep review** | Major decision, high stakes, strategy | Standard plus dialectical inquiry (counter-plan on opposite assumptions), red-cell analysis per key actor, high-impact/low-probability events, and a structured report for the sponsor |

Before starting, state the **question the red team is answering** (the "exam question"). If the user has not given one, propose one: for example "Will this plan achieve X by Y within budget Z, and what could stop it?"

## Procedure

Details per technique: `references/method.md`.

1. **Frame.** Restate the plan's goal, the decision to be taken, the time frame and the constraints in a few lines. Note what material you have and what is missing.
2. **Key-assumptions check.** List the assumptions the plan depends on – stated and unstated (demand, funding, staffing, timelines, legal room, behaviour of others, technology). For each: how well supported is it in the material, what if it is wrong, and how could it be tested early?
3. **Case against (devil's advocacy).** Argue, as strongly as the material allows, that the plan will fail or is the wrong choice – and why. Use the plan's own evidence where possible.
4. **Other actors (red cell).** For each key stakeholder, partner, competitor or opponent: what do they want, what will they likely do, and where does the plan assume behaviour they have no reason to show?
5. **Failure paths.** Trace how the plan could fail in implementation: dependencies, single points of failure, sequencing, capacity, incentives, second-order effects. Flag high-impact, low-probability events separately.
6. **Counter-plan (deep mode: dialectical inquiry).** Build the best alternative plan based on opposite or different key assumptions. Compare: which assumptions does the choice really hinge on?
7. **What holds up.** State the parts of the plan that survived challenge and why.
8. **Findings and fixes.** Rank the weaknesses by consequence and plausibility (high/medium/low, with a one-line reason). For each: a fix, a mitigation, an early warning sign, or a test that would show whether the assumption holds.

## Output format

### Quick check
**Question:** one line. **Top weaknesses:** 1–3, each with the passage it concerns and a one-line fix. **Holds up:** one or two sentences. **Next step:** one line. Stay under about 250 words in total: at most one closing sentence on limits (for example "based only on your description; assumptions to test"), no separate paragraphs on independence, legal checks or other methods unless the user asked.

### Standard review
1. **Red-team question and scope** – including what was not reviewed.
2. **Key assumptions** – table: assumption · support in material · if wrong · early test.
3. **The case against** – a short, strong argument.
4. **Other actors** – who, likely response, gap in the plan.
5. **Failure paths** – bullets.
6. **What holds up.**
7. **Ranked findings with fixes** – consequence · plausibility · fix/test.
8. **Limits of this review** – including the need for human challengers when stakes are high.

### Deep review
Standard, plus the **counter-plan** and the assumptions the choice hinges on, **red-cell notes** per key actor, **high-impact/low-probability events**, and a one-page **summary for the sponsor** (the person who commissioned the review and must act on it).

Keep the tone of a professional challenge report: direct, specific, fair.

## Calibration

- **Proportionality.** A small internal change gets a quick check, not a war game.
- **Specific beats comprehensive.** Three well-founded weaknesses beat a list of twenty generic risks.
- **Separate fact, inference and judgement.** "The plan assumes 20 new hires (p. 3)" is fact; "the local labour market makes that unlikely" is an inference that needs support; mark it as an assumption if you lack data.
- **Credit what is good.** A plan that already includes contingencies, pilots and exit points deserves to be told so.
- **Sound material gets a short list.** When a plan already handles its major risks, lead with what holds up, then give at most three prioritised improvements (the ones that would change the decision or the evaluation). Leave out minor points or put them in one line. A table of six weaknesses on a sound plan reads as manufactured criticism.
- **Role-played dissent is weaker than real dissent.** Research suggests that genuine minority dissent stimulates better thinking than an assigned devil's advocate. Use this review to prepare for, not replace, challenge from people with real stakes and knowledge.
- **No false precision.** Use qualitative ratings unless the material contains data that supports numbers.

## Combining with other methods

- `pre-mortem-analyst` – a deeper, prospective "it has failed – why?" exercise for the team.
- `steelman-reviewer` – when the issue is a disagreement and the opposing *argument* must be understood at its strongest.
- `competing-hypotheses-analyst` – when the plan rests on an interpretation of evidence that has rival explanations.
- `cognitive-bias-reviewer` – when the concern is the decision process (overconfidence, groupthink, anchoring) rather than the plan's content.
- `riskanalys` or `risk-och-sarbarhetsanalys` – to turn findings into a managed risk register.

## Reference files

- `references/method.md` – definitions, the techniques step by step, conditions for effective red teaming, research on devil's advocacy and dialectical inquiry, distinctions from AI and security red teaming, quotations and attributions.
- `references/limitations.md` – what the review can and cannot do, failure modes.
- `templates/red-team-report.md` – a template for standard and deep reviews.
- `references/sources.md` and `references/skillverket-principles.md` – sources and shared principles.
