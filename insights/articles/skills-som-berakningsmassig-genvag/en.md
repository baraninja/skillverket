---
title: Agent Skills as Computational Shortcuts – What Method Support Costs and What It Saves
slug: agent-skills-as-computational-shortcuts
summary: A skill contains procedural knowledge that an AI model would otherwise have to work out for itself. In Skillverket's tests, each answer with a skill required more tokens in total and more time, but per passed answer both the generated text and the time fell. This article sorts out which resources are involved, separates what has been measured from what is still a hypothesis, and discusses when a skill becomes a burden.
---

This is the second part of the series *Test, understand, apply*. [The first part](insikt:nar-mindre-modell-overtraffar-storre) showed that skills sharply raised the share of passed test cases for five different AI models. This article tests an explanation: that a skill works as a *computational shortcut*. The phrase is a teaching image, not an established scientific mechanism, and the results show that the image needs to be made more precise.

## Work that has already been done

When an AI model is given a task without method support, it has to work out what the task requires, choose an approach, recall the relevant rules, plan, carry out the work and check the result. Much of this has already been done by someone else, many times, in organizations that have solved the same kind of task. A skill makes use of that work. The choice of method has been made, the planning is structured into steps and the quality assurance is formulated as criteria, before the model has even seen the question.

{{figur:arbetsprocess}}
Figure 1. An agent's working process without and with a skill, as the hypothesis describes it. Conceptual illustration – the number of steps has not been measured, and in the measurements each answer with a skill was usually longer, not shorter.

This is what psychology calls *procedural knowledge*: knowledge of how something is done, as opposed to knowledge of what is true. That language models can change their behaviour based on instructions in the context, without new training, is well established,[@brown] and studies of task decomposition show that a task broken into the right sub-steps can be solved considerably better.[@zhou] Cognitive science has a related idea, *amortized inference*: reusing the results of earlier computation instead of starting from scratch, rather as an experienced case officer recognizes a type of case instead of reasoning it out from first principles. The closest concrete example in AI research is Microsoft's SkillOpt, where a skill is improved automatically in a training phase costing 21–214 million tokens. The finished skill is roughly 400–2,000 tokens and is then used without the optimization having to be repeated.[@skillopt] The cost is paid once, in advance.

The question is what the shortcut actually saves. The answer depends on which resource you mean.

## Six things that are often confused

In discussions of AI and resources, the words capacity, budget and cost are often used as if they meant the same thing. They do not, and the difference determines whether a skill helps.

*Model capability* is what the model can do: knowledge and reasoning ability fixed when the model was trained. A skill does not change capability, but it can compensate for some of what the model does not know.

*Context budget* is how much text the model can take in at once: instructions, skill, material and conversation. A skill *consumes* context. In Skillverket's tests, the skill and the shared principles added between 4,400 and 9,500 input tokens per question.[@sv-bred]

*Compute budget* is the computation the model performs. It is consumed both when the model processes its input, such as instructions and skill, and when it generates its answer, including hidden reasoning that never appears. Processing input is faster per token, but it is not free. Here computation is measured indirectly, through the number of input and generated tokens. Research on test-time compute shows that more reasoning while answering can in some cases yield as much as a larger model.[@snell] It is in generation that the shortcut could save the most, if the model needs to reason less to find the right method.

*Execution time* is how long the user waits. It depends on both input and generated tokens and on the hardware.

*Operations and tool calls* are how many steps an agent takes: searches, file reads, code execution. The tests were run entirely without tools, so this has not been measured.

*Quality per unit of resource* is what ultimately matters to whoever pays: how much usable output you get for a given input.

## What the measurements show

In the broad run, five models answered the same 262 test cases with and without a skill, and for each answer the input and generated tokens, time and, for the Claude models, estimated cost were recorded.[@sv-bred]

Per answer, the work became *greater* with a skill. Claude Sonnet read on average 7,182 tokens instead of 744 and generated 1,732 instead of 1,447, and each answer took 13.5 seconds instead of 11.4. The pattern is the same for the other Claude models. Only Gemma generated fewer tokens per answer with a skill. There is also an indication that the skill did not reduce the models' hidden reasoning. The Claude models generated four to five tokens per visible word, against about two for the local models, which may indicate hidden reasoning, though the difference could also reflect how the models split Swedish text into tokens. With a skill, the ratio was unchanged for Opus and rose slightly for Sonnet and Haiku. This is an interpretation of indirect data, but it argues against the simplest version of the hypothesis, that the model "thinks less" when it has a method.

