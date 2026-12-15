---
title: Organizational Expertise as Digital Infrastructure – Why Organizations Should Invest Beyond AI Models
slug: organizational-expertise-as-digital-infrastructure
summary: If method support can matter as much as the choice of model, the question becomes what an organization should itself own, maintain and share. This article discusses working methods and test cases as long-term assets, what it costs to maintain them, who carries responsibility and where codification ends.
---

This is the third part of the series *Test, understand, apply*. [The first part](insikt:nar-mindre-modell-overtraffar-storre) reports Skillverket's tests and [the second](insikt:skills-som-berakningsmassig-genvag) what the method support costs in resources. This part is a perspective. It builds on the test results but deals with questions the tests cannot settle: what organizations should own, how shared and local knowledge can be combined, and where the limits lie.

## What worked across all models

In the broad run, five models from three providers answered the same 262 test cases with and without Skillverket's skills. Two of the models were run locally on an ordinary computer. The models differed greatly in capability, but the same method texts, unchanged, sharply raised the share of passed cases for all five.[@sv-bred]

For an organization this is a more important observation than which model came out best. Models will be replaced. The knowledge that made the difference, about how an impact analysis should be done or when a case must be handed to a human, was not tied to any of them.

A caveat belongs here too. When the pass rate with a skill was compared skill by skill, the agreement between models was only moderate: the correlations, calculated from the report's per-skill table, ranged from 0.19 to 0.65. With 13–16 cases per skill, chance pushes such correlations down, so the true relationship may be stronger than it appears. But the data give no grounds for assuming that a method text that works well for one model works equally well for another. The method can be carried over when the model changes, but its effect needs to be measured again.

## What is worth writing down

Research on knowledge in organizations has long distinguished between what can be written down and what cannot. Polanyi's phrase that "we know more than we can tell" is a reminder that part of professional know-how lies in judgement and experience.[@polanyi] Nonaka described how organizational knowledge grows through an interplay between tacit and explicit knowledge.[@nonaka] Hansen, Nohria and Tierney distinguished between codifying knowledge for reuse and sharing it between people, and argued that organizations should choose which strategy is to dominate.[@hansen]

Two contributions are especially useful here. Cowan, David and Foray argued that the boundary between tacit and codified knowledge is partly economic: writing things down pays off when the benefit of reuse exceeds the cost of formulating and maintaining the text.[@cowan] Johnson, Lorenz and Lundvall objected that much learning only happens in practice and that a one-sided emphasis on codification risks underestimating it.[@johnson]

> [!tolkning] AI assistants do not move the boundary of what *can* be written down, but they change the calculation of what is *worth* writing down. A working method that used to be read by a few staff members, occasionally, can now be used in every question put to an AI assistant. The value of a well-formulated method increases, and so does the cost of a poor one.

## Routines as organizational memory

Organization research has a concept for what a skill contains: routines. Nelson and Winter described routines as the way an organization remembers how things are done, a memory that largely resides in the doing itself.[@nelson] Levitt and March described how organizations learn by encoding experience into routines, but also how routines can preserve outdated practice and create a *competency trap*, where an organization becomes so good at a familiar way of working that it stops trying better ones.[@levitt] Feldman and Pentland distinguished between the written form of a routine and how it is actually performed, and argued that performance changes the routine over time.[@feldman]

The distinction says something important about skills. A skill is the written form of a routine, not its performance. When an AI assistant follows it, a new performance arises, and it can deviate both from the text and from how experienced case officers work. That is why test cases are needed: they compare how the method is actually performed with how it was intended. It is also why the competency trap is a real risk. A skill used in thousands of cases spreads its errors as efficiently as its strengths, and those who do not try alternatives will not notice when the method has gone wrong.

## Buying capability or building capacity

The discussion of AI in the public sector is often framed as a procurement question: which model, which supplier, which licence. Model capability can be bought. Organization research gives reason to believe it is not enough.

Cohen and Levinthal introduced the concept of *absorptive capacity*: an organization's ability to recognize the value of new knowledge, assimilate it and apply it. That ability builds on knowledge the organization already has.[@cohen] The concept was developed for firms and technological innovation, but the logic carries over. An organization that buys AI without its own ability to judge what a good answer is will find it hard to judge when the tool gets it wrong.

