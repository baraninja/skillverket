---
title: What applies now? From documents to AI-ready organisational knowledge
slug: from-documents-to-ai-ready-organisational-knowledge
summary: An adviser in Tashkent has to explain the pathway to working in Sweden to a nurse. The information is held by two public authorities and changes over time. Starting from this hypothetical example, the article asks how organisational knowledge can be maintained as a resource in its own right, independent of any AI model, so that people and AI systems can rely on the same base, and what is still to be tested.
---

Three people staff a migrant resource centre in Tashkent. They are expected to answer questions about any country their visitors are interested in. "We might just have been talking about Sweden, and twenty minutes later someone comes along and asks about Russia, which has completely different legislation," one of them told the Swedish Migration Studies Delegation (Delmi). A session usually lasts nearly an hour, because "you answer one question, and then the next one pops up". Much of the contact happens on Telegram and Instagram, and most of the information is given in very simple Uzbek.[@delmi]

Suppose the next visitor is a nurse who wants to know whether working in Sweden is possible. The nurse is a fictional example; the questions are the ones Swedish rules give rise to. Can I get a work permit? How will a degree from Uzbekistan be assessed, and how much Swedish do I need?

The answers exist, but in different places. The National Board of Health and Welfare (Socialstyrelsen) describes a five-step route, from a review of the education through a knowledge test, a course on Swedish legislation and a period of supervised practice to the application for a licence. Swedish is needed from the second step, and the route usually takes two to four years.[@sos-ssk] The Swedish Migration Agency sets several conditions for a work permit, among them a contract of employment and terms in line with collective agreements. There is also a salary threshold: normally at least 90 percent of the median wage, but 75 percent for nurses with a foreign degree who are in the process of getting a Swedish licence. What counts is the median wage at the time of application, which changed in June 2026.[@mv-anstalld]

So the adviser has to find information from two agencies, work out how it fits together, check that it is still current and explain it in Uzbek, before the next person asks about Russia. An AI assistant could help with the searching, summarising and translating, but when rules change it also needs current, reliable material. This article is about that material. Its thesis is that organisational knowledge should be maintainable as a resource in its own right, independent of AI model, vendor and use. Models get replaced. The knowledge, the sources and the review work can live on. The same base can then serve the adviser, the applicant and an employer in Sweden, as well as the AI systems that help them.

## A problem many share

In December 2026, Delmi published a report on how regular migration pathways are organised and how information about them is provided in Pakistan, Uzbekistan and Iraq, and what this means for Sweden.[@delmi] The study rests on 29 interviews with 48 people at authorities, organisations and advice centres. It is not designed to measure effects, and potential migrants were not interviewed. In Sweden, "responsibility and information are spread across multiple actors", and between the systems in Sweden and in countries of origin there is no "durable link" that brings together verified opportunities. Changing rules make updating and source-checking part of counselling practice itself.[@delmi]

The report's main point matters just as much. Information "cannot compensate for limited, selective or relatively inaccessible migration pathways", and what is needed is not primarily more stand-alone information efforts but a durable institutional link between actors in Sweden and in countries of origin.[@delmi][@delmi-pb] The report does not discuss AI.

> [!notera] Delmi has not assessed or recommended any technical solution. The report is used here to describe the problem, not as evidence that the approach this article discusses works.

Delmi's link is institutional, not technical. But when every adviser, employer and applicant compiles the same fragmented rules separately, the likely result is duplicated work and conflicting answers. At that point it becomes a question of infrastructure: whether there is a shared, checked base to work from.

Nor is the problem peculiar to migration. A procurement officer who needs the current threshold, an HR officer applying a new collective agreement and a caseworker deciding on a benefit all ask the same three questions: what applies now, according to which source, and since when? Such facts often change on a set date, and an answer that was right last spring can be wrong today.

[The previous article](insikt:verksamhetskompetens-som-digital-infrastruktur) was about working methods: Agent Skills that describe how a task should be done, and that an organisation can own and maintain independently of the model. This one is about the facts that work has to rest on. The two complement each other. A skill can describe how the adviser walks through the route to a licence, and a knowledge package can supply the current facts about the salary requirement and the knowledge test.

