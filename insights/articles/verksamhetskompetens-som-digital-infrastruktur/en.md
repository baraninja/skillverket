---
title: Organizational Expertise as Digital Infrastructure – Why Organizations Should Invest Beyond AI Models
slug: organizational-expertise-as-digital-infrastructure
summary: Most discussion of AI in the public sector is about which model to buy. This article argues that structured, maintained organizational expertise may be an equally important investment – and sets out what speaks against it.
---

This article is the third part of the series *Test, understand, apply*. [The first part](insikt:nar-mindre-modell-overtraffar-storre) reports Skillverket's tests of smaller and larger models; [the second](insikt:skills-som-berakningsmassig-genvag) discusses why structured working methods may act as a computational shortcut. This part asks what that could mean for organizations. It is a perspective piece, and it separates what is established from what is interpretation and what is hypothesis.

## An organization's most important AI asset may not be the model

When municipalities, regions and government agencies discuss AI, much of the conversation is about model choice, licences and vendors. That is reasonable, but it can obscure a different question: what the model actually knows about how the work should be done.

A language model can produce text that looks like a decision memo for a municipal committee. It does not automatically know what formal requirements the proposed decision must meet, when an impact section is needed, or that conflicts of interest and delegated authority must be checked. That knowledge lives in the organization: in handbooks, routines, templates and experienced staff.

> [!resultat] In Skillverket's broadest test so far, the same model answered 1,175 test cases for 92 skills, with and without the skill. The share of passed cases rose from 40 to 85 per cent when the model had access to the structured working method. The assessment was made by a blinded AI judge, not by human experts, and answers were on average just over 50 per cent longer.[@sv-sonnet]

The result does not say that the model is unimportant. It says that the same model performed very differently depending on the organizational knowledge it was given. That makes it reasonable to treat that knowledge as an investment in its own right.

## Professional expertise as reusable knowledge

Research on knowledge management has long distinguished between knowledge that can be written down and knowledge that cannot. Michael Polanyi's observation that "we can know more than we can tell" remains a useful reminder that some professional skill resides in judgement and experience.[@polanyi] Ikujiro Nonaka described organizational knowledge as emerging from an interplay between tacit and explicit knowledge, in which some of it can be made explicit and combined with other knowledge.[@nonaka]

Hansen, Nohria and Tierney distinguished a *codification strategy*, in which knowledge is written down for reuse, from a *personalization strategy*, in which it is shared between people.[@hansen] Cowan, David and Foray argued that the boundary between the two is partly economic: codification pays off when the benefit of reuse exceeds the cost.[@cowan] Johnson, Lorenz and Lundvall objected that this debate risks underestimating the learning that only happens in practice.[@johnson]

> [!tolkning] AI assistants do not move that fundamental boundary, but they may change the calculation. A written working method that used to be read only by people can now also be used by an AI assistant in everyday work. That may make codification more worthwhile – but only for the part of the knowledge that can actually be written down.

## From document libraries to operational method support

Most organizations already hold a great deal of codified knowledge. The problem is often that it is written to be read, not to be used in the work itself. A knowledge package – in Skillverket's case a *skill* – gathers a working method in a form an AI assistant can follow: method steps, references, templates, test cases and metadata about sources, version and risk class.

{{figur:kunskapspaket}}
Figure 1. Knowledge usually written for human readers is structured into a knowledge package with method, references, templates, test cases and metadata.

Skillverket's catalogue shows what this can look like in practice. The skill for [decision memos](skill:tjansteskrivelse) contains a method, quality criteria, Swedish context and a template, and requires checks of preparation, conflicts of interest and delegated authority. The skill for [public access and secrecy](skill:offentlighet-sekretess) gives a structured, preliminary analysis before a request for official documents is assessed – the decision is made by an authorized official. The [impact assessment](skill:konsekvensanalys) skill compares proposals with a zero option and covers when formal impact assessments are required. [Data quality review](skill:datakvalitetsgranskning) includes a script that profiles the data and a quality log.

Further examples include [statistical analysis](skill:statistisk-analys), [municipal comparison](skill:kommunanalys), [inquiry methodology](skill:utredningsmetodik), [internal control](skill:intern-kontroll), [workforce planning](skill:kompetensforsorjningsanalys) and [operational planning](skill:verksamhetsplanering). Each skill has between 10 and 14 test cases describing what a good answer should contain and what it must not contain. The skills are written for Swedish public administration and are currently available in Swedish.

There is research support for separating a model's general capability from an external knowledge layer. Lewis and colleagues showed that language models with access to an external memory performed better on knowledge-intensive tasks,[@lewis] and the Atlas study showed that a model with retrieval could outperform a much larger model on a question-answering task – with a knowledge index that can be updated without changing the model.[@atlas] SkillsBench, so far available only as a preprint, found that curated skills raised the average task resolution rate from 33.9 to 50.5 per cent across 87 tasks, and that tasks with one to three skills improved more than tasks with four or more.[@skillsbench]

## Two complementary investment strategies

An organization can improve its AI support in two ways. It can invest in *model capacity*: larger models, more licences, better integrations. It can also invest in *structured organizational expertise*: formulating, testing and maintaining its working methods so that several models can use them.

