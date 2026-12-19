---
title: From open source to open working methods – the next step in public sector AI collaboration?
slug: from-open-source-to-open-working-methods
summary: Public organisations in several countries have begun to share not only code and data but also working methods and organisational knowledge in a form AI agents can use. This article looks at what actually exists in the Nordic countries, Europe and elsewhere, how it relates to Sweden's initiatives for shared AI capability, and what it would take for shared methods and knowledge packages to be trustworthy.
---

In a small GitHub repository that, judging by its name, belongs to the innovation work of Tønsberg, a Norwegian municipality south-west of Oslo, there are four AI skills. One of them describes how to turn an app that works into a method others can reuse. The principle is set in bold: "vi deler oppskriften, ikke appen": share the recipe, not the app.[@tonsberg]

The idea is that the look and the code are rebuilt each time, but from a description of what the app must do, how it is built and what has to be delivered. Code that does not depend on the design can be shared as building blocks. And the recipe is not finished when it has been written. "Den er ferdig når noen har bygget en ny app med den, i en ny sammenheng": it is finished when someone has built a new app with it, in a new context. The repository is candid about where its skills stand. One is in use, one has been tested once and two have not yet been tried on a new app.

The phrase captures a shift visible in several places. The public sector has long shared open source code and open data. Now government agencies and municipalities are also publishing something else: descriptions of how the work is done, written so that an AI agent can follow them. It might be a style guide, a review routine or a policy on AI use. It might be a method for strategic planning or for building an app.

This article is a scan of that landscape. It describes what exists in the Nordic countries, Europe and a few other countries, how it relates to Swedish initiatives for shared AI capability, and what it would take for shared methods and knowledge packages to be reliable. Skillverket, an independent initiative that is not part of the Swedish government's or SKR's programmes, itself publishes skills and test results and so belongs to the same movement. The inventory, with sources, verification and uncertainties, is documented in a separate research note.[@sv-research]

## Three ways to share the same thing

An example makes the difference clearest. Amsterdam has a style guide for the city's texts. Traditionally, a guide like that is distributed as a document or a web page that staff are expected to read. There are at least three ways to share it with AI support.

The first is to **share a solution**: the city builds a writing assistant, and others can use it if they take over the app and the platform it runs on. The second is to **share the method**. That is what Amsterdam has done. The city's innovation team has packaged the guide as a skill, `amsterdam-stijl`, following the open Agent Skills standard.[@amsterdam][@agentskills] A skill is a folder with an instruction file that the AI assistant loads when the task calls for it. At the heart of Amsterdam's skill is a stance on how to address the reader: text should not run from "the city" to "the citizen" but "van mij naar u/jou", from me to you. Any AI environment that supports the standard can read the skill, and other municipalities can read, copy and adapt it, because it is openly licensed.

The third is to **share the knowledge**: the rules, glossaries and sources behind the guide, in a form where every fact has a source and a date and where people and AI systems read the same material.

The three forms are not mutually exclusive, but they make different demands. An app is tied to its platform. A method and a body of knowledge can travel with the organisation when it changes AI model or supplier. Amsterdam's skill also shows a limitation. It has no tests, and some of its wording gives reason to think it will be loaded even when it is not needed. Publishing something openly says nothing yet about how well it works.

## What actually exists

The inventory covered the Nordic countries, the Netherlands and the rest of Europe, the EU level, the UK and a few countries outside Europe, with searches in national languages both on and off GitHub. It distinguished five types: Agent Skills, prompt libraries (stand-alone instruction texts that users paste in), agent platforms, knowledge infrastructure and broader collaboration. Five examples together show the range.

