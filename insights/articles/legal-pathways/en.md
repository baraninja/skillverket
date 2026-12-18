---
title: One knowledge base – many possibilities
slug: legal-pathways
summary: Legal Pathways began as an experiment with sourced AI guidance on work permits. In one week it became a knowledge base that a guide, a review app, an MCP server and an AI chat all read from – and the model for knowledge-kit. This case study shows what was built, why the prototype is not published openly and what remains before something similar can be used for real.
---

A truck driver from Uzbekistan has an offer from a Swedish haulage firm: SEK 33,000 a month. What applies? The question is one of the test questions in Legal Pathways, and it looks simple. The answer still needs facts from several places: the Swedish Migration Agency's salary requirement and which date sets the amount, the government's list of occupations exempt from the requirement, the government's list of countries whose citizens need a visa, and which Swedish mission receives applicants who live in Uzbekistan. The driving licence belongs to yet another authority.

When an AI agent was given the question in a blind test on 3 December 2026, it got the salary right but wrote that the knowledge base did not say whether truck drivers were among the exemptions. That was true: the list was missing. The same day all 27 occupational groups in the ordinance were added, with occupation codes and a note that truck drivers are not one of them. The next time the question is asked, the answer is in the knowledge base, the review app, the guide and the MCP server at once.

That is the point of this case study on a small scale. A knowledge base that several services read from gets better in one place, and the improvement shows everywhere. The article [What applies now?](insikt:fran-dokument-till-ai-anpassad-verksamhetskunskap) describes the idea in general terms, starting from an imagined adviser in Tashkent.[@delmi] This piece is about the project that article only mentioned in passing: how it grew, what the services look like and why a working prototype is still not a finished service.

{{bild:flode}}
The guide from question to plan on a phone (in Swedish). The salary is entered, the plan compares it with the salary requirement and shows the exemptions, and the steps are listed in the order they need to be taken, with who does what. The situation is made up. Local run, screenshot from 18 December 2026 (data version 2a0d45580205).

## From four questions to an experiment

The project started on 1 December 2026 with a narrow task: sourced guidance on a first work permit for a person from outside the EU/EEA who already has a job offer. The development plan set out four questions an applicant or an employer might ask: which pathways exist, which one fits me, what do I do and what does the employer do, and how do the countries differ.

The first version was a skill for Claude Code and a small command-line tool, with one permit pathway per country in Sweden, Finland and Norway. On the same day every fact got two fields that turned out to shape the rest of the project: who checked the fact, an AI agent or a person, and how.

{{figur:lp-tidslinje}}
Figure 1. The project's first week, summarised from the commit history.

On the second day a decision was made that steered the work: Sweden would be completed first, partly because Swedish facts can be reviewed by a person in Swedish. During the week came more permit pathways, licensing routes for regulated professions, a web app, a review function, an MCP server and a public guide. After the sixth day the knowledge base held 46 pathways in four countries, 21 of them Swedish pathways shown in the web views.

## Knowledge kept apart from instructions

A skill is usually an instruction file that an AI assistant reads. In Legal Pathways the instructions are shorter than the knowledge. The instruction file describes the workflow and the rules for the assistant, for example never to invent amounts and never to claim a fact was checked on a date when it was not. The knowledge itself is kept in separate files, one per permit pathway and one per country, with structured facts at the top and a plain-language text below.

This is how the salary requirement looked in the knowledge base on 18 December 2026 (data version 2a0d45580205), shortened:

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

Each field answers a question that would otherwise be guesswork: which date sets the amount, where the fact is stated, when and how it was checked, who did it and when it must be checked again. The text is in Swedish and English in the same entry, so a translation cannot drift from the original without it showing. The source is the Swedish Migration Agency's page on salary requirements.[@mv-lonekrav] The amount is the one that applied when the excerpt was taken; it changes when the requirement changes.

The separation means the same files can be read by more than one AI assistant. The skill reads them directly. The command-line tool reads the same files without a network and without a language model. The web app, the guide and the MCP server are built from them.

{{figur:lp-ett-underlag}}
Figure 2. The instructions are used only by the skill. The knowledge base is checked at every build and used by five services. The chat in the guide reads the same knowledge base through the MCP server; it is a prototype that has run with a language model in a test environment but is not published.

## One fact through the chain

