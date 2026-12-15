---
title: Agent Skills as Computational Shortcuts – When AI Needs to Do Less to Achieve More
slug: agent-skills-as-computational-shortcuts
summary: A skill can give an AI agent ready-made procedural knowledge it would otherwise have to work out for itself. That may save tokens, time and steps – but research shows that skills increase resource use just as often. This article examines the hypothesis and proposes how to test it.
---

This is the second part of the series *Test, understand, apply*. [The first part](insikt:nar-mindre-modell-overtraffar-storre) showed that skills sharply increased the share of passed test cases in Skillverket's tests. This part discusses one possible explanation: that a skill works as a *computational shortcut*. The term is used as a teaching image, not as an established scientific mechanism.

## The problem: AI often has to reinvent the workflow

When an AI agent gets a task without method support, it has to work out for itself what the task requires, choose an approach, look for relevant knowledge, plan the steps, carry them out and check the result. If the first attempt falls short, it starts again.

An experienced caseworker does not work like that. They already know how a decision memo should be structured, which checks are required and which pitfalls are common. That knowledge was acquired once and is then used again and again.

{{figur:arbetsprocess}}
Figure 1. An agent's work process without and with a skill. Conceptual illustration – the number of steps is not measured.

## Model capability is not the same as resource budget

A powerful model with a generous budget can often manage anyway: it has broad knowledge and can reason its way to a sensible method. In practice, though, AI agents often work with limited resources: a token budget, a context window, a time limit or a cap on tool calls. A smaller model also has less prior knowledge to reason from.

> [!hypotes] Skills compensate not only for limited model capability, but also for limited time, context length, token budget and number of permitted operations. If the choice of method, the priorities and the quality criteria are already in the skill, more of the budget can go to the task itself.

{{figur:budget}}
Figure 2. How a limited budget might be allocated without and with a skill. Hypothetical illustration with invented shares.

## The skill as reusable procedural knowledge

A skill contains what psychology calls *procedural knowledge*: knowledge of how something is done. In Skillverket it consists of method steps, decision rules, priorities, quality criteria, common pitfalls, scope limits and sometimes templates and scripts.

That models can change their behaviour based on instructions in their context, without any training, was shown early in research on language models.[@brown] Studies of task decomposition show that a task broken into the right sub-steps can be solved with far fewer examples than otherwise.[@zhou]

Cognitive science has a related idea, *amortized inference*: reusing the results of earlier computation instead of starting from scratch. It is an analogy, not the same mechanism. The closest concrete example in AI research is Microsoft's SkillOpt, where a skill is improved automatically in a training phase costing 21–214 million tokens. The finished skill is 300–2,000 tokens and adds no extra model calls in use.[@skillopt] The cost is paid once, up front.

## What research says about quality and resource use

Research supports the view that skills often improve quality. The evidence that they reduce resource use is weaker and mixed.

- **Both more and less.** In SkillsBench, token use with skills fell for some models and rose sharply for others. The authors write that skills "do not move token usage in a single direction". Cost per run fell for the most expensive models and rose for the cheapest. Time was broadly unchanged, but the slower half of the configurations became faster.[@skillsbench]
- **Fewer steps with workflow memory.** Agent Workflow Memory, which reuses workflows from earlier tasks, solved more web tasks in an average of 5.9 steps instead of 7.9.[@awm] This is the clearest peer-reviewed evidence of fewer steps, but it does not concern the SKILL.md format.
- **A long skill up front costs.** When the whole SKILL.md was inserted at the start of every web development session, the share of solved tasks fell by 1.3–4.2 per cent and token cost rose by 72–394 per cent. Only 17–36 per cent of skill–project combinations improved.[@signal]
- **Shorter is not always cheaper.** A study of cost-aware rewriting found that a heavily shortened skill can make the agent *more* expensive, because it loses the brief pointers that prevent needless exploration and debugging.[@skillremember]
- **Focused context helps.** Models make poorer use of information in the middle of a long context,[@liu] and a company report shows that short, focused input gives better results than full input.[@chroma] This supports loading skills only when needed.

> [!notera] No study we have found tests skills against explicit limits on the number of operations or tool calls. That part of the hypothesis is untested. Research showing that smaller models can match larger ones with more inference-time compute also holds only under specific conditions, such as maths problems of moderate difficulty.[@snell]

### What Skillverket's own tests show