**Nav**, Norway's labour and welfare administration, has gone furthest. Its `navikt/copilot` repository holds 46 MIT-licensed skills, together with a runtime for coding agents and a format for packaging agents.[@nav-copilot] The reason for the openness is a matter of principle: "offentlig finansierte løsninger bør være offentlig tilgjengelige", publicly funded solutions should be publicly available.[@nav-oppen] Nav has also published something almost no one else has: pre-registered tests of whether its skills are loaded when they should be. The tests use a control skill and cases that sit close to, but outside, a skill's scope. On 10 December 2026, Nav reported a negative result. New descriptions made two skills worse, and the old ones were kept. "Resultatet er et hint, ikke en dom", Nav writes: the result is a hint, not a verdict.[@nav-evals] According to Nav's own figures, sessions in its agent tool rose from 766 in October to 1,609 in November 2026, and the skill loaded most often is the one for plain language.[@nav-bruk]

**The Netherlands** has a catalogue of skills on developer.overheid.nl, an experiment commissioned by the Ministry of the Interior. One part of it turns national technical standards, for example for APIs and identity management, into skills. All ten skills in that part still have the status "concept".[@overheid-standaarden] What is interesting is the governance. Every skill is meant to pass through eight steps, from an AI draft to approval by the owner of the standard. It must be tested with at least two AI assistants, at least one of them open source or European. The documentation is unusually frank about the limits. Skills should not be seen as "een compliance garantie", a guarantee of compliance, and because they steer how other software behaves, "moeten ze in bepaalde context als software worden behandeld": in some contexts they must be treated as software.[@overheid-verantw] The register describes itself as "een verkenning, geen vastgestelde standaard", an exploration, not an adopted standard.[@overheid-register]

**France** shows how a policy can become a skill. DINUM, the French government's interministerial digital directorate, publishes skills at two levels: official ones, backed by its AI department, and experimental ones, which it does not back. One of the official skills turns the government's guide to AI use into a skill for civil servants. Its stance is educational rather than policing: flag the problem clearly, "sans bloquer" (without blocking), explain the rule and propose an alternative that complies with it.[@dinum]

**Japan** is the only country in the inventory where a government has formally decided to build a library of skills shared across ministries. The Digital Agency's standard for Gennai, the government's AI platform, published in October 2026, defines a skill as the working practices, judgement criteria and checks that used to live with individual staff, made explicit enough for an agent to carry them out. The library is meant to work as a marketplace where what works is selected and improved, sparing ministries from reinventing the wheel separately. But the standard also contains a caveat. Sharing skills unconditionally is not appropriate, and systems for review, quality assessment, security checks, versioning and retirement are still to be built. The library is labelled as under development.[@gennai]

**The AI Lab for Cities at Harvard** runs an open catalogue, the Civic Skill Exchange, with a clear promise: "a city that solves a problem once can hand the solution to the next hundred cities". The catalogue has two tiers, but even the higher one is explicitly "not an independent audit". So far, no city or government body has published anything in it.[@cse]

There are several smaller examples as well. KS Digital, the digital arm of the association of Norwegian local authorities, has published ten skills. The City of Oslo runs an internal plugin marketplace and has skills for its design system, with test cases but no licence.[@ks-skills][@oslo-punkt] The provincial government of British Columbia has published skills for strategic planning with a rule never to fabricate organisational facts, baselines or leadership mandates.[@bcgov] The UK has a prompt library that in December 2026 held 47 prompts, 17 of them verified by subject experts. Every prompt carries the caveat that the library "has not been formally evaluated".[@uk-prompts] Singapore shows the other extreme. About 80 per cent of its 150,000 public officers have used the government's AI chat tool, but the assistants staff build are shared within teams, not in a common library.[@pair]

## Five patterns

The examples differ, but some features recur.

**The same rationale everywhere.** The initiatives say almost word for word the same thing: avoid duplication. The Dutch association of municipalities, VNG, proposed that municipalities carry the costs together "zonder de lasten 342 keer apart te dragen", without bearing the burden 342 times over, and assumed a split of "80% generiek en 20% lokaal maatwerk", 80 per cent generic and 20 per cent local.[@vng] The UK government wanted departments to "learn from each other, avoid duplication".[@uk-hub] Japan wants to avoid reinventing the wheel. In a final report on data and AI, Sweden's Agency for Digital Government (Digg) describes the same problem as duplicated work, limited reuse and difficulty scaling solutions.[@digg]