The salary requirement shows how it fits together. An AI agent read the Migration Agency's page on 3 December and entered the amount with sources and dates. Two days later a person marked the fact as correct in the review app. From then on the same entry is used by every service: the guide compares a salary with the requirement, the MCP server works out the amount for a given application date, and the chat takes the amount from a lookup and the link from the source.

{{figur:lp-sparbarhet}}
Figure 3. The salary requirement from the Migration Agency's page to the services. The details refer to data version 2a0d45580205 on 18 December 2026.

What holds the chain together is a single status rule. A fact counts as confirmed only if it is checked and its review date has not passed. The rule is worked out the same way in the guide, the review app, the MCP server and the chat, but the services do different things with the result, and on purpose. The review app is there to make things visible: it shows every fact, stale ones included, and marks them so that they can be checked. The guide and the chat give answers and must therefore avoid unconfirmed ones. The MCP server hands over the fact with its status, and whoever uses the answer decides.

{{bild:granskningsdatum}}
The same section of the plan twice (in Swedish). On the left, today. On the right, with the date set to 1 July 2027, after the salary requirement's review date: the guide shows no amount and refers to the Migration Agency. The date is simulated in a local run; the knowledge base is the same. Screenshot from 18 December 2026.

## Sources, dates and conflicts

Three kinds of metadata turned out to carry more of the work than expected.

**The source register.** Every source has an entry with publisher, title, address, when it was read, whether the agent could actually read it and when it must be read again. The Swedish part has 437 sources. A source used by several permit pathways exists once and knows which facts it supports. A rule in the knowledge base says that an AI agent cannot verify against a source it has not been able to read.

**Dates.** Amounts change, and the date that decides whether a rule applies is not always the date that decides its amount. For the salary requirement the decision date decides whether the requirement applies and the application date sets the amount. The EU Blue Card salary threshold has three periods in the knowledge base, each with its own regulation. Such rules can be computed, and the same calculation is used in the app, the guide and the MCP server. A passed review date means the fact must be checked against its source, not that the rule has ended.

**Source conflicts.** When two official sources say different things, it is recorded as a conflict, with what each source says, which one is followed and why. A fact cannot be marked as verified while a conflict about it is unresolved. The Swedish part has 46 such conflicts. One concerns the EU Blue Card: the Migration Agency's pages for employers gave the wrong year for when a new salary threshold took effect, and the regulation is followed.

{{bild:konflikt}}
A source conflict in the source register (in Swedish). The label says openly that the weighing was done by an AI agent and has not been reviewed by a person. Screenshot from 18 December 2026.

Uzbekistan appears here too. For people living in Uzbekistan, the Migration Agency's selector names the embassy in Amman, while swedenabroad.se says the consulate-general in Istanbul handles applications.[@swedenabroad-uz] The knowledge base follows the Migration Agency, which handles the application, but shows both.

{{bild:visum}}
The visa box in the review app with Uzbekistan selected (in Swedish). The difference between the sources is shown rather than smoothed over. Screenshot from 18 December 2026.

## The person in the loop

The checks against the sources were made by AI agents. Reviewing what the agents concluded is something only a person can do, and this is where the project's biggest limitation lies.

The review app shows every fact with its text, amount, the agent's note, sources and check date. The reviewer chooses Correct, Wrong or Unclear. The marks are stored with a fingerprint of the fact and imported into the knowledge base with a command that first shows what would change. Only facts marked as correct and unchanged since then get the status verified by an AI agent and a person. Wrong and unclear are listed for correction.

{{bild:granska}}
A card in review mode (in Swedish). The agent's note shows how the fact was interpreted, so the reviewer can judge the interpretation and not just the text. Screenshot from 18 December 2026.

On 5 December, 36 facts were reviewed this way: every application fee in the Swedish permit pathways and the salary requirements for work permits, the EU Blue Card and extensions. Of more than 2,000 verified facts in four countries, those are all that a person has reviewed.

{{figur:lp-granskning}}
Figure 4. Verified facts per country, and how many of them a person has also reviewed.

{{bild:oversikt}}
The review app's overview (in Swedish). The label 36 of 751 facts reviewed by a person is on the front page, not in a footnote. Screenshot from 18 December 2026; amounts and counts change when the knowledge base is updated.

