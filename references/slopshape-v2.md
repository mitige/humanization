# Madler 2026 — SlopShape v2 study notes

- **Source:** Jochen Madler (Sitefire), “SlopShape: Identifying AI-Generated Commercial Web Content,” arXiv:2609.15369v2, revised 17 September 2026. Preprint, 20 pages.
- **Abstract page:** https://arxiv.org/abs/2609.15369v2
- **Full text:** https://arxiv.org/html/2609.15369v2 · PDF: https://arxiv.org/pdf/2609.15369v2
- **DOI:** https://doi.org/10.48550/arXiv.2609.15369
- **Release package:** https://github.com/pulse-energy-eu/slopshape
- **Read for these notes:** 5 December 2026, full text of v2 including Appendices A–J. The arXiv v2 PDF used here has sha256 `07f22bae…f1c203`.
- **Basis:** the skill is built on v2 because the user asked for it. v3 (28 September 2026) revised the analysis; the last section of this file lists what changed and which v2 findings it weakens. Every number below is v2 unless marked v3.

## Question and design

Can AI-generated commercial text be identified from structure — which points it makes, in what order, with what evidence, in what voice — rather than from wording? The study replicates StoryScope (Russell et al., 2026, fiction) on company blog posts.

- **Human corpus:** 2,250 English B2B informational blog posts, 600–2,500 words, from 268 company domains, taken from Wayback Machine snapshots dated 2008–2022 (75.5% from 2020–2022). Verticals: software/SaaS 26.5%, e-commerce 24.3%, services 17.4%, fintech 15.7%, devtools 11.7%, health 3.8%, edtech 0.6%.
- **AI corpus:** a content brief was reverse-engineered from each human post and given to gpt-5.4, claude-sonnet-4.6, gemini-3-flash, deepseek-v3.2, and kimi-k2.5, giving 11,250 single-pass “mirror” posts.
- **Instrument:** an 11-dimension schema found bottom-up from human posts — purpose, audience, structure and flow, explanation, evidence, voices, actionability, commercial integration, timeliness, page format, writing style. An LLM scores each post on 214 features: 187 structural and 27 writing-style. Style is kept in its own dimension so structural results can exclude it.
- **Protocol:** splits are disjoint by company domain (198/32/38 domains). Classifiers are XGBoost on encoded feature answers; results are on the held-out test split.

## Results (v2)

| Feature set | Features | Test macro-F1 |
|---|---|---|
| Structural | 187 | 98.0 |
| Style only | 27 | 88.1 |
| All | 214 | 98.1 |
| Ten core features | 10 | 93.5 |
| Core + model-specific | 33 | 95.9 |

- **Structure and style are different signals.** On 1,740 test posts the structural model made 19 errors and the style model 101; only 4 posts were missed by both.
- **Rewording did not move the structural result.** Each model rewrote its own test posts span by span, following the LAMP editing taxonomy of Chakrabarty et al. (2025), under a keep-every-claim constraint. On average 73% of a post’s 13-word sequences were replaced. Structural detection went from 98.0 to 98.1; style-only fell from 88.1 to 87.1. In a 20-post spot check 15.6% of feature answers changed after rewording, against 10.7% between two scorings of identical text, and the changes were “scattered across posts and features rather than directed toward the structural profile typical of human posts.”
- **Word-level detectors are near-perfect on unedited text** (ModernBERT and a stylometric baseline at 100.0, TF-IDF at 99.3). A length-only classifier scored 45.5: word count alone does not separate the classes.
- **Attribution:** 79.3% of posts assigned to the right one of six sources (chance 16.7%).
- **Validation:** scoring repeatability Krippendorff alpha 0.891; human-human kappa 0.928, mean human-model kappa 0.946 on 20 features × 12 posts. Both annotators were company-affiliated.

## The ten core features (v2 Table 6)

“Core” means top-quartile SHAP importance, stable across 50 refits, above a shuffled-label baseline, and a wide human-AI gap consistent across all five models. The right-hand column records whether the feature is still in the v3 core.

