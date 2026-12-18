---
title: One knowledge base – many possibilities
slug: legal-pathways
summary: Legal Pathways began as an experiment in source-based AI guidance on work permits. Within a week it had become a knowledge base used by a guide, a review app, an MCP server and an AI chat – and the model for knowledge-kit. This case study shows what was built, why the prototype has not been made publicly available, and what would be needed before a comparable service could be deployed in practice.
---

A lorry driver from Uzbekistan has been offered a job by a Swedish haulage company at SEK 33,000 a month. What requirements apply? The question is one of the test cases in Legal Pathways, and it looks simple. Answering it, however, draws on several sources: the Swedish Migration Agency's salary requirement and the date that determines the amount, the government's list of occupations exempt from that requirement, the government's list of countries whose citizens need a visa, and the Swedish mission that handles applications from people living in Uzbekistan. Driving licence requirements fall within the remit of another authority.

When an AI agent was given the question in a blind test on 3 December 2026, it calculated the salary correctly but noted that the knowledge base did not say whether lorry drivers were among the exempt occupations. It was right: the list was missing. The same day, all 27 occupational groups in the ordinance were added, with their occupation codes and a note that lorry drivers are not among them. Once the knowledge base is updated and the services are rebuilt, the same information becomes available across the review app, the guide and the MCP server.

That, on a small scale, is the point of this case study. When several services draw on one knowledge base, an improvement made in one place appears everywhere. The article [What applies now?](insikt:fran-dokument-till-ai-anpassad-verksamhetskunskap) sets out the idea in general terms, starting from a hypothetical adviser in Tashkent.[@delmi] This case study looks at the project that article mentioned only in passing: how it developed, what the services look like, and why a working prototype is not yet a finished service.

{{bild:flode}}
The guide from question to plan on a mobile phone (in Swedish). The user enters the salary; the plan compares it with the salary requirement, shows the exemptions and lists the steps in order, with who is responsible for each. The scenario is fictitious. Local run, screenshot taken on 18 December 2026 (data version 2a0d45580205).

## From four questions to an experiment

The project began on 1 December 2026 with a narrowly defined task: source-based guidance on a first work permit for someone from outside the EU/EEA who already has a job offer. The development plan set out four questions an applicant or employer might ask: which pathways exist, which one fits my situation, what do I need to do and what does the employer need to do, and how do the countries compare.

The first version consisted of a skill for Claude Code and a small command-line tool, covering one permit pathway each in Sweden, Finland and Norway. On the first day, every fact was given two fields that went on to shape the rest of the project: who had verified it – an AI agent or a human reviewer – and how.

{{figur:lp-tidslinje}}
Figure 1. The project's first week, summarised from the commit history.

On the second day, a decision was taken that steered the rest of the work: the Swedish knowledge base would be developed first, partly because Swedish facts can be reviewed by a human reviewer in Swedish. Over the following days came further permit pathways, licensing routes for regulated professions, a web app, a review function, an MCP server and a web guide. By the end of the sixth day, the knowledge base covered 46 pathways in four countries, 21 of them Swedish pathways shown in the web views.

## Separating knowledge from instructions

A skill is usually an instruction file that an AI assistant reads. In Legal Pathways, the instructions are shorter than the knowledge. The instruction file describes the workflow and the rules the assistant must follow – for example, never to invent amounts and never to claim that a fact was verified on a date when it was not. The knowledge itself is held in separate files, one per permit pathway and one per country, with structured facts at the top and a plain-language text below.

This is how the salary requirement appeared in the knowledge base on 18 December 2026 (data version 2a0d45580205), in abridged form:

```
- id: se-c-salary
  kind: requirement
  value: { amount: 34470, currency: SEK, period: month }
  governed_by: application_date
  rule_ref: se-r-salary-requirement
  status: verified
  sources: [se-mv-salary, se-mv-employees, se-mv-employer-wp, se-utl-2005-716]
  verified_on: "2026-12-03"
  verified_by: agent_and_human
  verification_method: authority_page
  review_by: "2027-06-15"
  volatile: true
```

Each field answers a question that would otherwise be left to guesswork: which date determines the amount, where the fact is stated, when and how it was verified, by whom, and when it is due for review. The text is held in Swedish and English in the same entry, which makes it easier to spot and resolve differences between the language versions. The source is the Swedish Migration Agency's page on salary requirements.[@mv-lonekrav] The amount is the one that applied when the excerpt was taken; it changes whenever the requirement changes.

This separation means the same files can be read by more than one AI assistant. The skill reads them directly. The command-line tool reads the same files without a network connection or a language model. The web app, the guide and the MCP server are all built from them.

