# Humanization

An editing skill for nonfiction prose, plus the checker that keeps the edits honest.

The rules come from SlopShape v2 (Madler, 2026), a study that separated 2,250 pre-ChatGPT company blog posts from 11,250 model-written ones by how they present information rather than by their words: what comes first, what counts as evidence, who is speaking, how the piece ends. Structural features alone reached 98.0 macro-F1 on companies the classifier never saw. When each model rewrote its own posts, replacing 73% of 13-word sequences on average, the same classifier scored 98.1.

That result sets the job. Revising vocabulary does not change the shape of a text, so this skill works on structure first: what the piece says, in what order, with what support, and to whom.

## Install

The skill is a single `SKILL.md` with a `references/` folder and one Python script. Any agent that loads the [Agent Skills](https://github.com/anthropics/skills) layout can use it.

```sh
git clone https://github.com/mitige/humanization.git
mkdir -p ~/.dsh/skills ~/.claude/skills
cp -r humanization ~/.dsh/skills/humanization      # DeepSeek Harness
cp -r humanization ~/.claude/skills/humanization   # Claude Code
```

The script needs Python 3.8 or newer and nothing else.

If you use DeepSeek Harness and want the rules in every session without asking for the skill, install the plugin in `plugin/`: **Plugins → Add plugin** and point it at that directory. It adds roughly 600–700 prompt tokens per request and no model calls. See [docs/plugin.md](docs/plugin.md).

## Use

Ask for the edit in plain language. The skill picks one of four modes from the request:

| Mode | When | Output |
|---|---|---|
| Rewrite | Text is supplied and the user wants it revised | The complete revised text |
| Audit | The user asks what is wrong, or wants a report | Three to seven findings, structural first, with locations |
| Draft | Writing from a brief | The piece, built from the material instead of repaired afterwards |
| Rewrite + rationale | The user asks for both, or a factual problem must be surfaced | The text, then at most five bullets |

The procedure is in [SKILL.md](SKILL.md). It runs in seven steps: recover the context the draft is missing, map the draft, check the ten features that carried most of the study's signal, use the supporting levers, pass over sentences, check for a new formula, verify.

## Check

Two commands, both offline:

```sh
python3 scripts/humanize_check.py preserve before.md after.md   # facts, links, code, quotations, length
python3 scripts/humanize_check.py shape after.md                 # template cues, with line numbers
```

`preserve` fails when a revision drops a number, URL, link target, code span, fenced block, or quotation. Numbers match on their digits, so `34-item` and `34 items` agree; section ordinals lost from headings are reported without failing. `shape` lists the patterns from step 3 of the skill, and separates the ones it can see from the ones a reader has to decide.

Neither command detects authorship, and neither prints a score. The study tested no humanizer and this repository does not claim otherwise.

These docs were written with the skill and pass `shape --fail-on-structural`.

[examples/before.md](examples/before.md) is an invented post written in the tidy shape; [examples/after.md](examples/after.md) is a revision a subagent produced with the skill. On the pair, `preserve` reports `ok` with 4% of sentences unchanged, and `shape` reports no structural cues.

The checker has tests, and CI runs them together with the two checks above:

```sh
python3 -m unittest discover -s tests
```

## What the evidence covers

The study compared company blog posts: English, B2B, informational, 600–2,500 words, collected from the Wayback Machine and dated 2008–2022. Five frontier models wrote the mirrors from reverse-engineered briefs. The detection claim is about single-pass generation from those models, as generated and after self-rewording.

The author revised the analysis as v3, which excluded eleven features as sensitive to page format. Two of them sit in the v2 core, so this skill does not use payoff-promising titles or problem placement as findings. [references/slopshape-v2.md](references/slopshape-v2.md) carries the numbers, the ten core features with their v2 and v3 status, and what changed between versions. [docs/evidence.md](docs/evidence.md) traces each rule to the finding behind it.

## Limits

- The corpus is English, B2B, and software-heavy. [SKILL.md](SKILL.md) says what transfers to READMEs, reports, emails, and landing pages, and marks the rest as a hypothesis.
- The models wrote from thinner briefs than the human authors had. Some of the measured difference may be missing context rather than writing style; the author names this as a limit, and the skill's first step answers it.
- Nothing here has been tested against a detector, and the study says why that claim would not follow from its results.
- The paper's release package licenses its code under PolyForm Noncommercial and reserves rights in the instrument, prompts, and artifacts. This repository summarizes the published tables and prose and does not reproduce the scoring instrument.

## Files

```
SKILL.md                    the procedure agents load
references/slopshape-v2.md  study notes, core features, v2 to v3 changes
scripts/humanize_check.py   preserve and shape checks
tests/                      checker tests
docs/usage.md               modes, the audit table, batches, other genres
docs/evidence.md            rule to finding map
docs/plugin.md              DeepSeek Harness always-on plugin
plugin/                     the plugin package
examples/                   before and after, and their check output
```

## License

MIT, in [LICENSE](LICENSE). The SlopShape paper and its release package keep their own terms; nothing from them is redistributed here.

If a rewrite makes a piece worse, open an issue with the before and after. That is the most useful report this repository can get.
