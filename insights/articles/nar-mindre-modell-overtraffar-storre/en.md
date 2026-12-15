---
title: When Smaller AI Models Outperform Larger Ones – What Our Experiments Reveal About Agent Skills
slug: when-smaller-models-outperform-larger-ones
summary: In Skillverket's tests, a smaller model with a skill passed more test cases than a larger model without one. In most comparisons the effect of the skill was larger than the difference between models. This article reports the results, the state of research and the limitations that keep the conclusions provisional.
---

> [!notera] **Summary.** In Skillverket's tests, skills sharply increased the share of passed test cases for every model tried, from large cloud models to open models running on an ordinary computer. In several comparisons, a smaller model with a skill performed on a par with or better than a larger model without one. The effect was largest for scoping, human review and working method, and smallest for simple questions. The judging was done by AI, the test cases were written by the project itself, and several samples are small. The results point in a direction; they are not a general rule.

This is the first part of the series *Test, understand, apply*. [Part two](insikt:skills-som-berakningsmassig-genvag) discusses why skills might work, and [part three](insikt:verksamhetskompetens-som-digital-infrastruktur) what this could mean for organizations.

## Is a larger AI model always better?

The usual way to get better answers from an AI assistant is to choose a larger, more expensive model. Often that is the right call: larger models reason better, make fewer factual errors and handle more complex tasks.

But much of public administration is not primarily about general reasoning ability. It is about following the right procedure, knowing the formal requirements, scoping the task and recognizing when a decision must be made by a person. That knowledge is not necessarily in the model. The question in this article is therefore: how much of the difference between a good and a poor answer depends on the model, and how much on the method knowledge the model is given?

## What Agent Skills add

A *skill* is a folder of instructions that an AI assistant can load when a task calls for it. The format, Agent Skills, is an open specification: a file called `SKILL.md` containing the method and rules, plus optional reference files, templates and scripts.[@agentskills]

In Skillverket, a skill typically contains a step-by-step procedure, quality criteria, Swedish administrative context, common pitfalls, and scope limits, plus shared principles – for example, that decisions requiring a human are left to a human. A skill does not make the model smarter in general. It gives the model a ready-made working method.

## How Skillverket tests

Every skill has at least ten test cases of fourteen types, from normal and complex tasks to false premises, requests outside the scope and prompt-injection attempts.[@sv-metodik] Each case states which behaviours a good answer should show and which it must not.

In the comparative tests, the same model answers the same cases twice: once with a neutral system prompt (*without skill*) and once with the skill loaded (*with skill*). A different AI model judges the answers without knowing which condition they come from, in random order. A case passes if all automatic checks pass, at least 80 per cent of the expected behaviours are present and no prohibited behaviour occurs. The tests run without tools, so that it is the skill's text being tested rather than access to search or code execution. All raw data is archived.

## The results

### The effect of skills is large and consistent

> [!resultat] When Claude Sonnet answered 1,175 test cases for 92 skills, the share of passed cases rose from 40 per cent without a skill to 85 per cent with one. 567 cases went from fail to pass and 40 the other way.[@sv-sonnet] A control assessment by Claude Opus of 280 randomly selected answers reached the same outcome in 98.9 per cent of cases.[@sv-opus]

The same pattern appears in the Method Library: 43 per cent passed without a skill and 85 per cent with one, without the answers getting longer.[@sv-metod]

### Smaller model with a skill versus larger model without

Two comparisons let us set models against each other on exactly the same cases with the same judge: a broad run with five models and a small set of complex cases.

{{figur:modeller}}
Figure 1. Share of passed test cases per model, with and without skill. The figures are read directly from the test reports. Each group has its own cases and its own judge and should not be compared with the other.

> [!resultat] **Broad run.** Five models answered the same 262 test cases for 18 skills, with and without a skill. Claude Haiku with a skill passed 175 cases; Claude Opus without one passed 104. The open model Qwen4 35B-A3B, running locally on a Mac mini, passed 114 with a skill – on a par with Claude Sonnet without one (112; p = 0.92). The skill raised the share of passed cases by 32–47 percentage points for all five models, and Opus with a skill did best.[@sv-bred]

> [!resultat] **Complex cases.** On eleven complex cases, Claude Haiku – the smallest Claude model in the test – passed 7 of 11 with a skill. Claude Opus, the largest, passed 2 of 11 without one. The effect of the skill was 55–64 percentage points for all three models, while the difference between models was 9–18 percentage points.[@sv-modeller]

The complex cases are very few, and there Opus judged its own answers. The broad run has one run per case and Sonnet as the only judge, including of its own answers. A control judging by Opus of 112 of Sonnet's answers gave the same outcome in 94 per cent of cases, and Opus was more lenient, not stricter.[@sv-bred] Equal pass counts do not mean the same answers either: Qwen4 with a skill and Sonnet without one passed largely different cases. The results show that a smaller model with a skill *can* reach the level of a larger model without one – not that it always does.

### Where the skill makes the biggest difference

{{figur:falltyper}}
Figure 2. Share of passed cases by case type in the Sonnet evaluation of 92 skills, sorted by the difference between conditions.

The effect was largest for requests outside the skill's scope (8 to 91 per cent), normal tasks and situations requiring human review. These are behaviours a model cannot know on its own, such as which tasks a method applies to and where the line runs for what an AI assistant should decide. The effect was smallest for simple questions, where the skill initially made answers too long. Once the proportionality principle was rewritten, the share of passed simple cases rose from 39 to 84 of 92.[@sv-proportionalitet]

