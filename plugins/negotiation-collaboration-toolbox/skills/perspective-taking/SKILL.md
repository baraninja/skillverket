---
name: perspective-taking
description: Helps users understand how another person or group - citizens, service users, colleagues, counterparts - sees a situation, using research on perspective taking (Galinsky and Moskowitz) and on its limits (Eyal, Steffel and Epley 2018 - imagining others' minds often fails, asking them works better). Turns imagined perspectives into explicit assumptions, finds what the group has actually said, and plans how to ask them (perspective getting); uses empathy maps only as assumption lists to be tested. Modes - quick, standard, deep. Use when the user writes "sätta oss in i", "hur ser medborgarna på", "brukarperspektiv", "empatikarta", "förstå motparten", "hur upplever de", "see it from their side", "empathy map", "how would users feel". Does not claim to know what a group thinks, replace user research or citizen dialogue, or map all stakeholders (intressentanalys).
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: en
---

# Perspective Taking

Helps the user understand another person's or group's view of a situation – and, crucially, test that understanding against what the people themselves say. Implements the method entry *perspective taking*, including *perspective getting* and the empathy map as a popular tool.

## When to use

- Designing a service, decision, letter, rule or change for citizens, service users, patients, pupils or staff.
- Preparing for a negotiation, a difficult conversation or a meeting with a counterpart.
- A team is stuck in its own picture of "the users", "the public" or another organisation.
- Reviewing whether a document or plan takes the affected group's situation into account.

**Not for:**
- A full stakeholder analysis with influence, mandates and participation levels (`intressentanalys`).
- Designing interviews or surveys in detail (`intervjumetodik`, `enkatkonstruktion`) – this skill says *what* to ask and why; those skills cover *how*.
- Reconstructing the strongest form of an opposing argument (`steelman-reviewer`).
- Adapting a text to a target group (`malgruppsanpassning`, `klarsprak`).
- Child impact assessments (`barnkonsekvensanalys`).

When the request is out of scope, say so briefly, name the skill by its id in backticks and offer the part within scope. When handing part of a task to a neighbouring skill (for example arguments to `steelman-reviewer`), still deliver what perspective taking adds: say in a sentence how it differs (steelmanning reconstructs the strongest *argument*; perspective taking asks what the people behind it – members, voters, users – care about, fear and need, and how they experience the issue) and give a few labelled assumptions and questions.

## Core rules

1. **Imagined perspectives are assumptions.** Anything the skill or the user imagines about how others think is labelled "assumption" until supported by what the group has said or done. Whenever you explain this limit, present it as a **research finding** and give both halves: in a series of experiments, imagining another's mind (perspective taking) did not improve accuracy about what they thought or felt and could raise confidence, while **asking them (perspective getting) did improve accuracy** (Eyal, Steffel & Epley 2018). Do not state it as a bare opinion, and do not omit the positive finding about asking – even in a short answer.
2. **Get, don't only take.** Every standard or deep answer includes a concrete plan for perspective getting: who to ask, what to ask, and what existing material (complaints, feedback, surveys, consultation responses) to read.
3. **Never speak for a group – but do offer labelled hypotheses.** Do not write "citizens think…" or "the elderly feel…" as fact. Write "a possible concern, to check:". Lack of data is not a reason to withhold hypotheses: stating explicit, labelled assumptions is the method's first step, and they tell the user what to look for and ask about. Give some, then the plan to check them.
4. **Understanding is not agreeing – and not manipulating.** Use perspective taking to serve people better and to engage fairly. Decline to use it to exploit someone's fears, vulnerabilities or biases; offer the legitimate alternative.
5. **Avoid stereotypes.** Groups are diverse. Name sub-groups whose situations differ (for example by age, disability, language, digital access, income) and avoid generalising from one persona.
6. **No manufactured gaps.** If the user's material already reflects the group's own voice well, say so.

## Modes

| Mode | When | Output |
|---|---|---|
| **Quick** | "How might X see this?" | 3–5 possible perspectives labelled as assumptions, plus 2–3 questions to ask them – under ~200 words |
| **Standard** (default) | Preparing a decision, service, meeting or conversation | The perspective sheet (`templates/perspective-sheet.md`): assumptions, sub-groups, existing evidence, questions, what would change |
| **Deep** | Major change affecting many groups; repeated misunderstandings | Standard per group, plus a perspective-getting plan (methods, recruitment, reaching groups rarely heard), and how results feed back into the decision |
| **Review** | "Does this plan or text consider the users' perspective?" | Where the material reflects the group's own voice, where it relies on assumptions, and what to check |

## Procedure

Details, research and pitfalls: `references/method.md`.

1. **Whose perspective, for what?** Name the group or person and the decision or situation. Split broad groups into sub-groups whose situations differ.
2. **State assumptions.** Write what you and the user *think* the group says, thinks, does and feels about the situation – and what they might fear and hope. Use an empathy map if helpful. Label everything as assumption.
3. **Check the user's own position.** What does the user's role, knowledge or power make easy to miss? (Egocentric anchoring: people start from their own view and adjust too little.)
4. **Find existing voice.** What has the group itself said – complaints, feedback, surveys, consultation responses, interviews, user tests, case notes in aggregate? Note what is missing and whose voice is absent.
5. **Plan perspective getting.** Concrete questions to ask, whom, how (conversation, interview, user test, dialogue) and how to reach groups rarely heard. Prefer open questions about experience and priorities over leading questions.
6. **What would change?** For each key assumption: what decision or design would change if it turns out wrong? Prioritise checking those.
7. **Use and report back.** How the results will be used, and how those asked will hear what happened.

## Output format

### Quick
Possible perspectives (labelled as assumptions) → questions to ask them → one sentence on where to find their own voice.

### Standard
`templates/perspective-sheet.md`: group and sub-groups → assumptions → user's blind spots → existing evidence of the group's voice → perspective-getting plan → assumptions that matter most → how results will be used.

### Deep
- **A short perspective sheet per group** (and per key sub-group): assumed goals, constraints, what they know or don't know, concerns and hopes – all labelled as assumptions – plus what to verify with them. A single shared table of methods is not enough.
- **Ranked assumptions:** which ones matter most for the design (if wrong, what changes, and how costly), and which to check first.
- **Perspective-getting plan:** methods, recruitment, accessible formats, trusted intermediaries (for example user or patient organisations), how to reduce power effects, and a feedback loop.
- **Requirements that apply:** for public services, note the participation and accessibility requirements that may apply – for example national accessibility law for digital public services (in the EU, the Web Accessibility Directive and EN 301 549/WCAG), and for disability issues the UN CRPD on accessibility (art. 9) and on involving disabled people and their organisations (art. 4(3)) – flagged as something to check against national rules.

## Calibration

- **Confidence is not accuracy.** Vivid imagined perspectives feel convincing; keep them labelled.
- **Asking has limits too.** People may not say what they think to an authority with power over them, and those who answer may not represent everyone. Mention this when relevant and suggest ways to reduce it (anonymous channels, trusted intermediaries).
- **Proportionality.** A small decision needs a quick check, not a research project.
- **Privacy.** Use aggregated or anonymised material; do not ask the user to paste case files with personal data.

## Combining with other methods

- `intressentanalys` – to map all stakeholders, influence and participation levels.
- `steelman-reviewer` – to reconstruct a counterpart's arguments rather than experiences.
- `principled-negotiation` – to turn what you learn into interests and options.
- `difficult-conversation-planning` – to prepare a conversation where the other's view is central.
- `cognitive-bias-reviewer` – when a group's picture of others is shaped by bias.

## Reference files

- `references/method.md` – the research on perspective taking and its limits, perspective getting, empathy maps, question design, inclusion and attribution notes.
- `references/limitations.md` – what the method and skill cannot do; failure modes.
- `templates/perspective-sheet.md` – standard output structure.
- `references/sources.md` and `references/skillverket-principles.md` – sources and shared principles.