{{figur:lp-ett-underlag}}
Figure 2. The instructions are used only by the skill. The knowledge base is checked at every build and used by five services. The chat in the guide reads the same knowledge base through the MCP server; it is a prototype that has run with a language model in a test environment but has not been made publicly available.

## Tracing a fact from source to service

The salary requirement shows how the pieces fit together. On 3 December an AI agent read the Migration Agency's page and entered the amount, with its sources and dates. Two days later a human reviewer marked the fact as correct in the review app. From then on, every service uses the same entry: the guide compares a salary with the requirement, the MCP server calculates the amount for a given application date, and the chat takes the amount from a lookup and the link from the source.

{{figur:lp-sparbarhet}}
Figure 3. The salary requirement from the Migration Agency's page to the services. The details refer to data version 2a0d45580205 on 18 December 2026.

What holds the chain together is a single status rule. A fact counts as confirmed only if it has been verified and its review date has not passed. The rule is applied in the same way in the guide, the review app, the MCP server and the chat, but each service handles the result differently – by design. The review app exists to make things visible: it shows every fact, including out-of-date ones, and flags them for checking. The guide and the chat give answers, so they must avoid giving unconfirmed ones. The MCP server returns each fact with its verification status and leaves the decision to whoever uses the response.

{{bild:granskningsdatum}}
The same section of the plan shown twice (in Swedish). On the left, as of 18 December 2026. On the right, with the date set to 1 July 2027, after the salary requirement's review date: the guide shows no amount and refers the user to the Migration Agency. The date was simulated in a local run; the knowledge base is unchanged. Screenshot taken on 18 December 2026.

## Sources, dates and conflicts

Three types of metadata proved particularly important.

**The source register.** Every source has an entry recording its publisher, title, address, when it was read, whether the agent was actually able to read it, and when it should be read again. The Swedish part contains 437 sources. Each source is registered once, with links to the facts it supports. A rule in the knowledge base states that an AI agent cannot verify a fact against a source it has not been able to read.

**Dates.** Amounts change, and the date that determines whether a rule applies is not always the date that determines its amount. For the salary requirement, the decision date determines whether the requirement applies, and the application date determines the amount. The EU Blue Card salary threshold has three periods in the knowledge base, each based on its own regulation. Rules like these can be calculated, and the same calculation is used in the app, the guide and the MCP server. When a review date has passed, the fact needs to be checked against its source again; it does not mean the rule has ceased to apply.

**Source conflicts.** When two official sources say different things, this is recorded as a conflict, setting out what each source says, which one is followed and why. A fact cannot be marked as verified while a conflict concerning it remains unresolved. The Swedish part contains 46 such conflicts. One concerns the EU Blue Card: the Migration Agency's pages for employers gave the wrong year for when a new salary threshold took effect, and the regulation is followed instead.

{{bild:konflikt}}
A source conflict in the source register (in Swedish). The label states openly that the assessment was made by an AI agent and has not been reviewed by a human reviewer. Screenshot taken on 18 December 2026.

Uzbekistan features here too. For people living in Uzbekistan, the Migration Agency's selector names the embassy in Amman, whereas swedenabroad.se states that the consulate-general in Istanbul handles applications.[@swedenabroad-uz] The knowledge base follows the Migration Agency, which handles the application, but shows both.

{{bild:visum}}
The visa panel in the review app with Uzbekistan selected (in Swedish). The discrepancy between the sources is shown rather than smoothed over. Screenshot taken on 18 December 2026.

## Human review and oversight

The checks against the sources were carried out by AI agents. Reviewing the agents' conclusions is something only a human can do, and this is where the project's main limitation lies.

The review app shows each fact with its text, amount, the agent's note, sources and verification date. The reviewer marks it as Correct, Wrong or Unclear. Each mark is stored with a fingerprint of the fact and imported into the knowledge base using a command that first shows what would change. Only facts marked as correct, and unchanged since, receive the status verified by an AI agent and a human reviewer. Facts marked wrong or unclear are listed for correction.

{{bild:granska}}
A card in review mode (in Swedish). The agent's note shows how the fact was interpreted, so that the reviewer can assess the interpretation and not just the wording. Screenshot taken on 18 December 2026.

On 5 December, 36 facts were reviewed in this way: every application fee in the Swedish permit pathways and the salary requirements for work permits, the EU Blue Card and extensions. Of more than 2,000 verified facts across four countries, these are the only ones that a human reviewer has checked.

{{figur:lp-granskning}}
Figure 4. Verified facts per country, and how many of them have also been reviewed by a human reviewer. The figures cover the whole knowledge base, including permit pathways not shown in the web views.

