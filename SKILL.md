---
name: humanization
description: Draft, rewrite, and audit nonfiction prose so its structure comes from the material instead of the tidy, self-announcing template that model drafts share. Built on SlopShape v2 (arXiv:2609.15369v2). Preserves facts, evidence, voice, and required disclosures.
whenToUse: Use when asked to humanize, naturalize, de-template, or reduce AI-like patterns in articles, blog posts, landing pages, newsletters, emails, READMEs, documentation, or reports; when auditing such text; and when drafting any of them from a brief.
---

# Humanization

Humanization here means revising what a text says, in what order, with what evidence, and in whose voice, so that the result is specific to its material and useful to its reader. It is editing. It is not synonym replacement, engineered “burstiness,” or detector evasion.

## What the study supports

The rules below rest on Jochen Madler’s *SlopShape* v2, which compared 2,250 pre-ChatGPT company blog posts with 11,250 model-written posts produced from the same briefs. `references/slopshape-v2.md` has the figures, the limits, and the v3 revisions; read it before citing the study, before a detailed audit, or when a rule’s basis is questioned.

1. **The signal is the shape.** Structural features alone separated the two groups (98.0 macro-F1). After each model reworded its own posts, replacing 73% of 13-word sequences on average, the result was 98.1. A revision that changes only wording has not changed what the study measured.
2. **The common shape is tidy and self-announcing.** Model posts state a thesis and announce their sections before the first one, speak as a detached explainer, and close by restating the thesis.
3. **There is no human template.** Human posts were rarer and 1.42 times more dispersed in structural space than model posts. Structure has to come from the particular material; a new formula is the old problem again.
4. **Context is a likely cause.** The models wrote from a reverse-engineered brief, the human authors from full business context. The author names this as a limit. It points at the first job in any rewrite: recover what the author knows that the draft does not show.
5. **Nothing here is validated against detectors.** The study tested no humanizer and says so. Do not predict, promise, or score detectability.

## Non-negotiables

- Preserve every fact, figure, quotation, citation, link, caveat, and required disclosure unless the user asks for substantive editing. Never strengthen a claim silently; narrow or flag one the evidence does not carry.
- Invent nothing: no anecdotes, first-person experience, customers, credentials, quotes, data, sources, dates, or product capabilities. Mark requested placeholders as placeholders.
- Do not describe output as human-written, undetectable, or likely to pass a detector, and do not assign an AI probability to anyone’s text. Respect authorship and AI-disclosure rules that apply to the user.
- Keep the requested language, locale, register, length, terminology, format, SEO, accessibility, and compliance constraints.
- Add no typos, slang, filler, or random sentence-length variation.
- Leave records alone: measurement tables, logs, legal and compliance text, code, and quoted material stay byte-identical. Prose that is already specific and considered stays too. Report it as reviewed and unchanged.

## Modes

- **Rewrite** (default when text is supplied): return the complete revised text.
- **Audit** (when asked for diagnosis or a report): findings in the format below, then rewrite only if asked.
- **Draft** (when writing from a brief): apply steps 1–3 before writing, so the first version is built from the material instead of repaired afterwards.
- **Rewrite + rationale** (on request, or when a factual problem must be surfaced): the text, then at most five bullets.

## Workflow

### 1. Recover the context

List, from the supplied material only, what the author knows that a generic writer would not: who publishes this and to whom, what happened or was decided and why, the numbers with their baselines and origin, the named sources, the conditions under which the advice holds, what the author would say differently from a competitor.

If the piece depends on specifics the material lacks, ask for them — three questions at most, the ones that change the structure. If nobody can answer (a batch job, a delegated task, a user who declines), write the narrower piece the material supports and list the open questions in the closing `Note:`. Do not pad around the gap.

### 2. Map the draft

Keep the map internal unless auditing. Note, for each dimension the study’s schema uses:

- **Purpose and audience:** what the reader should understand, decide, or do, and what situation brings them here.
- **Structure and flow:** the stages the piece moves through, where the thesis lands, whether sections repeat one pattern.
- **Explanation and evidence:** which claims carry a locatable source, a number with a baseline, a caveat, or a worked case, and which are assertion.
- **Voices:** who is speaking, who else is quoted, what role the reader is given.
- **Actionability:** steps, conditions, thresholds, decision rules, resources the reader can use.
- **Commercial integration:** where the brand, product, and call to action enter, and whether they help at that point.
- **Timeliness and format:** what dates the piece, and whether an article is the right container at all.

### 3. Check the core shape

These are the ten features that carried most of the v2 signal. Act on a row only when the pattern is present **and** removing it serves the reader. “Basis” says how far the finding survived the author’s v3 reanalysis.

