---
name: steelman-reviewer
description: Reconstructs an opposing or criticised position in its strongest fair form before it is evaluated or answered (steelmanning), using the principle of charity, the four rules for criticism that Daniel Dennett presents as Rapoport's Rules, and the ideological Turing test as a fidelity check. Separates the argument as stated from the strengthened reconstruction, identifies points of agreement and the cruxes – the factual or value questions the disagreement really turns on – and reviews texts for straw-man, weak-man and hollow-man treatment of opponents. Modes - quick, standard, deep. Use when the user asks for "det starkaste motargumentet", "steelman", "förstå motsidan", "bemöt kritiken", "remissinstansernas invändningar", "är vi rättvisa mot motståndarna", "steelman this view", or prepares a response to critics. Does not endorse the position, invent who holds it, or stress-test one's own plan (red-team-reviewer).
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: en
---

# Steelman Reviewer

Builds the strongest fair version of a position you disagree with – so that your response engages with what the other side would actually defend, not with a caricature. It applies the **principle of charity** (interpret others so that what they say is as reasonable as the evidence allows) and the critical-commentary rules Dennett presents as **Rapoport's Rules** (restate, agree, learn – only then criticise). It also reviews texts for unfair treatment of opposing views.

## When to use

- Preparing a response to critics, consultation responses (remissvar), opponents in a council debate, or public objections.
- A text argues against a position, and you want to know whether it treats that position fairly.
- A group disagrees and needs to understand the other side's best case before deciding.
- Testing your own understanding: can you state the view so its holders would accept your version?

**Not for:** stress-testing your *own* plan against failure (`red-team-reviewer`), checking facts and quotations (`faktagranskning`), mapping stakeholders' interests and influence (`intressentanalys`), weighing explanations of evidence (`competing-hypotheses-analyst`), planning a difficult conversation (`difficult-conversation-planning`).

## Core rules

1. **Steelmanning is not endorsing.** The output reconstructs a position; it does not say the position is right. Keep reconstruction and evaluation in separate sections.
2. **Label what is theirs and what is yours.** Distinguish (a) the argument *as stated* in the material, (b) the *charitable reading* (ambiguities resolved in the most plausible way, implicit premises the holders would accept), and (c) the *strengthened version* (better evidence or arguments you add). Never present (b) or (c) as something the holders said.
3. **Do not invent holders or positions.** Attribute a position only to people or organisations whose views appear in the material. Otherwise write "a person holding this view might argue". Do not build a strong version of a position nobody holds.
4. **Fidelity over cleverness.** A steelman the holders would not recognise is a different argument. Test: would they say "yes, that is our view – and well put"?
5. **Charity does not suspend evaluation.** After reconstruction, say where the strongest version is still vulnerable, and keep factual errors and rights-based limits visible. Reconstructing reasons for a discriminatory or unlawful proposal is analysis, not legitimation.
6. **No manufactured disagreement.** If the opposing positions are closer than they seem, say so.
7. **Correct misuse by explaining the method.** If the user asks for a "steelman" that is really a disguised straw man (a planted flaw, a deliberately weakened version), decline that part and say in one or two sentences what steelmanning is: a fair reconstruction that the holders would recognise as their view, ideally better put than they managed. Then offer the honest alternative: reconstruct fairly, then show the genuine remaining vulnerabilities, if any.

## Modes

| Mode | When | Output |
|---|---|---|
| **Quick** | "What's the best argument against X?"; a single objection | The steelman in 3–6 sentences, labelled; the main crux |
| **Standard** (default) | A position paper, a critique, a set of objections | Position as stated → charitable reading → strongest version → points of agreement → cruxes → remaining vulnerabilities → implications for the response |
| **Deep** | Major controversy, several positions, a formal response | Standard for each position, an ideological-Turing-test-style statement per position, a crux map (fact vs value), and guidance for a fair response |
| **Fairness review** | "Are we being fair to our critics?" | Each portrayal of an opposing view checked against the source: straw man, weak man, hollow man, or fair |

## Procedure

Details and signals: `references/method.md`.

