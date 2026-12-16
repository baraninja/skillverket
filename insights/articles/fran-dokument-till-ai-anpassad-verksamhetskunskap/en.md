---
title: What applies now? From documents to AI-ready organisational knowledge
slug: from-documents-to-ai-ready-organisational-knowledge
summary: An adviser in Tashkent has to explain to a nurse how to get to work in Sweden. The answers sit with two agencies and change over time. Starting from this hypothetical example, the article asks how organisational knowledge can be maintained so that people and AI systems can rely on the same base, and what is still to be tested.
---

Three people staff a migrant resource centre in Tashkent. They are expected to answer questions about any country their visitors are interested in. "We might just have been talking about Sweden, and twenty minutes later someone comes along and asks about Russia, which has completely different legislation," one of them told the Swedish Migration Studies Delegation (Delmi). A session usually lasts nearly an hour, because "you answer one question, and then the next one pops up". Much of the contact happens on Telegram and Instagram, and most of the information is given in very simple Uzbek.[@delmi]

Suppose the next visitor is a nurse who wants to know whether working in Sweden is possible. The nurse is invented; the questions are the ones Swedish rules give rise to. Can I get a work permit? What does it take to work as a nurse? How will a degree from Uzbekistan be assessed, how much Swedish do I need, and is there a quicker route?

The answers exist, but in different places. The National Board of Health and Welfare (Socialstyrelsen) describes a five-step route. First the education is reviewed. Then come a knowledge test with a theoretical and a practical part, a course on Swedish legislation, a period of supervised practice and, finally, the application for a licence. Swedish is needed from the second step, for example at level C1. The route usually takes two to four years. An alternative is a bridging programme at a Swedish university.[@sos-ssk] For a work permit, the Swedish Migration Agency normally requires a salary of at least 90 percent of the median wage, but for nurses with a foreign degree who are in the process of getting a Swedish licence, 75 percent is enough. What counts is the median wage in force when the application was submitted, and it changed in June 2026.[@mv-anstalld]

So the adviser has to find information from two agencies, work out how it fits together, check that it is still current and explain it in Uzbek, before the next person comes in to ask about Russia. An AI assistant could help with the searching, summarising and translating. But when rules change, being good at those things is not enough. The assistant also needs access to current, reliable material. This article is about that material: how knowledge can be built and maintained so that the adviser, the applicant and an employer in Sweden can rely on the same facts, and so that AI systems can use them.

## A problem many share

In December 2026, Delmi published a report on how regular migration pathways are organised and how information about them is provided in Pakistan, Uzbekistan and Iraq, and what this means for Sweden.[@delmi] The study rests on 29 interviews with 48 people at authorities, organisations and advice centres. It is not designed to measure effects, and potential migrants were not interviewed. Even so, it describes the information problem concretely. In Sweden, "responsibility and information are spread across multiple actors", and between the systems in Sweden and in countries of origin there is no "durable link" that brings together verified opportunities. Changing rules make updating and source-checking part of counselling practice itself.[@delmi] Without up-to-date information on employers, programmes, qualification requirements and application routes, counselling often stops at general orientation.[@delmi-pb]

The report's main point matters just as much. Information "cannot compensate for limited, selective or relatively inaccessible migration pathways", and what is needed is not primarily more stand-alone information efforts but a durable institutional link between actors in Sweden and in countries of origin.[@delmi][@delmi-pb] The report does not discuss AI.

> [!notera] Delmi has not assessed or recommended any technical solution. The report is used here to describe the problem, not as evidence that the approach this article discusses works.

Delmi's link is institutional, not technical. But with information as fragmented as the report describes, the adviser's problem is not the adviser's alone. When every adviser, employer and applicant compiles the same rules separately, the likely result is duplicated work and conflicting answers. That makes it a question of infrastructure: whether there is a shared, checked base to work from.

Nor is the problem peculiar to migration. A procurement officer who needs the current threshold, an HR officer applying a new collective agreement and a caseworker deciding on a benefit all ask the same three questions: what applies now, according to which source, and since when? [The previous article](insikt:verksamhetskompetens-som-digital-infrastruktur) was about working methods; this one is about facts of that kind. They often change on a set date, and an answer that was right last spring can be wrong today.