**Mostly for developers.** Most of what has been published helps programmers follow an organisation's technical guidelines. Examples that concern the business itself, such as Amsterdam's style guide, DINUM's guide to AI use, Tønsberg's recipes, BC's planning method and Japan's definition, are still few.

**Quality assurance is unsolved, and the initiatives say so themselves.** Japan has yet to build its review process. The Netherlands calls its skills drafts. The UK has not evaluated its library, and Harvard does no independent review. That this is stated openly is a strength. But it means no one yet knows how to review a shared method in a way the recipient can trust.

**Evidence of use exists for platforms, hardly for methods.** There are figures for how many people use the platforms in Singapore and Japan and Nav's environment. No download or usage figures were found for any shared skill or prompt library. Nav's report that the plain-language skill is loaded most often concerns use within Nav.

**Licences and publishers are often unclear.** Oslo's and Tønsberg's repositories have no licence file, which means the content may not be reused without permission. DINUM's licence file names a private individual as copyright holder. Meanwhile, an unofficial Norwegian repository has skills with names such as `nav-brevhjelp` (help with Nav letters) and `skattemelding-hjelp` (help with the tax return), with no disclaimer saying they have no connection to the agencies.[@kiferdighet]

A sixth feature is worth noting. Duplication has already begun in the new field. Norway has at least four separate plain-language skills, from Nav, KS, Oslo and a private individual.

## Four forms of sharing

How does this relate to what the public sector already shares? A useful analytical model distinguishes four forms of sharing.

{{figur:fyra-former}}
Figure 1. Four forms of sharing, with examples from the inventory. The split is an analytical model, not the initiatives' own description.

**Infrastructure** answers the question of where AI runs: platforms, models and runtimes. **Solutions** are finished services that others can take over. **Working methods** describe how the work is done: skills, instructions, workflows and test cases. **Knowledge** describes what applies, with sources, dates and versions, in a machine-readable form.

The first two forms are tied to a system. Anyone who wants to use a shared chatbot usually needs the platform it runs on as well. The last two can move between models and platforms, because they are text and structured data rather than software. The line between working method and knowledge is practical rather than principled. A style guide contains both a method and facts. But the distinction matters for maintenance, because methods and facts change at different speeds and for different reasons. [The article on AI-ready organisational knowledge](insikt:fran-dokument-till-ai-anpassad-verksamhetskunskap) develops that argument.

> [!tolkning] The forms complement each other. A shared platform without shared methods can move the duplication one level up: everyone uses the same technology, but each organisation writes its own instructions for the same task. KS Digital put exactly that question to the market ahead of a possible joint Norwegian AI initiative: how can municipalities share setups, agents, system prompts, RAG configurations and integrations without sharing personal data or confidential information, and how should shared components be approved, versioned, maintained and retired?[@ks-dialog] KS also wrote that no decision has been made on whether to run a procurement.

## The Swedish picture

Sweden has several initiatives for shared AI capability. None of them has decided to use skills or knowledge packages. Several of them do, however, describe the problems that such sharing could address.

| Initiative | What is shared today | Point of contact |
|---|---|---|
| Sweden's AI strategy (February 2026) | Goals and direction | Fragmented solutions make it harder "for public actors to share AI solutions and expertise with each other" |
| AI-verkstaden, the AI workshop (Swedish Social Insurance Agency and Swedish Tax Agency) | Lab, development and production environment, catalogue of reviewed AI services, guidance | Aims to give more organisations access to "shared technology, working practices and knowledge" |
| DELA (SKR and Adda) | Curated, proven solutions, packaged for dissemination | The packaging and curation resemble what shared methods need |
| Joint municipal AI initiative (the Digitalisation Handshake) | Concrete guidance material and implementation support, disseminated through DELA | Produces organisational knowledge, today as documents |
| Roadmap for AI in the regions | Shared applications, method support and quality review of material | The form of sharing is still to be investigated |
| Svea (AI Sweden) and Eneo (Sundsvall and others) | A shared assistant and an open platform respectively | Shared knowledge sources and shared prompts within the platform |

