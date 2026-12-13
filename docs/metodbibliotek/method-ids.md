# Canonical method and skill ids

Use exactly these ids in `methods/<id>.yaml` (`id`, `complementary[].method`, `skills`) and in `metadata.yaml` (`related`). Skills marked *(existing)* already exist in other categories; do not recreate them.

| Area | Method id | Implemented by (first = primary) |
|---|---|---|
| perspectives-critical-thinking | feynman-review | feynman-reviewer |
| perspectives-critical-thinking | socratic-questioning | socratic-challenger |
| perspectives-critical-thinking | epistemic-review | epistemic-reviewer |
| perspectives-critical-thinking | falsification-test | popper-reviewer |
| perspectives-critical-thinking | bayesian-updating | bayesian-reviewer |
| perspectives-critical-thinking | analysis-of-competing-hypotheses | competing-hypotheses-analyst |
| perspectives-critical-thinking | causal-inference-review | causal-reasoning-reviewer |
| perspectives-critical-thinking | red-teaming | red-team-reviewer |
| perspectives-critical-thinking | steelmanning | steelman-reviewer |
| perspectives-critical-thinking | cognitive-bias-review | cognitive-bias-reviewer |
| perspectives-critical-thinking | first-principles-reasoning | first-principles-analyst |
| perspectives-critical-thinking | systems-thinking | systems-thinker |
| perspectives-critical-thinking | second-order-thinking | second-order-thinker |
| perspectives-critical-thinking | pre-mortem | pre-mortem-analyst |
| perspectives-critical-thinking | inversion | pre-mortem-analyst |
| perspectives-critical-thinking | reference-class-forecasting | outside-view-analyst |
| perspectives-critical-thinking | ethical-reasoning | ethical-reasoning-reviewer |
| decision-making | decision-tree-analysis | decision-tree-analyst |
| decision-making | value-of-information | decision-tree-analyst |
| decision-making | weighted-decision-matrix | prioriteringsmatris *(existing)* |
| decision-making | decision-journal | decision-journal |
| decision-making | reversibility-analysis | reversibility-analyst |
| decision-making | opportunity-cost | opportunity-cost-analyst |
| decision-making | robust-decision-making | robust-decision-making |
| decision-making | regret-minimization | robust-decision-making |
| decision-making | ooda-loop | ooda-loop |
| creativity-innovation | six-thinking-hats | perspective-rounds |
| creativity-innovation | scamper | scamper |
| creativity-innovation | triz | triz |
| creativity-innovation | lateral-thinking | lateral-thinking |
| creativity-innovation | reverse-brainstorming | lateral-thinking |
| creativity-innovation | analogical-reasoning | analogical-reasoning |
| creativity-innovation | concept-blending | analogical-reasoning |
| creativity-innovation | morphological-analysis | morphological-analysis |
| creativity-innovation | design-thinking | design-thinking |
| creativity-innovation | jobs-to-be-done | jobs-to-be-done |
| strategic-foresight | horizon-scanning | omvarldsanalys *(existing)* |
| strategic-foresight | weak-signal-detection | omvarldsanalys *(existing)* |
| strategic-foresight | scenario-planning | scenarioanalys *(existing)* |
| strategic-foresight | backcasting | scenarioanalys *(existing)* |
| strategic-foresight | wind-tunneling | scenarioanalys *(existing)* |
| strategic-foresight | three-horizons | three-horizons |
| strategic-foresight | futures-wheel | second-order-thinker |
| strategic-foresight | cross-impact-analysis | cross-impact-analysis |
| strategic-foresight | causal-layered-analysis | causal-layered-analysis |
| strategic-foresight | futures-triangle | causal-layered-analysis |
| strategic-foresight | strategic-assumption-testing | strategic-assumption-testing |
| problem-diagnosis | five-whys | rotorsaksanalys *(existing)* |
| problem-diagnosis | ishikawa-diagram | rotorsaksanalys *(existing)* |
| problem-diagnosis | fault-tree-analysis | rotorsaksanalys *(existing)* |
| problem-diagnosis | pareto-analysis | rotorsaksanalys *(existing)* |
| problem-diagnosis | problem-framing | problem-framing |
| problem-diagnosis | problem-tree-analysis | problem-framing, utredningsmetodik *(existing)* |
| problem-diagnosis | wicked-problems | problem-framing |
| problem-diagnosis | theory-of-constraints | theory-of-constraints |
| problem-diagnosis | cynefin | cynefin-analyst |
| problem-diagnosis | kepner-tregoe-problem-analysis | problem-specification |
| problem-diagnosis | a3-problem-solving | a3-problem-solving |
| learning-knowledge | feynman-technique | feynman-tutor |
| learning-knowledge | blooms-taxonomy | bloom-learning-designer |
| learning-knowledge | retrieval-practice | retrieval-practice |
| learning-knowledge | spaced-repetition | retrieval-practice |
| learning-knowledge | deliberate-practice | deliberate-practice |
| learning-knowledge | cognitive-load-theory | cognitive-load-reviewer |
| learning-knowledge | concept-mapping | concept-mapping |
| learning-knowledge | reflective-practice | reflective-practice |
| learning-knowledge | teach-back | teach-back |
| learning-knowledge | transfer-of-learning | transfer-of-learning |
| negotiation-collaboration | principled-negotiation | principled-negotiation |
| negotiation-collaboration | batna | principled-negotiation |
| negotiation-collaboration | zopa | principled-negotiation |
| negotiation-collaboration | interest-mapping | principled-negotiation |
| negotiation-collaboration | mutual-gains-approach | principled-negotiation, consensus-building |
| negotiation-collaboration | conflict-dynamics | conflict-dynamics |
| negotiation-collaboration | consensus-building | consensus-building |
| negotiation-collaboration | perspective-taking | perspective-taking |
| negotiation-collaboration | difficult-conversations | difficult-conversation-planning |
| organizational-thinking | double-loop-learning | double-loop-learning |
| organizational-thinking | organizational-culture | organizational-culture-analyst |
| organizational-thinking | principal-agent-theory | incentive-analysis |
| organizational-thinking | incentive-analysis | incentive-analysis |
| organizational-thinking | street-level-bureaucracy | street-level-bureaucracy |
| organizational-thinking | institutional-analysis | institutional-analysis |
| organizational-thinking | psychological-safety | psychological-safety |
| organizational-thinking | complexity-leadership | complexity-leadership |
| organizational-thinking | organizational-sensemaking | organizational-sensemaking |
| organizational-thinking | network-governance | network-governance |
| scientific-methods | hypothesis-design | hypothesis-design |
| scientific-methods | research-design-review | research-design-review |
| scientific-methods | triangulation | research-design-review, utredningsmetodik *(existing)* |
| scientific-methods | confounding-analysis | causal-reasoning-reviewer |
| scientific-methods | measurement-validity | measurement-validity |
| scientific-methods | sensitivity-analysis | sensitivity-analysis |
| scientific-methods | replication-and-reproducibility | replication-reviewer |
| scientific-methods | theory-of-change | effektutvardering *(existing)*, contribution-analysis |
| scientific-methods | realist-evaluation | realist-evaluation |
| scientific-methods | contribution-analysis | contribution-analysis |

Existing Swedish skills that method skills may refer to by id (do not duplicate them): `faktagranskning`, `kallkritik`, `evidensgradering`, `forskningsoversikt`, `utredningsmetodik`, `effektutvardering`, `statistisk-analys`, `enkatkonstruktion`, `intervjumetodik`, `tematisk-analys`, `konsekvensanalys`, `beslutsunderlag`, `riskanalys`, `risk-och-sarbarhetsanalys`, `rotorsaksanalys`, `prioriteringsmatris`, `scenarioanalys`, `omvarldsanalys`, `intressentanalys`, `workshopdesign`, `forandringsledning`, `processkartlaggning`, `kostnadsnyttoanalys`, `investeringsbedomning`, `nyttorealisering`, `verksamhetsuppfoljning`, `klarsprak`, `malgruppsanpassning`, `interaktivt-utbildningsmaterial`, `kompetensforsorjningsanalys`, `arbetsmiljoanalys`, `jamstalldhetsanalys`, `barnkonsekvensanalys`, `ai-riskbedomning`, `visuell-granskning`, `statistikvisualisering`, `visuella-diagram`.
