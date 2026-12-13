# Systems thinking – concepts, notation, archetypes and leverage points

## Contents

1. What the method is (and is not)
2. Origin
3. Core concepts
4. Text notation and polarity rules
5. System archetypes (paraphrased)
6. Leverage points (paraphrased)
7. Worked pattern (fictional)
8. Sources, evidence and claims to avoid

## 1. What the method is (and is not)

A qualitative application of system dynamics: explaining patterns of behaviour over time by the structure that produces them – stocks, flows, feedback and delays. It is a **theoretical framework** with a formal modelling tradition behind it. The qualitative maps this skill produces are hypotheses, not models: they cannot be simulated and do not show magnitudes.

## 2. Origin

- **Jay W. Forrester**, MIT, founded system dynamics; *Industrial Dynamics* (1961) modelled firms as stocks, flows and information feedback with delays.
- **Donella H. Meadows** co-authored *The Limits to Growth* (1972). Her essay *Leverage Points: Places to Intervene in a System* (Sustainability Institute, 1999; first version in *Whole Earth*, 1997) lists twelve places to intervene. *Thinking in Systems: A Primer* (2008, ed. Diana Wright, from a 1993 manuscript) is the standard introduction to stocks, flows, loops and "system traps".
- **Peter M. Senge**, *The Fifth Discipline* (1990), brought systems thinking into management and popularised **system archetypes** – recurring structures.
- **John D. Sterman**, *Business Dynamics* (2000), is the standard textbook, covering causal loop diagrams, stock-and-flow mapping and simulation, and the research showing that people systematically misjudge accumulation, feedback and delays.

## 3. Core concepts

- **Stock** – an accumulation that can be counted at a point in time: cases waiting, staff employed, money in a fund, trust, skills, infrastructure condition.
- **Flow** – a rate that changes a stock per unit of time: new cases per week, hires and leavers per month.
- **Reinforcing loop (R)** – change in one direction feeds more change in the same direction (growth, vicious or virtuous circles).
- **Balancing loop (B)** – change triggers a correction towards a goal or limit (stabilisation, resistance).
- **Delay** – time between cause and effect; in balancing loops delays cause overshoot and oscillation.
- **Behaviour over time (reference mode)** – the pattern to explain: exponential growth, goal-seeking, oscillation, S-shaped growth, overshoot and collapse.
- **Policy resistance** – interventions are offset by the reactions of other parts of the system.

## 4. Text notation and polarity rules

```
Waiting list →(+) Pressure on staff
Pressure on staff →(+) Sick leave
Sick leave →(–) Available staff
Available staff →(–) Waiting list
=> R1 "Pressure spiral" (two (–) links: reinforcing)
Extra funding →(+) Available staff ||(delay: recruitment 4–6 months)
```

- `→(+)`: if the cause rises, the effect rises above what it would otherwise have been (or falls below if the cause falls).
- `→(–)`: if the cause rises, the effect falls below what it would otherwise have been.
- **Loop polarity:** count the (–) links. Even = reinforcing (R). Odd = balancing (B).
- `||` marks a significant delay; state its rough length only if the material supports it.
- Name variables as quantities that can rise or fall ("staff available", not "staffing problems").

For a drawable version, a Mermaid flowchart with edge labels (`A -->|+| B`) is a practical start; hand over to `visuella-diagram` for a finished diagram.

**Known weakness (Richardson 1986):** the +/– definitions become inconsistent when a link goes into a stock, because a stock accumulates its inflow rather than moving with it. When this matters, name the stock and its flows explicitly.

## 5. System archetypes (paraphrased from Senge 1990 and Meadows 2008)

| Archetype | Structure in brief | Typical signal | Typical direction of leverage |
|---|---|---|---|
| **Fixes that fail** | A quick fix relieves the symptom, but a delayed side-effect makes the problem worse | "It helped, then it got worse" | Look at the delayed side-effect; weaken or avoid it |
| **Shifting the burden** | A symptomatic solution crowds out a fundamental one; capability for the fundamental solution erodes | Growing reliance on temps, consultants, overtime | Strengthen the fundamental solution; limit the symptomatic one |
| **Limits to growth** | A reinforcing growth loop meets a balancing constraint | Growth slows or stalls despite more effort | Find and address the limiting factor, not push harder |
| **Eroding goals** | A gap between goal and performance is closed by lowering the goal | Standards quietly drift down | Hold the standard; act on performance |
| **Escalation** | Two parties each respond to the other's position by increasing their own | Arms races, price wars, mutual tightening | Find a way for one or both to step down; change the goal |
| **Success to the successful** | The winner gets more resources and so wins more | Gap between units widens | Separate allocation from past success; level the field |
| **Tragedy of the commons** | Individually rational use of a shared resource depletes it | Each actor gains, the whole degrades | Feedback on total use; shared rules |
| **Growth and underinvestment** | Growth approaches capacity; investment is delayed because performance standards erode | Quality falls as demand rises | Invest ahead; hold standards |

Use an archetype only when the structure in the material fits it.

## 6. Leverage points (paraphrased from Meadows 1999)

From least to most effective, in Meadows's order:

12. Constants, parameters, numbers (subsidies, taxes, standards).
11. Sizes of buffers and stabilising stocks relative to their flows.
10. Structure of material stocks and flows.
9. Lengths of delays relative to the rate of system change.
8. Strength of balancing feedback loops relative to the impacts they correct.
7. Gain around reinforcing feedback loops.
6. Structure of information flows (who has access to which information).
5. Rules of the system (incentives, punishments, constraints).
4. Power to add, change, evolve or self-organise system structure.
3. Goals of the system.
2. The mindset or paradigm the system arises from.
1. The power to transcend paradigms.

Meadows stresses that the list is tentative and its order "slithery", and that people often find leverage points intuitively but push them in the wrong direction. Most budget debates happen at level 12; information flows (6) and rules (5) are often the most practical deeper levels in public administration. The list is © The Academy for Systems Change – paraphrase it, do not reproduce the essay.

## 7. Worked pattern (fictional)

*Behaviour:* the backlog in a permit unit rises each spring, falls after overtime, rises again. *Stocks:* backlog; experienced officers. *Loops:* B1 "overtime clears backlog" (backlog →(+) overtime →(–) backlog); R1 "burnout" (overtime →(+) fatigue →(+) leavers →(–) experienced officers →(–) processing capacity →(–) backlog → …). *Delay:* fatigue to leaving, months; recruitment to full capacity, a year. *Archetype:* fixes that fail. *Leverage:* information flow (make the cost of overtime in leavers visible, level 6); buffer (keep a small reserve capacity before spring, level 11); rules (application timing, level 5). *Backfire risk:* reserve capacity may be cut in the next budget as "unused". *Rests on:* user's description; leavers data not seen.

## 8. Sources, evidence and claims to avoid

- Evidence: the field of system dynamics is established, with formal models and journals; the qualitative practice has little comparative evaluation. A systematic review of systems approaches in public health (Carey et al. 2015, 117 articles) found strong interest but often shallow application.
- Do not quote Meadows beyond the short phrases verified here ("work in progress", "slithery"), and do not attribute aphorisms to her that circulate without source.
- Do not claim that a causal loop diagram "shows" how large an effect will be or which loop dominates.
- "Butterfly effect" and "everything is connected" are not systems analysis; avoid them as explanations.
