---
title: A skill doesn't need to know your council's colours
slug: a-skill-does-not-need-to-know-your-councils-colours
summary: Why method, knowledge, design and visual identity should be kept apart when organisations work with AI. Three fictional Swedish municipalities that use the same impact assessment method but have different brand guidelines show how modular building blocks can deliver both shared quality and local identity. Microsoft 365 Copilot is a current example, but the principle applies whatever the vendor.
---

Imagine that all 290 of Sweden's municipalities want to use the same AI skill to carry out an impact assessment. Each has its own visual identity, with its own colours, fonts and document templates. Do they need 290 versions of the same skill?

Hardly.

A good method for impact assessment does not need to know the colour of the council's logo. What it does need to know is which perspectives to cover, how to weigh the evidence and how to quality-assure the conclusions. How the result then looks is a separate question.

That is one of the core ideas behind Skillverket. Many of its skills are generic and independent of any one organisation, and that is a deliberate choice. By separating method, knowledge, visual design and visual identity, organisations can reuse shared methods without giving up their own identity. Recent developments in Microsoft 365 Copilot, among others, show how these parts can start to work together in practice.

## Four building blocks

This article starts from four building blocks, each answering its own question.

| Building block | Question |
|---|---|
| Method skill | How should the work be done? |
| Knowledge package | What knowledge and which sources should the work rest on? |
| Design skill | How should the result be communicated visually? |
| Brand profile | How should the result follow the organisation's visual identity? |

A **method skill** describes a way of working. Skillverket's [impact assessment skill](skill:konsekvensanalys), for example, works through the groups affected, financial and legal consequences, distributional effects, alternatives and uncertainties. It says nothing about colours or fonts.

A **knowledge package** holds the facts the work should rest on, with sources, validity periods and review status. [The previous article](insikt:fran-dokument-till-ai-anpassad-verksamhetskunskap) described how such packages can be maintained with the knowledge-kit tool and used by both people and AI systems.

A **design skill** describes how to make a result clear and accessible: how to structure a presentation, which chart suits which data, and how to check contrast and reading order. Skillverket's [presentation design](skill:presentationsdesign) and [statistical visualisation](skill:statistikvisualisering) skills are examples.

A **brand profile** holds the organisation's own colours, fonts, logo rules and templates. In Microsoft 365 the equivalent is called a Brand Kit. In Skillverket, the [brand profile skill](skill:grafisk-profil) turns an organisation's brand guidelines into design tokens: named values for colours, fonts and dimensions in a JSON file that the visual skills can read.

{{figur:byggstenar}}
Figure 1. Four building blocks combined into one result. The examples come from Skillverket and Microsoft 365. Who owns each building block is a suggestion, not a description of how any organisation works today.

[The article on organisational expertise](insikt:verksamhetskompetens-som-digital-infrastruktur) was about working methods that an organisation can own independently of any AI model. The article on knowledge packages was about the facts. This article adds the two visual building blocks. Together they describe a model in which each part has its own purpose, its own owner and its own pace of change.

## Three municipalities, one method

Picture three fictional municipalities, A, B and C, each presenting an impact assessment of a change to school transport rules to its committee. All three use the same method skill, the same knowledge package of rules and sources and the same presentation design skill. Municipality A's brand profile uses petrol blue, B's ochre and C's dark blue.

{{figur:tre-kommuner}}
Figure 2. Three fictional municipalities use the same method, knowledge and design but get presentations in their own brand profiles. Conceptual illustration.

The result is three presentations with the same structure. Each opens with the most important consequences and uncertainties, sets out the alternatives and shows the costs in charts chosen for what they need to show. But the colours, fonts, logo and template are the municipality's own.

What is interesting is what happens when something changes. If the school transport rules change, the knowledge package is updated. If the method is improved, say with a clearer analysis of the best interests of the child, the method skill changes. And if municipality B adopts a new visual identity, only the profile changes. In each case just one building block is affected, and the others can be left alone.

## What the separation offers

The split can bring several benefits:

- **Reuse.** The same method can be used by many organisations and in several AI environments, because it is not tied to any particular profile.
- **Less duplication.** Instructions about colours and fonts do not have to be written into every skill, and a method does not have to be copied for each profile.
- **Independent versioning.** The method, the knowledge, the design principles and the profile can each be versioned at their own pace.
- **Easier testing.** A method skill can be tested on whether the analysis is correct and complete, and a profile on whether its colours have enough contrast. It becomes easier to see where a fault lies.
- **A new profile without a new method.** A council that changes its visual identity does not need to change its methods of analysis.
- **A better method without new guidelines.** An improved method of analysis requires no changes to the brand guidelines.
- **Clearer responsibilities.** Subject experts can be responsible for methods and knowledge, communications staff for the brand profile, IT for distribution, and business developers for how the building blocks are combined.

