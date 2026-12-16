---
title: A skill doesn't need to know your council's colours
slug: a-skill-does-not-need-to-know-your-councils-colours
summary: Shared methods need not produce generic results. By separating method, knowledge, design and visual identity, organisations can reuse AI skills while tailoring the results to their own circumstances. Microsoft 365 Copilot offers a concrete example, but the principle applies whatever the vendor.
---

Imagine that all 290 of Sweden's municipalities want to use the same AI skill to carry out an impact assessment. Each has its own visual identity, with its own colours, fonts and document templates. Do they need 290 versions of the same skill?

Hardly.

A good method for impact assessment does not need to know the colour of the municipality's logo. What it does need to know is which perspectives to cover, how to weigh the evidence and how to ensure the quality of the conclusions. How the result then looks is a separate question.

That is one of the core ideas behind Skillverket. Many of its skills are generic and independent of any one organisation, and that is a deliberate choice. By separating method, knowledge, visual design and visual identity, organisations can reuse shared methods without giving up their own identity. Recent developments in Microsoft 365 Copilot, among others, illustrate how these components can work together.

Being generic does not make a skill simple. A method skill that is not tied to any organisation can still contain advanced ways of working, detailed quality requirements and extensive expertise in how a task should be done. What makes it generic is that the method is not bound to a particular organisation, not that it lacks depth.

## Four building blocks

This article starts from four building blocks, each answering its own question.

| Building block | Question |
|---|---|
| Method skill | How should the work be done? |
| Knowledge package | What knowledge and which sources should the work rest on? |
| Design skill | How should the result be communicated visually? |
| Brand profile | How should the result follow the organisation's visual identity? |

A **method skill** describes a way of working. Skillverket's [impact assessment skill](skill:konsekvensanalys), for example, works through the groups affected, financial and legal consequences, distributional effects, alternatives and uncertainties. It says nothing about colours or fonts.

A **knowledge package** holds the facts the work should rest on, with sources, validity periods and review status. [The article on knowledge packages](insikt:fran-dokument-till-ai-anpassad-verksamhetskunskap) describes how such packages can be maintained with the knowledge-kit tool and used by both people and AI systems.

A **design skill** describes how to make a result clear and accessible: how to structure a presentation, which chart suits which data, and how to check contrast and reading order. Skillverket's [presentation design](skill:presentationsdesign) and [statistical visualisation](skill:statistikvisualisering) skills are examples.

A **brand profile** holds the organisation's own colours, fonts, logo rules and templates. Microsoft 365 has a related feature called a Brand Kit. In Skillverket, the [brand profile skill](skill:grafisk-profil) turns an organisation's brand guidelines into design tokens: named values for colours, fonts and dimensions in a JSON file that the visual skills can read.

A skill, in other words, does not have to handle the whole task on its own. Agent Skills make it possible for several specialised skills to complement one another. The method skill contributes the analytical method, the design skill the principles of visual communication and the brand profile the organisation's identity, while the knowledge package supplies the facts. It is the combination that produces support tailored to the organisation. How well skills can be combined does, however, vary between AI environments, as discussed below.

{{figur:byggstenar}}
Figure 1. Four building blocks combined into one result. The examples come from Skillverket and Microsoft 365. Who owns each building block is a suggestion, not a description of how any organisation works today.

The article [Organizational Expertise as Digital Infrastructure](insikt:verksamhetskompetens-som-digital-infrastruktur) describes how an organisation can own and maintain its working methods independently of any AI model. The article on knowledge packages describes how knowledge can be maintained independently of any AI application. This article adds the two visual building blocks and shows how shared methods can be combined with local circumstances and visual identity. Together, the articles describe a model in which each part has its own purpose, its own owner and its own pace of change.

## Three municipalities, one method

Picture three fictional municipalities, A, B and C, each presenting an impact assessment of a change to school transport rules to its committee. All three use the same impact assessment method skill, a shared knowledge package on the national rules and the same presentation design skill. Each supplements the shared knowledge package with its own local school transport policy, operational data and financial circumstances. Municipality A's brand profile uses petrol blue, B's ochre and C's dark blue.

{{figur:tre-kommuner}}
Figure 2. Three fictional municipalities share a method, national knowledge and design but have their own local evidence and brand profiles. The presentations share a structure but reach their own conclusions and have their own look. Conceptual illustration.

The municipalities do not, then, have to reach the same conclusions. Their circumstances differ. A change to school transport rules can, for instance, have very different financial and practical consequences in a sparsely populated rural municipality and in an urban one, even when the consequences are analysed with the same method. What the municipalities can do is use the same method to reach well-founded conclusions, report them in a comparable way and present them in their own visual identity.

