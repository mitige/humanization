# Rule to finding

Each rule in `SKILL.md` comes from a table, a result, or a stated limit in SlopShape v2. This file is the audit trail: what the study measured, and how far the rule can be pushed. Numbers are v2 unless marked v3.

## Where the rules come from

| Rule in the skill | Finding | Strength |
|---|---|---|
| End on something new instead of restating the thesis | Conclusion Behavior, “restated thesis or reframe”, the largest human–AI gap in the core (0.650) | Strong, and still in the v3 core |
| Cut a summary stage that only closes the template | Functional Stage Inventory, “summary or synthesis” (0.609) | Strong, kept in v3 |
| Do not announce the sections | Thesis Before First Unit (0.419); human posts lacked the signpost | Strong, kept in v3 |
| Do not set the subject against an “old way” | Legacy-versus-Modern Contrast (0.497) | Strong, kept in v3 |
| Leave a reader route that exists, invent none | External Participation Pathway absent in model posts (0.592) | Strong, kept in v3 |
| Shorten when the content allows | Article Length Class, under 800 words, human-leaning (0.274); length alone did not separate the classes (length-only classifier 45.5) | Moderate, kept in v3 |
| State stakes the evidence establishes | Stakes Escalation (0.362) | Weak: dropped from the v3 core, not excluded |
| Write as the real speaker | Primary Voice Identity, “editorial explainer” (0.308); v3 carries a neighbouring signal, Dominant Credibility Basis “confident institutional explanation” (0.347) | Weak in v2 form; related signal in v3 |
| — (not used) | Payoff First-Promise Location “title” (0.624) and Problem Placement (0.222) | **No basis:** v3 excluded both as sensitive to page format |

The three remaining core features of the ten — v3’s Freshness Signaling, Functional Stage Inventory “mechanism explanation”, and Temporal Reference Types — are recorded in `references/slopshape-v2.md` and are not part of the rules.

## Why structure rather than wording

Structural features alone scored 98.0 macro-F1 on held-out companies; style alone scored 88.1. On 1,740 test posts the structural model made 19 errors and the style model 101, and only 4 posts were missed by both. Two models that read the same signal would fail on the same posts; these fail on different ones.

The rewording arm is the direct test. Each model rewrote its own posts span by span under a keep-every-claim constraint, replacing 73% of 13-word sequences on average. Structural detection went from 98.0 to 98.1. In a 20-post spot check 15.6% of feature answers changed, against 10.7% between two scorings of the same text, and the changes were “scattered across posts and features rather than directed toward the structural profile typical of human posts.”

An edit that only swaps words is therefore not the edit the study measured. That is the whole reason the skill puts structure first and sentences last.

## Why there is no human template

Human posts sat at mean rarity percentile 0.838 against 0.435 for model posts (Cohen’s d 1.83), and the human post was the rarest of its six-post group in 85.5% of prompts. As a class they were 1.42 times more dispersed than the average model, while the five models overlapped heavily with each other.

Rare is not good. Rarity is a corpus statistic, and the study is explicit that it measures distance from the crowd, not quality. What it rules out is a recipe: if a single configuration were what human writing looks like, the model posts would not all cluster in the common one and the human posts would not scatter.

## Why context is the first step

The study’s own limit: human authors wrote from full business context, while each model wrote from a brief reverse-engineered from the finished post. “Some human–AI structural differences may therefore reflect what the brief fails to carry rather than how models write.”

That is a reason to start a rewrite by recovering what the draft is missing, and a reason to be careful with the result. A piece written from a thin brief will look model-written for reasons that have nothing to do with syntax.

## What would falsify the skill’s advice

- A rewrite that changes structure and still reads as mass-produced would mean the features are not the cause, only a correlate.
- Evidence that readers prefer the tidy shape in a given genre would make the rules wrong there, not the study. The skill already exempts reference pages, abstracts, and replies for this reason.
- The study tested no humanizer and no paraphrase tool. Anyone claiming that following these rules defeats a structural classifier is making a claim the study does not support and this repository does not make.

## Version history of the evidence

v2 (17 September 2026): 214 features, 187 structural, 98.0 macro-F1, 10 core features at 93.5, 79.3% six-source attribution, human–human kappa 0.928.

v3 (28 September 2026): added a format-sensitivity filter that rescored samples with only the page format changed, and excluded 11 features that answered to the format. 203 features, 176 structural, 97.0 macro-F1, 96.1 after rewording, 9 core features at 90.1, 68.6% attribution, kappa 0.939.

The direction of every effect survives. Two core features do not: payoff-in-title and problem placement, both tied to how titles and headings were extracted. A skill built on v2 that kept them would be teaching an artifact, so this one names them as editorial judgment and says why.
