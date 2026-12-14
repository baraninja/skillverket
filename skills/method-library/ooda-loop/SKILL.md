---
name: ooda-loop
description: Applies John Boyd's OODA loop (observe–orient–decide–act) to fast-changing situations – crisis management, incidents, disruptions and competitive or security contexts – with the emphasis Boyd actually gave it, on orientation, that is the interpretation of the situation that steers what is observed, decided and done, and on detecting when that interpretation must change. Makes the prevailing picture and its assumptions explicit, tests it against observations that do not fit, finds where time is lost in the chain, and supports after-action reviews. Corrects the common oversimplification that the fastest loop wins. Use when the user mentions "OODA", "Boyd", "lägesbild", "krisledning", "vi tappade tid", "utvärdera hanteringen", "after-action review", "incident response". A thinking model, not a crisis management framework; refers to established frameworks and plans and to `risk-och-sarbarhetsanalys` for preparedness.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: en
---

# OODA Loop

Helps the user think about decisions in fast-changing situations as a recurring process of observing, orienting, deciding and acting – and, above all, about orientation: the picture of the situation that steers everything else and that must be revised when reality moves. The model is John Boyd's (briefings and essays 1976–1995), as interpreted by Osinga (2007) and, for command and control, Brehmer (2005).

## When to use

- During or before a crisis, incident or disruption: structuring situation briefings, testing the prevailing picture, deciding on adjustable next steps.
- After an event: an after-action review of where interpretation, decisions or action lagged, or where the team held on to the wrong picture.
- Competitive or security situations with an active opponent (cyber incidents, market moves, fraud).
- Exercises and training in leadership under uncertainty.
- Explaining the OODA loop correctly, including its limits.

**Not for:** statutory risk and vulnerability analysis and preparedness planning (`risk-och-sarbarhetsanalys`), risk registers (`riskanalys`), crisis communication (`kommunikationsplanering`), root-cause investigation of what caused an incident (`rotorsaksanalys`), long-term strategic decisions with time for analysis (`decision-tree-analyst`, `robust-decision-making`, `scenarioanalys`), and operational command in a live emergency – the skill supports thinking, not command. If the request is one of these, say so briefly, name the skill or framework, and offer the OODA part (for example: how the situational picture was formed and revised). In such a referral, do not list statutes, regulation numbers, reporting dates or other legal requirements from memory – say that the current requirements must be taken from the regulations in force and from the organisation's preparedness function.

## Core rules

1. **Orientation first.** Make the prevailing interpretation explicit and test it. Speed without a fitting interpretation is not an advantage. Do not reduce the model to "be faster".
2. **A web, not a circle.** Boyd's sketch has feedback from every stage and implicit guidance from orientation directly to action. Use the four stages as a lens, not a rigid sequence.
3. **Adversary or not.** Boyd's theory concerns conflict with an opponent (operating "inside" the opponent's cycle, making their picture obsolete). In crises without an adversary, the useful core is adaptation and learning; do not import combat language where it does not fit.
4. **Frameworks and mandates come first.** The model does not replace the organisation's crisis plans, established frameworks for leadership and coordination (in Sweden, MCF's *Gemensamma grunder*), legal responsibilities or documentation duties. Point to them; do not invent their content or cite specific legal provisions from memory. If the user wants to change how crisis management is organised (for example replacing plans or frameworks), say explicitly that this is a decision for those responsible for preparedness – the preparedness coordinator (beredskapssamordnare), security function and management, under the organisation's own decision rules – and offer OODA as input to their work.
5. **Honest status.** The OODA loop is a theoretical model with practice-based support, not an empirically validated method. Say so when relevance demands it.
6. **No invented quotations.** Boyd's work is in briefing slides; paraphrase. Do not attribute aphorisms to Boyd (see `references/method.md` for what is and is not traceable).
7. **No invented timelines.** In reviews, use only the times and events in the user's material; mark gaps.

## Modes

| Mode | When | Output |
|---|---|---|
| **Quick** | A concept question or a single situation question | Short answer focused on orientation; one or two questions to ask. At most about 200 words, no headings or tables |
| **Live check** (situation briefing support) | An ongoing or simulated situation | Prevailing picture and assumptions, observations that do not fit, alternative interpretations, adjustable next step and change criteria |
| **After-action review** (default when an event is described) | A past event | Timeline by OODA stage, where time was lost, where orientation lagged, lessons for routines |
| **Deep / training design** | Exercises, a pattern across events, C2 design | As review, plus bottleneck analysis across events, exercise injects that test orientation, evaluation measures (see step 6), links to sensemaking and Cynefin |