The result is three presentations with the same structure. Each opens with the most important consequences and uncertainties, sets out the alternatives and shows the costs in charts chosen for what they need to show. But the content rests on each municipality's own evidence, and the colours, fonts, logo and template are its own.

The interesting part is what happens when something changes. If the national rules change, the shared knowledge package is updated, and if a municipality changes its own policy, its local evidence is updated. If the method is improved, say with a clearer analysis of the best interests of the child, the method skill changes. And if municipality B adopts a new brand profile, only the profile changes. In each case the change can be handled mainly in the building block concerned, without the others having to be rewritten from scratch. The combined solution may, however, need to be validated again.

## What the separation offers

The split can bring several benefits:

- **Support matched to the task.** Users can put together the building blocks a particular task calls for, rather than looking for one skill that does everything.
- **Reuse.** The same method can be used by many organisations and in several AI environments, because it is not tied to any particular profile.
- **Less duplication.** Instructions about colours and fonts do not have to be written into every skill, and a method does not have to be copied for each profile.
- **Change where it belongs.** The method, the knowledge, the design principles and the profile can each be versioned at their own pace.
- **Clearer testing.** A method skill can be tested on whether the analysis is correct and complete, and a profile on whether its colours have enough contrast. It becomes easier to see where a fault lies. But once the method skill is combined with a knowledge package, a design skill and a brand profile, the whole also has to work. Modularity makes quality assurance easier, but it does not replace it.
- **Clearer responsibilities.** Subject experts can be responsible for methods and knowledge, communications staff for the brand profile, IT for distribution, and service development staff for how the building blocks are combined.

> [!tolkning] The last point may be the most important. A skill that mixes a method of analysis, design advice and one municipality's colours is hard to maintain, because no single team owns all of its content. When each building block has a clear owner, the people who know most about the content can also be responsible for it.

## Where to draw the line

The separation does not mean that a method skill should be indifferent to how its result is presented. Some presentation requirements follow from the method itself. In Skillverket's impact assessment skill, for example, the standard deliverable opens with a summary of the most important consequences and uncertainties, and the skill states that results should be given as ranges rather than point estimates when the evidence is uncertain. These are not design choices. They are requirements for the analysis to be correctly understood.

The line therefore runs between **presentation requirements justified by the method** and **choices that are organisation-specific or purely aesthetic**. Requirements for clarity, information structure, relevant charts and reporting uncertainty belong in the method. General principles for presentations, charts and accessibility belong in a design skill. Colours, fonts, logos and templates belong in the brand profile.

Not every case is as clear-cut. Accessibility is a basic design principle and, in some contexts, a legal requirement as well. In Sweden, for example, the Act on accessibility to digital public services applies to public bodies' websites, mobile apps and the documents published on them, but not every internal document is covered.[@digg-dos][@dos-lagen] At the same time, a brand profile can contain colours or colour combinations that do not give enough contrast. Skillverket's brand profile skill checks the profile's colours against the contrast requirements in WCAG 2.2 and proposes adjustments, but the organisation makes the decision. Contrast is only one part of accessibility. Heading structure, reading order, alternative text and much else also determine whether a document or presentation is accessible, and passing a colour check does not mean the material meets every legal requirement.

## Microsoft 365 Copilot as an example

Microsoft 365 Copilot is a current example of how the building blocks can start to work together. This account is based on Microsoft's documentation as it stood in December 2026. The features change quickly.

According to Microsoft, a **Brand Kit** can include logos, colour palettes, fonts, images and templates.[@ms-brandkit-gov] Brand Kits and skills in Copilot in PowerPoint became generally available in September 2026 for users with a Microsoft 365 Copilot licence.[@ms-ga] Brand managers can share skills with their organisation through a Brand Kit, and users can select a Brand Kit and then add skills in the same workflow.[@ms-brandskill] This resembles a combination of a design skill and a brand profile.

Three features are of particular interest for the question of how tightly the profile should steer:

- **Strict adherence.** The owner of a Brand Kit or a brand manager can restrict Copilot to the template's approved layouts. Copilot then neither adds nor removes placeholders and does not create layouts of its own. With the setting off, Copilot can be more creative but still applies the profile's colours, fonts and assets. Users cannot change the setting.[@ms-mallinst]
- **Instructions in speaker notes.** Copilot reads instructions in the template's speaker notes each time it creates a presentation from the template. Microsoft calls this *note steering*.[@ms-mallinst]
- **Sample slides.** Copilot works primarily from the template's sample slides and uses the slide masters only when there are not enough sample slides.[@ms-onbrand] An existing template with few sample slides may therefore need to be extended to work well with Copilot.

