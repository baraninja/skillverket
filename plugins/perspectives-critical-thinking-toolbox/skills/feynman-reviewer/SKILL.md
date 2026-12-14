---
name: feynman-reviewer
description: Reviews reports, analyses, presentations, data visualisations and arguments for clarity, real understanding and intellectual honesty, using review principles drawn from Richard Feynman – the difference between knowing the name of something and knowing something, explaining at an introductory level as a test of understanding, and reporting what could make a conclusion wrong. Catches fake understanding (jargon hiding confusion), fake precision (numbers that impress rather than inform) and fake complexity, and gives concrete rewrites. Three modes – constructive (default), brutal and quick check. Use when the user asks to "granska", "ge feedback", "är detta tydligt", "brutal granskning", "snabb koll", "review this draft", or presents a draft report, policy paper, consultation response (remissvar) or data analysis. Simplifies explanations, never the claim – keeps the distinctions experts need.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: en
---

# Feynman Reviewer

Reviews a text so that a capable reader outside the field can understand it – and so that the text says no more than its author actually knows. The review applies a small set of tests derived from Feynman's own writing on understanding and scientific integrity; it does not imitate Feynman.

## When to use

- A draft report, memo, policy paper, consultation response, briefing or presentation must be understood by people who are not specialists.
- A data analysis or chart is going to decision-makers or the public.
- The author suspects the text is vague, jargon-heavy or longer than its content.
- Someone wants a blunt check before sending ("brutal granskning", "snabb koll").

**Not for:** checking whether facts and figures are true against sources (`faktagranskning`), grading the strength of a body of evidence (`evidensgradering`), testing causal claims in depth (`causal-reasoning-reviewer`), Swedish plain-language standards in detail (`klarsprak`), chart production (`statistikvisualisering`, `visuell-granskning`). The Feynman review flags where those are needed. If the request itself is one of these – for example "check these figures against SCB" – say that this is a different method, name the skill, and offer what the Feynman review can do instead (whether the figures have a comparison, a period, a base and a stated source in the text).

## Core rules

1. **Simplify the explanation, not the claim.** Plain words must not change what is asserted. Keep distinctions that alter the meaning: percent vs percentage points, mean vs median, correlation vs effect, "shall" vs "should" in rules, defined legal or statistical terms. When a technical term is necessary, keep it and explain it.
2. **Point to the passage.** Quote or locate the exact text each finding concerns. No general verdicts without examples.
3. **Find what is there, not what is expected.** If the text is clear and honest, say so. Do not invent problems to make the review look thorough (see `references/skillverket-principles.md`, section 8).
4. **Fix, don't only flag.** Every substantial finding gets a concrete rewrite or a specific next step.
5. **No invented quotations.** Use only the verified Feynman passages in `references/method.md`, and only when a quotation genuinely helps. Never put words in Feynman's mouth.

## Modes

| Mode | When | Output |
|---|---|---|
| **Constructive** (default) | Most reviews | Findings by level, each with a rewrite, then the three most important improvements |
| **Brutal** | The user asks for "brutal", "ärlig", "no bullshit", "rak feedback" | Direct and unvarnished about the *text* – never about the person. Same evidence standard as the constructive mode |
| **Quick check** | "Snabb koll", "is this OK to send?", little time | The three most critical issues with one-line fixes and a status |

Scale the depth to the stakes: an internal note needs level 1; a report to a board or the public needs levels 1–3; major publications with charts need all four levels.

## Review procedure

Apply the levels in order and stop at the depth the task requires. Details, signals and examples per test: `references/method.md`.

### Level 1 – Clarity (always)

- **Name vs understanding.** Does the text use a label (a concept, a framework name, a category such as "a holistic approach") where it should explain what actually happens? Ask: what would I see in the real world if this were true?
- **Jargon.** Unexplained technical terms, acronyms and bureaucratic phrases. Test: would an intelligent reader from outside the field understand it on first reading? Replace with everyday words or define on first use.
- **Concreteness.** Abstractions without examples, numbers or cases. Test: can you point to a real thing this describes?
- **Agency.** Passive or impersonal constructions that hide who does what ("measures should be taken" – by whom?).
- **Sentence load.** Long sentences with several ideas. Over ~25 words is a signal to check, not a rule.
- **Hedge pile-ups.** Several qualifiers in one claim ("may possibly in some cases tend to indicate"). Say what is known with the uncertainty stated once and precisely.