Per *passed* answer, the picture is different.

{{figur:resurser}}
Figure 2. Resource use per passed test case without and with a skill: generated tokens, total tokens (including instructions and skill) and time. Each panel has its own scale. Lower is better.

> [!resultat] With a skill, generated tokens per passed case fell for all five models, for Sonnet from 3,385 to 2,091 and for Gemma from 15,830 to 1,942. Time per passed case also fell for all of them, for Qwen4 to about a quarter and for Gemma to about a seventh. But counted in *total* tokens, including the text of the skill, use per passed case rose for the Claude models: for Sonnet from 5,125 to 10,763. Estimated cost per passed case nevertheless fell for Opus and Sonnet (for Sonnet from 0.041 to 0.027 dollars) and was roughly unchanged for Haiku.[@sv-bred]

That time and cost per passed case fell even though total tokens rose is mainly a matter of the denominator. For Sonnet, the estimated cost per answer rose by about 30 percent, but the number of passed answers nearly doubled. The increase per answer was not larger because input tokens are cheaper and faster to process than generated ones, and text that recurs in every question can be cached. The costs are the estimates reported by the command-line tool, not invoiced amounts.

So the shortcut looks different from what one might expect. The model does not do less per answer. It produces *fewer failed answers*, and therefore less is used per passed answer. If a failed answer is lost work, and someone has to ask again, revise or redo it, the cost per passed result is the relevant measure. Actual retries, however, have not been tested: how many new questions a failed answer leads to, and what they cost, is not part of the measurements.

That measure has a weakness that should be stated plainly: it assumes that a failed answer has no value and that a passed answer is finished. In reality an almost-passed answer can be useful, and even a passed answer has to be read and checked by a person. The cost of that review is not included in any of the figures.

## Which budget binds?

The measurements lead to a conclusion more important than any single number: whether a skill is a shortcut depends on which resource is scarce.

In Skillverket's tests, resource limits were not varied systematically as an experimental variable. Technical limits did exist, however. The local models had a cap of 4,000 generated tokens per answer, and twelve of Qwen4's answers with a skill, and two without, were cut off by that cap. Gemma ran with a context length of 32,768 tokens, and the Claude models with the command-line tool's own limits, under which no answer was cut off. What has been observed, then, is resource use per passed result under fixed limits that were sufficient for most answers. How a skill performs when a resource is deliberately made scarce is a hypothesis that remains to be tested, but the measurements make it possible to state it precisely.

If *generation or time* is the constraint, for example a local model on an ordinary computer where every generated token takes time, the measurements suggest the skill can be a shortcut, since it reduced both generation and time per passed answer. If *context* is the constraint, the skill instead costs space, and a long skill can crowd out material that is needed. If *money* is the constraint, the outcome depends on the pricing model. With per-token pricing and caching, the estimated cost per passed answer was lower for two of the three Claude models and roughly unchanged for the third. No monetary cost has been calculated for the local models, and with pricing that charges for every input token without a discount the calculation could look different. And if the *number of operations* is the constraint, there are as yet no measurements.

## Microsoft 365 Copilot and other constrained environments

Many organizations use AI through Microsoft 365, where the user has limited control over both model and resources. The conditions differ between products and should not be confused. In Microsoft 365 Copilot Chat, users with Microsoft Copilot (Premium) can upload their own skills, and Microsoft recommends keeping SKILL.md under 20,000 characters. Scripts run without network access, except during browser use.[@ms-chat] The user can choose between modes such as Auto, Quick response and Think deeper. No documentation could be found stating that the user can choose a specific model.[@ms-copilot] In Agent Builder, an agent can have at most eight skills, each SKILL.md *must* be under 20,000 characters, and the agent's own instructions are limited to 8,000 characters. The eight-skill limit explicitly applies to Agent Builder and the Agents Toolkit; other development routes have their own limits.[@ms-builder] In Copilot Studio the developer chooses the model, and in the web app and Teams each individual stream of model responses has a five-minute timeout that cannot be changed.[@ms-studio] Nor could any documentation be found stating that the user in any of the products can control the token budget or the number of tool calls.