Skills in Copilot Chat and Copilot in PowerPoint follow the format of the open Agent Skills standard, with a file called SKILL.md.[@ms-createskills][@ms-pptskills][@agentskills] In principle, that makes it possible to use the same generic skill in Copilot and in other AI environments. But support differs between parts of Copilot. In PowerPoint, for example, images and PDF files are not supported among a skill's supporting files,[@ms-pptskills] whereas Copilot Chat accepts more file types and can run scripts, although the scripts have no network access except when a browser is used.[@ms-chatskills] A skill that works in Copilot Chat will therefore not necessarily work in PowerPoint.

> [!notera] Several questions are not answered in the documentation that could be found. It is not stated how Copilot prioritises when a skill, a Brand Kit, the template and the speaker notes give conflicting instructions. Nor is it stated whether Brand Kits and skills have particular restrictions in the EU or for certain languages, or whether scripts in PowerPoint skills are run. Microsoft's pages also give differing information about which versions of PowerPoint are supported.

There is still little evidence of how well the combination works. Microsoft's own demonstrations and guidance describe how the features are meant to be used, but they are not evaluations. Microsoft's documentation, which says Copilot works from the sample slides, is consistent with the idea that representative, filled-in slides give better results than empty templates. In comments on Microsoft's blog post, two users reported that the Brand Kit button had disappeared from the interface.[@ms-ga] Self-reported experiences like these show that the feature is new, but say nothing about how well it works in general. No independent comparison could be found, either of sample slides or of how strict control affects visual quality.

## The same principle elsewhere

This article is not a product guide to Microsoft 365 Copilot. The same split can be made in other AI environments, since several of them support Agent Skills and can use more than one skill at a time.

- **Claude.** Anthropic says that skills can be combined and that Claude itself works out which ones a task needs.[@claude-skills] On Team and Enterprise plans, owners can make skills available to all users.[@claude-help] Anthropic's own example collection includes a skill that does nothing but apply Anthropic's colours and fonts, in other words a pure brand profile, alongside separate skills for generic design.[@anthropic-skills]
- **Claude Code.** Skills can be installed centrally for an organisation, for a user or for a project. The documentation states which applies when two skills share a name, and that users can load several skills in the same message.[@cc-skills]
- **Codex and ChatGPT.** OpenAI states that skills build on the open standard, and ChatGPT can use one or more skills when they are needed.[@openai-skills][@chatgpt-skills]
- **Gemini.** Since autumn 2026, skills in the Gemini app and Google Workspace can be built with SKILL.md, and several skills can be used in the same prompt.[@google-skills]

An organisation can therefore package its brand profile as a skill of its own, with design tokens, templates and rules, and combine it with generic method and design skills. For the design tokens themselves there is a vendor-neutral format: in 2025 the W3C Design Tokens Community Group published a first stable version of a file format for exchanging colours, fonts and dimensions between tools.[@dtcg] It is, however, a community group report, not a W3C Standard.

> [!notera] The Agent Skills standard does not guarantee that every AI environment supports the same combinations, file types or ways of prioritising instructions. The specification describes what a skill should look like but not what applies when two skills give conflicting instructions, and it explicitly leaves several choices to those who build the AI environments.[@agentskills][@agentskills-klient] The documentation for Claude Code and Codex describes what happens when two skills share a name. None of the sources reviewed from Anthropic, OpenAI or Google says what applies when two skills contradict each other. Anthropic's documentation on instruction files for Claude Code says that Claude may pick arbitrarily between two instructions that contradict each other.[@cc-memory]

The intended priorities therefore need to be written into the skills themselves. A design skill can, for example, state that the organisation's template and brand profile should take precedence over the skill's own defaults. That makes the intended order clearer, but it does not guarantee that the AI system will always follow it. So the combination also needs to be tried out in the AI environment where it will be used.

A simple order of precedence might look like this:

1. Methodological requirements should not be overridden by aesthetic preferences.
2. Applicable accessibility requirements should not be overridden by brand guidelines.
3. The organisation's approved brand profile normally takes precedence over the design skill's neutral defaults.

This is a recommended design principle for people writing skills, not a technical order that AI environments enforce on their own.

## How it looks in Skillverket

A review of Skillverket's skills shows that much of this separation is already in place. The skill standard distinguishes between method skills, which describe the way of working, and production skills, which produce the file, and states that a brand profile in JSON replaces the skills' default colours and fonts.[@sv-standard] The brand profile skill is itself a production skill. Method skills such as process mapping and concept mapping refer to production skills when the result is to become a finished diagram. The document design skill says explicitly that the organisation's template or brand profile takes precedence over the skill's own design styles. The presentation design skill asks the user to open the organisation's template or select a Brand Kit before anything is created in PowerPoint.