SKR is the Swedish Association of Local Authorities and Regions, and Adda its procurement company. The quotations in the table and below are translated from Swedish.

The strategy identifies the problem but not the form of the solution.[@ai-strategi] AI-verkstaden, which the Swedish Social Insurance Agency and the Swedish Tax Agency are setting up on the government's instructions, is primarily about infrastructure and services.[@aiv-uppdrag] In the study that preceded the assignment, the two agencies described a problem close to working methods: what happens "when every public actor has to make its own interpretation of the rules, such as the General Data Protection Regulation and the AI Act". The report does not mention prompts or agents.[@aiv-rapport] Even so, AI-verkstaden's website describes its purpose more broadly: "The focus is on giving more organisations access to shared technology, working practices and knowledge."[@aiv-faq]

DELA, where SKR and Adda package and publish proven solutions, is the Swedish initiative closest to shared working methods, but for people. A solution in DELA can be "a way of working, a process or a technical application".[@dela] The joint municipal AI initiative within the Digitalisation Handshake produces concrete guidance and implementation support, including for AI-assisted scheduling and meeting documentation, and disseminates it through DELA.[@handslaget] The regions' roadmap has the most developed description of a life cycle for shared material: method support for how solutions are to be "identified, qualified, packaged, shared, scaled and followed up", quality review before publication and a goal that at least ten regions decide to reuse material from other regions. But the roadmap also notes that the form is open: "How solutions and material for AI are best shared between the regions will be investigated."[@fardplan]

Svea, AI Sweden's shared assistant, and Eneo, the open platform developed by Sundsvall and Ånge, are infrastructure, with elements of shared knowledge sources and shared prompts within the platform respectively.[@svea][@eneo] The only Swedish public sector publication of Agent Skills found is Sundsvall Municipality's skills for software development.[@sundsvall] No shared Swedish prompt library was found.

> [!tolkning] The points of contact are clear. AI-verkstaden's catalogue with stated quality requirements, DELA's packaging and curation, and the roadmap's life cycle are all mechanisms that shared working methods and knowledge packages would need. The material from the joint municipal initiative is already organisational knowledge meant for others to use. If it were also published in a form AI assistants can read, with sources and dates, the same material could serve both staff and municipalities' AI tools. That is a possibility. It has not been decided, and it is not obvious that it is the right priority for the initiatives.

## General, national and local

A shared method almost always has to be adapted. The question is how to do that without each organisation rewriting it from scratch. Several initiatives are converging on the same answer: split the content into layers.

{{figur:tre-lager}}
Figure 2. Three layers in a shared working method, with plain language as the example. Conceptual illustration.

Plain language shows why. The principles of clear writing are broadly the same in Norway, the Netherlands and Sweden. The national layer differs: in Sweden, the Language Act's requirement that public language be cultivated, simple and comprehensible, and the government's style guide, Myndigheternas skrivregler. The local layer is the organisation's own choices, such as form of address, glossary and templates. Amsterdam's "van mij naar u/jou" belongs there. Skillverket's own [plain-language skill](skill:klarsprak) is built on the first two layers. It treats the organisation's own style rules as a third: the skill lists where they differ from the national rules and lets the organisation choose.