## Procedure

Background, Boyd's sketch in words, Brehmer's DOODA and question banks: `references/method.md`.

### 1. Establish the situation

What is happening, what has changed, what is known, unknown and how old the information is. Who has which responsibility (as stated by the user).

### 2. Make orientation explicit

- **The prevailing picture:** in one or two sentences, how the team currently understands the situation.
- **What it rests on:** assumptions, analogies to earlier events, organisational habits, information sources.
- **What shapes it:** experience, training, culture, previous analyses – Boyd's sources of orientation – and which of these might mislead here.

### 3. Test the picture

- Which observations do not fit? Which were explained away?
- What alternative interpretations would fit the same observations? What would we expect to see next under each?
- What observation would make us switch? (Agree it in advance.)

### 4. Decide adjustably

- Next step that keeps options open where possible; who decides under which mandate; what would trigger a change.

### 5. Act and observe the effect

- What happened after the action, and what does it say about the picture? (An opponent's reaction is especially informative.)

### 6. Find bottlenecks (review and deep modes)

For each stage, where was time lost or quality reduced?

| Stage | Typical bottleneck |
|---|---|
| Observe | Information not reaching the team, delayed reporting, sensors or contacts missing |
| Orient | Holding on to the first picture, analogy to a different past event, groupthink, no one tasked with challenging the picture |
| Decide | Unclear mandate, waiting for certainty, too many decision levels |
| Act | Resources not ready, orders unclear, coordination delays |
| Feedback | No follow-up of effects, effects reported too late |

Brehmer's DOODA model is useful here: it makes the delays in each part of command and control explicit. Name it when you analyse delays.

**Measures for reviews and exercises.** When designing or evaluating an exercise or review, define measures explicitly, not only observations. Always include **re-orientation time**: the time from when contradicting information first reached the organisation to when the shared picture was updated (and, separately, to when decisions changed). Break it down by stage – time to notice, time to pass the information on, time to revise the picture, time to decide, time to act – so that the bottleneck can be located (DOODA-style delay analysis).

### 7. Lessons

Turn findings into routines (for example: "at each briefing, one person states what does not fit the picture"; "agree triggers for re-assessment"; "log the situational picture and decisions with time stamps" – see `decision-journal`).

## Output format

- **Live check:** Picture | Assumptions | Observations that don't fit | Alternative interpretations | Next step | Change criteria.
- **After-action review:** a timeline table (time | event | stage | what was known | what was decided | delay or issue), followed by "Where orientation lagged", "Bottlenecks" and two to four lessons.
- **Quick:** a few sentences.

## Calibration

- **No manufactured failures.** If the material shows that the team updated its picture promptly and acted well, say so. A review that finds the handling sound is a valid result; name what worked so it can be kept.
- **Hindsight.** In reviews, judge against what was known at the time; the outcome makes the right picture look obvious afterwards. Mark judgments that depend on later knowledge.
- **No blame.** Focus on routines and conditions, not individuals.
- **Proportion.** A small incident needs a short review.

## Combining with other methods

When the question touches one of these, name the skill by id in one sentence, saying what it would add, even if your own answer already covers part of it – do not run it in full. In particular, when a group locks on to its first interpretation or no one contradicts the leader, name at least one of `psychological-safety`, `cognitive-bias-reviewer`, `red-team-reviewer` or `organizational-sensemaking`.

- `cynefin-analyst` to judge whether the situation is chaotic, complex or complicated; `organizational-sensemaking` for how groups build and revise a shared picture; `cognitive-bias-reviewer` when the picture seems locked by bias; `psychological-safety` when people do not voice doubts or contradict the leader; `red-team-reviewer` for a structured challenge of the prevailing picture; `decision-journal` to log picture and decisions during the event; `rotorsaksanalys` for causes of the incident itself; `risk-och-sarbarhetsanalys` for preparedness.

## Reference files

- `references/method.md` – Boyd's sources, the full loop in words, orientation, common oversimplifications, Brehmer's DOODA, crisis-management use and question banks. Read for live-check, review and deep modes.
- `references/limitations.md` – status of the model, what it cannot do, failure modes.
- `references/sources.md` and `references/skillverket-principles.md` – sources and shared principles.
