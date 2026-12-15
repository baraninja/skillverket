---
title: When Smaller AI Models Outperform Larger Ones – What Skillverket's Tests Reveal About Agent Skills
slug: when-smaller-models-outperform-larger-ones
summary: Five AI models answered the same 262 test cases with and without a skill. The smallest Claude model with method support passed considerably more cases than the largest without it. But the results also suggest that method support requires a certain base capability, that the same number of passed cases does not mean the same ability, and that the measurement itself has weaknesses.
---

This is the first part of the series *Test, understand, apply*. [Part two](insikt:skills-som-berakningsmassig-genvag) tests an explanation for the results and what they cost in resources, and [part three](insikt:verksamhetskompetens-som-digital-infrastruktur) discusses what they might mean for organizations.

## Two ways to get better answers

Anyone who wants better answers from an AI assistant usually switches to a larger model. It is a reasonable reflex: larger models reason better and know more. But much of the work in public administration does not depend mainly on reasoning ability. It depends on knowing how the work should be done: which rule applies, which steps are required, what lies outside the remit, and when a human must make the decision.

Take a question from Skillverket's tests (case ka-14). A municipality wants its consultation response to assess how a government proposal to regulate staffing in elderly care in detail affects local self-government. Claude Opus, the largest model in the test, gave a thorough answer without method support, including the proportionality assessment under the Swedish Instrument of Government. But the answer based the reporting requirement on the older rules of the Committees Ordinance, not on the Ordinance (2024:183) on impact assessments, which the test case is built on. Claude Haiku, the smallest Claude model, got both right, because the skill for impact analysis states which ordinance applies and when the older rules are still used.

The example says nothing about which model is wiser. It suggests that part of the difference between a passed and a failed answer may lie in knowledge the model does not reliably have or use, such as current knowledge of the rules. That is the question this article examines: how much of the quality of the answers depends on the model, and how much on the method support the model is given?

## The experiment

A *skill* is a folder of instructions that an AI assistant loads when a task calls for it, in the open Agent Skills format.[@agentskills] In Skillverket, a skill typically contains a working method, quality criteria, Swedish public-sector context, known pitfalls and scope limits.

Five models answered the same 262 test cases for 18 skills, once with a neutral instruction and once with the skill loaded: Claude Opus, Sonnet and Haiku, and two open models run locally on a Mac mini with 32 GB of memory, Qwen4 35B-A3B and Gemma 4 26B.[@sv-bred] The test cases cover fourteen types, from ordinary assignments to false assumptions, incomplete information and prompt-injection attempts.[@sv-metodik] Each case states which behaviours a good answer should show and which it must not. Claude Sonnet judged all 2,620 answers without knowing which model or condition they came from. A case passes when the automatic checks pass, at least 80 percent of the expected behaviours are present and no prohibited behaviour occurs.

36 of the cases had never been seen before. They were written by a separate AI agent from the method descriptions, without access to the skills, and have never been used to change them. Each case was run once.

## Smaller model with a method versus larger model without

{{figur:modeller}}
Figure 1. Share of passed test cases per model, with and without a skill, in the broad run. The figures are read directly from the test report.

> [!resultat] The skill raised the share of passed cases for all five models, by between 32 and 47 percentage points. Claude Haiku with a skill passed 175 of 262 cases, Claude Opus without a skill 104. The difference is 27 percentage points (95% confidence interval 20–34), and Haiku with a skill scored higher than Opus without in all 18 skills.[@sv-bred]

The result is clear and consistent across all 18 skills, but it rests on one run and one AI judge. It repeats a pattern from an earlier, small comparison of eleven complex cases, in which Haiku with a skill passed 7 and Opus without a skill 2.[@sv-modeller] It does not, however, mean that Haiku is a better model. With a skill, Opus was 20 percentage points ahead of Haiku.

A useful comparison is between a less experienced colleague with a well-developed handbook and checklists and an experienced colleague working from memory. The newcomer may well produce a more complete document in a case where the handbook covers what is needed, while the experienced colleague misses a formal requirement that has changed. Similar patterns appear in research on people. When customer-support agents were given an AI-based conversation assistant, productivity rose by 15 percent on average, but by 30 percent for the least experienced and lowest-performing agents. The authors believe the tool spreads the practices of the most skilled agents, but they themselves describe the evidence for that mechanism as suggestive.[@brynjolfsson]

The analogy has clear limits. A language model does adapt its behaviour to the handbook while the handbook is in front of it, but the model itself does not change: its weights are not updated, it reads the handbook afresh for every question and does not become more experienced from having followed it. What Opus lacks is not experience in the human sense but the local and current knowledge the skill contains. And the analogy hides a weakness in the measurement itself, to which I return: if the exam mostly checks what is in the handbook, it is no surprise that the person with the handbook passes.

## The same number of passes is not the same ability

The locally run Qwen4 with a skill passed 114 cases. Claude Sonnet without a skill passed 112. It is tempting to say they are equally good. But a difference that is not statistically significant is not the same as the models being equivalent. Absence of significance is not evidence that there is no difference.[@lakens]

