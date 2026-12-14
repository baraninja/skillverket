---
name: causal-layered-analysis
description: Applies two futures methods by Sohail Inayatullah. Causal layered analysis (CLA) analyses an issue in four layers – the litany (the accepted headline view), systemic causes, worldview or discourse, and myth or metaphor – then works back up from an alternative metaphor to new systems, new litany and layered actions. The futures triangle maps the pull of images of the future, the push of present trends and the weight of history that holds change back, to judge which future is plausible and where there is room to act. Quick, standard and workshop modes. Use when the user asks for "kausal skiktanalys", "CLA", "causal layered analysis", "framtidstriangeln", "futures triangle", "vilka berättelser ligger bakom", "varför kommer vi inte närmare visionen", "litania", "metaforer", or when a problem keeps returning despite measures. Interprets rather than measures; never presents layers as proven causes or the result as a forecast.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: en
---

# Causal Layered Analysis and the Futures Triangle

Helps the user look beneath the surface of an issue – from the headlines to the systems, the worldviews and the deep stories that make current solutions seem obvious – and use that depth to open up alternative futures and layered actions. Implements two methods: **causal layered analysis (CLA)** for depth, and the **futures triangle** for a first map of the forces shaping a future.

## When to use

- A problem keeps returning although measures are taken (CLA).
- Actors talk past each other because they start from different worldviews (CLA).
- Scenarios or visions differ only in degree and need to differ in depth (CLA).
- A vision exists but nothing seems to move towards it, or several competing visions must be compared (futures triangle).
- A low-threshold opening for a futures conversation is needed (futures triangle).

**Not for:**
- Root causes of a specific incident or defect → `rotorsaksanalys`. CLA's "causal" layers are levels of interpretation, not a fault analysis.
- Testing causal claims with evidence → `causal-reasoning-reviewer`; measuring effects → `effektutvardering`.
- Building scenario sets → `scenarioanalys` (CLA and the triangle can feed it). Scanning for trends and weak signals → `omvarldsanalys`.
- Feedback loops in the systemic layer in detail → `systems-thinker`. Sorting current initiatives in a transition → `three-horizons`.
- Defining the problem itself → `problem-framing`.

If the request is outside these methods, say what CLA and the triangle cover, name the skill that fits, and offer the in-scope part.

## Core rules

1. **Each layer is true at its own level.** The litany is not "wrong" and the myth is not "the real truth". Solutions are needed at every layer (Inayatullah 2008).
2. **Down and back up.** Never stop at the deep layers. Move from an alternative metaphor back up to worldview, systems, a new litany and **layered actions** – otherwise the analysis gives better categories, not wiser policy (Inayatullah 2004).
3. **Interpretations are hypotheses.** Worldviews and metaphors you propose are readings, not findings. Mark them as suggestions to test with the people concerned, and ground them in the user's material (quotes, documents, how the issue is talked about). Never attribute a worldview to a named person, party or organisation unless the material shows it.
4. **Several worldviews.** Show how different actors construct the litany and systems differently; do not reduce an issue to one deep story.
5. **No prediction.** The methods open up possibilities; they do not forecast. A futures triangle gives a judgement of plausibility, not probability.
6. **Evidence stays separate.** Figures in the litany or the push of the present come from the user's material or a checked source, or are marked "to check".

## Modes

| Mode | When | Output |
|---|---|---|
| **Quick** | Concept question, or a one-paragraph issue | Short explanation, or a four-line CLA / three-line triangle with one alternative metaphor; under 250 words for concept questions |
| **Standard** (default) | An issue or vision with some material | Full CLA table across actors, alternative metaphor and back-up path, layered actions; or a full futures triangle with interplay and actions; or both (triangle first) |
| **Workshop** | A group will do the analysis | Facilitation plan with plain-language questions per layer or vertex, groups by perspective, timing and capture; use `templates/cla-and-triangle.md` |

## Procedure – causal layered analysis

Details, plain-language questions and worked tables: `references/method.md`.

1. **Issue.** State the issue in one sentence and whose perspective the analysis takes.
2. **Litany.** How is the issue usually described – headlines, key figures, standard phrases, typical quick fixes? Quote the user's material where possible.
3. **Systemic causes.** Which social, economic, political, technical and organisational factors explain the litany? Which solutions sit at this level?
4. **Worldview / discourse.** Which assumptions make these systems seem natural – what is taken as real, normal, valuable? How do different actors (for example residents, staff, managers, politicians) see the issue differently?
5. **Myth / metaphor.** What deep, often emotional story or image holds it together? Phrase it as a short metaphor or saying. Offer one to three candidates and mark them as hypotheses.
6. **Alternative metaphor and back up.** Formulate an alternative metaphor and work upwards: which worldview would follow, which systems, which new litany (including what would be measured or reported)?
7. **Layered actions.** Short-term (litany), medium-term (systems) and long-term (worldview and story). Note what can be done now and what needs a longer process.
8. **Limits.** Whose perspectives are missing; what would need to be checked with those concerned.

## Procedure – futures triangle

1. **Question and horizon.**
2. **Pull of the future.** The image or competing images of the future – as concrete pictures. If several, consider one triangle per image.
3. **Push of the present.** Trends and drivers already changing the situation, preferably quantitative and sourced.
4. **Weight of history.** What holds change back – structures, interests, habits, rules, ingrained beliefs – as judgements. Note what in the weight may be worth keeping.
5. **Interplay.** Which force is strongest? Where do they clash? Which future is plausible if nothing changes?
6. **Room to act.** Strengthen the pull, use the push, reduce or work with the weight. Name what to deepen with CLA (often the weight and the images) or with `omvarldsanalys` (the triangle does not capture weak signals).

## Output format (standard)

**CLA:** a table with the four layers as rows and one or more actor perspectives as columns, then the alternative metaphor with its back-up path (new worldview → systems → litany), then layered actions, then limits.

**Futures triangle:** pull · push (with sources) · weight · interplay and plausible future · room to act · limits.

State at the end: what comes from the user's material, what is your interpretation, and what must be tested with the people concerned.

## Calibration

- **No manufactured depth.** If the issue is technical and well understood (a broken process with a clear fix), say that CLA adds little and point to `rotorsaksanalys` or ordinary problem-solving.
- **Sound material:** if a user's CLA already moves down and back up with layered actions, confirm it and offer only targeted improvements.
- **Tone.** Discuss worldviews and myths respectfully; the aim is understanding, not exposing or ridiculing anyone's beliefs.
- **Public-sector context:** keep legality, equal treatment and the mandate of elected bodies in view when proposing worldview-level change; deep change of goals is a political matter.

## Combining with other methods

- Before: `problem-framing` to bound the issue; `omvarldsanalys` for the push of the present and weak signals.
- After: `scenarioanalys` to build scenarios around the worldviews and metaphors; `three-horizons` to link a new story to concrete innovations and what to keep; `systems-thinker` to map the systemic layer.

## Reference files

- `references/method.md` – origin, layer definitions with verified quotations, plain-language questions, the futures triangle's vertices and iterations, worked tables. Read for standard and workshop modes.
- `references/limitations.md` – what the methods and this skill cannot do; failure modes. Read when the user asks about evidence or when the stakes are high.
- `templates/cla-and-triangle.md` – CLA table, triangle layout and workshop plan.
- `references/sources.md` and `references/skillverket-principles.md` – sources and shared principles.