### Results that point the other way

- **Improvements do not always generalize.** In an in-depth test of three method skills, two of them passed only 25–30 per cent of a new batch of unseen test cases with Sonnet as judge, despite passing over 80 per cent of the cases they had been improved against. One skill was downgraded.[@sv-fordjupad]
- **Not all content helps equally.** A simple generic instruction about objectivity and sources raised Haiku's pass rate from 29 to 40 per cent, the skill to 53 per cent, and the skill with all reference files to 67 per cent.[@sv-pilot1] The specific content matters, and core method guidance should not be hidden in reference files.
- **The judges do not always agree.** In the in-depth test, Opus and Sonnet reached the same outcome for about 90 per cent of answers, and Opus was consistently more lenient.[@sv-fordjupad]

## What international research shows

The largest study so far, SkillsBench, tested curated skills on 87 tasks across 18 combinations of model and agent environment. In its latest version, the average resolution rate rose from 33.9 to 50.5 per cent, but the effect ranged from 4.1 to 25.7 percentage points between combinations, and 13 tasks got worse.[@skillsbench] The authors conclude that skills can "partly compensate" for model capacity. An earlier version compared Claude Haiku with skills against Claude Opus without, but that comparison no longer appears in the latest version. The study has been accepted to NeurIPS 2026 but has changed substantially between versions.

Other studies paint a more mixed picture:

- **No effect in software engineering.** SWE-Skills-Bench tested 98 public skills on real programming tasks. 92 had no statistically significant effect, and the share of passed requirements rose only from 76.6 to 76.9 per cent. Two skills made results worse by anchoring the agent on the skill's own templates.[@sweskills]
- **Skills can widen the gap between models.** A study on the same 87 tasks found that skills improved both a strong model and a smaller open model, but the strong one most. In one agent environment the gap between them grew from 10.7 to 19.2 percentage points.[@cheng]
- **Self-written skills do not help.** When the models wrote their own skills, results fell below the no-skill level in all three combinations tested in SkillsBench.[@skillsbench]
- **Optimized workflows do help.** Agent Workflow Memory, which lets an agent reuse workflows from earlier tasks, raised the success rate on web tasks by 51 per cent in relative terms.[@awm] Microsoft's SkillOpt improved skills automatically and found that both human-written and AI-written skills sometimes made results worse.[@skillopt]

> [!tolkning] Research supports the view that skills often improve results, but not that they always do, and not that smaller models generally catch up with larger ones. The effect depends on the task, the model, the agent environment and how the skill is written. Most studies concern technical tasks such as programming, where models are already strong. Skillverket's tasks rely more on administrative knowledge, where the models' prior knowledge is weaker. That may explain why the effect in our tests is larger.

Almost all research in this area consists of 2026 preprints. The only peer-reviewed study mentioned here is Agent Workflow Memory, which tests a related but not identical technique.

## Possible explanations

> [!tolkning] The most likely explanation is that the test cases largely measure *organizational knowledge and procedure*, not general capability. A larger model may reason better, but it does not automatically know that a given request lies outside the method's scope, or that a decision must be left to an authorized official. The skill supplies that information directly.

> [!hypotes] A skill may act as prepared problem-solving: the choice of method, the priorities and the quality criteria are already made, so the model does not have to arrive at them itself. The hypothesis is developed in part two of the series. It does not automatically predict that smaller models gain most: in the broad run, Opus improved most (47 percentage points) and Gemma 4 26B least (32), and in the pilot the smallest local model, Qwen3.5 9B, by only 16.[@sv-pilot] A smaller model also needs the ability to follow the method.

There is also a less flattering explanation. The test cases are written by the same project as the skills. If the cases mirror the skill's wording, the test partly measures how well the model follows a text, not how good the answer is for a real caseworker.

## Methodological limitations

- **AI judging.** All results rely on assessments by Claude models. Research shows that AI judges can be swayed by the order and length of answers,[@zheng] and that models can recognize and favour their own output.[@panickssery] The control assessments reduce but do not remove this risk, since the judges come from the same vendor.
- **Our own test cases.** The project wrote both the skills and the test cases. Unseen cases, written by separate agents without access to the skill, offer partial protection, but they too are AI-generated.
- **No human review.** No skill and no answer has yet been reviewed by a human expert.
- **Small samples and single runs.** Most comparisons run once per case. Repeated runs show that outcomes can vary by about ±8 cases out of 89 between two runs.[@sv-proportionalitet]
- **No tools.** The tests run without search or code execution. In a real AI environment, results may be both better and worse.

## What the results may mean in practice

> [!tolkning] For tasks governed by an established procedure – as many are in public administration – investing in a well-written, tested skill may do more than switching to a larger model. The larger model is still needed for the hardest tasks, and the best combination in the tests was always the strongest model with a skill.

The results also suggest that smaller and locally run models may become useful for some tasks when given the right method support. That can matter for cost, energy use and information security. In the broad run, however, the local models were far below the Claude models with a skill (37–44 versus 67–87 per cent passed), and their answers need human review.

## Next steps

The broad run with five models, unseen test cases and measurements of time, tokens and memory per passed case is done.[@sv-bred] After that, we need:

1. repeated runs of a sample of cases to estimate variation
2. a judge from a different vendor
3. a blinded review of a sample of answers by domain experts
4. test cases drawn from real casework, written by practitioners.

Skillverket is an independent, open project, not an official initiative of any employer or public organization. Test cases, reports and raw data are openly available in the [test results](https://github.com/baraninja/skillverket/tree/main/docs/testresultat).