When an organisation wants AI to get better at its own work, two answers come to mind: buy a better model, or adapt a model with its own data. A third gets less attention: improving the knowledge the model reads, in a maintainable form that I call knowledge packages. Two questions then tend to get mixed up. Do knowledge packages give better answers from AI systems? And do they give the organisation something else of value, such as easier maintenance, review, traceability and control over its own knowledge? The answer to the second could be yes even if the answer to the first is no. Neither benefit has yet been systematically evaluated for the approach described here. This perspective article draws on research and established practice, on a prototype I have built, and on two open tools I have developed: [knowledge-kit](https://github.com/baraninja/knowledge-kit) and [knowledge-package-template](https://github.com/baraninja/knowledge-package-template).

## When AI reads the documents

Much of an organisation's documented knowledge sits in texts written for people who already know the context. A common way to connect them to an AI model is *retrieval-augmented generation*, RAG: when a question is asked, relevant passages are retrieved and added to what the model sees. One of the key advantages highlighted when the technique was described in 2020 was that knowledge can be updated without retraining the model.[@lewis] Making it work well is harder. A study of three RAG systems in production identified seven typical failure points, from the answer missing from the documents to the right passage not being found or not being used. According to the authors, such systems can only be validated in operation.[@barnett] A study of legal AI tools that retrieve from legal sources found that 17–33 percent of answers contained fabricated or incorrectly grounded statements.[@magesh]

Now suppose the adviser puts the nurse's questions to an AI assistant that searches the web. It may find the Migration Agency's current page, but also older articles and posts that give the salary requirement based on an earlier median wage, or leave out the exception for health professions. According to Delmi, the digital environment in Uzbekistan is also full of fake job offers and misleading information, and the advisers' work is as much about sifting out what is wrong as about spreading what is right.[@delmi] An assistant that summarises what it finds can weave an old and a new version of the same rule into one fluent answer without it being obvious.

To an AI model, documents often lack exactly what an experienced reader brings: which statement applies at which time, which source carries more weight when two disagree, what has been checked and by whom, and what the documents do *not* answer.

By a knowledge package I mean a collection of discrete facts, each carrying its own quality information: a reference to the exact place in the source, the status of the check against that source, a date by which it must be checked again and, where needed, a validity period. What sets a package apart from documents is not the file format, but that the knowledge carries information about its own reliability. Figure 1 shows how the exemption for nurses working towards a licence could look as a fact in such a package.

{{figur:uppgift}}
Figure 1. A fact in a knowledge package. The example was constructed for this article from the Swedish Migration Agency's page on work permits for employees, and its fields follow the format in knowledge-package-template.

## Not a new concept

The idea of breaking knowledge into checkable, sourced units is old.

- **Knowledge engineering.** The expert systems of the 1970s and 1980s rested on formalising experts' knowledge as rules. As early as 1977, Edward Feigenbaum described acquiring that knowledge as the bottleneck.[@feigenbaum]
- **Wikidata.** Statements can carry references, and a value that used to be correct gets start and end dates instead of being removed.[@wikidata] That is close to the model needed for rules that change on a given date.
- **Nanopublications and FAIR.** Researchers have proposed publishing individual assertions with their provenance,[@groth] and the FAIR principles require detailed provenance.[@fair]
- **Docs-as-code and multi-channel publishing.** Documentation can be maintained with the same tools as software,[@docsascode] and content kept separate from its presentation can be reused across many channels, as the US broadcaster NPR described in 2009.[@cope]
- **Rules as code.** The OECD has described how rules can be drafted in an official version that both people and machines can read,[@mohun] and the OpenFisca platform[@openfisca] and the Catala programming language[@catala] have been used to write tax and benefit rules as executable code.

> [!tolkning] A knowledge package, as the term is used here, combines these ideas: discrete, sourced facts as in Wikidata, maintained like code and published to several channels from one store. What is new is at best the combination. What makes the old ideas more interesting now is that language models can work at both ends. They can help build and maintain the knowledge by proposing facts from source texts, locating quotes and watching for changes, which is part of the expert systems' bottleneck. And they can use the knowledge in conversation, in the adviser's or the applicant's language, through Agent Skills and the Model Context Protocol (MCP). Experts are still needed, but at best they can spend more of their time judging and less of it gathering.

A package sits between ordinary guidance and rules as code. Most facts are text with sources; an amount that applies from a given date can be made computable, but many questions in an organisation cannot be reduced to rules.

{{figur:spektrum}}
Figure 2. Four ways to give AI access to organisational knowledge. They are not mutually exclusive.

## A complement to RAG

Knowledge packages and RAG are not competing approaches. A package can be the collection that RAG retrieves from, and a small package can be placed in the model's context in full; one comparative study found that models given the whole text answered better on average than with RAG when resources allowed, while RAG was far cheaper.[@li] A third option is a tool that searches the package and hands the facts, with sources and status, to the model, which an MCP server can make possible.

Documents can also be structured automatically. Microsoft's GraphRAG has a language model build a knowledge graph from the texts, which according to its authors improves answers to questions that need an overview of the whole collection.[@graphrag] In the standard set-up, the statements in the graph are not checked one by one against the sources. GraphRAG is built for overview, a knowledge package for individual facts that have to be right, and the package may take more work per fact because it records how each fact has been checked. The two can be combined, so that automatically extracted statements become proposals that are checked before they are added.

The UK's GOV.UK Chat, which answers only from guidance on GOV.UK, is built on RAG with metadata and re-ranking that favour authoritative, current pages.[@govuk-dev] In the latest published evaluation, the share of answers rated accurate rose from 76 to 90 percent, and an answer counted as accurate only if it met all the standards of published content.[@govuk-chat] There, well-maintained content was part of the solution, not an alternative to RAG.

Two studies give reason for caution about fine-tuning a model on your own facts instead. In one, RAG did better than fine-tuning, for both familiar and new knowledge.[@ovadia] In the other, models learned new facts slowly and then became more prone to fabricate.[@gekhman] The results apply to the set-ups tested, but they suggest that facts which change on a given date belong outside the model, where they can be traced and corrected.

## Two kinds of benefit

A knowledge package might benefit an organisation even if answers are no better than with well-kept documents and RAG:

- **Maintenance.** A rule change can be entered in one place and then reach every channel connected to the package.
- **Review.** Subject experts can assess discrete claims with their sources, rather than long texts or AI instructions.
- **Traceability.** It becomes possible to see which version of which fact, with which source, lay behind an answer.
- **Portability and control.** The knowledge lives in open text formats that the organisation owns and can move between models, vendors and forms of presentation, rather than being built up inside a vendor's search service or assistant.
- **Collaboration.** Several organisations can maintain one shared package instead of each building its own.

> [!hypotes] The organisational benefits may matter as much as the effect on answers. But they are not a given. Breaking knowledge into facts takes time, and a format nobody else uses offers limited portability. These benefits need to be studied just as answer quality does.

## One knowledge base, multiple users

The nurse's questions need answering in more places than Tashkent. The applicant will want to read about the route in their own language, and a Swedish region that wants to hire needs to know what salary it must offer. The idea is one shared, sourced base that several services read from.

I have tried the idea in a prototype, Legal Pathways, covering first work permits in Sweden and licensing for a few regulated professions. The code is not public and the prototype is not a finished service, but it suggests that the approach is workable and shows where the difficulties lie:

- **Dates were harder than content.** For the salary requirement, the decision date determines whether the requirement applies and the application date determines the amount. The prototype made such rules computable, so that the date logic is the same in every answer.
- **The sources' own text was needed.** Fetching tools often return summaries and some authorities block automated retrieval, so checks had to be made against saved copies of the sources.
- **Sources sometimes disagreed.** An agency's guidance could differ from the legislation, and such conflicts had to be recorded openly.
- **Human review was the bottleneck.** The agents checked many facts against their sources, but only a small share could be reviewed by a person.

The experience points towards the article's thesis: knowledge should be maintainable independently of the model, the AI platform and the form of presentation used to reach it. This can be described as four layers: a *knowledge layer* with facts, source register, open questions and source conflicts in open text formats; a *maintenance layer* with checks against sources, watching for changes, expert review and version control; a *distribution layer* that makes a release available through MCP, skills or the web; and a *use layer* with the services, in the example the adviser's assistant, guidance for applicants and support for employers.

{{figur:arkitektur}}
Figure 3. Knowledge is maintained in two layers and made available through a third. The services in the use layer are examples. Solid boxes exist in knowledge-kit and knowledge-package-template; dashed boxes describe the principle but are not part of the tools.

The idea is that the layers can be replaced one at a time. If the advice centre switches AI service, the knowledge and its maintenance should stay the same. A rule change can be entered and reviewed in one place, regardless of where it is later shown, but guidance in Uzbek still has to be translated and the translation reviewed. How well the separation holds up in practice needs testing.

Knowledge-package-template and knowledge-kit cover the first two layers and part of the third. The template defines the format: a manifest of what the package covers, a source register, one file per fact, and notes on open questions, conflicts and watch points.[@kpt] The toolkit has the `kp` command, which validates a package, fetches the sources' text, looks up every quote in it and builds a versioned release. It also includes a review web app where experts mark facts as Correct, Wrong or Unclear (Stämmer, Fel, Oklart in the Swedish interface), support for recurring checks, a read-only MCP server and ready-made delivery formats for Microsoft 365 Copilot, Claude Code and a self-hosted server.[@kk] The use layer is not included; the tools build no public guidance or chatbot.

> [!notera] The tools were created in December 2026, and `kp` is at version 0.1.9. They have been tried on a few test packages of my own. The interface is in Swedish, search is based on words and word forms, the quote check shows that a quote occurs in the source but not that the claim follows from it, and reviewer names are not verified. The Copilot delivery has not been tried in Copilot. Answer quality with and without a package has not yet been systematically evaluated.

## When the rules change

Maintenance determines whether a knowledge package becomes an asset or a burden. When Statistics Sweden publishes a new median wage, the amount changes for new applications but not for those already submitted. This is how such a change is meant to pass through a package:

1. **The source changes.** The Migration Agency updates the amount on its website. The package has a watch point for the fact, with an approximate date when it usually changes.
2. **The change is detected.** The recurring check selects the sources that are due for checking, and an AI agent compares the source's text with the package's facts.
3. **A change is proposed.** If only check dates need moving, that can be entered directly, after confirming that the quotes are still in the source. A substantive change becomes a proposal for a person, with the package's and the source's wording as evidence.
4. **Expert review.** The changed fact gets a new fingerprint, so earlier approvals do not apply. A subject expert reviews it in the review web app.
5. **New version.** The new amount becomes a new fact with its own validity period, and the old one stays because it applies to earlier applications. `kp build` creates a new release with its own id.
6. **Distribution.** An MCP server that reads the release directly picks up the new one automatically. Packaged deliveries, for Copilot or as a self-hosted server, have to be rebuilt and republished.

{{figur:livscykel}}
Figure 4. The life cycle of a fact from a change in the source to a new release. Steps 2–5 and part of step 6 are supported by knowledge-kit. Scheduling the check and publishing the deliveries happen outside the tools.

The chain has been tried in tests but not on a real rule change. If it works as intended, the adviser, the applicant and the employer all get the new amount from the same release, and it is possible afterwards to see which amount applied when. Checking can be partly automated, but every substantive change takes an expert's time.

## Shared and local packages

The same reasoning holds for Swedish municipalities and regions. Much of the knowledge they need is the same across the country: legislation, regulations, national collective agreements and guidance from public authorities. What differs is their own guidelines, delegation rules and local agreements. That argues for the same split the previous article proposed for working methods: shared packages for what applies to everyone and local ones for what applies to one organisation.

A shared package needs a named steward, such as an agency, a local-government association or a group of municipalities, and an agreement on how often it is checked and who reviews it. An assistant can read both a shared and a local package, but which fact applies when they disagree has to be settled by rules the tools do not have today. An MCP server can serve several packages but does not rank them.

Shared packages might be worth trying for procurement, where the European Commission usually revises the thresholds every two years, and for eligibility requirements and licensing routes, which recruiting regions and the adviser in Tashkent both need.

**Public and internal knowledge must be kept apart.** A package on legislation and agency guidance can be open. A package on internal procedures, security measures or contingency plans may contain information that should not be shared. The format has no per-fact information classification. Access is governed by where the package is stored and who may read it, so classification is in practice done per package, and facts with different protection needs belong in different packages. Knowledge packages are also meant for general knowledge, not for information about individual people or cases.

**Copyright needs attention.** Facts are not protected, but wording can be. Under section 9 of the Swedish Copyright Act, legislation and the decisions and statements of Swedish public authorities are exempt; for reports and other material, the right of quotation in section 22 applies. Facts should therefore be written in your own words and quotes kept short. Full copies of protected material should be used only for checking, not redistributed, and knowledge-kit does not commit them by default.

## What the base cannot answer

A knowledge package is never complete. The nurse's session contains three kinds of question that the base should not answer as if it knew.

**Questions outside its scope.** A Swedish package says nothing about Russia. The manifest states what the package covers, and an assistant should say that a question falls outside instead of guessing. A Japanese study of a cancer-information chatbot points to the trade-off: with an expert-reviewed source there were fewer fabrications than with web search, but on questions the source did not cover, the chatbot declined to answer.[@nishisako] A bounded source can give fewer wrong answers, but also fewer answers.

**Individual assessments.** Whether this particular degree is enough is for Socialstyrelsen to decide. The base can describe the route and who decides but not predict the outcome, and such questions should be marked as the authority's assessments.

**Facts no expert has reviewed.** An answer should distinguish between facts a subject expert has reviewed and those that only an AI agent has checked against the source, or status may be read as a guarantee. Neither a check against the source nor expert review means that the authority stands behind the fact. A package built by someone other than the responsible authority is a compilation, not an official statement.

Some limits no knowledge base can shift. It creates no new routes, does not replace the institutional link Delmi calls for, and does not solve the problem of trust. Informal sources may be seen as more credible than official channels, and information needs to be more than accurate: it must also fit the situation, be up to date and be linked to options people see as realistic.[@delmi] Experience with AI chatbots in this field is also mixed; the Finnish Immigration Service closed its chatbot in 2024, saying it could not meet customers' needs.[@migri]

Finally, the approach carries risks of its own. A package that is not maintained can become worse than the documents it was built from, because outdated facts look reliable, and a fact lifted out of its context can mislead. A knowledge package is probably not the right answer when the body of knowledge is limited and stable, when it consists mainly of experience and judgement, when questions require an overview of large text collections, or when nobody has the mandate and time to maintain it.

## What needs testing

**Answer quality.** An experiment should be able to separate *which* facts the model gets (selection), *how* they are broken down and worded (structure), *what* comes with them (metadata such as status, dates and sources), *how* the model is instructed to use them, and *by which route* they reach the model (the whole material, retrieval or an MCP tool). The same models can answer the same questions under a series of conditions where one thing changes at a time:

1. no knowledge support
2. the whole document collection through RAG
3. only the source passages the package is built on, as running text (selection)
4. the package's facts as running text, without status, dates and sources (structure)
5. the facts with metadata (metadata)
6. the facts with metadata and explicit rules on how status and dates are to be reported (instructions).

Conditions 3–6 should be given to the model in full, which requires a small package. Even so, the comparisons are not entirely clean. Conditions 2 and 3 differ in both selection and delivery, so the selection should also be tested through RAG. The step from 3 to 4 changes both the breakdown and the wording, since the facts are reworded. An intermediate condition in which each fact is given as its verbatim quote from the source can separate the two, even though the quotes contain less text than the source passages. The effect of distribution is measured separately, by delivering condition 5 or 6 in full, through RAG and through an MCP tool with the same content. The questions should mirror the nurse's session, with questions outside the material, recently changed rules, source conflicts and individual assessments. Answers can be judged claim by claim against the sources[@factscore] and the citations separately,[@alce] with subject experts judging a sample without knowing which condition an answer came from, across several models and repeated runs. A full experimental protocol needs to be developed separately.

**Organisational benefit and cost.** The benefits listed above could be studied in a pilot where a package is maintained over a longer period, ideally compared with a similar area maintained as documents:

- the time from a change in the source until every channel shows the right fact
- how often different channels give different answers
- the time taken by building, checking and expert review, per fact and per month
- the share of facts a person has reviewed, and how it develops
- the cost of switching model or platform, tested with the same package in two environments
- whether it is possible afterwards to see which version and source lay behind an answer
- how experts and maintainers experience the work.

Without figures on cost, there is no way to tell whether the benefit is worth the price. Migration pathways are a good test domain, because the rules change often and errors have real consequences.

## Open questions

- **Who should own a shared package** when the sources belong to one agency but the need exists in many places?
- **How small should facts be** to be checkable without losing their context?
- **Can human review scale**, and what should an answer say about facts no person has reviewed?
- **How do organisations find and trust each other's packages?** That may require registries, signing and shared quality rules.

## Back in Tashkent

A better knowledge base would not make the session with the nurse unnecessary. According to Delmi, counselling is also about explaining and building trust. An IOM representative in Tashkent said that sometimes "you have to sit down with people and, step by step, bit by bit, explain what is going to happen, how they can verify what we're saying, and what outcome they can expect".[@delmi] No knowledge package can take over that work. Nor does the route to a licence get any shorter.

What could change is the ground the adviser stands on. The facts about the salary requirement, the knowledge test and the language requirement would be the same ones the applicant and the employer read, each with a source and a date. The answer would show what a subject expert has reviewed and what only an AI agent has checked, and when a question calls for Socialstyrelsen's judgement, the base would say so.

That is why this is a question of infrastructure rather than of any one tool: the same facts, maintained jointly and continuously, available to everyone who needs them, whichever model or service reads them. The same goes for the procurement officer, the HR officer and everyone else who needs to know what applies now. The knowledge people and AI systems read is worth looking after, both for the sake of the answers and for the organisation's. How large the benefit is in practice, and what it costs, is what remains to be studied.

Skillverket is an independent, open experiment, not an official initiative of any employer or public body. Knowledge-kit and knowledge-package-template are open to scrutiny and further development.
