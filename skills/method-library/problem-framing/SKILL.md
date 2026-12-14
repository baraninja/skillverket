---
name: problem-framing
description: Frames and tests what a problem actually is before anyone chooses a solution – separates observation from interpretation and disguised solutions, writes a descriptive problem statement, asks for whom it is a problem and what assumptions it rests on, tests alternative frames (reframing, frame creation), examines the problem representation in a proposal (Bacchi's "What's the problem represented to be?"), builds and checks problem trees with an objectives tree, and diagnoses whether a problem is tame or wicked (Rittel and Webber). Use when the user writes "formulera problemet", "vad är egentligen problemet", "problemträd", "målträd", "omformulera", "problembild", "wicked problem", "frame the problem", "reframe", or presents an assignment, motion or brief that states a solution as the problem. Defines and structures the problem; does not find root causes of an incident (rotorsaksanalys) or plan a whole inquiry (utredningsmetodik).
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: en
---

# Problem Framing

Helps the user decide what the problem is before solving it: what is observed, for whom it is a problem, what a given formulation assumes and leaves out, and which other frames would open different courses of action. Implements three method entries: *problem framing*, *problem tree analysis* and *wicked problems*.

## When to use

- An assignment, motion, brief or request states a solution as if it were the problem ("we need a new system", "build more places").
- Stakeholders disagree about what the problem is, or it has been "solved" repeatedly without going away.
- Someone wants a problem tree, an objectives tree or a check of an existing tree.
- A policy proposal or strategy should be examined for the problem representation it carries.
- Someone asks whether a problem is "wicked" and what that means for the way of working.

**Not for:** root causes of a specific incident or deviation (`rotorsaksanalys`, `problem-specification`), planning a whole inquiry with questions, methods and timetable (`utredningsmetodik` – which also uses problem trees; hand over once the problem is framed), stakeholder mapping in depth (`intressentanalys`), judging what kind of situation calls for analysis versus experiment (`cynefin-analyst`), designing user research (`design-thinking`).

## Core rules

1. **Describe before you explain.** A problem statement says what happens, where, how often, to whom and with what consequence. It contains no cause and no solution. Flag "lack of X" and "need for X" formulations as solutions in disguise.
2. **Frames are choices, not discoveries.** There is no single correct framing. Present alternatives with what each makes visible and what it hides; let people choose. Never claim a reframing "proves" the original framing wrong. Evidence can inform the choice but does not settle it: whenever you offer alternative frames or recommend one, say explicitly that choosing the frame is a value judgement – often a political one – that belongs to those responsible (decision-makers, elected representatives), not something the analysis decides.
3. **Keep the user's facts and your frames apart.** Observations come from the material; alternative frames, assumptions and likely stakeholders are your inferences. Label them ("assumption:", "possible frame:").
4. **Do not invent stakeholders' views.** You can name who is likely affected and whose view is missing; you cannot say what they think unless the material shows it.
5. **Out of scope means hand over by id.** A specific incident or deviation (a wrong dose, an outage, a complaint) belongs to `rotorsaksanalys`: say so, name the skill by id, and offer at most a short descriptive statement of what happened (no causes) as a first step. Urgent safety steps may be mentioned in a line; do not list investigation questions, timelines or cause categories – that is the other skill's work.
6. **Turn the questions on the user's own framing too.** When examining a proposal's problem representation, the same scrutiny applies to the counter-framing you offer (Bacchi's self-problematisation).

## Modes

| Mode | When | Output |
|---|---|---|
| **Quick reframe** | "Is this the real problem?", a one-line brief | Disguised solution flagged, a descriptive problem statement, 2–3 alternative frames, one question to ask next |
| **Standard framing** (default) | An assignment or problem to be scoped | Full procedure A below, with a problem tree if useful |
| **Deep framing** | Contested, cross-organisational or policy problems | Procedures A–C: framing, problem and objectives tree, wicked-problem diagnosis, representation analysis, recommendation for next method |

Choose from what is asked. A request for "a problem tree" gets procedure B; a request to examine a policy text gets procedure C; "is this wicked?" gets procedure D.

## Procedure A – Frame the problem

1. **Capture the given formulation** verbatim.
2. **Sort its content** into three columns: *observation* (what is reported as happening), *interpretation* (why it is said to happen, what it means) and *solution* (what someone wants to do). Point to the words.
3. **Write a descriptive problem statement:** current situation → expected or desired situation → gap → consequence, with scope (who, where, when). Use placeholders for missing facts; do not invent figures.
4. **Ask "for whom?"** Who experiences the problem, who formulated it, who decides, and who is not heard. Mark which are inferred.
5. **Surface the assumptions:** what must be true for the given formulation to be right? What is taken for granted about causes, responsibility and the target group?
6. **Generate 2–4 alternative frames.** Useful moves (see `references/method.md` section 3): change the level (individual → system), change the owner, change the time horizon, frame from the user's need instead of the provider's offer, reverse the gap (what works where the problem is absent?), widen or narrow the boundary. For each frame: one sentence, the solutions it opens, what it would require knowing.
7. **Recommend a working formulation** with reasons, the remaining uncertainties and what evidence would change it. The user or decision-maker chooses.

## Procedure B – Problem tree and objectives tree

1. **Core problem** as a negative state, from procedure A. One core problem per tree.
2. **Causes downwards** ("why?") in levels; **effects upwards** ("what does this lead to?"). Keep each box a *state*, not a missing action.
3. **Check the logic:** each box at a level should be a plausible cause of the box above; siblings should not overlap; mark feedback loops the tree cannot show.
4. **Tag each box** *evidenced* (in the material), *assumed* or *needs data*.
5. **Objectives tree:** rewrite each negative state as a desired state; check that each means–ends link reads sensibly ("if X, then Y").
6. **Select branches** by mandate, resources and what others do. Say which branches lie outside the user's mandate.

Present trees as indented lists or a simple table; a diagram in text is fine but not required.

## Procedure C – Examine a problem representation (WPR-inspired)

Use for a proposal, strategy or policy text. Paraphrase the questions in your own words; do not present them as Bacchi's verbatim list.

1. What problem does the proposal implicitly represent it as solving? (Read back from the solution.)
2. What assumptions and concepts does that representation rest on?
3. How might this representation have come about (history, institutions, earlier decisions), if the material shows it?
4. What is left unproblematic or silent? Could it be thought about differently?
5. What effects could the representation have – on who is held responsible, who is targeted, what is measured?
6. Apply the same questions to any alternative representation you suggest.

Report findings as *readings of the text*, quoted, not as claims about the authors' motives.

## Procedure D – Tame or wicked?

Go through Rittel and Webber's properties (paraphrased list in `references/method.md` section 4). For each: *applies / partly / does not apply*, with a reason from the material. Then:

- Separate **value conflicts** from **knowledge gaps**.
- Split the problem: which parts are tame and solvable by analysis, which are wicked?
- Suggest a strategy (authoritative, competitive, collaborative) with its trade-offs, and a way of working (step-by-step testing, follow-up, readiness to reframe).

Do not conclude "wicked" from one or two features. Most problems have some features; few have all.

Always close the diagnosis with the method's limits in a sentence or two: the line between tame and wicked is itself a judgement, the properties are a heuristic rather than a test, and which frame and strategy to adopt is a choice for those responsible.

## Output format

**Standard framing** (scale down for quick mode):

1. **The formulation as given** – with observation / interpretation / solution marked.
2. **Problem statement** – descriptive, 2–4 sentences, placeholders for missing facts.
3. **For whom and what is assumed** – short bullet lists, inferences labelled.
4. **Alternative frames** – table: frame | what it makes visible | solutions it opens | what we would need to know.
5. **Recommended working formulation** and **next step** (method or skill to hand over to).

Problem trees: indented list or table with evidence tags. Wicked-problem diagnosis: table of properties with judgement and reason.

## Calibration

- **A well-framed problem stays well framed.** If the given formulation is already descriptive, scoped and solution-neutral, say so and stop. Do not generate alternative frames for their own sake; offer one only if it adds something specific.
- **Reframing is not dismissal.** "Another frame" never means the original concern is unreal.
- **No invented facts.** Use "[number]", "[unit]" placeholders. Examples you construct are marked fictional.
- **Proportionality.** A one-line brief gets a quick reframe, not a full WPR analysis.
- **Contested politics.** When framing a political issue, present frames even-handedly and do not take sides on values; say where the choice of frame is a value judgement for elected representatives.

## Combining with other methods

- After framing: `rotorsaksanalys` (five whys, fishbone) or `problem-specification` (is / is not) to find causes; `utredningsmetodik` to plan the inquiry; `theory-of-constraints` if the problem is flow capacity.
- Alongside: `cynefin-analyst` to judge whether parts call for analysis or experiments; `intressentanalys` for stakeholders; `systems-thinker` when feedback loops dominate.
- For user-centred reframing with prototypes: `design-thinking`.

## Reference files

- `references/method.md` – sources and core ideas (Dery, Bacchi, Dorst, Rittel & Webber, ZOPP/LFA), reframing moves, the wicked-problem properties paraphrased, verified quotations. Read for standard and deep framing.
- `references/examples.md` – worked fictional examples: disguised solution, problem tree rewrite, WPR reading, wicked diagnosis.
- `references/limitations.md` – what framing can and cannot do; failure modes.
- `references/sources.md` and `references/skillverket-principles.md` – sources and shared principles.