The project also tried letting AI agents review each other's work. Two independent agent reviews on 5 and 6 December produced 529 findings in total, from outright errors to overstatements and inconsistencies, and all were addressed according to the project's documentation. The agent reviews do not replace human review. The project also collected 41 questions and tips for the authorities, where sources disagree or a page appears to be wrong. None of them has been sent.

## The guide and the chat

The same knowledge base is used today by five services: the skill in Claude Code, the command-line tool, the review app, the MCP server and the public guide. The guide has one entrance for people who want to work in Sweden and one for those who want to recruit, in Swedish and English. The guide's own texts are written by hand, but every rule, amount, date and link comes from the knowledge base. The build rejects a guide text that contains a number.

{{bild:guide-sv}}
The guide's start page with its two entrances, in Swedish. Local run, screenshot from 18 December 2026.

{{bild:guide-en}}
The same guide in English on a phone. Screenshot from 18 December 2026.

A chat for follow-up questions was also built for the guide. It has no knowledge base of its own. A language model looks up the facts through the MCP server, with six of the seven read-only tools that other AI assistants can use, for example to fetch a permit pathway, work out a date-governed rule or check visa requirements.[@mcp] This is also the clearest way to show what an MCP server is for: the person asking does not see the tool calls, but the amounts in the answer are meant to come from them.

{{figur:lp-mcp}}
Figure 5. The chat's path from question to answer. The model words the answer, but the amounts are meant to come from the MCP server's lookups, and the server checks the answer before it is shown.

Before an answer is shown, the server makes a mechanical check. Every number in the answer must appear in the lookups or in the question, every fact the answer refers to must have been looked up, and links are taken from the facts' sources, not from the model's text. If the answer refers to a fact that is not confirmed, the answer becomes a note that the fact needs to be clarified with the authority. The check catches made-up amounts and dates. It cannot tell whether the model has understood the question, chosen the right rule or drawn the right conclusion. An answer can have the right amount and still be wrong.

{{bild:chatt}}
The chat as a side panel next to the plan, with a made-up question (in Swedish). The MCP lookups, the check and the links are real. The wording comes from a test service standing in for the language model, so no question was sent to an AI provider. Local run, screenshot from 18 December 2026.

## From working prototype to reliable service

In December 2026 an open demonstration was prepared: an address of its own, an entrance explaining what the services are, an info bar in every view, and the chat with a daily cost cap and a limit per visitor. It all worked technically, and in the test environment the chat had answered with a real language model. It was the work of making it public that raised the questions the prototype could not answer.

**Personal data.** A chat about work permits draws out real situations: citizenship, salary, family, sometimes a personal identity number. The prototype asked for made-up details and stopped obvious personal data, but a filter cannot find everything. The questions would be processed by an AI provider outside the EU, and no data protection assessment had been made.

**Review.** 36 of 751 Swedish facts had been reviewed by a person. The rest had been checked by AI agents. That is enough for an experiment, but not for answers someone might act on.

**Quality assurance.** The check in the chat secures the numbers, not the interpretation. Nobody had systematically evaluated whether the answers were right for the situations described.

**Responsibility.** A knowledge base that several services rely on needs someone who follows rule changes and answers for the content. That role does not exist in an experiment.

**The provider's terms.** Anthropic's Usage Policy, in the version effective from 8 December 2026, counts advising an individual on their legal rights and obligations, and determining someone's immigration, asylum or citizenship status, as high-risk areas.[@aup] When an AI service makes a recommendation to or about a specific individual in those areas, a qualified person must meaningfully review the recommendation with the authority to change it, and it must be disclosed that AI was used. The policy explicitly excludes general information and educational content, such as explaining what a law says without applying it to the individual's circumstances, as well as applying a fixed rule where the model exercises no judgment about the individual. Information about migration is therefore not prohibited. But the line runs through exactly the question the chat was built for. The guide compares a salary with a fixed rule. A chat that takes a person's occupation, country and salary and says what applies to that person comes close to an individual recommendation, and there a mechanical check is not enough.

The conclusion was not to publish the prototype openly. Legal Pathways remains a private test and development environment, with everything that has been built, and this case study shows the services in screenshots instead. It was not a technical problem that stopped the demonstration. It was the question of who takes responsibility for the answers.

## What remains before real use

Before a service like this can be used by applicants, employers or advisers, more than technology is needed:

