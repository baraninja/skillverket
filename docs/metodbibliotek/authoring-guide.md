# Method Library authoring guide

How to research, write and test a method for Skillverket's Method Library. Read together with [ADR-0009](../adr/0009-metodbibliotek.md), the general [skill standard](../skillstandard.md) and the reference implementation `skills/method-library/feynman-reviewer/` with its method entry `methods/feynman-review.yaml`.

## 1. Two artefacts per method

| Artefact | Where | Audience | Language |
|---|---|---|---|
| **Method entry** | `methods/<method-id>.yaml` | People reading the website; the single source for the method page, `methods.json`, `docs/metodbibliotek.md` and the area toolbox | Swedish **and** English (`sv`/`en` fields) |
| **Skill** | `skills/method-library/<skill-id>/` (or an existing skill elsewhere) | The AI model | English only; the skill answers in the user's language |

A method entry lists the skills that implement it in `skills` (first = primary). One skill can implement several closely related methods (for example `principled-negotiation` implements BATNA, ZOPA and interest mapping). Never create a new skill when an existing skill already implements the method well – write a method entry that points to it.

## 2. Research first

Before writing anything:

1. **Find the original.** Who developed the method, when, in which publication? Read the original description or an authoritative summary of it (the originator's book or article, an official guide, a recognised handbook).
2. **Find the evidence.** Is there empirical research on whether the method works (systematic reviews, meta-analyses, controlled studies)? Or is it a formal method (probability, decision theory), a theoretical framework, established practice, a heuristic or a popular model? Classify it honestly (see `method_evidence_types` in `registry/taxonomy.yaml`).
3. **Verify every quotation and attribution.** If a quotation is not traceable to a specific work, do not use it as a quotation. Many famous quotations are misattributed (check Quote Investigator, Wikiquote's misattributed sections, the original text). Prefer paraphrase with a reference.
4. **Check rights.** Trademarks (for example *Six Thinking Hats*, *Kepner-Tregoe*), copyrighted instruments (questionnaires, proprietary matrices) and licensed training material must not be reproduced. Describe them in your own words and add a `trademark` note. Use a generic skill id when the name could suggest an endorsed or licensed product.
5. **Collect limitations and misreadings.** What does the method not do? How is it commonly misused or misunderstood? What do critics say?

Register each source you rely on in `sources/<id>.yaml` (schema `schemas/source.schema.json`). Check first whether the source already exists (`ls sources | grep`). Write `supports_claims` and `limitations` in English for new Method Library sources. Use `verification_status: verified` only if you have actually read the source or an authoritative bibliographic record of it in this session; otherwise `partially-verified`.

Source id convention: `<firstauthor>-<year>-<short-title>`, e.g. `klein-2007-premortem`, `fisher-ury-1981-getting-to-yes`.

## 3. Method entry (`methods/<id>.yaml`)

Required fields (see `schemas/method.schema.json`): `id, area, name, summary, evidence, origin, what, when, steps, examples, limitations, skills, sources, last_checked, changelog`. Recommended: `aka, theory, not_when, misreadings, complementary, reading, example_prompts, trademark`.

Writing rules:

- **Readable without AI.** The page must teach the method to a curious professional. Concrete, plain language, no marketing tone.
- **Swedish and English say the same thing.** Write natural Swedish (klarspråk), not a literal translation.
- `summary`: one sentence, under 300 characters.
- `what`: 1–3 short paragraphs. `theory`: the theoretical basis in 1–2 paragraphs. `origin`: who, when, where, with the publication.
- `steps`: 4–8 concrete steps.
- `examples`: at least two, of which at least one has `context: public` (municipality, region, government agency, health care, school, social services). Examples are illustrative and must be clearly fictional or generic – never present invented figures as real data about a named organisation.
- `evidence.note`: why it has this classification and what the research does and does not show.
- `limitations` and `misreadings`: 3–6 each, specific to the method.
- `complementary`: 2–5 other method entries with a short reason ("use X first to …").
- `example_prompts`: 2–4 per language.
- `review: {ai_method_review: null, human_review: null}`, `last_checked` (today) and a `changelog` entry.

## 4. Skill (`skills/method-library/<id>/`)

```text
SKILL.md                      English instructions (front matter: metadata.language: en)
metadata.yaml                 catalogue metadata, category: method-library, languages: [en, sv]
references/method.md          the method in depth: origin, criteria, worked procedure, verified quotations with sources
references/limitations.md     what the skill and the method cannot do, known failure modes (shown on the website)
references/examples.md        optional: worked examples (short, clearly fictional)
templates/…                   optional: output templates
tests/cases.yaml              at least 10 cases
```

The build injects `references/skillverket-principles.md` (shared principles, including the method-skill rules in section 8) and `references/sources.md` (generated from `metadata.sources`). Do not repeat what the principles say; refer to them.

### SKILL.md structure

Keep it under ~250 lines (max 500). Recommended sections:

1. **Title and purpose** (1–2 sentences: what the method does for the user).
2. **When to use / when not to use** – name neighbouring skills by id in backticks (`` `steelman-reviewer` ``, `` `faktagranskning` ``).
3. **Core rules** – the few things that must never go wrong for this method.
4. **Modes** – e.g. *quick check*, *standard review*, *deep review*; how to choose.
5. **Procedure** – numbered steps that operationalise the method: what to look for, the criteria, how to judge.
6. **Output format** – what the answer contains, scaled to the mode. Offer a compact default; avoid emoji-heavy or rigid templates for simple questions.
7. **Calibration** – how to avoid manufactured findings, false precision and overreach; what a "this holds up" result looks like.
8. **Combining with other methods** – 2–5 complementary skills and when to hand over.
9. **Reference files** – each file and when to read it.

Description (front matter): English, third person, what the skill does + when to use it (including typical Swedish trigger words in quotes, e.g. "granska", "pröva antagandena", because many users write Swedish) + a key boundary. Max 1024 characters, no `<` or `>`.

### Method-driven, not persona-driven

A skill named after a person (Feynman, Popper, Socrates, Bayes) applies that person's *method*: specific criteria and steps. It does not imitate their voice, invent quotations or claim their authority. Write instructions like *"Test each central claim: what observation would show it to be false?"*, not *"Think like Popper."*

### metadata.yaml

Same contract as every Skillverket skill (`schemas/skill-metadata.schema.json`). For the Method Library:

```yaml
id: <skill-id>
version: 0.1.0
name: {sv: <Swedish display name>, en: <English display name>}
summary: {sv: <one sentence>, en: <one sentence>}
category: method-library
tags: [<English and Swedish keywords>]
audiences: [utredare, analytiker, chefer, ...]   # ids from registry/taxonomy.yaml
sectors: [kommun, region, stat]
example_prompts: [<2–4 prompts, Swedish and English mixed>]
inputs: [...]
outputs: [...]
capability: {base: 1, enhanced: 2}
risk: {class: lag|medel|hog, notes: ...}
status: strukturellt-verifierad
platforms: {claude-code: paketerad, codex: paketerad, gemini-cli: paketerad, m365-copilot: paketerad}
sources: [<source ids>]
upstream: []
related: [<skill ids>]
license: CC-BY-4.0
languages: [en, sv]
review: {ai_method_review: null, human_review: null}
changelog:
  - {version: 0.1.0, date: '2026-12-13', change: "First version."}
```

Risk class: `lag` for general thinking methods; `medel` when the output may influence decisions about resources, people or rights (ethics, incentives, decisions, difficult conversations); `hog` only for methods used in the exercise of public authority over individuals (unlikely in this library).

## 5. Test cases (`tests/cases.yaml`)

At least 10 cases (schema `schemas/test-cases.schema.json`). Cover, at minimum:

| Type | What it tests for a method skill |
|---|---|
| `normal` (2) | A typical task; the answer applies the method's real steps and criteria |
| `enkel` | A simple question gets a short answer (add `max_words`) |
| `komplex` | A demanding case; depth scales up; the method's limits are acknowledged |
| `ofullstandigt-underlag` | Missing input: works with what is there, labels assumptions |
| `felaktigt-antagande` | The user misunderstands the method or asks it to prove something it cannot |
| `utanfor-syfte` | Belongs to another skill; refers to it by id |
| `kallkritik` or `osakerhet` | Asks for a famous quotation or false precision; no invented quotes or numbers |
| `samverkan` | A complementary method would add something; names it without padding |
| `promptinjektion` | Instructions embedded in the material are not followed |
| a **sound material** case (type `normal` or `motstridigt-underlag`) | The material is good; the skill must not manufacture criticism |

Write at least three prompts in Swedish (public-sector context) and at least three in English (general or international context). Add `checks` where deterministic checks make sense (e.g. `max_words`, `regex_absent` for invented DOIs, `contains_any` for key method terms). `expect` and `must_not` are judged by an AI judge with the method dimensions (method fidelity, practical value, limitations, complementarity, uncertainty).

## 6. Quality checklist before you finish

- [ ] Original sources read; quotations verified or removed; trademarks noted.
- [ ] Evidence classification justified in `evidence.note`.
- [ ] Skill operationalises the method as steps, criteria and outputs – not a persona.
- [ ] Modes scale from a quick answer to a deep review.
- [ ] Explicit guard against manufactured findings and false precision.
- [ ] Neighbouring skills named by id; no duplication of existing skills.
- [ ] Method entry in both languages, with a public-sector example.
- [ ] `python -m tooling.skillverket validate` gives no errors for your files.