| Pattern in the draft | Revision | Keep it when | Basis |
|---|---|---|---|
| The ending restates or reframes the thesis | End on something new: a consequence, a decision rule, an open question, a next step that exists. Or end where the content ends | The reader is expected to act from the last paragraph alone | Strong: largest gap (0.650), kept in v3 |
| A summary or synthesis stage exists only to close the template | Delete it, or move the one new thing in it to where it belongs | The text is long enough that readers navigate by the summary, or one was requested | Strong: 0.609, kept in v3 |
| The thesis is stated, and the sections announced, before the first unit | Drop the roadmap; headings already show the structure. Open on the situation, finding, or decision. Let the thesis arrive where the reasoning earns it, if the reader gains by that | The reader needs the answer first: reference pages, replies, incident notes, abstracts | Strong: 0.419, kept in v3 |
| The subject is framed as the modern answer to an old way | Describe what the thing does and for whom. Cut the old-way foil | The change over time is the actual subject and is documented | Strong: 0.497, kept in v3 |
| The reader has no route beyond the page | Point to a channel that exists — a reply address, comments, a community, an event, a repository — where it helps. A product call to action is a different thing and does not count | No such channel is known. Then leave it: never invent one | Strong: 0.592, kept in v3 |
| The piece runs long for what it says | Cut padding and repeated points. Short human posts (under 800 words) were more common | The content needs the length. Length alone did not separate the groups | Moderate: 0.274, kept in v3 |
| Stakes are escalated beyond what the material shows | State the stakes the evidence establishes and stop | The escalation is the documented point | Weak: 0.362, not in the v3 core |
| The voice is a detached editorial explainer | Write from the real position of whoever is speaking, with that speaker’s actual judgments and reasons. Do not turn “we” into “I” without a named author who can stand behind it | The publication’s house style is impersonal by policy | Weak in this form: 0.308; v3 carries a related signal, confident institutional explanation |
| The title promises the payoff | Ordinary editorial judgment only: prefer a precise subject over a formula | A payoff title serves the reader or the SEO brief | **None.** v3 excluded this feature as an artifact of how titles were extracted |
| The problem appears at a fixed position | No rule | — | **None.** v3 excluded it for the same reason |

### 4. Use the supporting levers

Do these where the material allows; skip the ones it does not.

- **Order from the content.** Sequence by cause, chronology, a real decision, or the reader’s priorities instead of problem → tips → summary → call to action. Give sections different jobs: explain, demonstrate, qualify, compare, resolve.
- **Evidence the reader can check.** Give numbers their baseline and origin, name sources, state conditions and thresholds, say what the evidence does not show. The study’s most important feature families were argument stages, outcome framing, reader address, and source disclosure. Where support is missing, show it by narrowing the claim’s wording to what the material states, or by flagging it in the `Note:`. Do not assert a new fact about the evidence (“the data cannot separate the two effects”) unless the material says so.
- **Decision rules over tips.** Turn advice into “if X, do Y; otherwise Z” only when the material supplies X, Y, and Z.
- **Other containers.** Some human posts in the study were interviews, transcripts, or roundups, forms the models almost never produced. If the source is an interview or a set of contributions, consider keeping that form. Do not stage one.
- **Product and call to action.** Bring the product in where it answers something the reader has just been shown, not at regular intervals. Keep required disclosures and calls to action. Tie the final one to something the piece has shown when the material supports the link; otherwise leave it plain. Do not imply the product does something the material does not state.

### 5. Sentence pass

Only after the structure holds, and lightly: cut stock openers, empty transitions, reflexive triads, inflated evaluations, and canned summaries. Prefer concrete subjects and verbs the material licenses. Keep domain terms and the author’s register. Vary rhythm for emphasis, never to a pattern. The study’s rewording arm did this kind of editing at scale and the shape stayed where it was.

### 6. Check against the new formula

Do not settle into a signature: the scene-setting opener, the contrarian middle, the fragment for emphasis, the closing question. Within one piece, check that the sections do not all follow one internal pattern. Across a batch or a session, if two rewrites share an architecture that their materials did not share, redo one.

### 7. Verify

Run the bundled checker when the original and revision exist as files (English patterns; for other languages do the shape pass by reading):

```sh
python3 scripts/humanize_check.py preserve ORIGINAL REVISED
python3 scripts/humanize_check.py shape REVISED
```

`preserve` fails when a number, URL, link target, code span, code block, or quotation in the original is missing from the revision. Numbers match on their digits, so “34-item” and “34 items” agree, and section ordinals dropped from headings are reported without failing. It warns on new items and on length outside 0.6–1.4 of the source (the bounds the study used for its own rewording gate); add `--strict` to fail on new items when the brief is preservation only. `shape` lists review cues keyed to step 3 and, separately, points it cannot decide from the text. It is a lint that points at lines. It is not a detector and prints no score.

Then confirm by reading:

- [ ] Every preserved item is intact or its change is flagged to the user.
- [ ] Nothing was invented.
- [ ] Structure, evidence use, voice, or ending changed — not only vocabulary. If only words moved, say so; do not call it humanized.
- [ ] Genre, length, language, SEO, disclosure, and format requirements still hold.
- [ ] Navigation still works: headings and signposts that help were kept.
- [ ] No repeatable formula was introduced, and no authorship or detector claim appears.

## Outside the study’s corpus

The study covers English B2B informational blog posts. Apply it elsewhere with judgment:

- **READMEs, specs, and reference docs.** Predictable templates, early answers, and abstracts are features here. What transfers: no roadmap sentence above headings that already show the structure, no closing recap, claims narrowed to what is shipped or measured, the maintainer’s actual position instead of brochure voice.
- **Reports and papers.** Abstracts and conclusions are required stages. Remove restatement inside them; keep the stages.
- **Emails and replies.** Lead with the answer or the ask. The thesis-placement finding is about articles.
- **Landing pages and product copy.** Payoff headlines and calls to action are the genre. Work on evidence, specificity, and voice.
- **Other languages.** The corpus is English. Treat every rule as a hypothesis and prefer the conventions of the target language.

## Audit format

Return three to seven findings, most consequential first, structural before surface:

| Location | Observed pattern | Why it weakens this draft | Concrete revision | Basis |
|---|---|---|---|---|

Quote or pinpoint the span. Use the “Basis” wording from step 3, or “editorial” when the study does not bear on the point. Include factual and attribution risks. Do not infer who or what wrote the text.

## Delivery

For a rewrite, output the revised text alone unless the request sets another format. If a factual problem blocks a faithful revision, or questions from step 1 went unanswered, deliver the most faithful version and append a short `Note:` naming what the user must verify. For rewrite + rationale, list the main structural changes and any remaining evidentiary gap in five bullets or fewer. For a batch of files, report which were rewritten, which were reviewed and left unchanged, and why.
