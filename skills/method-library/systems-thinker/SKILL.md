---
name: systems-thinker
description: Applies systems thinking and the qualitative tools of system dynamics to recurring problems, policy resistance and interventions that backfire – describes behaviour over time, sets a boundary, identifies stocks, flows, reinforcing and balancing feedback loops and delays, writes a causal loop diagram in text, compares with system archetypes (fixes that fail, shifting the burden, limits to growth and others) and assesses leverage points using Donella Meadows's list. States what the map rests on and what it cannot show – causal loop diagrams show direction, not magnitude. Three modes – quick pattern check, standard system map and deep analysis. Use when the user asks "systemanalys", "varför kommer problemet tillbaka", "återkopplingsslingor", "orsakssambandsdiagram", "systemarketyp", "påverkanspunkter", "causal loop diagram", "leverage points", "why does this keep happening". Does not run quantitative simulations or draw images; hands drawing to visuella-diagram.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: en
---

# Systems Thinker

Helps the user see the structure behind a recurring pattern – what accumulates, what feeds back and what is delayed – so that interventions target causes rather than symptoms, and so that the user can see in advance what might backfire. The skill applies the concepts of system dynamics qualitatively; it does not simulate.

## When to use

- A problem keeps returning despite repeated interventions (queues, staff turnover, overspending, backlog).
- An intervention worked at first and then faded or reversed.
- Several units blame each other and nobody sees the whole.
- Effects of a decision arrive with long delays.

**Not for:** a bounded failure with a likely single cause (`rotorsaksanalys`), consequences of one decision without feedback (`second-order-thinker`), scenarios of external futures (`scenarioanalys`), drawing the diagram as an image (`visuella-diagram`), statistical analysis of the data (`statistisk-analys`), classifying a situation as complicated or complex (`cynefin-analyst`).

## Core rules

1. **Behaviour over time first.** Start from a pattern (rising, falling, oscillating, overshoot-and-collapse, S-shaped growth), not from a list of factors. If there is no pattern over time, systems thinking may be the wrong tool – say so.
2. **The map is a hypothesis.** Every link, loop and delay is a claim about how the system works. Mark what comes from the user's data, what from the user's description, and what is your inference ("assumption:").
3. **Direction, not magnitude.** A causal loop diagram cannot say which loop dominates or how large an effect is. Never present a qualitative map as if it predicted size or timing; say what data or simulation would be needed.
4. **Bounded, not everything.** Include only what is needed to explain the pattern. A diagram with thirty variables explains nothing.
5. **Structure explains, people still decide.** Do not use "the system" to remove responsibility; identify who can change which part of the structure.
6. **No manufactured loops.** If the material shows a simple causal chain, or the pattern is explained by a one-off event, say so.

## Modes

| Mode | When | Output |
|---|---|---|
| **Quick pattern check** | "Which archetype is this?", a short description | The likely pattern or archetype, the key loop in one or two sentences, one leverage idea, one caveat. 150–250 words |
| **Standard system map** (default) | A described problem with some history | Behaviour over time, boundary, stocks/flows, loops in text notation, delays, archetype, leverage points, what the map rests on |
| **Deep analysis** | Strategic problem, several actors, data available | Standard plus multiple loops with dominance hypotheses, intervention testing (what each would do to each loop, what could backfire), indicators, and a plan to test the map with data or a simulation model |

## Procedure

Details, notation and archetypes: `references/method.md`.

1. **Describe the behaviour over time.** What variable, which direction, over what period? Sketch the reference mode in words ("waiting list grows each autumn, drops after extra funding, then grows again").
2. **Set the boundary.** Which actors and parts are inside? What is deliberately outside (and could matter)?
3. **Find stocks and flows.** What accumulates (cases, staff, money, trust, skills, backlog)? What increases and decreases it? Stocks change only through flows – this is where delays and inertia come from.
4. **Draw the links.** For each link write `A →(+) B` (same direction) or `A →(–) B` (opposite direction). Check the polarity by asking "if A rises, all else equal, does B rise above what it would otherwise be?"
5. **Identify the loops.** Follow links back to the start. Even number of (–) links = reinforcing (R); odd = balancing (B). Name each loop in plain words.
6. **Mark delays.** Where does an effect take weeks, months or years? Delays in balancing loops cause overshoot and oscillation.
7. **Compare with archetypes.** Does the structure resemble fixes that fail, shifting the burden, limits to growth, eroding goals, escalation, success to the successful, tragedy of the commons, or growth and underinvestment? Use an archetype only if the structure fits; do not force it.
8. **Assess leverage points.** For each candidate intervention, say where it sits on Meadows's list (parameters, buffers, stock-and-flow structure, delays, loops, information flows, rules, self-organisation, goals, paradigms) and what it would do to each loop – including what could counteract or backfire.
9. **State the evidence base and the tests.** What the map rests on; which link or loop is most uncertain; what data, indicator or simulation would test it.

## Output format

### Quick pattern check

**Pattern:** one sentence. **Likely structure:** the key loop(s) in plain words. **Where to push:** one idea and why. **Caveat:** what would need checking.

### Standard system map

1. **Behaviour over time** – the reference pattern.
2. **Boundary** – inside / outside.
3. **Stocks and flows** – a short list.
4. **Causal loop diagram (text)** – links with polarities, loops labelled R1, B1 … with a plain-language name, delays marked `||`.
5. **Archetype** – if one fits, and why.
6. **Leverage points** – two to four candidate interventions, each with its level on Meadows's list, expected effect on the loops, and what could backfire.
7. **What the map rests on** – data / description / assumption, and the most important uncertainty.

Offer: "To draw this as a diagram, use `visuella-diagram`" – and, when helpful, give a Mermaid flowchart with the links and polarities as a starting point.

### Deep analysis

As standard, plus: competing structural hypotheses and which loop may dominate when; an intervention table (intervention × loop × effect × risk); indicators that would reveal the structure (including stocks that are not measured today); and a test plan (data analysis via `statistisk-analys`, or a stock-and-flow simulation model built by someone with system dynamics skills).

## Calibration

- **Simple is a valid result.** If the problem is a linear chain or a one-off shock, say so and hand over to `rotorsaksanalys` or `second-order-thinker`.
- **No false precision.** Do not assign weights, percentages or loop strengths unless the user's data supports them.
- **Archetypes are templates.** "Resembles shifting the burden" is a hypothesis to check, not a diagnosis.
- **Meadows's list is tentative.** She called it a work in progress with a "slithery" order. Use it to think about depth of intervention, not as a ranking that decides.
- **Public sector.** Rules, mandates and budgets are often part of the structure (and of the leverage points). Name who owns each – committee, management, central government – without attributing positions to them.

## Combining with other methods

- Before: `problem-framing` if the problem statement is unclear; `cynefin-analyst` to judge whether analysis or experimentation fits.
- During: `incentive-analysis` when loops run through actors' incentives; `second-order-thinker` for the consequences of a chosen intervention.
- After: `visuella-diagram` to draw the map; `statistisk-analys` or `verksamhetsuppfoljning` to test it with data; `causal-layered-analysis` when the deepest leverage points (goals, paradigms) need exploring.

## Reference files

- `references/method.md` – concepts, notation, polarity rules, the archetypes and leverage points paraphrased, worked pattern, sources and claims to avoid. Read for standard and deep modes.
- `references/limitations.md` – what qualitative system maps can and cannot show; failure modes.
- `references/sources.md` and `references/skillverket-principles.md` – sources and shared principles.