One of the most cited field experiments with generative AI in knowledge work makes the point concrete. Consultants given access to a language model produced work of about 30 percent higher quality on tasks within the model's capability. On a task outside it, those using AI were 19 percentage points less likely to reach the correct answer than those working without it.[@dellacqua] The boundary of what the model could do was uneven and not visible to the users.

> [!tolkning] Test cases are one way of mapping that boundary for one's own work. In Skillverket's tests they showed, for example, that a local model with method support passed roughly as many cases as a larger model without, but fewer in the case type incomplete information, 8 against 14 of 20 cases.[@sv-bred] That is an indication, not an established result, but it is exactly the kind of knowledge an organization needs. It does not come with the model when the model is bought. It has to be built within the organization, and it is part of the organization's absorptive capacity for AI.

## What an organization should own

If methods and models are different investments, it becomes possible to say more precisely what an organization should own itself. Three things stand out.

The first is the *working methods*, formulated so that they can be used by both people and AI assistants. This is the part most often discussed.

The second, more often overlooked, is the *test cases*: descriptions of what a good answer should contain and what it must never contain, in realistic situations. The test cases are the organization's operational definition of good quality. They survive model changes, and they are one of the few systematic ways of determining whether a new model or a revised method is better or worse than the old one. Other ways are assessments by domain experts and follow-up of real cases, and test cases need to be complemented by these, since test cases and methods are often based on the same descriptions. Skillverket's experience shows that test cases must be used with discipline. When three skills were improved against their own test cases, two of them generalized poorly to new cases.[@sv-fordjupad] Test cases used to improve a method cannot at the same time be the independent check on it.

The third is *traceability*: who changed what, why and on what basis. It makes it possible to hold people accountable and to understand afterwards why an answer turned out as it did.

The organization does not need to own the model in the same way. It is replaceable in principle, but in practice a switch is rarely simple. Integrations with business systems, contracts and procurement, security and data-protection assessments, training and retesting all cost, and local hosting adds hardware, operations and expertise that the organization must provide itself. Supplier dependence can therefore be substantial even when the model is formally a service.[@opara] That is precisely why methods and test cases should exist in open formats and be independent of any particular model: they lower the cost of a switch and make it possible to test whether the switch is actually an improvement.

It is tempting to conclude that smaller organizations can choose cheaper models and compensate with better methods. The tests give some support for that, but not unlimited support. The local models remained clearly weaker even with method support, and the method support gave no less to the largest models than to the smallest.[@sv-bred]

## A shared foundation and local knowledge

A working method for official memoranda, internal control or impact analysis is largely the same across Sweden's 290 municipalities. What differs is the local level: the delegation scheme, the organization's own guidelines and templates, the committees' practice and the conditions of the service.

That argues for a structure in two layers. The shared layer contains the method, the legal framework and the quality criteria. It can be formulated, tested and maintained jointly instead of being rebuilt in every organization. The local layer contains what applies only in a particular organization and can only be maintained there. The boundary between the layers needs to be explicit, so that a municipality can receive an updated shared method without losing its local additions.

The EU's Interoperable Europe Act counts guidelines, conceptual frameworks and documented technical components as reusable interoperability solutions, and it requires public bodies to prioritize solutions without restrictive licensing terms when they are equivalent to others. The regulation concerns cross-border digital services.[@interop] The G20 has described digital public infrastructure as shared systems built on open standards.[@g20] Neither source is about method support for AI, but the idea carries over.

For a shared method to be maintained independently of any supplier, it must exist in an open format. Research on cloud services points to standardized formats as one of the most important protections against lock-in.[@opara] Agent Skills is such a format: a folder with a `SKILL.md` file and optional references, scripts and resources.[@agentskills] It was developed by Anthropic and has been published as an open specification.[@anthropic] The Model Context Protocol is a corresponding open protocol for connecting AI assistants to data and tools.[@mcp]

{{figur:plattformar}}
Figure 1. The same knowledge resource can be made available in several AI environments through open formats. Support varies between platforms.

