# Using the skill

The skill is a checklist an agent follows, not a program that rewrites text. What it needs from you is the material: who publishes the piece, to whom, and what the author knows that the draft does not show. Everything else it can work out from the text.

## Pick a mode

**Rewrite** is the default. Supply the text and say what should change, or say nothing and it will look for the structural problems itself. The output is the complete revised text.

**Audit** answers a different question: what is wrong here, and where. It returns three to seven findings, most consequential first, structural before surface. Each row carries the location, the pattern, why it weakens this particular draft, a concrete revision, and the finding’s basis — a study number, or “editorial” when the study does not bear on the point.

| Location | Observed pattern | Why it weakens this draft | Concrete revision | Basis |
|---|---|---|---|---|
| L3 | Roadmap before the first section: “In this post, we’ll cover…” | The reader has to hold a promise of structure in mind before any of it is useful; the headings already show it | Delete the sentence and open on the decision the post is about | Strong: 0.419, kept in v3 |
| L38–40 | A “Conclusion” heading followed by a restatement of the thesis | The last paragraph asks the reader to reread what they just read | End on the limit of the result and the check a reader can run | Strong: 0.650, kept in v3 |

**Draft** applies the same rules before the first sentence, which is cheaper than repairing a formula afterwards. Give it the brief, the audience, and the specifics; it will ask about the ones that change the structure.

**Rewrite + rationale** adds at most five bullets after the text. Ask for it when you need to defend a change to someone else.

## The seven steps

1. **Recover the context.** List what the author knows that a generic writer would not: the situation, the numbers with their baselines, the named sources, the conditions, the position that is theirs rather than a competitor’s. Missing specifics become at most three questions. If nobody can answer, the piece gets narrower and the open questions go in a `Note:`.
2. **Map the draft** across the study’s dimensions — purpose, structure, evidence, voices, actionability, commercial integration, timeliness, format. This stays internal unless you asked for an audit.
3. **Check the ten core features.** Each pattern in the table has a revision, a reason to keep it, and a basis strength. Act on a row only when the pattern is present *and* removing it serves the reader.
4. **Use the supporting levers** where the material allows: order from the content, evidence a reader can check, decision rules over tips, the right container for interviews or roundups, product mentions that answer something the reader was just shown.
5. **Pass over sentences** last, and lightly. Cut stock openers, empty transitions, triads, inflated adjectives. Keep domain terms and the author’s register.
6. **Check for a new formula.** The scene-setting opener, the contrarian middle, the fragment for emphasis, the closing question — none of them should become the house style.
7. **Verify.** Run the checker, then read the result against the six checks at the end of the skill.

## Batches

For a directory of files, the skill reports which files were rewritten, which were reviewed and left unchanged, and why. Records, measurements, compliance text, and prose that is already specific stay byte-identical — a rewrite that changes a log entry to make it sound better has failed.

## Genres

The study covers English B2B informational blog posts. What transfers:

- **READMEs and reference docs.** Templates and early answers are features here. What does not transfer is the roadmap sentence above headings that already show the structure, the closing recap, and claims written wider than what ships.
- **Reports and papers.** Abstracts and conclusions are required stages. Remove restatement inside them; keep the stages.
- **Emails and replies.** Lead with the answer or the ask. The thesis-placement finding is about articles.
- **Landing pages.** Payoff headlines and calls to action are the genre. Work on evidence, specificity, and voice.
- **Other languages.** Treat every rule as a hypothesis and prefer the conventions of the target language.

## The checker

```sh
python3 scripts/humanize_check.py preserve ORIGINAL REVISED [--strict] [--json]
python3 scripts/humanize_check.py shape FILE [--fail-on-structural] [--json]
```

`preserve` extracts code blocks, inline code, URLs, link targets, quotations, and number tokens from both files and compares multisets. Exit 1 when something is missing; `--strict` also fails on new items, which is what you want when the brief is preservation only. A length ratio outside 0.6–1.4 warns — those are the bounds the study used for its own rewording gate, not a style rule. A revision that leaves 90% of its sentences verbatim also warns: that is a copy, not an edit.

`shape` reads headings, list markers, paragraphs, and sentence openers and reports: announced flow before the first unit, summary or conclusion stages, closing restatements, legacy-versus-modern framing, stakes escalation, a formulaic title, a repeated section template, and stock phrases. It prints line numbers and never a score.

What it cannot see: whether a claim is true, whether the evidence in the piece supports it, whether the voice belongs to the author, and whether the structure fits this reader. Those are the parts of the skill that need a person.

## Worked example

[`examples/before.md`](../examples/before.md) is an invented post about customer onboarding, written the way a single-pass draft comes out: payoff title, roadmap paragraph, three numbered fixes with a bulleted list each, conclusion.

[`examples/after.md`](../examples/after.md) is the subagent’s revision. The checker on the pair:

```
preserve: before.md -> after.md
  words 329 -> 321 (ratio 0.98); 4% of revised sentences unchanged
  result: ok
```

```
shape: after.md  (321 words, 3 H2 sections; first person 4, second person 3, attributions 2)
  structural cues (SKILL.md step 3): none
  to confirm by reading (cannot be decided from the text):
    - no reader route beyond the page was found (a product call to action does not count).
      Strong finding, but correct as is when no real channel exists.
```

The remaining note is the honest kind of residue: the invented post has no community, no reply address, and no newsletter, and the skill forbids inventing one. The demo link stays because it was already in the source.