The strategies are not mutually exclusive, but they behave differently. Model capacity is usually bought in and changes when the vendor releases a new version. Structured organizational expertise is built inside the organization and can, in principle, move with it to the next model.

> [!hypotes] For many everyday administrative tasks, a smaller or cheaper model with a well-maintained working method may produce good enough results, while the largest models are needed less often. This is tested in the first part of the series and is not established for public administration in general.

## Open standards and vendor independence

If organizational expertise is to be an asset the organization owns, it needs to exist in a format that does not lock it to a single vendor. Research on cloud services points to standardized formats and protocols as one of the main safeguards against lock-in.[@opara]

Agent Skills is an open format: a folder with a `SKILL.md` file and optional references, scripts and resources.[@agentskills] The format was developed by Anthropic and published as an open standard,[@anthropic] and is now supported in several AI environments. The Model Context Protocol (MCP) is an open protocol for connecting AI assistants to data and tools.[@mcp]

{{figur:plattformar}}
Figure 2. The same knowledge package can be made available in several AI environments through open formats. Support varies between platforms.

> [!notera] The Agent Skills specification describes the folder structure and the file's fields, but not versioning, testing or a security model. A versioned and tested knowledge package is good practice that the organization has to build for itself – the format does not guarantee it.

Skillverket exports the same skills to Claude Code, Codex, Gemini CLI and Microsoft 365 Copilot. The packages are structurally checked against each platform's format. The test cases, however, have so far only been run with Claude models from the command line. In Codex, Gemini CLI and Microsoft 365 Copilot the skills have not yet been functionally tested, and the test protocols for them have not been filled in. A portable format does not mean portable results.

## Opportunities for municipalities and regions

In 2023 the G20 described digital public infrastructure as shared digital systems that can be built on open standards and provide equitable access to services.[@g20] The EU's Interoperable Europe Act counts guidelines, conceptual frameworks and documented technical components as reusable interoperability solutions, and asks public bodies to prefer solutions without restrictive licensing terms.[@interop]

> [!tolkning] None of these sources concerns organizational knowledge for AI assistants. But the idea carries over: a working method for decision memos or internal control is largely the same across Sweden's 290 municipalities. If it is formulated, tested and shared openly, it can be maintained jointly instead of being rebuilt in each organization.

This could give smaller municipalities access to the same method support as larger ones, and make it easier to compare and improve ways of working across organizational boundaries. It does, however, require someone to take responsibility for maintenance.

## Governance, maintenance and accountability

A knowledge package used in public administration needs to be managed like other business-critical documentation: ownership, quality assurance, versioning, sources and updates. Levitt and March described how organizations learn by encoding experience into routines – but also how routines can carry wrong conclusions and outdated practice.[@levitt] Feldman and Pentland showed that a written routine is never the same as how the work is actually performed, and that performance changes the routine over time.[@feldman]

{{figur:kretslopp}}
Figure 3. Maintenance, testing, use and feedback as a cycle with human accountability at its centre.

In Skillverket, some of this is built and some remains an ambition:

- **Built:** a version number and changelog for each skill, a source register with dates for the next check, a risk class (8 skills are high, 86 medium and 78 low risk), test cases that run as regression tests, and monitoring that flags changed sources without changing content automatically.
- **Not built:** named owners per skill, and human method review. None of the 172 skills has yet been reviewed by a named person with relevant expertise. The status "functionally tested" is based on AI assessment.

Information classification and access control sit outside the knowledge packages. They have to be handled in the environment where the AI assistant is used. And responsibility for decisions stays with people. For high-risk systems, the EU AI Act requires that people can exercise effective oversight and remain aware of the risk of over-relying on the system's output.[@aiact]

## Limitations and risks

There are strong reasons not to overstate the argument.

- **Not everything can be codified.** Judgement, relationships and local knowledge cannot be fully written down.[@polanyi][@johnson] A knowledge package supports the work but does not replace experienced staff.
- **Better answers can increase overreliance.** Research on automation shows that overreliance occurs in both novices and experts and cannot be trained away.[@parasuraman] A study of retrieval-based legal AI tools found incorrect answers in 17–33 per cent of cases, despite vendor claims to the contrary.[@magesh]
- **Knowledge packages are an attack surface.** Skills can contain harmful instructions or scripts and should only be installed from trusted sources.[@anthropic][@sok]
- **Maintenance costs money.** Longer answers mean a higher cost per query, and every package needs time for updates and review. That cost remains after the package is written.
- **The evidence base is narrow.** Skillverket's results rely on AI assessment, and external research on agent skills rests largely on a single benchmark that has not yet been fully published.[@sok]

## A long-term perspective

Argyris and Schön distinguished between learning that improves a routine and learning that questions whether the routine is right at all.[@argyris] A knowledge package can support the first: it can be tested, corrected and improved. The second requires people who reflect on the work.

The long-term argument is therefore not that organizations should automate their expertise, but that they should take care of it. AI models will be replaced several times in the coming years. An organization that has formulated, tested and maintained its working methods has something that lasts beyond each model change.

Skillverket is an independent, open experiment, not an official initiative of any employer or public organization. The catalogue, tests and raw data are open to scrutiny – including the results that speak against the argument.