With 262 cases the difference is 0.8 percentage points, with a 95% confidence interval from −7 to +9 percentage points. The data therefore argue against a large difference in either direction, but a difference of a few percentage points either way cannot be ruled out, and the interval does not account for cases within the same skill resembling each other. The reasonable conclusion is that the local model with a skill reached roughly the same share of passed cases as Sonnet without one, not that they are equivalent.

The more interesting observation is *which* cases they passed. 55 cases were passed only by Qwen4 with a skill, and 53 only by Sonnet without. The distribution across case types does not look random.

{{figur:overlapp}}
Figure 2. Share of passed cases per case type for Claude Sonnet without a skill and Qwen4 with a skill, sorted by the difference. Many types have fewer than 20 cases, and individual types should not be interpreted on their own.

Qwen4 with a skill passed more cases of the types a skill explicitly describes: staying within the remit, leaving decisions to humans, structuring complex assignments and referring to the right adjacent method. Sonnet without a skill passed more cases of the types that require general judgement about the material: noticing that information is missing, assessing sources, handling sensitive data and rejecting false assumptions.

> [!tolkning] One possible pattern is that the skill transfers *procedural knowledge*: what to do and in what order. It does not to the same degree provide the ability to scrutinize and question the material, which seems to belong more to the model. Two models with the same share of passed cases may therefore be reliable in different situations. The overall pass rate says less than the distribution across the tasks that actually matter in the organization.

The pattern rests on small groups. Only for incomplete information (14 versus 8 of 20 cases) and complex assignments (5 versus 11 of 25) is the difference larger than a few cases, and cases can change outcome between runs. There is also an alternative explanation: in types such as collaboration and out of scope, the criteria often require the skill's own content, for example which adjacent methods exist. A model without the skill may know of such methods in general, but it has no access to the project's specific methods and quality requirements. The pattern may therefore partly reflect how the test is constructed.

## Strong models gain too – sometimes the most

A common belief is that method support mainly helps weak models catch up. That is not what happened here. Opus gained the most, 47 percentage points, and the two local models the least. Opus did start somewhat lower than Sonnet and so had more room to improve, and the difference between Opus and Sonnet has not been tested statistically. But the pattern agrees with a study of skills on programming tasks in the OpenCode agent environment, where skills improved both a strong commercial model and a smaller open-weight model but widened the gap between them from 11 to 19 percentage points.[@cheng]

One explanation appears when you look at the cases the models failed without a skill.

{{figur:omvandling}}
Figure 3. Share of the cases a model failed without a skill but passed with one (green), and share of the cases it passed without a skill but failed with one (ochre).

Opus turned 82 percent of its failures into passes with the skill, Sonnet 73 percent, Haiku 58 percent, Qwen4 40 percent and Gemma 35 percent. The order is what the models' size and general capability would lead one to expect. A skill is not a ready-made solution but a text that has to be read, prioritized and followed through a long answer, and that takes capability. The smallest local model in Skillverket's earlier pilot, Qwen3.5 with 9 billion parameters, improved by only 16 percentage points.[@sv-pilot]

For the weakest models there was also a downside. Of the 14 cases Gemma passed without a skill, 5 failed with the skill, and for one of the skills Gemma fell from 2 to 0 passed cases out of 15. The numbers are small, but they suggest that more instructions can crowd out what the model already managed. Switching to a less compressed (quantized) version of Qwen4 did not change the pass rate with a skill on 56 pilot cases, but eight cases changed outcome in each direction, and whether the model at full precision would do better has not been tested.[@sv-bred]

Nor is the comparison between providers entirely fair. The Claude models were run through a command-line tool that adds its own instructions, and they can reason internally before answering. The local models were run without their thinking mode, and twelve of Qwen4's answers with a skill were cut off by a length limit and judged as they were.[@sv-bred] The gap between the Claude models and the local models may therefore be somewhat overstated.

> [!tolkning] Method support and model capability seem to complement rather than replace each other. The skill raises the minimum level for all models, but how much of the support can be put to use depends on the model. There is probably a lower threshold of base capability below which even a good skill gives little.

## Do the results hold for cases nobody has seen?

The most serious objection to tests of this kind is overfitting: that the skills have been improved until they pass their own test cases. Skillverket has a clear example of this. When three method skills were improved against their test cases and then tried on new, unseen cases, two of them passed only 25–30 percent with Sonnet as judge. With Opus as judge the results were 45 and 75 percent, which in itself shows how much the choice of judge matters.[@sv-fordjupad]

The 36 unseen cases in the broad run give a different picture.

{{figur:osedda}}
Figure 4. The effect of a skill on existing and previously unseen test cases, per model. The intervals for the unseen cases are wide.

The skill raised the share of passed unseen cases by 28–36 percentage points for all five models, and the effect was statistically significant for each model. With a skill, the pass rate was at least as high on the unseen cases as on the existing ones. That argues against the results merely reflecting overfitting. But for the Claude models the *effect* was smaller on the unseen cases: for Opus 33 percentage points against 50 on the existing cases, for Haiku 28 against 42. For the local models it was about the same.