{{bild:oversikt}}
The review app's overview (in Swedish). The label stating that 36 of 751 facts have been reviewed by a human reviewer is on the front page, not in a footnote. The 751 are all the facts in the web views, including those not yet verified. Screenshot taken on 18 December 2026; amounts and counts change as the knowledge base is updated.

The project also tested having AI agents review each other's work. Two independent agent reviews, on 5 and 6 December, produced 529 findings in total, ranging from outright errors to overstatements and inconsistencies; according to the project's documentation, all were addressed. Agent reviews do not replace human review. The project also compiled 41 questions and suggestions for the authorities, covering cases where sources disagree or a page appears to be incorrect. None has yet been sent.

## The guide and the chat

The same knowledge base is used by five services: the skill in Claude Code, the command-line tool, the review app, the MCP server and the web guide. The guide offers separate pathways for people who want to work in Sweden and for employers who want to recruit, in Swedish and English. The guide's own texts are written by hand, but every rule, amount, date and link comes from the knowledge base. The build rejects any guide text that contains a number.

{{bild:guide-sv}}
The guide's start page with its two pathways, in Swedish. Local run, screenshot taken on 18 December 2026.

{{bild:guide-en}}
The same guide in English on a mobile phone. Screenshot taken on 18 December 2026.

A chat for follow-up questions was also built into the guide. It has no knowledge base of its own. A language model looks up facts through the MCP server, using six of the seven read-only tools that other AI assistants can also use – for example, to retrieve a permit pathway, calculate a date-governed rule or check visa requirements.[@mcp] This is also the clearest way to show what an MCP server is for: the user does not see the tool calls, but the amounts in the answer are meant to come from them.

{{figur:lp-mcp}}
Figure 5. The chat's path from question to answer. The model generates the response, but the amounts are meant to come from the MCP server's lookups, and the server checks the response before it is shown.

Before an answer is shown, the server runs a mechanical check. Every number in the answer must appear in the lookups or in the question, every fact the answer refers to must have been looked up, and links are taken from the facts' sources rather than from the model's text. If the answer relies on a fact that is not confirmed, it is replaced by a note that the matter needs to be clarified with the authority. The check catches fabricated amounts and dates. It cannot tell whether the model has understood the question, chosen the right rule or drawn the right conclusion. An answer can contain the right amount and still be wrong.

{{bild:chatt}}
The chat as a side panel next to the plan, with a fictitious question (in Swedish). The MCP lookups, the check and the links are real. The wording comes from a test service standing in for the language model, so no question was sent to an AI provider. Local run, screenshot taken on 18 December 2026.

## From working prototype to reliable service

In December 2026 a public demonstration was prepared: a dedicated address, an entry page explaining what the services are, an information bar in every view, and the chat with a daily cost cap and a per-visitor limit. The core functionality had been implemented and tested in a development environment, where the chat had answered using a real language model. It was the work of making it public that raised questions the prototype could not answer.

**Personal data.** A chat about work permits invites people to describe real situations: citizenship, salary, family, sometimes a personal identity number. The prototype asked users to make up their details and blocked obvious personal data, but no filter can catch everything. The questions could be processed outside the EU, which would need to be addressed in a data protection assessment. None had been carried out.

**Review.** Of the 751 facts in the web views, 744 had been verified by AI agents, and 36 of those had also been checked by a human reviewer. That is enough for an experiment, but not for answers that people might act on.

**Quality assurance.** The checks reduce the risk of fabricated figures but cannot ensure that the correct rule or amount has been applied. The answers had not been systematically evaluated against the situations users described.

**Responsibility.** A knowledge base that several services rely on needs someone to track rule changes and take responsibility for the content. No arrangement for ongoing maintenance had been established within the project.

**The provider's terms.** Anthropic's Usage Policy, in the version effective from 8 December 2026, classes advising an individual on their legal rights and obligations, and determining someone's immigration, asylum or citizenship status, as high-risk use cases.[@aup] Where an AI service makes a recommendation to or about a specific individual in these areas, a qualified person must meaningfully review it, with the authority to change it, before it reaches the person concerned, and the use of AI must be disclosed. The policy expressly excludes general information and educational content – such as explaining what a law says without applying it to an individual's circumstances – as well as applying a fixed rule where the model exercises no judgement about the individual. Information about migration is therefore not prohibited. But the line runs through precisely the question the chat was built to answer. The guide compares a salary with a fixed rule. A chat that takes a person's occupation, country and salary and tells them what applies to them comes close to an individual recommendation – and there, a mechanical check is not enough.

The decision was not to make the prototype publicly available. It is no longer hosted at any public address; it runs locally as a private test and development environment, with everything that was built intact, and this case study presents the services through screenshots instead. What stopped the public demonstration was not a technical limitation, but the question of who would take responsibility for the answers.