So the split is not just a model for the future. A municipality with brand guidelines in a PDF can use the brand profile skill to transfer the colours, fonts and logo rules into a JSON file, check the contrast and get questions about anything the guidelines leave out. The communications team reviews and approves the profile. The same file can then be read by the presentation design, document design and infographics skills and several other visual skills, without rewriting the instructions for how a good presentation or report is put together. The brand profile skill can also export the profile to a PowerPoint template, Word styles and style files for the web and for charts. Where there is no profile, the visual skills use a neutral design style. The review found no skill that contains a real organisation's colours, fonts or logo. The examples use a fictional municipality called Exempelkommun ("Example Municipality").

What has been built is not the same as what has been tested, however. The profile format, the checks and the exports exist. The brand profile skill has also been tested on its own. In Skillverket's [broad test run with Claude Sonnet in December 2026](testresultat:2026-12-11-sonnet-alla-skills-data.md) (in Swedish), it passed 12 of 13 test cases. A case counts as passed when the response clears every automated check, meets at least 80 per cent of the expected behaviours and shows no prohibited behaviour, as judged by an AI model. The test used only the skill's instructions, and the scripts were not run. The result therefore says nothing about how the profile works together with other visual skills, which has not been systematically tested, or about how the combination works in Microsoft 365 Copilot or other AI environments. Skillverket's JSON profile and Microsoft's Brand Kit are different implementations of a similar principle. The profile can supply a template and values to put into a Brand Kit, but it is not a Brand Kit.

The review also shows where the separation could be clearer. General advice on contrast and colour choice is repeated in several skills and could be gathered in one place. The review also found references that were missing or pointed to the wrong place. The report writing skill, for example, asked for the organisation's brand profile without referring to the brand profile skill, and some skills referred to a planned visual communication skill that does not exist. Those references have been corrected since the review. The advice on contrast and colour choice has not been consolidated.

## Adapting without rebuilding

An organisation that wants to use a skill from Skillverket does not necessarily need to change the skill itself. If the adaptation is about the brand profile, document templates or visual preferences, it can often be added separately. The same goes for local knowledge: the municipality's own policies and data can go into a local knowledge package rather than into the method.

The same reasoning applies to anyone who wants to contribute to Skillverket. An improvement to the method itself can benefit many organisations, while organisation-specific adaptations often do more good as complementary building blocks. If a municipality develops a better way of analysing distributional effects, for example, that could be a valuable improvement to the shared impact assessment skill. If the municipality instead wants the result presented in its own colours, fonts and logo, that adaptation would normally be made in the brand profile.

Local adaptation is welcome, in other words. The only question is the level at which it works best.

## A possible design library

Skillverket already has a Method Library of generic method skills. One possible direction is a corresponding design library. It would not have to start from scratch. The visual communication category already has 19 skills, including skills for presentation design, document design, data visualisation, visual review and brand profiles. A design library could bring them together and develop them further, make clear how they combine, and add support for preparing and quality-assuring organisations' own brand profiles and templates, for example:

- reviewing PowerPoint templates before they are used with AI, such as whether a template has enough representative sample slides, uses placeholders rather than free-floating text boxes and has clear instructions in its speaker notes.
- a single description of how the visual skills combine and which order of precedence applies, which could also bring together the repeated advice on contrast and colour choice.

> [!hypotes] A design library is an idea, not something that exists today. If it is built, it should follow the principle this article describes: generic skills that read the organisation's profile, not skills that contain it.

## How the benefit could be tested

The claim that the split is easier to maintain is an argument about organisation and responsibility. Whether it also produces better results is an empirical question that has not yet been tested. An experiment could compare four conditions for the same task, such as presenting an impact assessment:

1. AI with neither a design skill nor a brand profile.
2. AI with a generic design skill.
3. AI with a brand profile, such as a Brand Kit.
4. AI with both a design skill and a brand profile.

Conditions 3 and 4 could also be run with both strict and flexible layout control. Relevant outcomes are visual quality, adherence to the brand profile, accessibility, factual fidelity to the source material, how easy the result is to edit, and how much rework is needed. Adherence to the profile and accessibility can partly be checked automatically, for instance contrast and which colours and fonts are used. Visual quality needs to be judged by people who do not know which condition they are assessing.

> [!hypotes] A reasonable expectation is that the design skill mainly affects clarity and accessibility, and that the profile mainly affects adherence to the brand guidelines. Strict control may increase adherence but reduce flexibility. These are expectations, not results. The experiment has not been carried out.

## Back to 290 municipalities

Sweden's 290 municipalities do not need 290 versions of the same impact assessment method. They can collaborate on methods, knowledge and design principles while adding their own circumstances and their own visual identity.

A method improved in one municipality can benefit many others. A municipality that adopts a new brand profile does not have to redo its methods of analysis. And the people who know each building block best can take responsibility for its content and quality.

A generic skill does not have to produce a generic result. Being generic means that the same building block can contribute to many different results, each suited to a different organisation and need.

That is one of the core ideas behind Skillverket.
