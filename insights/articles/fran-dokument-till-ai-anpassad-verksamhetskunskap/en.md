---
title: From documents to AI-ready organisational knowledge
slug: from-documents-to-ai-ready-organisational-knowledge
summary: An alternative to training your own AI models is to invest in the quality of the knowledge the models are given. Whether this gives better answers has not yet been tested. This article discusses what separates sourced, structured knowledge from documents, how it relates to RAG and other established methods, and what two open tools for knowledge packages can and cannot do.
---

When an organisation wants AI to get better at its own work, two answers come to mind: buy a better model, or adapt a model with its own data. A third answer gets less attention. The organisation can improve the knowledge the model has access to when it answers.

[The previous article](insikt:verksamhetskompetens-som-digital-infrastruktur) was about working methods: how a task is done. This one is about factual knowledge: what applies, according to which source, from when and until when. Methods change slowly. Amounts, thresholds and eligibility rules can change on a given date, and an answer that was right last spring can be wrong today.

The question is how organisations can make such knowledge available to AI in a way that is structured, reliable, reusable and maintainable over time. This article is a perspective. It draws on research and established practice, on an example I have tried out in practice, and on two open tools I have developed: [knowledge-kit](https://github.com/baraninja/knowledge-kit) and [knowledge-package-template](https://github.com/baraninja/knowledge-package-template). The tools are new and have not been evaluated against alternatives, so anything said about their benefits is a hypothesis.

## Documents are written for readers

Most of an organisation's knowledge lives in documents: legislation, handbooks, web pages, decisions and memos. They are written to be read by a person who understands the context and can tell for themselves what is the main rule, what is an exception and what has become outdated.

Giving an AI model access to those documents is easy. The most common approach is *retrieval-augmented generation*, RAG: when a question is asked, relevant passages are retrieved and added to what the model sees. The technique was described in 2020, and one of its advantages was that knowledge can be updated by swapping the document collection, without retraining the model.[@lewis] RAG is now the standard way to let AI answer from an organisation's material, and it often works well.

Experience also shows where it falls short. A study of three RAG systems in production identified seven typical failure points. The first is that the answer is not in the documents at all. The others concern the right passage not being found, not making it into the context, or not being used correctly. The authors concluded that such a system can only be validated in operation, that its robustness evolves over time, and that metadata improves retrieval.[@barnett] A study of legal AI tools that retrieve from legal sources found that 17–33 percent of answers contained fabricated or incorrectly grounded statements.[@magesh]

From an AI model's point of view, documents often lack exactly what an experienced reader supplies:

- which statement applies at which point in time
- which source carries more weight when two disagree
- what has been checked, by whom and when
- what the documents do *not* answer.

A person handles this with judgement. A model can mix an old and a new version of the same page and still produce a coherent answer.

By structured organisational knowledge I mean knowledge broken down into discrete facts, where each fact carries its own quality information: a reference to the exact place in the source, the status of the check against the source, a date by which it must be checked again and, where needed, a validity period. What differs from documents is not the file format, but that the knowledge carries information about its own reliability.

{{figur:uppgift}}
Figure 1. A fact in a knowledge package. The example comes from the sample package in knowledge-package-template, which is based on the Swedish Public Holidays Act.

## Not a new concept, and that is a strength

The idea of breaking knowledge into checkable units with sources is old. That is worth saying clearly, because there is a lot to learn from what came before.

- **Knowledge engineering.** The expert systems of the 1970s and 1980s rested on formalising experts' knowledge as rules, work that was called *knowledge engineering*. As early as 1977, Edward Feigenbaum described the acquisition of experts' knowledge as the bottleneck in building such systems.[@feigenbaum]
- **Wikidata.** Every statement in Wikidata can carry references, and statements can be ranked. A statement known to be wrong is marked as deprecated, while a value that used to be correct gets start and end dates instead.[@wikidata] That is almost exactly the model needed for rules that change on a given date.
- **Nanopublications.** In research, it has been proposed to publish individual assertions together with their provenance and publication information.[@groth] The FAIR principles for research data require data and metadata to carry detailed provenance.[@fair]
- **Docs-as-code.** Documentation can be written and maintained with the same tools as software: version control, review of changes and automated checks.[@docsascode]
- **Create once, publish everywhere.** In 2009, the US broadcaster NPR described how content kept separate from its presentation can be reused across many channels from a single store.[@cope]
- **Rules as code.** The OECD has described how rules can be drafted in an official version that both people and machines can read.[@mohun] The Catala programming language has been used to write tax and benefit rules as executable code.[@catala]

> [!tolkning] A knowledge package, as the term is used here, combines these ideas: discrete, sourced facts as in Wikidata, maintained like code and published to several channels from one store. What is new is at best the combination, and the fact that the channels now include AI environments, through Agent Skills and the Model Context Protocol (MCP). It is not a new approach.

A package sits between ordinary guidance and rules as code. Most facts are text with sources. A few rules, such as an amount that applies from a certain date, can be made computable. The tools described below store such values in structured form but do not compute rules. The rest stays as text, because most questions in practice cannot be reduced to a rule.

{{figur:spektrum}}
Figure 2. Four ways to give AI access to organisational knowledge. They are not mutually exclusive.

## A complement to RAG, not an alternative

It would be wrong to set knowledge packages against RAG. A package can be the collection that RAG retrieves from. A small package can also be placed in the model's context in full. One comparative study found that long-context models on average answered better than RAG when resources allowed, while RAG was far cheaper.[@li] A package of a few hundred facts can fit in full; an archive of tens of thousands of pages cannot. A third option is a tool that searches the package and hands the facts, with sources and status, to the model, which is what an MCP server does.

There are also automated ways to structure documents. Microsoft's GraphRAG lets a language model build a knowledge graph from the texts, which according to its authors improves answers to questions that need an overview of the whole collection.[@graphrag] The graph is then produced by a model, not checked against the sources. A knowledge package is smaller and more expensive to build, but each fact records whether and how it has been checked against its source, and quotes are checked automatically against the source text. The techniques can be combined, so that automatically extracted statements become proposals that are checked before they are added.

The most instructive public-sector example is the UK's GOV.UK Chat, an AI assistant that answers only from guidance published on GOV.UK. It is built on RAG, and its developers added metadata and re-ranking that favour authoritative, current pages.[@govuk-dev] In the latest published evaluation, the share of answers rated accurate rose from 76 to 90 percent. An answer counted as accurate only if it met all the standards of published content.[@govuk-chat]

> [!tolkning] GOV.UK Chat shows two things. Well-maintained content with metadata about currency was part of the solution, not an alternative to RAG. And even with a very carefully maintained public website as its source, one answer in ten fell short of the standard.

Few studies compare a curated source with raw ones. A Japanese study of a cancer-information chatbot found fewer fabricated statements when answers drew on an expert-reviewed source than when they drew on web search. On questions the source did not cover, the chatbot declined to answer more often.[@nishisako] It is one study in one domain, but it points to a trade-off that may hold more generally: a bounded source gives fewer wrong answers, but also fewer answers.

### Why not train your own model?

Fine-tuning a model on your own data is another way to add knowledge. Research suggests it is a poor fit for factual information. One comparison found that RAG did better than fine-tuning, both for knowledge the model had seen in training and for entirely new knowledge.[@ovadia] Another study found that models learn new facts slowly through fine-tuning, and become more prone to fabricate once they have learned them.[@gekhman] Fine-tuning is better suited to form and behaviour than to facts that change on a given date. A fact stored in a model's weights also cannot be traced to a source or corrected without retraining.

This supports the article's starting point, but it does not show that a knowledge package gives better answers than well-kept documents. That question is open, and I return to how it could be tested.

## An example: information about routes to work in Sweden

One area where the need is plain is information about regular migration pathways: the legal routes to work and study in Sweden for people from outside the EU.

In December 2026, the Swedish Migration Studies Delegation (Delmi) published a report on how regular pathways are organised and how information about them is provided in Pakistan, Uzbekistan and Iraq, and what this means for Sweden.[@delmi] The study rests on 29 interviews with 48 people at authorities, organisations and advice centres in the three countries and in Sweden. It is not designed to measure effects, and potential migrants were not interviewed. Even so, it describes the information problem concretely.

- **Information is scattered.** In Sweden, "responsibility and information are spread across multiple actors", and between the systems in Sweden and in countries of origin there is no "durable link" that brings together verified opportunities.[@delmi]
- **Rules change.** The salary requirement for work permits was raised to 90 percent of the median wage on 1 June 2026, with 75 percent for about twenty shortage occupations, and the option to switch from asylum to a work permit (*spårbyte*) was abolished on 1 April 2025. Drawing on an interview with an advice centre in Baghdad, Delmi notes that changing visa rules, admission requirements and policy make updating and source-checking part of counselling practice itself.[@delmi]
- **Target groups need different information.** A centre in Erbil described how the content differs completely between rural youth centres and universities, and how the information has to be tailored to different demographic groups.[@delmi]
- **Advisers need current material.** Without up-to-date information on employers, programmes, qualification requirements and application routes, counselling often stops at general orientation.[@delmi-pb] The report recommends that a national strategy clarify which actors are responsible for ensuring that counsellors in non-EU countries receive "up-to-date information on Swedish migration rules, qualification requirements and recruitment opportunities".[@delmi]

The report's main point is just as important. Information is most useful when it is connected to actual opportunities for work or study, and it "cannot compensate for limited, selective or relatively inaccessible migration pathways". Delmi writes that what is needed is not primarily more stand-alone information efforts but a durable institutional link between actors in Sweden and in countries of origin.[@delmi][@delmi-pb] The report does not discuss AI or chatbots.

> [!notera] Delmi has not assessed or recommended any technical solution. The report is used here to describe the problem, not as evidence that the approach below works.

### The idea: one source for several audiences

What makes the example interesting is that the same facts are needed by many. A potential migrant wants to know which route fits. An employer wants to know what hiring requires. An adviser in Baghdad or Tashkent needs current information on Swedish rules. A caseworker needs to check what was said and on what basis. Today, each of them gathers the facts from the Swedish Migration Agency, the National Board of Health and Welfare, the Swedish Institute and other sources, and puts them together on their own.

The idea is to build one shared, sourced knowledge base about the routes and let several services read from it:

- public guidance in several languages
- AI support for potential migrants, with answers that point to the facts and their sources
- knowledge support for employers and recruiters
- support for advisers, agencies and other organisations
- a review tool where subject experts check and correct the facts.

{{figur:ettunderlag}}
Figure 3. One shared knowledge base can be read by several services for different audiences. Experts' verdicts go back to the base, not to each service separately.

I have tried the idea in a prototype, Legal Pathways, covering first work permits in Sweden and licensing for a few regulated professions. The code is not public, and the prototype is not a finished service. It does suggest that the approach is workable, and it shows where the difficulties lie:

- **Dates were harder than content.** For the salary requirement, the decision date determines whether the requirement applies, while the application date determines the amount. Such rules became computable rules rather than free text, so that the answer is right even for someone asking about an application already submitted.
- **The sources' own text is needed.** AI agents' web-fetching tools often return summaries instead of the source's text, and some agencies' websites block automated retrieval. Checks therefore have to be made against saved copies of the sources' text.
- **Sources sometimes disagree.** An agency's guidance could differ from the legislation. Such conflicts had to be recorded openly rather than settled silently.
- **Maintenance is the main job.** The rules changed several times in 2025 and 2026. Each change means the affected facts have to be checked again.
- **Human review is the bottleneck.** The agents could check many facts against their sources. Only a small share could be reviewed by a person, and that difference needs to show in every answer.

> [!hypotes] A shared base could reduce the risk that web guidance, a chatbot and advisers' material say different things, and mean that a rule change only has to be entered in one place. This has not been studied.

Just as important is what such a base cannot do. It creates no new routes and no matching between employers and job seekers, and it does not replace the institutional link Delmi calls for. Nor does it solve the problem of trust. Delmi notes that informal sources, such as networks of family and earlier migrants and sometimes smugglers, may be seen as more credible than official channels, and that information therefore needs to be more than correct: it must also fit the situation, be up to date and be linked to options people see as possible.[@delmi] Experience with AI chatbots in this field is also mixed. The Finnish Immigration Service closed its chatbot in 2024, saying it could not meet customers' needs.[@migri]

## From example to tools

Knowledge-kit and knowledge-package-template are an attempt to make the approach reusable in other domains. Both are public on GitHub and can be used by anyone.

**The template** describes the format. A package is a folder of plain text files: a manifest stating what the package does and does not cover, a source register, one file per fact, and notes on open questions, source conflicts and things to watch. It comes with a small sample package on Swedish public holidays. The template is licensed CC0, so whoever creates a package chooses the licence for its content.[@kpt]

**The toolkit** contains what is needed to work with packages:[@kk]

- the `kp` command, which validates a package, fetches the sources' text, looks up every quote in it and builds a versioned release
- a read-only MCP server with four tools: package information, search, a single fact and a single source
- a review web app where a subject expert marks each fact as Correct, Wrong or Unclear (Stämmer, Fel, Oklart in the Swedish interface) without editing any files
- a recurring check that selects the sources due for rechecking and lets an AI agent compare the facts with the sources' current text; substantive changes become proposals for a person
- ready-made delivery formats: a skill for Microsoft 365 Copilot, a Claude Code plugin and an MCP server to run on your own server
- Claude Code skills that support each step, from a first draft to maintenance.

The format keeps three ideas apart. The source check records what an AI agent or person saw when the fact was compared with its source. Human review applies to one version of a fact, and a change to the claim or its citation requires a new review. The review date says when the fact must be checked again, not that it has stopped applying.

The subject expert does not need to be an AI developer. The review happens in a web browser, and the result is a file of verdicts. Whoever maintains the package imports it after first seeing what would change, and no verdict overwrites another.

> [!notera] The tools are new. Both repositories were created in December 2026, and the `kp` engine is at version 0.1.9. The tools' automated tests pass, and the tools have been tried on a few test packages of my own. The interface and skills are in Swedish. Search is based on words and word forms, not semantic search. The quote check confirms that a quote occurs in the source's text, not that the claim follows from it. Reviewer names are not verified. The Copilot delivery is checked against the platform's format but has not been tried in Copilot. No one has compared answer quality with and without a package.

## Where it could fit in municipalities and regions

The approach fits best where facts are numerous, change regularly, come from several sources and are needed by different audiences. Some examples from Swedish municipalities and regions:

- **Employer policy.** Provisions in collective agreements and law, and what changes after a bargaining round. Managers, HR and union representatives need the same facts for different purposes.
- **Public procurement.** Thresholds that the European Commission usually revises every two years, rules on direct awards and guidance from several agencies.
- **Skills supply.** Eligibility requirements, licensing routes and support for retraining and study, which change with political decisions.
- **Information security.** Regulations and requirements that have changed rapidly in recent years, and that both the organisation and its suppliers need to know.
- **Emergency preparedness.** Responsibilities and obligations under law and agreements, where the facts must be right exactly when they are needed.
- **Local government finance.** Tax-base forecasts, the equalisation system and rules for budgeting and accounting, with figures that apply to a given year.

Packages can be shared between organisations. A shared package on legislation and agreements can be complemented with a local one on the organisation's own guidelines, in the same way as [the previous article](insikt:verksamhetskompetens-som-digital-infrastruktur) described for working methods. Copyright needs attention. In Sweden, legislation and official decisions are not protected by copyright (section 9 of the Copyright Act), but reports and other material are subject to the publisher's terms, and quotes should be kept short.

## Costs, risks and when it is the wrong choice

**Maintenance costs.** The bottleneck of the expert systems still applies: knowledge has to be elicited, checked and kept current. AI agents can do much of the checking against sources, but human review cannot be automated away. A package that nobody maintains becomes worse than the documents it was built from, because it looks more reliable than it is.

**Breaking knowledge down can lose context.** A fact lifted out of its context can mislead. Assessments that must take an individual's situation into account cannot be written as facts, and should be marked as precisely that: assessments the authority makes.

**Status can be read as a guarantee.** "Checked against the source by an AI agent" may be read as if the fact had been reviewed. The difference between the agent's check and human review must show in every answer, and neither means that the authority stands behind the fact.

**The package is not the source.** A package built by someone other than the responsible authority is a compilation, not an official statement. That must be clear, and it is one reason why the package should be maintained by, or together with, those who own the sources.

There are also situations where a knowledge package is not the right answer:

- when the knowledge is small and stable, so that well-kept documents are enough
- when the knowledge is mainly experience and judgement that cannot be written down as facts
- when questions require an overview of large text collections, where RAG or GraphRAG fits better
- when nobody has the mandate and time to maintain the package.

## What needs testing

The central question is whether structured, sourced knowledge gives better answers than the same sources as ordinary documents. A reasonable experiment would have the same models answer the same questions under five conditions:

1. no knowledge support
2. the original documents, through RAG or in full
3. the same facts as in the package, but as running text without status, dates or citations
4. the knowledge package, through MCP or in full
5. the package plus explicit rules on how status and dates are to be reported.

Comparing conditions 3 and 4 separates the effect of the structure from the effect of the selection.

The questions should include ones the material does not cover, to measure whether the model abstains, and ones about rules that have recently changed, to see whether the model keeps to the right date. Answers can be judged claim by claim against the sources, as established measures of factual precision do,[@factscore] and the citations can be checked separately.[@alce] Subject experts should judge a sample, and the cost of building and maintaining the package should be reported. Without that figure, there is no way to tell whether the improvement is worth the price.

Migration pathways are a good test domain, because the rules change often and errors have real consequences.

## Open questions

- **Who should own a shared package** when the sources belong to one agency but the need exists in many places?
- **How small should facts be** to be checkable without losing their context?
- **Can human review scale**, and what should an answer say about facts no person has reviewed?
- **How do organisations find and trust each other's packages?** That may require registries, signing and shared quality rules.
- **Does structure give better answers?** That is the empirical question that decides whether the investment pays off.

The argument of this article is therefore cautious. Organisations that want AI to do better at their work have an alternative to training their own models: taking care of the knowledge the models read. How large the difference is in practice is an open question, and the answer determines how much the knowledge is worth investing in.

Skillverket is an independent, open experiment, not an official initiative of any employer or public body. Knowledge-kit and knowledge-package-template are open to scrutiny and further development.
