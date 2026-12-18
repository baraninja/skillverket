---
title: One knowledge base – many possibilities
slug: legal-pathways
summary: Legal Pathways began as an experiment with sourced AI guidance on work permits. In one week it became a knowledge base that a skill, a review app, a public guide and an MCP server all read from – and the model for knowledge-kit. This case study tells how it happened, what worked, what was hard and what has not been tested.
---

A truck driver from Uzbekistan has an offer from a Swedish haulage firm: SEK 33,000 a month. What applies? The question is one of the test questions in Legal Pathways, and it looks simple. The answer still needs facts from several places: the Swedish Migration Agency's salary requirement and which date sets the amount, the government's list of occupations exempt from the requirement, the government's list of countries whose citizens need a visa, and which Swedish mission receives applicants who live in Uzbekistan. The driving licence belongs to yet another authority.

When an AI agent was given the question in a blind test on 3 December 2026, it got the salary right but wrote that the knowledge base did not say whether truck drivers were among the exemptions. That was true: the list was missing. The same day all 27 occupational groups in the ordinance were added, with occupation codes and a note that truck drivers are not one of them. The next time the question is asked, the answer is in the knowledge base, the review app, the guide and the MCP server at once.

That is the point of this case study on a small scale. A knowledge base that several services read from gets better in one place, and the improvement shows everywhere. The article [What applies now?](insikt:fran-dokument-till-ai-anpassad-verksamhetskunskap) describes the idea in general terms, starting from an imagined adviser in Tashkent.[@delmi] This piece is about the project that article only mentioned in passing: how it grew, what it consists of and what it has taught me. The demonstration can be tried at [legal-pathways-demo.skillverket.se](https://legal-pathways-demo.skillverket.se/).

{{bild:demo}}
The demonstration's start page. The info bar at the top follows the visitor through every view: this is an experiment, not a government service and not advice. Screenshot from 18 December 2026.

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

Each field answers a question that would otherwise be guesswork: which date sets the amount, where the fact is stated, when and how it was checked, who did it and when it must be checked again. The text is in Swedish and English in the same entry, so a translation cannot drift from the original without it showing. The source is the Swedish Migration Agency's page on salary requirements.[@mv-lonekrav] The amount is the one that applied when the excerpt was taken; it changes when the requirement changes and must be checked again by the date given in the entry.

The separation means the same files can be read by more than one AI assistant. The skill reads them directly. The command-line tool reads the same files without a network and without a language model. The web app, the guide and the MCP server are built from them.

{{figur:lp-ett-underlag}}
Figure 2. The instructions are used only by the skill. The knowledge base is checked at every build and used by five services. The chat in the guide reads the same knowledge base through the MCP server; it is prepared but switched off.

## Sources, dates and conflicts

Three kinds of metadata turned out to carry more of the work than expected.

**The source register.** Every source has an entry with publisher, title, address, when it was read, whether the agent could actually read it and when it must be read again. The Swedish part has 437 sources. A source used by several permit pathways exists once and knows which facts it supports. A rule in the knowledge base says that an AI agent cannot verify against a source it has not been able to read.

**Dates.** Amounts change, and the date that decides whether a rule applies is not always the date that decides its amount. For the salary requirement the decision date decides whether the requirement applies and the application date sets the amount. The EU Blue Card salary threshold has three periods in the knowledge base, each with its own regulation. Such rules can be computed, and the same calculation is used in the app, the guide and the MCP server. Facts that change often have a date when they must be checked again. A passed date means the fact must be checked against its source, not that the rule has ended.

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
Figure 3. Verified facts per country, and how many of them a person has also reviewed.

The project also tried letting AI agents review each other's work. Two independent agent reviews on 5 and 6 December produced 529 findings in total, from outright errors to overstatements and inconsistencies, and all were addressed according to the project's documentation. The documentation also says that the agent reviews do not replace human review.

The project also collected 41 questions and tips for the authorities, where sources disagree or a page appears to be wrong. None of them has been sent.

## One knowledge base, several services

The same knowledge base is used in five ways today.

- **The skill** in Claude Code reads the files directly and answers with sources.
- **The command-line tool** looks up pathways, compares them, computes date-governed rules and lists facts that must be checked again.
- **The review app** shows the whole Swedish knowledge base with the source register, open items and conflicts, and works offline.
- **The public guide** has one entrance for people who want to work in Sweden and one for those who want to recruit, in Swedish and English. The guide's own texts are written by hand, but every rule, amount, date and link comes from the knowledge base. The build rejects a guide text that contains a number.
- **The MCP server** gives AI assistants seven read-only tools, among them looking up a permit pathway, computing a date-governed rule, checking visa requirements and finding regulated professions.[@mcp] Every response carries sources and verification status.

The services treat a fact that is not confirmed, or has passed its review date, differently, and on purpose. The review app is there to make things visible: it shows every fact, stale ones included, and marks them so that they can be checked. The guide and the chat give answers and must therefore avoid unconfirmed ones: they show no amount, only that the fact needs to be checked with the authority. The MCP server hands over the fact with its status, and whoever uses the answer decides.

{{bild:guide-sv}}
The public guide in Swedish. The amounts come from the knowledge base; the text around them is the guide's own. Screenshot from 18 December 2026.

{{bild:guide-en}}
The same guide in English on a phone. Screenshot from 18 December 2026.

The guide also has a chat for follow-up questions. It has no knowledge base of its own. A language model looks up the facts through the MCP server, the same facts the guide shows. This is also the clearest way to show what an MCP server is for: the person asking does not see the tool calls, but the amounts in the answer are meant to come from them.

Before an answer is shown, the server makes a mechanical check. Every number in the answer must appear in the lookups or in the question, every fact the answer refers to must have been looked up, and links are taken from the facts' sources, not from the model's text. If the answer refers to a fact that is not confirmed, or has passed its review date, the answer becomes a note that the fact needs to be clarified with the authority. The check catches made-up amounts and dates. It cannot tell whether the model has understood the question, chosen the right rule or drawn the right conclusion for the situation. An answer can have the right amount and still be wrong.

The chat is meant for made-up situations. Before the first question it says that no personal data or real cases should be entered and that the questions are sent to Anthropic. The server stops obvious personal data such as personal identity numbers, phone numbers and email addresses, but no filter can find everything. The chat also has a cap on its estimated cost per day and a limit on how many questions one visitor can ask. It is still switched off. A public AI chat requires decisions on cost, personal data and quality assurance that have not been made, and the cost per question has not been measured in operation. The demonstration's entrance shows whether the chat is on, paused or off.

{{bild:oversikt}}
The review app's overview (in Swedish). The label 36 of 751 facts reviewed by a person is on the front page, not in a footnote. Screenshot from 18 December 2026; amounts and counts change when the knowledge base is updated.

## From experiment to tools

Legal Pathways came first. The approach – one fact per entry, a source register, review dates, source conflicts, human review with fingerprints and a read-only MCP server – was built for a single subject during the first week of December 2026.

After that, from 6 December, the approach was made general in two other projects: the toolkit knowledge-kit and the template knowledge-package-template.[@kk][@kpt] The toolkit's README itself says that the approach comes from an earlier project with sourced guidance on work permits. The template describes a format anyone can use for a subject of their own, and the toolkit has counterparts to what Legal Pathways built for migration: package checks, a review web app, import of assessments, an MCP server and recurring checks against the sources.

The relationship runs one way only. Legal Pathways does not use knowledge-kit or the template; it has its own code and its own format. It was the concrete experiment that showed what a general solution needed to contain. Which parts were needed was discovered while working on a real subject, not in advance.

> [!tolkning] The order is part of the story. A concrete organisational problem came first, and the reusable methods and tools grew out of it. What became general in knowledge-kit had already been tried on a real subject.

## What the project has taught me

The article on knowledge packages sums up four lessons from the project: that dates were harder than content, that the sources' own text was needed, that sources sometimes disagreed, and that human review was the bottleneck. Three more belong here.

**Gaps show only when someone asks.** According to the project's review of the blind tests, the gaps did not lead to wrong answers, but they made the answers less useful. The truck driver learned that the salary was not enough, but not whether the exemption for certain occupations applied.

**Sources break and close.** Authority pages move and addresses stop working. Finland's immigration service Migri has blocked automated retrieval since its new website on 1 December 2026. That is why Finland deliberately has only two permit pathways in the knowledge base.

**Every new surface needed the same status rule.** A fact counts as confirmed only if it is checked and its review date has not passed. The rule has to be worked out the same way in the app, the guide, the MCP server, the chat and the demonstration's entrance, or one surface may give an answer that another has stopped giving. The entrance therefore reads the salary requirement again in the browser and works out its status against today's date, instead of showing what applied when the page was built.

## What has not been tested

> [!notera] Legal Pathways is an experiment, not a service in operation. The knowledge base was built in one week and most of it has only been checked by an AI agent. No applicant, employer or adviser has used the services in a real case. Answer quality with and without the knowledge base has not been compared systematically; the two blind tests covered 14 and 12 questions. The web views have been tested only in Chrome, and screen readers have not been tried. The web views and the MCP server cover Sweden only.

There are also questions the project cannot answer on its own. Who should review the facts for Denmark, Finland and Norway? How often does an amount need checking, and who is responsible when an authority changes its page without anyone noticing? A knowledge base that several services rely on needs a steward, and an experiment does not have that role.

## Reuse in the public sector

> [!hypotes] The same pattern ought to work wherever the public sector explains rules that change over time and involve several parties: benefits and fees, permit processes, procurement rules or qualification requirements. What would be reused is the approach – facts with sources, dates and status, a review in which a person confirms what an agent has checked, and a knowledge base that several services read from – not the code in Legal Pathways. That is what knowledge-kit and the template are for. Whether the pattern holds in a real organisation has not been tested.

Anyone who wants to start does not need to build their own app. The template describes the format, and the toolkit has the review web app and the MCP server. The demonstration shows what it can look like when a subject has come some way, with the weaknesses that remain.

## Try the demonstration

[The demonstration](https://legal-pathways-demo.skillverket.se/) has two entrances. **Try the guide** leads to the guide for people who want to work in Sweden and for those who want to recruit, in Swedish and English, and to the chat when it is switched on. **Explore the knowledge behind it** leads to the knowledge base, the source register, the review with conflicts and open items, and the MCP server, where a couple of tool calls can be tried directly. There you can also follow the salary requirement from the Migration Agency's page through the knowledge base and the review to the guide and the chat. The demonstration runs separately from Skillverket and is a project of its own with its own code and knowledge base. It is not a government service, and the content is not advice.
