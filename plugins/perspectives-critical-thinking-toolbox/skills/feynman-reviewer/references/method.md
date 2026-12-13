# The Feynman review – principles, tests and verified sources

## Contents

1. What the review is (and is not)
2. Five principles from Feynman's own writing
3. The three failure modes
4. Tests per level: signals and fixes
5. Quotations: verified, and commonly misattributed
6. Background research

## 1. What the review is (and is not)

A structured review of clarity and intellectual honesty, using principles that Richard P. Feynman (1918–1988) set out in lectures, essays and his work on the Challenger accident. It is a practical heuristic: the principles are well documented, but the review procedure itself has not been tested in controlled studies. It is not a reconstruction of how Feynman himself reviewed texts, and it does not imitate his voice.

## 2. Five principles from Feynman's own writing

| Principle | Source | Review test |
|---|---|---|
| **Knowing the name of something is not knowing something.** | *"What Do You Care What Other People Think?"* (1988), chapter "The Making of a Scientist" | Does the text explain what happens, or only name it (frameworks, categories, buzzwords)? |
| **You must not fool yourself.** Scientific integrity means "a kind of utter honesty – a kind of leaning over backwards", reporting everything you think might make your result invalid. | "Cargo Cult Science", Caltech commencement address 1974, *Engineering and Science* 37(7) | Does the text report its limitations, alternative explanations and contrary evidence? |
| **Reality must take precedence over public relations.** | Rogers Commission report (1986), vol. 2, Appendix F | Does the text present the situation as it is, or as the organisation would like it to look? |
| **If it disagrees with experiment, it is wrong** – however elegant the idea or eminent its author. | *The Character of Physical Law* (1965), ch. 7 "Seeking New Laws" | Does the conclusion follow from the evidence, rather than from authority or appeal? |
| **If it cannot be explained at an introductory level, it may not be understood.** | David L. Goodstein's account of Feynman preparing a freshman lecture, *Physics Today* 42(2), 1989 | Can the core be explained to a capable newcomer? Where does the explanation break down? |

A sixth idea, "What I cannot create, I do not understand" (on Feynman's blackboard at his death, 1988, Caltech Archives), underlies the *reconstruct the argument* tool: rebuild the reasoning yourself; steps you cannot rebuild are gaps.

Feynman's demonstration at the Rogers Commission hearing on 11 February 1986 – putting a piece of O-ring material in ice water to show that it lost resilience at 0 °C – is a model for *showing* rather than asserting: a concrete demonstration can carry a point better than pages of abstract description.

## 3. The three failure modes

1. **Fake understanding** – vocabulary in place of explanation. Signals: undefined terms, labels doing the work of arguments, sentences that could appear in any report.
2. **Fake precision** – numbers that impress rather than inform. Signals: decimals beyond the data, indices without explained construction, percentages without base, scores from unclear judgements.
3. **Fake complexity** – simple things made to sound complicated. Signals: nominal style ("genomförandet av implementeringen"), stacked abstractions, long introductions before the point.

There is a fourth risk the reviewer itself must avoid: **fake simplicity** – a rewrite that is easier to read but says something different from the original (see core rule 1 in SKILL.md).

## 4. Tests per level: signals and fixes

### Level 1 – Clarity

| Test | Signal | Fix |
|---|---|---|
| Name vs understanding | "A holistic approach", "value creation in the ecosystem", "the three pillars" | Ask what concretely happens; rewrite with actors, actions and outcomes |
| Jargon | Unexplained acronyms and terms | Everyday words, or define once on first use; keep necessary technical terms |
| Concreteness | Abstract claims without cases | Add an example, a number or a case |
| Agency | "It has been decided", "measures should be taken" | Name the actor |
| Sentence load | Several ideas in one sentence | Split; one idea per sentence |
| Hedge pile-up | Three or more qualifiers in one claim | State the uncertainty once and specifically |

### Level 2 – Substance

| Test | Questions |
|---|---|
| Claim–support | What evidence supports this claim? Is it in the text? |
| Logical leaps | Correlation → effect? One case → general rule? Premises → conclusion? |
| Numbers | Compared with what? Period? Base? Absolute and relative? |
| Leaning over backwards | Are limitations, alternative explanations and contrary data reported? |
| Evidence vs position | Are facts, interpretations, values and recommendations kept apart? |

### Level 3 – Pedagogical structure

- Basics before what depends on them; the main point first.
- Concrete example before general principle.
- One message per section; cut or move detail that does not serve the reader.
- The introductory-level test: write the core in one paragraph for a capable newcomer; note where it breaks down.

### Level 4 – Visualisations

- The chart's point is visible without the text; the title states the finding.
- Honest scales (bar charts start at zero; line charts may zoom but must show the axis clearly).
- Uncertainty shown when it matters; sources stated.
- One message per chart.

## 5. Quotations: verified, and commonly misattributed

Use a quotation only if it helps the reader, and cite it.

**Verified:**

- "The first principle is that you must not fool yourself – and you are the easiest person to fool." – "Cargo Cult Science" (1974).
- "For a successful technology, reality must take precedence over public relations, for nature cannot be fooled." – Rogers Commission report, vol. 2, Appendix F (1986).
- "I learned very early the difference between knowing the name of something and knowing something." – *"What Do You Care What Other People Think?"* (1988), "The Making of a Scientist". (Not in *Surely You're Joking, Mr. Feynman!*.)
- "It does not make any difference how beautiful your guess is. It does not make any difference how smart you are, who made the guess, or what his name is – if it disagrees with experiment it is wrong." – *The Character of Physical Law* (1965), ch. 7. Spoken versions differ slightly.
- "I couldn't reduce it to the freshman level. That means we really don't understand it." – reported by David L. Goodstein, "Richard P. Feynman, Teacher", *Physics Today* 42(2), 1989. This is Goodstein's recollection, not Feynman's own writing.
- "What I cannot create, I do not understand." – Feynman's blackboard, 1988 (Caltech Archives).

**Do not use as Feynman quotations:**

- "If you can't explain it simply, you don't understand it well enough." – no source for Feynman (or Einstein). Use the Goodstein account instead.
- "I would rather have questions that can't be answered than answers that can't be questioned." – misattributed; traced to a 1995 Usenet signature (Quote Investigator, 2024).
- Dialogues in which Feynman dismisses "electromagnetic mass" as "just words" – no source found; *The Feynman Lectures on Physics* vol. II ch. 28 is an ordinary chapter on electromagnetic mass.
- "The Feynman Technique" (choose a concept, explain it to a child, find the gaps, simplify) – a modern study technique popularised from 2011 by Scott H. Young, inspired by Feynman but not documented as his method. James Gleick's *Genius* (1992) describes Feynman's notebook "of things I don't know about" as part of his own learning. See `feynman-tutor` for learning use.

## 6. Background research

- **Illusion of explanatory depth.** People believe they understand how things work in more detail than they do; trying to explain step by step reveals the gap (Rozenblit & Keil, 2002). This is the empirical basis for the introductory-level test and the *reconstruct the argument* tool.
- **Plain language.** Plain-language guidance (for Swedish texts: Myndigheternas skrivregler and Institutet för språk och folkminnen's klarspråk guidance) supports the level-1 tests. Use `klarsprak` for systematic plain-language editing of Swedish public texts.
- **Communicating uncertainty and charts.** Guidance from statistical bodies supports the level-2 and level-4 tests on numbers, uncertainty and honest charts.