> [!tolkning] The last point may be the most important. A skill that mixes a method of analysis, design advice and one council's colours is hard to maintain, because no single function owns all of its content. When each building block has a clear owner, the people who know most about the content can also be responsible for it.

## Where to draw the line

The separation does not mean that a method skill should be indifferent to how its result is presented. Some presentation requirements follow from the method itself. In Skillverket's impact assessment skill, for example, the standard deliverable opens with a summary of the most important consequences and uncertainties, and the skill states that results should be given as ranges rather than point estimates when the evidence is uncertain. These are not design choices. They are requirements for the analysis to be correctly understood.

The line therefore runs between **presentation requirements justified by the method** and **choices that are organisation-specific or purely aesthetic**. Requirements for clarity, information structure, relevant charts and reporting uncertainty belong in the method. General principles for presentations, charts and accessibility belong in a design skill. Colours, fonts, logos and templates belong in the brand profile.

Not every case is as clear-cut. Accessibility is both a general design principle and a legal requirement, and a brand profile can contain colours that do not give enough contrast. Skillverket's brand profile skill handles this by checking the profile's colours against WCAG 2.2 and proposing adjustments, while leaving the decision to the organisation.

## Microsoft 365 Copilot as an example

Microsoft 365 Copilot is a current example of how the building blocks can start to work together. This account is based on Microsoft's documentation as it stood in December 2026. The features change quickly.

According to Microsoft, a **Brand Kit** can include logos, colour palettes, fonts, images and templates.[@ms-brandkit-gov] Brand Kits and skills in Copilot in PowerPoint became generally available in September 2026 for users with a Microsoft 365 Copilot licence.[@ms-ga] Brand managers can share skills with their organisation through a Brand Kit, and users can select a Brand Kit and then add skills in the same workflow.[@ms-brandskill] In practice, this corresponds to combining a design skill with a brand profile.

Three features are of particular interest for the question of how tightly the profile should steer:

- **Strict adherence.** The owner of a Brand Kit or a brand manager can restrict Copilot to the template's approved layouts. Copilot then neither adds nor removes placeholders and does not create layouts of its own. With the setting off, Copilot can be more creative but still applies the profile's colours, fonts and assets. Users cannot change the setting.[@ms-mallinst]
- **Instructions in speaker notes.** Copilot reads instructions in the template's speaker notes each time it creates a presentation from the template.[@ms-mallinst]
- **Sample slides.** Copilot works primarily from the template's sample slides and uses the slide masters only when there are not enough sample slides.[@ms-onbrand] An existing template with few sample slides may therefore need to be extended to work well with Copilot.

Skills in Copilot Chat and Copilot in PowerPoint follow the format of the open Agent Skills standard, with a file called SKILL.md.[@ms-createskills][@ms-pptskills][@agentskills] That makes it possible to use the same generic skill in Copilot and in other AI environments. But support differs between parts of Copilot. In PowerPoint, for example, images and PDF files are not supported among a skill's supporting files,[@ms-pptskills] whereas Copilot Chat accepts more file types and can run scripts, which then have no network access except when a browser is used.[@ms-chatskills] A skill that works in Copilot Chat will therefore not necessarily work in PowerPoint.

> [!notera] Several questions are not answered in the documentation that could be found. It is not stated how Copilot prioritises when a skill, a Brand Kit, the template and the speaker notes give conflicting instructions. Nor is it stated whether Brand Kits and skills have particular restrictions in the EU or for certain languages, or whether scripts in PowerPoint skills are run. Microsoft's pages also give differing information about which versions of PowerPoint are supported.

There is still little evidence of how well the combination works. Microsoft's own demonstrations and guidance describe how the features are meant to be used, but they are not evaluations. That representative, filled-in sample slides give better results than empty templates is consistent with Microsoft's documentation stating that Copilot works from the sample slides, but no independent comparison could be found. In comments on Microsoft's blog post, two users reported that the Brand Kit button had disappeared from the interface.[@ms-ga] Self-reported experiences like these say something about the feature being new, but nothing about how well it works in general. Nor could any independent evaluation be found of how strict control affects visual quality.

## The same principle elsewhere

This article is not a product guide to Microsoft 365 Copilot. The same split can be made in other AI environments, since several of them support Agent Skills and can use more than one skill at a time.

- **Claude.** Anthropic says that skills can be combined and that Claude itself works out which ones a task needs.[@claude-skills] Owners of Team and Enterprise organisations can make skills available to all users.[@claude-help] Anthropic's own example collection includes a skill that does nothing but apply Anthropic's colours and fonts, in other words a pure brand profile, alongside separate skills for generic design.[@anthropic-skills]
- **Claude Code.** Skills can be installed centrally for an organisation, for a user or for a project. The documentation states which applies when two skills share a name, and that users can load several skills in the same message.[@cc-skills]
- **Codex and ChatGPT.** OpenAI states that skills build on the open standard, and ChatGPT can use one or more skills when they are helpful.[@openai-skills][@chatgpt-skills]
- **Gemini.** Since autumn 2026, skills in the Gemini app and Google Workspace can be built with SKILL.md, and several skills can be used in the same prompt.[@google-skills]