| Feature | Value | Leans | Gap | In v3 core |
|---|---|---|---|---|
| Conclusion Behavior | restated thesis or reframe | AI | 0.650 | yes |
| Payoff First-Promise Location | title | AI | 0.624 | **no — excluded as format-sensitive** |
| Functional Stage Inventory | summary or synthesis | AI | 0.609 | yes |
| External Participation Pathway | absent | AI | 0.592 | yes |
| Legacy-versus-Modern Contrast | no | human | 0.497 | yes |
| Thesis Before First Unit | no | human | 0.419 | yes |
| Stakes Escalation | absent | human | 0.362 | no — not in the v3 core |
| Primary Voice Identity | editorial explainer | AI | 0.308 | no — replaced by a related credibility feature |
| Article Length Class | short, under 800 words | human | 0.274 | yes |
| Problem Placement | ordinal position | human | 0.222 | **no — excluded as format-sensitive** |

The paper’s own illustration of the “tidy, self-announcing blog post”: a title that promises the payoff (“How to Cut Onboarding Time in Half”), a thesis and announced flow before the first section (“In this post, we’ll cover why onboarding stalls, three fixes that work, and how to measure the difference”), an editorial-explainer voice, and a close that restates the thesis (“In short, structured onboarding saves time”). Human-leaning posts lack those signposts: no announced section flow, no escalation of stakes, no closing restatement.

The paper publishes feature names and core values, not the scoring questions. Read the names plainly; the exact wording is in the release, which is all rights reserved (see Reuse).

## Supporting detail

- **Most important feature families (Figure 3):** argument-structure stages, purpose and outcome framing, how the reader is addressed, how sources are disclosed.
- **Rarity:** per-post mean distance to its 25 nearest neighbours in structural feature space, as a percentile. Human mean 0.838, AI mean 0.435 (Cohen’s d 1.83). The human post was the rarest of its six-post group in 85.5% of prompts. Among posts above the 99th percentile, 149 were human and 4 AI. Per-model means: deepseek 0.547, claude 0.483, gemini 0.461, kimi 0.356, gpt 0.329.
- **Dispersion:** human posts are 1.42 times more dispersed as a class than the average AI model; the five models overlap heavily with each other. There is no single human configuration to copy.
- **Format:** some human posts are interviews, transcripts, or roundups, “formats the AI mirrors almost never produce.” Restricted to the 86.5% of human posts that are regular self-contained pages, the structural result was 97.5.
- **Length:** mean words — human 1,186; gpt 1,541; deepseek 1,447; gemini 1,283; claude 1,279; kimi 1,064. On a length-matched subsample detection was unchanged (98.1) and length was nearly uncorrelated with rarity (0.09).
- **Model-specific features (Table F3).** The table lists features whose importance concentrates on one source. It gives names only; **it does not say which value each source prefers**, so none of these can be turned into a direction-of-edit rule from the paper alone.
  - human: Execution Support Resources, Decision Rule Presence, False Default Challenged, Stakes Escalation, External Voice Construction (17 features in total)
  - gpt: Artifact Production Requirement, Limits or Caveats Presence, Numeric Density, Baseline Disclosure for Comparative Numbers, Quantitative Claim Sourcing (6)
  - claude: Numbered Procedure Presence (1)
  - gemini: Self-Reference Frequency, Evidence Limitation Disclosure (2)
  - deepseek: Operational Threshold Use, Change Requested of Reader (2)
  - kimi: Proprietary Authority Claim, Commercial CTA Intensity (2)
- **Rewording gates (Appendix J),** fixed before generation: rewritten length within 0.6–1.4 of the source (observed mean 0.922), no refusals, no trivial copies, and a claim-preservation judge on all 1,450 pairs — 90.3% preserved every claim on the first pass, 98.2% after regeneration. `scripts/humanize_check.py preserve` borrows the length bounds and the idea of a preservation gate; it is a mechanical check, not the study’s LLM judge.

## Limits stated by the author