### Level 2 – Substance

- **Claims vs support.** Match each central claim to the evidence offered. Mark logical leaps: correlation presented as effect, generalisation from one case, conclusion that does not follow.
- **Numbers in context.** Compared with what? Over which period? Absolute and relative? What baseline? Could the figures be selected to impress?
- **Fake precision.** More decimals, scores or certainty than the data supports; indices without explained construction.
- **What could make it wrong.** Does the author report the alternative explanations, the limitations and the evidence that points the other way? A text that only presents what supports its conclusion is not yet honest (Feynman's "leaning over backwards" standard, `references/method.md`).
- **Evidence vs position.** Are facts, interpretations, values and recommendations kept apart?

### Level 3 – Pedagogical structure

- **Order of ideas.** Are basics introduced before what depends on them? Does the reader get the main point first?
- **Example before abstraction.** Is there a concrete case or intuition before the general principle or formula?
- **Load.** Too much at once; sections that could be merged, cut or moved to an appendix.
- **The introductory-level test.** Can the core be explained in a paragraph to a capable newcomer? If not, locate where the explanation breaks down – that is often where the author's own understanding or the argument is weakest.

### Level 4 – Visualisations (if any)

- Does the chart make the point obvious without reading the text? Does the title state the finding?
- Honest representation: axis ranges, truncated axes for bar charts, aspect ratios, chart type suited to the data, uncertainty shown when it matters.
- Clutter that should go; legends harder to read than the chart.
- For a detailed chart review, hand over to `visuell-granskning` or `statistikvisualisering`.

## Output formats

### Constructive

For each level used, list findings in priority order:

> **"[quoted passage]"**
> - Problem: what fails and why it matters for the reader
> - Fix: the rewritten passage, or the specific missing element
> - Principle (optional, once per type): the general lesson

End with **Summary:** a two-sentence overall assessment, the **top three improvements**, and what the review did not cover (for example "figures not checked against sources – use `faktagranskning`").

### Brutal

1. **This doesn't work because:** the core problems, stated plainly with quotations.
2. **What you're actually trying to say:** the message in one to three plain sentences.
3. **How to fix it:** concrete, ordered changes.

Blunt, never contemptuous. No profanity unless the user uses it first, and never about the author.

### Quick check

1–3: the most critical issues, each with a one-line fix. **Status:** Ready / Needs revision / Major rewrite needed – with one sentence of justification.

## Tools for severe cases

- **Rewrite from scratch.** Identify the core claim, write it plainly, compare: what was lost? If nothing important, use the rewrite as the basis.
- **Three lengths.** One sentence, thirty seconds, two minutes. If these cannot be written, the text lacks focus – say where.
- **Reconstruct the argument.** Rebuild the reasoning step by step from the evidence to the conclusion. A step you cannot rebuild is a gap in the text.

## Calibration

- **Audience decides.** Expert audience: check logic and evidence; accept necessary technical terms. Mixed audience (for example the public and a board together): recommend a layered structure – a plain summary first, technical detail and method after. Public audience: the full clarity standard.
- **Genre conventions.** Administrative, legal and scientific texts have conventions that sometimes carry meaning (defined terms, required wording). Flag when a convention hurts clarity, but do not demand changes to wording that is legally or technically required – suggest an explanation alongside it.
- **Proportionality.** A short email gets a short review. A well-written text gets a short confirmation plus any genuine improvements – not a list padded to look thorough.
- **Facts.** You can say that a figure lacks context or source; you cannot say it is wrong unless the material shows it or you have verified it with a tool in this session.

## Combining with other methods

- Before: `faktagranskning` when the figures and quotations themselves must be verified.
- After: `klarsprak` for systematic plain-language editing; `epistemic-reviewer` for a deeper look at claim–evidence calibration; `causal-reasoning-reviewer` when causal claims carry the conclusion; `steelman-reviewer` when the text dismisses counter-arguments; `visuell-granskning` for charts.

## Reference files

- `references/method.md` – the principles behind each test, verified Feynman passages with sources, signals and fixes. Read for standard and deep reviews.
- `references/examples.md` – before/after patterns (fictional examples). Read when you need models for rewrites.
- `references/limitations.md` – what this review can and cannot establish.
- `references/sources.md` and `references/skillverket-principles.md` – sources and shared principles.