> [!resultat] In the broad run with 262 cases per model, Claude Sonnet read about ten times as many tokens with a skill, and each answer took slightly longer (13.5 vs 11.4 seconds). But because far more cases passed, the cost *per passed case* fell: from 3,385 to 2,091 generated tokens, from 27 to 16 seconds and from 0.041 to 0.027 dollars in estimated cost. For Opus, the time per passed case halved, and for the local models Qwen4 and Gemma it fell to about a quarter (from 193 and 327 seconds respectively to 49).[@sv-bred]

The gain therefore comes mainly from more answers being usable, not from each answer being cheaper. This is a result from 56 cases per condition and should be read with caution.

Answer length shows the same duality. In the Sonnet evaluation of 92 skills, answers were on average 55 per cent longer with a skill (467 vs 725 words).[@sv-sonnet] In the Method Library they were no longer at all.[@sv-metod] When a proportionality rule was introduced, answers to simple questions shrank from 297 to 212 words, and the share passed rose from 39 to 84 of 92.[@sv-proportionalitet]

Where the content sits also matters. In the earliest pilot, a generic instruction gave 40 per cent passed, SKILL.md 53 per cent and SKILL.md with all reference files 67 per cent.[@sv-pilot1] When core content in the seven weakest skills was moved from reference files into SKILL.md, the pass rate rose from 48 to 90 per cent – but the shared principles changed at the same time, so the effects cannot be separated.[@sv-forbattring] A rule against over-elaborating answers worked only once it was moved from the end of the instructions into the core rules.[@sv-fordjupad]

## Why this may matter especially in Microsoft 365 Copilot

Many organizations use AI through Microsoft 365. There, users have limited control over resources, and conditions differ between products:

- **Microsoft 365 Copilot Chat:** users with Microsoft Copilot (Premium) can upload their own skills. Microsoft recommends keeping SKILL.md under 20,000 characters. Users can choose between Auto, Quick response and Think deeper, but not a specific model. Scripts run without network access.[@ms-chat]
- **Agent Builder:** an agent can have at most eight skills, and SKILL.md *must* be under 20,000 characters. The agent's own instructions are capped at 8,000 characters – Microsoft presents skills as a way to provide longer guidance without degrading instruction-following.[@ms-builder]
- **Copilot Studio:** the developer chooses the model. Each model response has a five-minute timeout, and all content must fit in the model's context window.[@ms-studio]

None of the products documents user control over token budgets or the number of tool calls.

> [!hypotes] When users cannot choose a larger model or give the agent more time, a well-written skill may be one of the few ways to improve results. This is untested: Skillverket's skills have not yet been functionally tested in Microsoft 365 Copilot.

The limits already affect Skillverket. The skill for decision memos is 20,465 characters long and is therefore left out of the Microsoft 365 packages until it is shortened.

## When skills become a burden

A skill costs context and can steer the agent wrong. Research points to several risks: skills that prescribe a heavy pipeline where a simple solution would do, skills that displace the model's own better strategy,[@skillsbench] and skills that turn checklists into mandatory extra work.[@signal] Self-written skills performed worse than no skill at all.[@skillsbench]

In Skillverket's tests, over-elaboration was the most common weakness: answers that were too long for simple questions, or that proposed too many changes when the input was already sound.

{{figur:budgetkurva}}
Figure 3. Hypothetical relationship between resource budget and quality. The curves are invented to illustrate the hypothesis, not measured data.

## How the hypothesis can be tested

Skillverket's test engine can be extended to test the hypothesis:

1. **Budget variants.** The same tasks run under different caps on generated tokens, context window, time and – in agent environments – number of tool calls. The hypothesis predicts that the skill's advantage *grows* as the budget shrinks.
2. **Resource use per passed task** as a key metric: tokens, time, memory and cost divided by the number of passed cases, reported alongside the pass rate. Research on AI agents has made a similar case for always reporting cost together with accuracy.[@kapoor]
3. **Ablation tests.** Parts of the skill are removed one at a time – method steps, decision rules, quality criteria, pitfalls, examples – to see what actually adds value.
4. **Length-matched control.** An irrelevant text of the same length as the skill shows how much of the effect is simply due to more context.

## Implications for how skills should be designed

> [!tolkning] If the hypothesis holds, skills should be short, focused and contain what the model cannot work out on its own: decision rules, scope limits, quality criteria and known pitfalls. General knowledge the model already has adds cost but not value.

Practical lessons already supported by tests: put the most important content in SKILL.md rather than in reference files, build in proportionality so simple questions get short answers, and give the skill a clear scope. That skills save resources in general has not been shown. It is a hypothesis that needs testing.

Skillverket is an independent, open project, not an official initiative of any employer or public organization. [The third part of the series](insikt:verksamhetskompetens-som-digital-infrastruktur) discusses what the results may mean for organizations.