- The detection claim covers single-pass output from five models, as generated and after self-rewording. It does not cover humanized, heavily post-processed, or human-AI collaborative text.
- No humanizer or paraphrase tool was tested. The study therefore says nothing about whether any rewriting method, including this skill, changes a structural classifier’s verdict.
- **Brief lossiness.** Human authors wrote from full business context; each model wrote from a reverse-engineered brief. Some structural differences may reflect what the brief failed to carry rather than how models write.
- Authorship and period are confounded: human posts predate ChatGPT, mirrors were generated in August 2026. A check found structure does not predict a human post’s publication period (macro-F1 49.3, at chance).
- The corpus is English, B2B, informational, software-heavy and US-heavy. Feature discovery optimized separation on this corpus, so magnitudes are not claimed to generalize.
- The pipeline is LLM-run end to end; validity rests on the repeatability and human-gold checks.
- The author operates a commercial GEO product and both annotators were affiliated with it.

## What v3 changed

v3 (28 September 2026) added a format-sensitivity filter. Human posts reached the scorer as extracted web pages and AI posts as generated markdown, so v3 rescored samples with only the format changed and excluded features whose answers moved. It removed 11 structural features, “all tied to titles, headings, or lists: where the payoff and the problem first appear, brand in the title, author identity treatment, heading depth, density, and workflow, bulleted and numbered lists, numbered steps, and numbered main sections.”

| | v2 | v3 |
|---|---|---|
| Instrument | 214 features, 187 structural | 203 features, 176 structural |
| Structural macro-F1 | 98.0 | 97.0 |
| After rewording | 98.1 | 96.1 |
| Core | 10 features, 93.5 | 9 features (10 values), 90.1 |
| Six-source accuracy | 79.3% | 68.6% |
| Kappa, human-human / human-model | 0.928 / 0.946 | 0.939 / 0.951 |

Consequences for a v2-based skill:

- **Payoff-in-title and problem placement are measurement artifacts by the author’s later account.** Do not present either as a study finding. A formulaic title can still be weak writing, but that is an editorial judgment.
- Stakes escalation and editorial-explainer voice left the core without being excluded. Treat them as weaker cues. The voice signal persists in v3 under a neighbouring feature (Dominant Credibility Basis: “confident institutional explanation,” AI-leaning, gap 0.347).
- v3 adds three core values not in v2: Freshness Signaling (“modern or next-generation framing,” AI-leaning, 0.360), Functional Stage Inventory “mechanism explanation” (AI-leaning, 0.285), and Temporal Reference Types “historical date or period” (human-leaning, 0.283). They are recorded here for cross-checking and are not part of this skill’s rules.
- In v3 rewording costs the structural classifier about one point (97.0 → 96.1; 18 of 1,450 reworded posts misread as human, against 9 before). “Unchanged” in v2 becomes “nearly unchanged.” The conclusion that rewording alone does not change the shape stands in both.
- The release repository now documents v3. Its files will not reproduce v2’s numbers.

## Reuse

The repository licenses its code under PolyForm Noncommercial 1.0.0 and reserves all rights in the instrument, prompts, artifacts, and documentation, which are public “for verification and audit.” This skill therefore uses an original checklist built from the paper’s published tables and prose and does not reproduce the instrument’s questions or answer menus. Ask the author before reusing those files.

## Bibliography

```bibtex
@misc{madler2026slopshape,
  author        = {Madler, Jochen},
  title         = {SlopShape: Identifying AI-Generated Commercial Web Content},
  year          = {2026},
  eprint        = {2609.15369},
  archivePrefix = {arXiv},
  primaryClass  = {cs.CL},
  url           = {https://arxiv.org/abs/2609.15369v2},
  doi           = {10.48550/arXiv.2609.15369},
  note          = {Preprint, version 2, revised 17 September 2026}
}

@misc{russell2026storyscope,
  author        = {Russell, J. and Rajendhran, P. and Pham, C. and Iyyer, M. and Wieting, J.},
  title         = {StoryScope: Investigating idiosyncrasies in AI fiction},
  year          = {2026},
  eprint        = {2604.03136},
  archivePrefix = {arXiv}
}

@inproceedings{chakrabarty2025salvaged,
  author    = {Chakrabarty, T. and Laban, P. and Wu, C.-S.},
  title     = {Can AI writing be salvaged? Mitigating Idiosyncrasies and Improving Human-AI Alignment in the Writing Process through Edits},
  booktitle = {Proceedings of the 2025 CHI Conference on Human Factors in Computing Systems},
  year      = {2025},
  eprint    = {2409.14509},
  archivePrefix = {arXiv}
}
```