## What would be needed before deployment

Before a service like this could be used by applicants, employers or advisers, more than technology would be required:

- **Systematic expert review** of the knowledge base by people who know the rules, not just of the facts that are easiest to check.
- **Evaluation of the AI responses and legal interpretations**, using realistic test scenarios and clear criteria for what counts as a correct answer.
- **Qualified human oversight** wherever answers concern an individual's situation and the law or the provider's terms require it.
- **Clear ownership and procedures for rule changes**, so that someone notices when an authority changes an amount or a page.
- **A data protection assessment and a review of the providers' terms**, including where questions are processed and how long they are retained.
- **User testing** with the groups the service is intended for.

Reviewing the knowledge base is necessary but not sufficient. Even a fully reviewed knowledge base does not guarantee that a language model will pick the right fact, understand the question or draw the right conclusion. Both human review of the knowledge base and evaluation of the answers are needed.

## From a domain-specific experiment to reusable tools

Legal Pathways came first. Its approach – one fact per entry, a source register, review dates, source conflicts, human review with fingerprints and a read-only MCP server – was built for a single subject during the first week of December 2026.

Each element met a need that emerged during the work. Amounts that changed called for date-governed rules and review dates. Sources that disagreed called for a way to record conflicts. The AI agents' checks called for a human reviewer to confirm them, and the fingerprint ensures that a confirmation does not carry over once a fact changes. Several services that had to give consistent answers called for a shared knowledge base and a shared status rule.

From 6 December, the approach was generalised in two separate projects: the toolkit knowledge-kit and the template knowledge-package-template.[@kk][@kpt] The toolkit's README itself states that the approach comes from an earlier project on source-based guidance about work permits. The template describes a knowledge package format that anyone can use for a subject of their own, and the toolkit provides counterparts to what Legal Pathways built specifically for migration: package checks, a review web app, import of assessments, an MCP server and recurring checks against the sources.

The relationship runs in one direction only. Legal Pathways does not use knowledge-kit or the template; it has its own code and its own format. It was the concrete experiment that showed what a general solution would need to contain.

> [!tolkning] The order matters to the story. A concrete organisational problem came first, and the reusable methods and tools grew out of it. Future interactive demonstrations on Skillverket could be built with knowledge-kit in lower-risk areas, where the answers do not concern an individual's rights.

## What the project has taught me

The article on knowledge packages summarises four lessons from the project: that dates were harder than content, that the sources' own wording was needed, that sources sometimes disagreed, and that human review was the bottleneck. Three further lessons belong here.

**Gaps only become visible when someone asks.** According to the project's analysis of the blind tests, the gaps did not lead to wrong answers, but they made the answers less useful. The lorry driver learned that the salary was too low, but not whether the exemption for certain occupations applied.

**Sources change or become inaccessible.** Authority pages move and addresses stop working. Finland's immigration service, Migri, has blocked automated retrieval since launching its new website on 1 December 2026. For that reason, Finland deliberately has only two permit pathways in the knowledge base.

**Every interface needed consistent verification rules.** The status rule has to be applied in the same way in the app, the guide, the MCP server and the chat; otherwise one interface may give an answer that another has stopped giving. It is therefore applied against today's date when a page is displayed, not when it was built.

> [!notera] Legal Pathways is an experiment, not a service in operation. No applicant, employer or adviser has used the services in a real case. Answer quality with and without the knowledge base has not been compared systematically; the two blind tests covered 14 and 12 questions. The web views have been tested only in Chrome, and not with screen readers. The web views and the MCP server cover Sweden only.

## A lesson for the public sector

AI lowers the barriers to building digital services, but it does not diminish the responsibility of providing them. In a single week it was possible to build a guide, a review app, an MCP server and a working chat. What takes longer is what makes a service reliable: review by people who know the rules, evaluation, clear ownership and a decision about which questions an AI should be allowed to answer.

That is where the value of a structured knowledge base lies. It makes knowledge visible, reviewable and maintainable independently of the service that presents it. An authority with such a knowledge base can have experts review it, see what is confirmed and what is not, and decide which services may draw on it – a guide based on fixed rules today, perhaps a chat later, once responsibility has been settled.

> [!hypotes] The same pattern ought to work wherever the public sector explains rules that change over time and involve several parties: benefits and fees, permit processes, procurement rules or qualification requirements. What would be reused is the approach – facts with sources, dates and verification status, human review that confirms what an agent has checked, and a knowledge base that several services draw on – not the code in Legal Pathways. That is what knowledge-kit and the template are for. Whether the pattern holds up in a real organisation has yet to be tested.