When an organisation wants AI to get better at its own work, two answers come to mind: buy a better model, or adapt a model with its own data. A third gets less attention: improving the knowledge the model reads, in a structured, maintainable form that I call knowledge packages.

Two questions tend to get mixed up here. The first is whether knowledge packages give better answers from AI systems. The second is whether they give the organisation something else of value: easier maintenance, reuse, review, traceability and control over its own knowledge. The answer to the second could be yes even if the answer to the first is no. Neither benefit has yet been systematically evaluated for the approach described here. This article is a perspective. It draws on research and established practice, on a prototype I have built, and on two open tools I have developed: [knowledge-kit](https://github.com/baraninja/knowledge-kit) and [knowledge-package-template](https://github.com/baraninja/knowledge-package-template).

## When AI reads the documents

Most of an organisation's knowledge lives in documents written for a person who understands the context. Connecting those documents to an AI model is now fairly quick. The most common approach is *retrieval-augmented generation*, RAG: when a question is asked, relevant passages are retrieved and added to what the model sees. The technique was described in 2020, and one of its selling points was that knowledge can be updated without retraining the model.[@lewis] Making it work well is harder. A study of three RAG systems in production identified seven typical failure points, from the answer not being in the documents at all to the right passage not being found, not being included or not being used correctly. The authors concluded that such systems can only be validated in operation, and in one of their cases adding metadata such as file names and chunk numbers helped.[@barnett] A study of legal AI tools that retrieve from legal sources found that 17–33 percent of answers contained fabricated or incorrectly grounded statements.[@magesh]

Now suppose the adviser puts the nurse's questions to an AI assistant that searches the web. It may find the Migration Agency's current page, but also older news stories, recruitment agencies' pages and social media posts that give the salary requirement based on an earlier median wage, or leave out the exception for health professions. According to Delmi, the digital environment in Uzbekistan is also full of fake job offers, unlicensed actors and misleading information, and the advisers' work is as much about sifting out what is wrong as about spreading what is right.[@delmi] An assistant that summarises what it finds can turn an old and a new version of the same rule into one fluent answer, and nobody will notice.

From an AI model's point of view, documents often lack exactly what an experienced reader brings: which statement applies at which time, which source carries more weight when two disagree, what has been checked and by whom, and what the documents do *not* answer.

By a knowledge package I mean a collection of discrete facts, each carrying its own quality information: a reference to the exact place in the source, the status of the check against that source, a date by which it must be checked again and, where needed, a validity period. What sets it apart from documents is not the file format, but that the knowledge carries information about its own reliability. In such a package, the rule that 75 percent is enough for nurses working towards a licence would carry a reference to the Migration Agency's page and the regulation behind it, a status and the date it was last checked.

{{figur:uppgift}}
Figure 1. A fact in a knowledge package. The example comes from the sample package in knowledge-package-template, which is based on the Swedish Public Holidays Act.

## Not a new concept

The idea of breaking knowledge into checkable, sourced units is old, and its predecessors have a lot to teach.

- **Knowledge engineering.** The expert systems of the 1970s and 1980s rested on formalising experts' knowledge as rules. As early as 1977, Edward Feigenbaum described acquiring that knowledge as the bottleneck.[@feigenbaum]
- **Wikidata.** Statements can carry references and be ranked. A statement known to be wrong is marked as deprecated, while a value that used to be correct gets start and end dates.[@wikidata] That is close to the model needed for rules that change on a given date.
- **Nanopublications and FAIR.** Researchers have proposed publishing individual assertions with their provenance,[@groth] and the FAIR principles require detailed provenance.[@fair]
- **Docs-as-code and multi-channel publishing.** Documentation can be maintained with the same tools as software: version control, review and automated checks.[@docsascode] In 2009, the US broadcaster NPR described how content kept separate from its presentation can be reused across many channels.[@cope]
- **Rules as code.** The OECD has described how rules can be drafted in an official version that both people and machines can read,[@mohun] and the OpenFisca platform[@openfisca] and the Catala programming language[@catala] have been used to write tax and benefit rules as executable code.

> [!tolkning] A knowledge package, as the term is used here, combines these ideas: discrete, sourced facts as in Wikidata, maintained like code and published to several channels from one store. What is new is at best the combination. What makes the old ideas more interesting now is that language models can work at both ends. They can help build and maintain the knowledge, by proposing facts from source texts, locating quotes and watching for changes, which is part of the work that was the expert systems' bottleneck. And they can use the knowledge in conversation, in the adviser's or the applicant's language, through Agent Skills and the Model Context Protocol (MCP). Expert review is still needed, but if this support works, experts can spend more of their time judging and less of it gathering.

A package sits between ordinary guidance and rules as code. Most facts are text with sources. A rule such as an amount that applies from a given date can in principle be made computable, but most questions in an organisation cannot be reduced to rules.

{{figur:spektrum}}
Figure 2. Four ways to give AI access to organisational knowledge. They are not mutually exclusive.

## A complement to RAG

It would be wrong to set knowledge packages against RAG. A package can be the collection that RAG retrieves from. A small package can be placed in the model's context in full; one comparative study found that long-context models on average answered better than RAG when resources allowed, while RAG was far cheaper.[@li] A third option is a tool that searches the package and hands the facts, with sources and status, to the model, which is what an MCP server does.

There are also automated ways to structure documents. Microsoft's GraphRAG has a language model build a knowledge graph from the texts, which according to its authors improves answers to questions that need an overview of the whole collection.[@graphrag] Its statements are produced by a model and, in the standard set-up, are not checked one by one against the sources. The aims differ too: GraphRAG is built for an overview of large text collections, a knowledge package for individual facts that have to be right. A knowledge package is normally narrower and may take more work per fact, because it also records whether and how each fact has been checked. The two can be combined, so that automatically extracted statements become proposals that are checked before they are added.

An instructive public-sector example is the UK's GOV.UK Chat, which answers only from guidance on GOV.UK. It is built on RAG, and its developers added metadata and re-ranking that favour authoritative, current pages.[@govuk-dev] In the latest published evaluation, the share of answers rated accurate rose from 76 to 90 percent. An answer counted as accurate only if it met all the standards of published content.[@govuk-chat] Well-maintained content with metadata about currency was part of the solution, not an alternative to RAG.

Two studies give reason for caution about fine-tuning a model on your own facts instead. In one, RAG did better than fine-tuning, both for knowledge the model had seen in training and for new knowledge.[@ovadia] In the other, models learned new facts slowly and became more prone to fabricate once they had learned them.[@gekhman] The results apply to the set-ups tested, but they suggest that facts which change on a given date belong outside the model, where they can be traced and corrected.

## Two kinds of benefit

Discussion of AI and knowledge is mostly about answer quality. A knowledge package might benefit an organisation even if answers are no better than with well-kept documents and RAG:

- **Maintenance.** A rule change is entered in one place and reaches every channel that reads from the package.
- **Review.** Subject experts assess discrete claims with their sources, rather than long texts or AI instructions.
- **Traceability.** It is possible to see which version of which fact, with which source, underlay an answer.
- **Portability.** The knowledge lives in open text formats and can move between models, AI platforms and forms of presentation.
- **Collaboration.** Several organisations can maintain one shared package instead of each building its own.
- **Control.** The organisation owns and understands its knowledge base, rather than having it built up inside a vendor's search service or assistant.

> [!hypotes] The organisational benefits may matter as much as the effect on answers, and they may exist even when answers are no better. But they are not a given. Breaking knowledge into facts takes time, and a format nobody else uses offers limited portability. These benefits need to be studied just as answer quality does.

## One base, several users

The nurse's questions need answering in more places than Tashkent. The applicant will want to read about the route directly, in their own language and at their own pace. A Swedish region that wants to hire needs to know what salary it must offer and what applies during the period of supervised practice. The idea is one shared, sourced base that several services read from.

I have tried the idea in a prototype, Legal Pathways, covering first work permits in Sweden and licensing for a few regulated professions. The code is not public, and the prototype is not a finished service. It does suggest that the approach is workable, and it shows where the difficulties lie:

- **Dates were harder than content.** For the salary requirement, the decision date determines whether the requirement applies, while the application date determines the amount. The prototype made such rules computable, so that the same date logic is applied every time instead of being rephrased in each answer.
- **The sources' own text is needed.** AI agents' fetching tools often return summaries, and some agencies block automated retrieval, so checks have to be made against saved copies of the sources' text.
- **Sources sometimes disagree.** An agency's guidance could differ from the legislation, and such conflicts had to be recorded openly.
- **Human review is the bottleneck.** The agents checked many facts against their sources, but only a small share could be reviewed by a person.

The experience points towards a principle that can be generalised: knowledge should be maintainable independently of the model, the AI platform and the form of presentation used to reach it. This can be described as four layers.

1. **The knowledge layer** holds the facts, the source register, open questions and source conflicts, in open text formats.
2. **The maintenance layer** holds what keeps the knowledge correct: checks against sources, watching for changes, expert review and version control.
3. **The distribution layer** makes a given release of the knowledge available in different forms: to AI assistants through MCP or skills, to people through the web.
4. **The use layer** is the services where the knowledge is used; in the example, the adviser's assistant, guidance for applicants and support for employers.

{{figur:arkitektur}}
Figure 3. Knowledge is maintained in two layers and made available through a third. The services in the use layer are examples. Solid boxes exist in knowledge-kit and knowledge-package-template; dashed boxes describe the principle but are not part of the tools.

The idea of the separation is that the layers can be replaced one at a time. If the advice centre switches AI service, the knowledge and its maintenance should stay the same; what needs redoing is mainly the delivery and the service. Guidance in Uzbek can build on the same release as everything else, although the text has to be translated and the translation reviewed. A rule change is entered and reviewed in one place, regardless of where it is later shown. How well the separation holds up in practice is one of the things that need testing.

Knowledge-package-template and knowledge-kit implement the first two layers and part of the third. The template defines the format: a manifest stating what the package does and does not cover, a source register, one file per fact, and notes on open questions, conflicts and watch points.[@kpt] The toolkit contains the `kp` command, which validates a package, fetches the sources' text, looks up every quote in it and builds a versioned release; a review web app where experts mark facts as Correct, Wrong or Unclear (Stämmer, Fel, Oklart in the Swedish interface) without editing files; support for recurring checks against sources; a read-only MCP server; and ready-made delivery formats for Microsoft 365 Copilot, Claude Code and your own server.[@kk] The use layer is not included. The tools build no public guidance or chatbot.

> [!notera] The tools were created in December 2026, and `kp` is at version 0.1.9. They have been tried on a few test packages of my own. The interface is in Swedish, search is based on words and word forms, the quote check shows that a quote occurs in the source but not that the claim follows from it, and reviewer names are not verified. The Copilot delivery has not been tried in Copilot. No one has compared answer quality with and without a package.

## When the rules change

Maintenance decides whether a knowledge package becomes an asset or a burden, and the salary requirement shows what it involves. When the Migration Agency sets a new median wage, the amount changes for new applications but not for those already submitted. If the nurse in the example has already applied, the old amount applies; the next applicant gets the new one. This is how such a change is meant to pass through a knowledge package:

1. **The source changes.** The agency publishes the new amount. The package has a watch point for that very fact, with a rough time when it usually changes.
2. **The change is detected.** The recurring check selects sources whose watch window is open or whose review date has passed, and an AI agent compares the source's current text with the package's facts.
3. **A change is proposed.** If only check dates need moving, that can be entered directly, but only after confirming that the quotes occur in the source's current text. A substantive change instead becomes a proposal for a person, showing what the package says, what the source says and the quote as evidence.
4. **Expert review.** The new or changed fact gets a new fingerprint, so earlier approvals do not apply to it. A subject expert reviews it in the review web app.
5. **New version.** The new amount becomes a new fact with its own validity period, and the old one stays, because it still applies to earlier applications. The change is committed to version control, and `kp build` creates a new release with its own id.
6. **Distribution.** An MCP server that reads the package's release directly picks up the new one automatically. Packaged deliveries, for Copilot or as an MCP server on your own server, have to be rebuilt and republished.

{{figur:livscykel}}
Figure 4. The life cycle of a fact from a change in the source to a new release. Steps 2–5 and part of step 6 are supported by knowledge-kit. Scheduling the check and publishing the deliveries happen outside the tools.

For step 3, proposals can be opened as a draft change in the repository, which a person must approve. The chain has been tried in tests but has not been run end to end on a real rule change. If it works as intended, the adviser in Tashkent, the applicant and the employer all get the new amount from the same release, and it is possible afterwards to see which amount applied when. The life cycle also shows where the cost lies. Checking can be partly automated, but every substantive change takes an expert's time.

## Shared and local packages

What holds for migration holds for Swedish municipalities and regions too. Much of the knowledge they need is the same across the country: legislation, regulations, central agreements and agency guidance. What differs is local: their own guidelines, delegation rules and local agreements. That argues for the same split the previous article proposed for working methods: shared packages for what applies to everyone and local packages for what applies to one organisation.

That raises questions of responsibility. A shared package needs a named steward, such as an agency, a local-government association or a group of municipalities taking turns, and an agreement on how often it is checked and who reviews it. A local package is maintained by the organisation itself. In use, an assistant can read both the shared and the local package, but which fact applies when they disagree has to be settled by rules the tools do not have today. An MCP server can serve several packages, but it does not rank them.

Shared packages might be worth trying for procurement, where the European Commission usually revises the thresholds every two years, for employer matters that change after bargaining rounds, and for eligibility requirements and licensing routes, the very facts that recruiting regions and the adviser in Tashkent both need.

**Public and internal knowledge must be kept apart.** A package on legislation and agency guidance can be open. A package on internal procedures, security measures or contingency plans may contain information that should not be shared. The format has no per-fact information classification, and access is governed by where the package is stored and who may read it: permissions on the repository and, for an MCP server on the network, an access token. In practice, classification is therefore done per package, and facts with different protection needs belong in different packages. Knowledge packages are also meant for general knowledge, not for information about individual people or cases.

**Copyright needs attention.** Facts as such are not protected, but wording can be. Under Swedish law (section 9 of the Copyright Act), legislation, official decisions and statements by Swedish public authorities are not protected by copyright. Reports and other material are, but quoting is permitted to the extent the purpose justifies and in accordance with good practice (section 22). Facts should therefore be written in your own words and quotes kept short. Full copies of protected material can be used for checking but should not be redistributed, and knowledge-kit does not commit them by default.

## What the base cannot answer

A knowledge package is never complete, and how it handles its own limits may matter most. The nurse's session contains three kinds of question that the base should not answer as if it knew.

**Questions outside its scope.** A Swedish package says nothing about Russia, Korea or Japan, which the adviser is also asked about. The package's manifest states what it covers, and an assistant reading it should say that a question falls outside, not guess. This is the trade-off a Japanese study of a cancer-information chatbot points to: answers based on an expert-reviewed source contained fewer fabrications than answers based on web search, but on questions the source did not cover, the chatbot declined to answer.[@nishisako] A bounded source can give fewer wrong answers, but also fewer answers.

**Individual assessments.** Whether this particular degree is enough is for Socialstyrelsen to decide when it reviews the education. The base can describe the route, who decides and how long it usually takes, but not predict the outcome. Such questions should be marked as assessments the authority makes.

**Facts no expert has reviewed.** An answer should show the difference between a fact a subject expert has reviewed and one that an AI agent has only checked against the source. Otherwise status may be read as a guarantee. No status, not even expert review, means that the authority stands behind the fact. A package built by someone other than the responsible authority is a compilation, not an official statement.

Some limits no knowledge base can shift. It creates no new routes, does not replace the institutional link Delmi calls for, and does not solve the problem of trust. Informal sources may be seen as more credible than official channels, and information needs to be more than accurate: it must also fit the situation, be up to date and be linked to options people see as realistic.[@delmi] Experience with AI chatbots in this field is also mixed; the Finnish Immigration Service closed its chatbot in 2024, saying it could not meet customers' needs.[@migri]

Finally, the approach carries risks of its own. A package that is not maintained can become worse than the documents it was built from, because outdated facts can look more reliable than they are. A fact lifted out of its context can mislead. A knowledge package is probably not the right answer when the knowledge is small and stable, when it consists mainly of experience and judgement, when questions require an overview of large text collections, or when nobody has the mandate and time to maintain it.

## What needs testing

Both kinds of benefit need to be studied.

**Answer quality.** An experiment should be able to separate several things that are easily conflated: *which* facts the model gets (selection), *how* they are broken down (structure), *what* comes with them (metadata such as status, dates and sources), *how* the model is instructed to use them, and *by which route* they reach the model (the whole material, retrieval or an MCP tool). One way is to have the same models answer the same questions under a series of conditions where one thing changes at a time:

1. no knowledge support
2. the whole document collection through RAG
3. only the source passages the package is built on, as running text (selection)
4. the package's facts as running text, without status, dates and sources (structure)
5. the facts with metadata (metadata)
6. the facts with metadata and explicit rules on how status and dates are to be reported (instructions).

Adjacent conditions should differ in one respect only. Conditions 3–6 should therefore be given to the model in full, which requires a small package. Conditions 2 and 3 differ in both selection and delivery, so the selection should also be tested through RAG. The step from 3 to 4 changes both the breakdown and the wording, since the facts are reworded. The effect of distribution is measured separately, by delivering condition 5 or 6 in full, through RAG and through an MCP tool with the same content. The questions should mirror the nurse's session: ones the material covers, ones it does not, rules that have recently changed, questions where sources disagree and questions that require an individual assessment. Answers can be judged claim by claim against the sources[@factscore] and the citations separately,[@alce] with subject experts judging a sample without knowing which condition an answer came from. The experiment should cover several models and repeated runs.

**Organisational benefit and cost.** The benefits listed above could be studied in a pilot where a package is maintained over a longer period, ideally compared with a similar area maintained as documents:

- how long it takes from a change in the source until every channel shows the right fact
- how often different channels give different answers
- how much time building, checking and expert review take, per fact and per month
- what share of facts has been reviewed by a person, and how that share develops
- what it costs to switch model or platform, tested by using the same package in two environments
- whether it is possible afterwards to reconstruct which version and source lay behind a given answer
- how experts and maintainers experience the work.

Without figures on cost, there is no way to tell whether the benefit is worth the price. Migration pathways are a good test domain, because the rules change often and errors have real consequences.

## Open questions

- **Who should own a shared package** when the sources belong to one agency but the need exists in many places?
- **How small should facts be** to be checkable without losing their context?
- **Can human review scale**, and what should an answer say about facts no person has reviewed?
- **How do organisations find and trust each other's packages?** That may require registries, signing and shared quality rules.

## Back in Tashkent

A better knowledge base would not make the session with the nurse unnecessary. According to Delmi, counselling is also a work of explanation and trust-building. An IOM representative in Tashkent said that sometimes "you have to sit down with people and, step by step, bit by bit, explain what is going to happen, how they can verify what we're saying, and what outcome they can expect".[@delmi] No knowledge package can take over that work. Nor does the route to a licence get any shorter.

What could change is the ground the adviser stands on. The facts about the salary requirement, the knowledge test and the language requirement would be the same ones the applicant reads directly and the employer in Sweden works from. Each fact would have a source and a date. The answer would show what a subject expert has reviewed and what an AI agent has only checked. And when a question calls for Socialstyrelsen's judgement, the base would say so rather than guess.

That is why this is a question of infrastructure rather than of any one tool: the same facts, maintained jointly and continuously, available to everyone who needs them. The same goes for the procurement officer, the HR officer and everyone else who needs to know what applies now. The argument of this article is that the knowledge people and AI systems read is worth looking after, both for the sake of the answers and for the organisation's. How large the benefit is in practice, and what it costs, is what remains to be studied.

Skillverket is an independent, open experiment, not an official initiative of any employer or public body. Knowledge-kit and knowledge-package-template are open to scrutiny and further development.