- **Systematic expert review** of the knowledge base, by people who know the rules, and not only of the facts that are easiest to check.
- **Evaluation of the AI answers and the legal interpretations**, with realistic typical cases and clear criteria for what a correct answer is.
- **Qualified human oversight** where the answers concern an individual's situation and the rules or the provider's terms require it.
- **Clear ownership and routines for rule changes**, so that someone notices when an authority changes an amount or a page.
- **A data protection assessment and a review of the providers' terms**, including where the questions are processed and how long they are kept.
- **User testing** with the groups the service is meant for.

Reviewing the knowledge base is necessary but not sufficient. A fully reviewed knowledge base does not guarantee that a language model picks the right fact, understands the question or draws the right conclusion. That is why both the review and the evaluation of the answers are needed.

## From experiment to tools

Legal Pathways came first. The approach – one fact per entry, a source register, review dates, source conflicts, human review with fingerprints and a read-only MCP server – was built for a single subject during the first week of December 2026.

Each part answered a need discovered in the work. Amounts that changed called for date-governed rules and review dates. Sources that disagreed called for a way to record conflicts. The AI agents' checks called for a person who could confirm them, and the fingerprint makes sure a confirmation does not carry over when the fact changes. Several services that were to give the same answers called for a shared knowledge base and a shared status rule.

From 6 December the approach was made general in two other projects: the toolkit knowledge-kit and the template knowledge-package-template.[@kk][@kpt] The toolkit's README itself says that the approach comes from an earlier project with sourced guidance on work permits. The template describes a format anyone can use for a subject of their own, and the toolkit has counterparts to what Legal Pathways built for migration: package checks, a review web app, import of assessments, an MCP server and recurring checks against the sources.

The relationship runs one way only. Legal Pathways does not use knowledge-kit or the template; it has its own code and its own format. It was the concrete experiment that showed what a general solution needed to contain.

> [!tolkning] The order is part of the story. A concrete organisational problem came first, and the reusable methods and tools grew out of it. Future interactive demonstrations on Skillverket can be built with knowledge-kit in lower-risk areas, where the answers do not concern an individual's rights.

## What the project has taught me

The article on knowledge packages sums up four lessons from the project: that dates were harder than content, that the sources' own text was needed, that sources sometimes disagreed, and that human review was the bottleneck. Three more belong here.

**Gaps show only when someone asks.** According to the project's review of the blind tests, the gaps did not lead to wrong answers, but they made the answers less useful. The truck driver learned that the salary was not enough, but not whether the exemption for certain occupations applied.

**Sources break and close.** Authority pages move and addresses stop working. Finland's immigration service Migri has blocked automated retrieval since its new website on 1 December 2026. That is why Finland deliberately has only two permit pathways in the knowledge base.

**Every new surface needed the same status rule.** The rule has to be worked out the same way in the app, the guide, the MCP server and the chat, or one surface may give an answer that another has stopped giving. It is therefore worked out against today's date when the page is shown, not when it was built.

> [!notera] Legal Pathways is an experiment, not a service in operation. No applicant, employer or adviser has used the services in a real case. Answer quality with and without the knowledge base has not been compared systematically; the two blind tests covered 14 and 12 questions. The web views have been tested only in Chrome, and screen readers have not been tried. The web views and the MCP server cover Sweden only.

## A lesson for the public sector

AI lowers the threshold for building services, but not the threshold for taking responsibility for them. In one week it was possible to build a guide, a review app, an MCP server and a chat that work. What takes longer is what makes a service reliable: review by people who know the rules, evaluation, ownership and a decision about which questions an AI should be allowed to answer.

That is where the value of a structured knowledge base lies. The knowledge becomes visible, reviewable and possible to update independently of the service that shows it. An authority with such a knowledge base can have experts review it, see what is confirmed and what is not, and choose which services may build on it – a guide with fixed rules today, perhaps a chat later, once responsibility is settled.

> [!hypotes] The same pattern ought to work wherever the public sector explains rules that change over time and involve several parties: benefits and fees, permit processes, procurement rules or qualification requirements. What would be reused is the approach – facts with sources, dates and status, a review in which a person confirms what an agent has checked, and a knowledge base that several services read from – not the code in Legal Pathways. That is what knowledge-kit and the template are for. Whether the pattern holds in a real organisation has not been tested.