The initiatives describe the same idea in different ways. Harvard's catalogue marks every skill as generalised or localised and includes skills that move a skill between the two.[@cse] Tønsberg's method sorts content into what is fixed, what must be adapted and what is incidental.[@tonsberg] VNG speaks of 80 per cent shared and 20 per cent local.[@vng] [The article on skills and brand profiles](insikt:en-skill-behover-inte-veta-vilken-farg-din-kommun-har) applies the same principle to visual identity: a method for impact assessment does not need to know the council's colours.

> [!tolkning] Layers make it possible to share more than one might think. Most of a good method is general and can be shared widely, even across countries. The national layer can be maintained jointly within a country. Only the local layer needs to be owned by the individual organisation. If the layers are mixed in the same file, the whole method has to be rewritten every time it moves.

## Knowledge packages and collaboration between agencies

The fourth form, shared knowledge, is the least developed in the inventory. There is open data through MCP servers, for example for France's open data portal, but almost no examples of organisational knowledge maintained jointly by several agencies for both people and AI systems.

[The Legal Pathways case study](insikt:legal-pathways) describes a private project with sourced guidance on work permits, where a guide, a review app, an MCP server and an AI chat all read from the same material. The project contains information that in reality belongs to several agencies. That raises a question beyond the project: how could such material be maintained if the agencies themselves were responsible for it?

{{figur:federerat-paket}}
Figure 3. A possible federated model in which several organisations each maintain their part of a shared knowledge package. No such collaboration exists today, either within Legal Pathways or elsewhere.

> [!hypotes] One possible model is federated. The Swedish Migration Agency maintains the facts on work permits and salary requirements, the National Board of Health and Welfare on licences to practise in health care, the Swedish Council for Higher Education (UHR) on the recognition of foreign qualifications, the National Agency for Education on teacher certification, the Public Employment Service on occupations and matching, and universities on bridging programmes. Each part has sources, dates and an owner. The parts are combined into a shared machine-readable package that can serve public guidance, AI assistants, support for caseworkers and employers, Agent Skills, and APIs or MCP. The agencies would not need to build a shared app or chatbot. They would need to agree on the format and on how changes and conflicting facts are handled.

The model has clear prerequisites that do not exist today. Someone has to hold the package together. Each agency must be able to state what applies and from when, and take responsibility for its part even when it is used in others' services. And conflicts between facts must be made visible rather than smoothed over. The Dutch work offers a clue. Each standards skill has a file documenting known discrepancies between sources, for example where the published version of a standard differs from the version in the source repository, and the sources are monitored so that a change is detected.[@overheid-verantw]

The same pattern appears in other areas where knowledge is spread out. **Sickness absence and rehabilitation** involves the Social Insurance Agency, employers, the regions, the Public Employment Service and work environment rules. **Skills supply** involves forecasts, education provision and rules on validation at several agencies. **Public procurement** rests on legislation, guidance from the supervisory authority and support from several national bodies. In all three areas, people seeking guidance today read several sources and piece the picture together themselves. Whether it would pay to maintain the knowledge jointly is an open question. The answer depends, among other things, on how often it changes and how many people need it.

## What it would take

The inventory does not show what works, but it does show which questions the most advanced initiatives are wrestling with.

**Quality assurance and testing.** Nav tests whether skills are loaded when they should be and reports negative outcomes too.[@nav-evals] Oslo has test cases where no skill should be triggered.[@oslo-punkt] The Netherlands requires testing with at least two AI assistants.[@overheid-verantw] None of them has published systematic results on whether the skills improve the work. That is also the hardest question. A shared method needs test cases that travel with it, so that the recipient can try it in their own environment. [The article on organisational expertise as digital infrastructure](insikt:verksamhetskompetens-som-digital-infrastruktur) explains why test cases are an asset in themselves.

**Security.** A skill is text, but it steers what an agent does. The City of Oslo advises its developers not to install plugins from third parties "fordi de kan inneholde skadevare", because they may contain malware.[@oslo-ki] A shared method needs to be reviewed as seriously as shared code, especially if it contains scripts or gives the agent access to systems.