Here it is above all context that is explicitly limited, and the limit already affects Skillverket: the skills for official memoranda and for public access and secrecy are just over 20,400 characters long and are therefore excluded from the Microsoft 365 packages until they have been shortened.

> [!hypotes] In environments where the user cannot choose a larger model or give the agent more time, a well-written skill may be one of the few ways to improve the result. At the same time, the length limits mean that every section of a skill must earn its place. None of this has been tested: Skillverket's skills have not yet been functionally tested in Microsoft 365 Copilot, and the measurements concern a different environment without tools.

## When the shortcut becomes a detour

A skill is not free, and research shows several ways it can do harm. When the whole SKILL.md was loaded at the start of every web-development session, the share of solved tasks (measured as Pass@2) fell by 1.3–4.2 percent, and token cost rose by 72–91 percent for three of four models and by 394 percent for the fourth.[@signal] In SkillsBench, tasks with one to three skills improved by 18–19 percentage points, but tasks with four or more by only 10, and skills the models wrote themselves were worse than no skills at all in the three configurations where this was tested.[@skillsbench] Models use information in the middle of a long context less well than at the beginning and end,[@liu] and performance can decline as the amount of input grows, even for simple tasks.[@chroma]

Skillverket's own data contain corresponding warning signs. For the weakest models, some cases they passed without a skill failed with one. Over-elaboration was the most common shortcoming in Skillverket's earlier tests: answers that became too long for simple questions. Before a proportionality rule was introduced, 51 of the 53 failed answers to simple questions failed solely on the word limit. When the rule was introduced, answers shrank from 297 to 212 words and the pass rate rose from 39 to 84 of 92, mainly because the answers no longer exceeded the word limit.[@sv-proportionalitet] A rule against over-elaborate answers only worked once it was moved from the end of the instructions to the core rules.[@sv-fordjupad]

It is tempting to conclude that skills should be as short as possible. That conclusion is premature. A study of cost-aware rewriting found that a heavily shortened skill can make the agent *more* expensive, because it loses the brief directions that prevent unnecessary searching.[@skillremember] And in the broad run there was no clear relationship between how long a skill was and how much it helped: the correlation across 18 skills ranged from −0.26 to 0.18 for the five models.[@sv-bred] With 18 skills a moderate relationship cannot be ruled out, but the data give no support for longer skills helping more.

> [!tolkning] The relevant measure is *information value per token*: how much of what the model cannot work out for itself each part of the skill contributes. A line stating which ordinance has applied since 2024 can be worth more than a page of general advice on good structure, which the model has already mastered. An effective skill is therefore not the shortest one, but one in which every part carries information the model lacks: decision rules, scope limits, quality criteria, known pitfalls and current references.

{{figur:budgetkurva}}
Figure 3. Hypothetical relationship between resource budget and quality. The curves are invented and illustrate the hypothesis, not measured data.

## How the hypothesis can be tested

The sharpened hypothesis is that a skill trades a fixed cost in context for a lower share of failed answers, and that the trade pays off more the scarcer generation and time are and the less the model itself knows about the task. It can be tested in three ways with Skillverket's test engine.

The first is *budget variants*: the same tasks with different caps on generated tokens, context and time, and in agent environments on the number of tool calls. The hypothesis predicts that the skill's advantage grows when generation and time are limited but shrinks when context is limited. The second is *ablation*, removing parts of the skill one at a time to measure the information value of method steps, decision rules, criteria and examples, with an irrelevant text of the same length as a control. The third is to always report resource use per passed task together with the pass rate, and to separate generated from total tokens. A similar call to report cost alongside accuracy has been made in research on AI agents.[@kapoor]

What already has support in Skillverket's tests is more limited but practical: put what is always needed in SKILL.md (the tests were run without reference files, so the results concern SKILL.md alone), build in proportionality so that simple questions get short answers, give the skill a clear scope and measure what it costs. That skills save resources in general has not been shown. What Skillverket's tests show is that they reduced generated text and time per passed result, but not total tokens for the Claude models, in an environment where resource limits were not varied and mostly did not bind.

Skillverket is an independent and open project, not an official initiative of any employer or public organization. [The third part of the series](insikt:verksamhetskompetens-som-digital-infrastruktur) discusses what the results might mean for organizations.