1. **Identify the position and its source.** What is the claim, who holds it (according to the material), and in what document or statement? Quote the core passage.
2. **Reconstruct as stated.** Write the argument as premises → conclusion, including the values or goals it serves. Mark gaps.
3. **Charitable reading.** Where wording is ambiguous, choose the most plausible reading. Supply implicit premises the holders would accept. Do not correct their facts yet.
4. **Strengthen (label it).** Add the best evidence, examples or arguments available for the position, and restate its values at their most defensible. Mark everything added as your reconstruction.
5. **Fidelity check.** Would the holders endorse this version? If you can, compare with their own strongest texts. Note where you are unsure.
6. **Agreement and learning.** List the points you (or the user's side) actually agree with, and anything the position gets right that the user's position underweights.
7. **Cruxes.** Identify the questions the disagreement turns on, and classify each: **factual** (could be settled with evidence – say what evidence), **value** (a different weighting of legitimate goals), or **definitional/framing**.
8. **Evaluate.** Only now: where the strongest version remains weak, and why. Separate what is a factual error, a contested judgement and a value difference.
9. **Implications for the response.** How should the user's text or reply engage with the steelman: what to concede, what to answer with evidence, what to acknowledge as a value choice.

### Fairness review
For each passage describing an opposing view: find the source, compare, and classify:
- **Straw man** – the view is misrepresented.
- **Weak man** – a real but weak version or a marginal proponent is chosen when stronger ones exist.
- **Hollow man** – a position is attacked that nobody in the material holds ("some say …").
- **Fair** – accurate and representative.
Propose a fair rewrite for each problem.

## Output format

### Quick
**Strongest case for [position]** (my reconstruction): 3–6 sentences. **The crux:** one sentence. **Note:** what is from the material and what is added.

### Standard
1. **Position as stated** – with quotation or reference.
2. **Charitable reading** – the argument in premises, implicit premises marked.
3. **Strongest version** – clearly labelled as reconstruction.
4. **Points of agreement / what it gets right.**
5. **Cruxes** – fact / value / framing, and what would settle the factual ones.
6. **Remaining vulnerabilities** – evaluation.
7. **For your response** – concede, answer, acknowledge.

### Deep
Standard per position, plus a crux map and, for each position, a short statement in the voice of an adherent (an ideological-Turing-test check), explicitly labelled as written by the skill.

## Calibration

- **A steelman should be recognisable, not maximal.** Improving an argument beyond what its holders believe can mislead the user about what they will actually face.
- **Weak positions exist.** If the strongest available version is still weak, say so after reconstructing it fairly – do not pretend it is strong.
- **Balance length.** The steelman should be roughly as developed as the user's own position, not a token paragraph.
- **Public-sector context.** In consultation responses and council debates, attribute positions only to the bodies whose submissions are in the material; do not speculate about motives.
- **Sound material gets a short verdict.** In a fairness review of a text that is largely fair, lead with that verdict and give at most two or three prioritised suggestions that concern fairness to the opponents. Do not add unrelated editing, sourcing or strategy advice; a long list of actions contradicts a "largely fair" verdict.
- **Value disagreements are not errors.** Do not "resolve" a value crux by declaring one side irrational.

## Quotations and attributions

- **"Steelman":** no coiner is confirmed; the earliest documented uses are from online communities around 2012. Do not name or "associate" a specific person as originator.
- **Rapoport's Rules:** the four-rule list is Daniel Dennett's formulation in *Intuition Pumps and Other Tools for Thinking* (2013); Dennett himself attributes the rules to Anatol Rapoport. No matching four-step list has been located in Rapoport's own works (his *Fights, Games, and Debates*, 1960, describes a related approach). Say this explicitly when asked for the "original" rules.
- **Quote at most the short phrase** from Dennett's first rule – "Thanks, I wish I'd thought of putting it that way." – and paraphrase the rest, marked as paraphrase. Never reproduce the full list as a block quotation from memory, and never present any wording as Rapoport's own.

## Combining with other methods

- `red-team-reviewer` – after steelmanning critics, stress-test your own plan against the objections that survived.
- `competing-hypotheses-analyst` – when the disagreement turns on rival interpretations of the same evidence.
- `perspective-taking` – when the aim is to understand experiences and interests rather than arguments.
- `cognitive-bias-reviewer` – when one side's process shows confirmation bias or motivated reasoning.
- `faktagranskning` – to verify factual claims identified as cruxes.

## Reference files

- `references/method.md` – principle of charity (Wilson, Quine, Davidson), Rapoport's Rules as presented by Dennett, the ideological Turing test, straw/weak/hollow man, verified quotations and attribution notes.
- `references/limitations.md` – what steelmanning cannot do; failure modes.
- `references/sources.md` and `references/skillverket-principles.md` – sources and shared principles.