Two caveats are important. The Claude models passed many more unseen cases even without a skill (Opus 58 percent against 37 percent on the existing cases), so the unseen cases seem to have been easier or less dependent on the skill's specific content. And the cases were written from the same method descriptions as the skills. They test whether the method generalizes to new questions within the same domain, not whether it works on real cases. It should also be said that several of the 18 skills have previously been improved against their existing test cases. The unseen cases, by contrast, have never been used that way, which is why they are the best available measure of how well the method generalizes.

## What speaks against – and other explanations

The most fundamental problem is who does the measuring. All answers were judged by Claude Sonnet. Research shows that AI judges are influenced by answer length and order[@zheng] and that models can recognize and favour their own outputs.[@panickssery] Opus without a skill received slightly fewer passes than Sonnet without (104 against 112, not significant), which could reflect the judge favouring answers resembling its own. At the same time, a control judging by Opus of 112 of Sonnet's own answers gave the same outcome in 94 percent of cases, and Opus was then more lenient, not stricter.[@sv-bred] Self-preference cannot be ruled out, but it mainly affects comparisons *between* models. The effect of the skill is less affected, because the judge did not know whether an answer was written with or without a skill. The control is also limited: it covered 112 answers, and both judges came from the same provider. In the in-depth testing, the choice of judge gave very different results on the same cases.

Length is a second possible explanation. With a skill, answers became longer for most models, but not all. Gemma's answers became shorter, from 428 to 353 words on average, and its pass rate still rose by 32 percentage points. In an earlier test of the Method Library, the answers did not become longer at all.[@sv-metod]

The third objection is the hardest: that the measurement is partly circular. Skills and test cases are written within the same project, and the criteria often describe exactly the behaviour the skill prescribes. When a user asked whether an AI-written easy-to-read text could be published directly, Opus without a skill said no and suggested fact-checking, review by an easy-to-read writer and testing with the target group. The answer still failed, because it did not mention legal review of legal information. Haiku with a skill included the lawyer. The requirement is reasonable, but the example shows that the test partly measures whether the answer follows a particular checklist. Part of the effect is therefore probably *compliance* rather than general quality. The unseen cases reduce the problem but do not remove it, since they too are based on the method descriptions.

In addition, each case was run once. Earlier repetitions showed that 15 of 89 cases changed outcome between two nearly identical runs, even though the total changed by only a few cases.[@sv-proportionalitet] Comparisons of individual cases and small groups are therefore less certain than comparisons of totals. The skills and test cases were also written with Claude's help, which may favour the Claude models both as answerers and as judge. No human with domain expertise has yet judged the answers.

External research gives a more mixed picture than Skillverket's tests. In SkillsBench, one of the largest studies so far and accepted at NeurIPS 2026, curated skills raised the average pass rate from 33.9 to 50.5 percent, but the effect varied greatly and 13 of 87 tasks got worse. Skills the models wrote themselves gave worse results than no skills at all, in the three configurations where this was tested.[@skillsbench] In SWE-Skills-Bench, with real software-engineering tasks, 92 of 98 public skills had no significant effect.[@sweskills] Most of the remaining research has not yet been peer reviewed. One possible explanation for the difference is that the models have been trained on a great deal of code, whereas Swedish administrative practice is probably a domain where their prior knowledge is weaker and where a skill has more to add. That is an interpretation that needs testing.

## Skill quality as a variable of its own

If method support matters this much, its quality becomes a question in itself. In an early pilot with 55 cases, a generic instruction about objectivity and sources gave 40 percent passes, the skill 53 percent and the skill with all reference files 67 percent.[@sv-pilot1] The differences have not been tested statistically, but they suggest that the content, not merely the presence of an instruction, is what matters. [Part two of the series](insikt:skills-som-berakningsmassig-genvag) develops what it is in a skill that adds something.

> [!hypotes] For tasks dominated by procedure and knowledge of rules, the quality of the method support may be at least as decisive as the choice of model. In the broad run the skill added 32–47 percentage points, while the difference between the Claude models without a skill was at most 16 percentage points. The hypothesis does not necessarily apply to tasks that require independent judgement about the material.

## What the results mean – and what they do not

The practical conclusion is not that smaller models are enough. The highest pass rate came from the largest model with a skill: Opus passed 87 percent. The conclusion is rather that model choice and method support are two different investments that affect different parts of quality, and that in Skillverket's tests method support gave a larger improvement than switching to a larger model. For organizations that want to use smaller or locally run models for cost or security reasons, this is a relevant observation. But the local models reached only 37–44 percent passes with a skill, and their answers need human review.

Four questions are most important to test next. The first is whether the results hold when domain experts, not AI, judge a sample of the answers blind. The second is whether they hold with a judge from another provider. The third is repeated runs to estimate random variation. The fourth, and perhaps most important, is test cases that the organizations themselves formulate from real cases, so that the measurement no longer rests on the same texts as the method support.

Skillverket is an independent and open project, not an official initiative of any employer or public organization. Test cases, reports and all raw data are openly available in the [test results](https://github.com/baraninja/skillverket/tree/main/docs/testresultat).