**Licences.** Without a licence, content may not be reused, however openly it is published. The EU's Interoperable Europe Act offers a model. It counts guidelines and documented technical components as interoperability solutions, favours licences without restrictions, and requires solutions shared through the European portal to be maintained.[@interop] The obligation to share applies only to solutions for cross-border public services, so for most skills the regulation is a model rather than a requirement.

**Sources and currency.** A method built on rules goes wrong when the rules change. Every fact therefore needs a source and a date, and someone has to monitor the sources.

**Accountability.** It must be clear who stands behind a shared method and what that means. DINUM's split into official and experimental skills and the Dutch requirement that the owner of a standard approve the skill are two answers.[@dinum][@overheid-verantw] Japan adds a limit: where a task affects citizens' rights and obligations, the official's own judgement is always required.[@gennai]

**Information.** Tønsberg's rule is simple: no personal data, no case information and no internal names in the skills.[@tonsberg] A method can be shared widely precisely because it contains none of these.

## Limitations and risks

There are several reasons for caution.

**Openness is not quality.** That an agency publishes a skill does not mean it has been reviewed, that it works in other AI environments or that it suits another organisation. Most published skills have no reported results.

**False reassurance.** A skill with compliance in its name can lead users to believe the output complies with the rules. The Dutch wording bears repeating: skills are no guarantee of compliance.[@overheid-verantw]

**Skills that are not loaded.** A skill that is never triggered does no good, and one triggered too often can get in the way of other work. Nav's negative result shows that even an apparently improved description can make things worse.[@nav-evals]

**Maintenance cost.** A published method has to be maintained. Several repositories in the inventory are only a few weeks old, and no one yet knows how many will still be maintained two years from now.

**Confusion.** Unofficial skills bearing agencies' names can spread as easily as official ones.[@kiferdighet] Without clear publishers and catalogues, it is hard for users to know which is which.

**Thin evidence.** There are as yet no studies of what shared working methods deliver in the public sector. Both the arguments for them and the concerns rest on reasoning and isolated experience.

**A young format.** Agent Skills is an open standard supported by several AI environments, but it is young, and support varies between environments.[@agentskills] What is portable today is mainly the instruction text, not every associated feature.

## Nordic and European exchange

The Norwegian initiatives publish in a language Swedish readers understand, and they are further ahead than the Swedish ones. Nav, KS, Oslo and Digdir, the Norwegian Digitalisation Agency, have already run into the questions of testing, licensing, cataloguing and maintenance. The Netherlands has the most thoroughly worked-out governance model, and France shows how a policy can become a skill.

> [!tolkning] Exchange need not start with a shared platform. It can start with simpler things: every published skill having a licence, an owner and a status, initiatives describing skills in the same way, test cases being shared so that a method can be tried in another country, and the general layer of a method being kept separate from the national one. The last of these makes it possible to share a method across countries even when the rules differ.

## Does the message hold?

One way to sum up the development is that the public sector needs to collaborate not only on AI technology itself, but also on the working methods and knowledge that make the technology useful in practice. The inventory supports that as a direction. The problem of duplication is described in the same terms in every country, and it does not go away because everyone uses the same platform. It moves to the instructions.

But the message needs sharpening. Publishing a method is not the hard part. Many have already done it, often in a matter of weeks. The hard part is maintaining it: showing that it works, keeping it current, making clear who stands behind it, and letting others adapt it without rewriting it. On that, every initiative is still at the beginning, and most say so themselves.

That leads back to Tønsberg. An app skill is finished "når noen har bygget en ny app med den, i en ny sammenheng", when someone has built a new app with it, in a new context. The same yardstick fits the whole field. A shared working method has proven its value only when someone else has used it in a new organisation and got a good result. Very few of the methods published so far have got that far. That is where the next step in AI collaboration lies, whether it is taken in Sweden, in the Nordic countries or in Europe.