Portability has limits that should be stated clearly. The specification describes folder structure and fields, but not versioning, testing or a security model. Skillverket's packages for Claude Code, Codex, Gemini CLI and Microsoft 365 Copilot have been checked structurally against each format. Functionally, the skills have so far only been tested with Claude models via the command line, and 18 of them also with two open models run locally. That the format is portable does not mean the effect is.

## Responsibility, quality and security

A skill used in the exercise of public authority is business-critical documentation and needs to be managed as such, with an owner, quality assurance, version control, sources and a plan for updates.

{{figur:kretslopp}}
Figure 2. Maintenance, testing, use and feedback as a cycle with human accountability at the centre.

An example from an entirely different field shows both what such documentation can achieve and what it requires. When the WHO Surgical Safety Checklist was introduced in eight hospitals in different countries, postoperative mortality fell from 1.5 to 0.8 percent and complications from 11.0 to 7.0 percent.[@haynes] The study compared periods before and after introduction, not randomly assigned groups, and the authors speak of an association, not a proven effect. The checklist did not replace the surgeons' competence. It ensured that certain steps were not skipped, and it worked because the team used it together. A skill can serve a similar function: it takes care of what is easy to forget, so that professional judgement can be devoted to what requires judgement.

Schön described the professional practitioner as someone who reflects *in* action, who notices when a situation does not fit the template and adapts.[@schon] That is precisely the ability a skill lacks, and it risks being crowded out if users stop scrutinizing what the AI assistant delivers. Research on automation shows that overreliance occurs among both novices and experts and is hard to train away.[@parasuraman] A study of legal AI tools with retrieval found that 17–33 percent of answers contained fabricated or incorrectly grounded information, even though the vendors claimed the tools did not hallucinate.[@magesh] The EU AI Act requires that for high-risk systems people must be able to exercise effective oversight and be aware of the risk of over-relying on the system's output.[@aiact]

The security questions are of two kinds. The first is that skills are instructions, and sometimes code, that an AI assistant follows. They can contain harmful instructions or scripts and should only be installed from sources the organization trusts and has reviewed.[@anthropic][@sok] The second is where sensitive information ends up. Information classification and access control lie outside the skills and must be handled in the environment where they are used. Locally run models can keep sensitive information within the organization, but in Skillverket's tests they were also the models that passed the fewest cases, and their answers need careful review.[@sv-bred] The trade-off between information security and quality therefore cannot be resolved by method support alone.

## What maintenance costs

Writing a skill costs little compared with keeping it correct. According to the catalogue's metadata, Skillverket's 172 skills together contain around 1,600 source references. Laws, regulations and guidance change, and a single outdated reference can make a method that was right last year lead people astray this year. Every change also needs to be tested. The broad run on which this series is based comprised 2,620 answers, each judged by an AI model.

The most important cost has not yet been paid. None of Skillverket's skills has been reviewed by a named person with relevant domain expertise, and none has a named owner. The status "functionally tested" is based on AI judging. That is the biggest difference between an experiment and maintained infrastructure, and the cost consists of time from qualified staff that cannot be automated away.

## Where codification ends

There is knowledge that should not be written into a skill even if it were possible. Assessments that must take account of an individual's situation, as in needs assessment for social care or child welfare, can be supported with structure and checking questions but not decided by a method text. Relationships, trust and knowledge of the local service cannot be fully written down.[@polanyi][@johnson]

Argyris and Schön distinguished between learning that improves a routine and learning that questions the assumptions the routine rests on.[@argyris] A skill can support the first: it can be tested, corrected and improved. The second requires people who reflect on the work, and it requires the organization to retain that competence even when the methods have been written down. If the experienced staff disappear once the methods have been codified, so does the ability to notice when the methods have gone wrong.

The long-term argument is therefore not that organizations should automate their competence, but that they should take care of it: formulate it, test it, share it where possible and keep the people who can question it. AI models will be replaced several times in the coming years. Working methods, test cases and knowledge of where the models fall short can last.

Skillverket is an independent and open experiment, not an official initiative of any employer or public organization. The catalogue, the tests and the raw data are open to scrutiny, including the results that speak against the argument.
