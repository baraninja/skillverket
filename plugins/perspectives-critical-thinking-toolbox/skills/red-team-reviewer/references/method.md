# Red teaming of plans – method, techniques and sources

## Contents

1. What red teaming is here – and what it is not
2. Conditions for effective red teaming
3. Techniques step by step
4. What the research says
5. Quotations and attributions

## 1. What red teaming is here – and what it is not

The UK Ministry of Defence's *Red Teaming Handbook* (3rd ed., 2021) defines red teaming as the independent application of structured, creative and critical thinking techniques to help the end user make a better-informed decision or produce a more robust product. It distinguishes:

- a **red team** – a team set up to subject an organisation's plans, programmes, ideas and assumptions to rigorous analysis and challenge;
- a **red cell** – a team that adopts the viewpoint of an adversary or key stakeholder;
- a **red team mindset** – the routine use of quick red-teaming techniques by any individual or team, close to critical thinking.

This skill applies red teaming in that sense: **challenge of plans, strategies, proposals and decisions**. Three other uses of the term are out of scope:

| Use | What it is | Where it belongs |
|---|---|---|
| AI red teaming | Adversarial testing of AI models and applications for harmful outputs, jailbreaks, prompt injection, bias | `ai-riskbedomning` |
| Security red teaming / penetration testing | Authorised simulated attacks on IT systems, organisations or premises | Information-security specialists, under a mandate |
| Exercises and war-gaming | Simulated play against an opposing force | Specialised exercise design; red-cell analysis here is a desk version |

*Licence note:* the MoD handbook is Crown copyright and its conditions of release restrict reproduction to UK government and MoD use; it is **not** published under the Open Government Licence. This skill describes its approach in its own words and does not reproduce its text, tables or templates.

## 2. Conditions for effective red teaming

Drawn from the MoD handbook, Zenko (2015) and the research below:

- **A sponsor and a question.** Someone commissions the review, sets the question and is prepared to act on findings. Without this, red teaming becomes theatre.
- **Independence with knowledge.** Challengers should not be invested in the plan, yet must understand the organisation well enough to be credible. A mix of subject experts and capable outsiders works best.
- **Psychological safety and a culture of challenge.** People must be able to say unwelcome things without penalty.
- **Fair, non-personal, constructive findings** – and willingness to deliver hard truths.
- **Not a hatchet job.** Red teams can be misused to discredit a plan someone dislikes, or resented by the planning team. Scope and purpose must be clear.
- **Not lip service.** A challenge that is performed but ignored can make a flawed plan look tested and so *increase* unjustified confidence – a warning in the MoD handbook's treatment of devil's advocacy.

## 3. Techniques step by step

### Key-assumptions check
1. List every assumption the plan needs to be true (stated and implicit).
2. For each, ask: what supports it? Under what conditions would it fail? Has it been true before?
3. Classify: well supported / supported with caveats / unsupported.
4. Identify early tests or indicators for the unsupported ones.

### Devil's advocacy
Once a plan exists, one person (ideally not its author, ideally rotating) argues that it will fail and why, as strongly as possible. The output is a list of the strongest objections, each with what would answer it.

### Dialectical inquiry
Developed in strategic-planning research (Richard O. Mason, 1969) and tested by Schweiger and colleagues: identify the assumptions behind the plan, negate or replace the most important ones, build the best **counter-plan** on those, and debate plan against counter-plan. The aim is not to pick the counter-plan but to see which assumptions the choice really hinges on and to synthesise a better plan.

### Red cell (adversary or stakeholder view)
For each key actor: interests, constraints, information, likely moves, and how they will perceive the plan. Ask where the plan assumes cooperation, inaction or ignorance that the actor has no reason to show. In public-sector contexts the key "adversaries" are often not enemies but affected groups, other authorities, suppliers, media or political opponents.

### Failure paths and high-impact/low-probability events
Trace dependencies and single points of failure; sequence and capacity; incentives that pull against the plan; second-order effects. Separately, consider rare events with large consequences and whether the plan has any resilience to them.

### Related techniques implemented elsewhere
Pre-mortem analysis (`pre-mortem-analyst`), analysis of competing hypotheses (`competing-hypotheses-analyst`), alternative futures and scenarios (`scenarioanalys`).

## 4. What the research says

- **Structured dissent improves the quality of assumptions and recommendations in laboratory studies.** Schweiger, Sandberg and Ragan (1986) found that groups using dialectical inquiry or devil's advocacy produced higher-quality recommendations and assumptions than groups seeking consensus; dialectical inquiry surfaced better assumptions than devil's advocacy. Consensus groups were more satisfied with their process – a trade-off worth naming.
- **Devil's advocacy versus dialectical inquiry is not settled.** Schwenk's meta-analysis (1990) found devil's advocacy generally better than an expert-recommendation approach but no consistent advantage of dialectical inquiry over devil's advocacy. Choose by purpose: dialectical inquiry for strategic choices with contested assumptions; devil's advocacy for quick stress tests.
- **Authentic dissent beats role-played dissent.** Nemeth, Brown and Rogers (2001) found that a genuine minority dissenter stimulated more and better solutions than role-played devil's advocates. Red teaming by assignment – including by an AI – is a supplement to, not a substitute for, real disagreement.
- **Groupthink** (Janis 1982) is the classic rationale for institutional challenge. It rests largely on historical case studies, and empirical tests of the full model are mixed; use the idea as a warning, not a diagnosis.
- **Effect on real-world outcomes** of red teaming as practised in organisations has not been established in controlled comparative studies. The evidence is mainly laboratory research on the component techniques plus documented practice and case accounts (Zenko 2015).

## 5. Quotations and attributions

- Paraphrase the MoD definitions with attribution; do not reproduce long passages (see licence note).
- The MoD handbook's foreword opens with "We cannot solve our problems with the same thinking we used when we created them", attributed to Albert Einstein. Wikiquote lists it as **disputed**: no source has been found in Einstein's writings; it may derive from his 1946 statement that "a new type of thinking is essential if mankind is to survive and move toward higher levels". Do not use it as an Einstein quotation.
- "Red team" originates in military war-gaming, where the opposing force was conventionally coloured red; avoid more specific origin stories unless sourced.