An organisation can therefore package its brand profile as a skill of its own, with design tokens, templates and rules, and combine it with generic method and design skills. For the design tokens themselves there is a vendor-neutral format: in 2025 the W3C Design Tokens Community Group published a first stable version of a file format for exchanging colours, fonts and dimensions between tools.[@dtcg] It is, however, a community group report, not a W3C Standard.

> [!notera] The Agent Skills standard does not guarantee that every AI environment supports the same combinations, file types or ways of prioritising instructions. The specification describes what a skill should look like but not what applies when two skills give conflicting instructions, and it explicitly leaves several choices to those who build the AI environments.[@agentskills][@agentskills-klient] The documentation for Claude Code and Codex describes what happens when two skills share a name. None of the sources reviewed from Anthropic, OpenAI or Google says what applies when two skills contradict each other. Anthropic's documentation on instruction files for Claude Code says that Claude may pick arbitrarily between two instructions that contradict each other.[@cc-memory]

The conclusion is that priorities need to be written into the skills themselves. A design skill can, for example, state that the organisation's template and profile take precedence over the skill's own defaults. That makes the order clear, however the AI environment handles conflicts.

## How it looks in Skillverket

A review of Skillverket's skills shows that much of this separation is already in place. The skill standard distinguishes between method skills, which describe the way of working, and production skills, which produce the file, and states that a brand profile in JSON replaces colours and fonts.[@sv-standard] Method skills such as process mapping and concept mapping refer to production skills when the result is to become a finished diagram. The document design skill says explicitly that the organisation's template or profile takes precedence over the skill's own design styles. The presentation design skill asks the user to open the organisation's template or select a Brand Kit before anything is created in PowerPoint.

The brand profile is held in a single skill. It turns the organisation's guidelines into design tokens, checks the contrast and exports the profile to PowerPoint, Word, the web and charts. The other visual skills read the profile when there is one and otherwise use a neutral design style. The review found no skill that contains a real organisation's colours, fonts or logo. The examples use the fictional Exempelkommun.

The review also shows where the separation could be clearer. General advice on contrast and colour choice is repeated in several skills and could be gathered in one place. Some skills that are not visual, such as report writing, ask about the organisation's visual identity without referring to the brand profile skill. No changes have been made to the skills as part of this article.

## A possible design library

Skillverket already has a Method Library of generic method skills. One possible direction is a corresponding design library of generic skills for visual communication. Several building blocks already exist in the visual communication category, including skills for presentation design, document design, data visualisation, accessibility review and visual review against a brand profile. A design library could bring them together and add skills for, for example:

- visual storytelling
- adapting brand guidelines for AI, so that guidelines written for designers can also be used by AI systems
- quality review of PowerPoint templates, for instance whether a template has enough representative sample slides and uses placeholders rather than free-floating text boxes.

> [!hypotes] A design library is an idea, not something that exists today. If it is built, it should follow the principle this article describes: generic skills that read the organisation's profile, not skills that contain it.

## How the benefit could be tested

That the split is easier to maintain is an argument about organisation and responsibility. Whether it also produces better results is an empirical question that has not yet been tested. An experiment could compare four conditions for the same task, such as presenting an impact assessment:

1. AI with neither a design skill nor a brand profile.
2. AI with a generic design skill.
3. AI with a brand profile, such as a Brand Kit.
4. AI with both a design skill and a brand profile.

Conditions 3 and 4 could also be run with strict and with flexible control of layouts. Relevant outcomes are visual quality, adherence to the brand profile, accessibility, factual fidelity to the source material, how easy the result is to edit, and how much rework is needed. Adherence to the profile and accessibility can partly be checked automatically, for instance contrast and which colours and fonts are used. Visual quality needs to be judged by people who do not know which condition they are assessing.

> [!hypotes] A reasonable expectation is that the design skill mainly affects clarity and accessibility, and that the profile mainly affects adherence to the brand guidelines. Strict control may increase adherence but reduce flexibility. These are expectations, not results. The experiment has not been carried out.

## Back to 290 municipalities

Sweden's 290 municipalities do not, then, need 290 versions of the same impact assessment method. They need one shared method of high quality, shared knowledge packages that are kept up to date, generic design principles that make the result clear and accessible, and a brand profile each.

That split makes it possible to collaborate on what is shared and keep what is local. A method improved in one municipality can benefit all of them. A council that adopts a new visual identity does not have to redo its methods of analysis. And the people who know each part best can take responsibility for that part.
