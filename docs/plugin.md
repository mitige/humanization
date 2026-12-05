# The always-on plugin

The skill waits to be loaded. The plugin does not: it writes the core rules into the system prompt of every agent in a DeepSeek Harness profile, so replies, commit messages, READMEs, and reports start from the same standard without anyone asking.

It is one Host row and one static prompt section. No tools, no model calls, no state.

## What it adds

A section named `writing:humanization`, about 445 words, roughly 600–700 tokens per request. The text is in [`plugin/prompt/always-on.md`](../plugin/prompt/always-on.md) and covers:

- start with the substance; do not announce the sections;
- order by the material, not by a fixed problem → tips → summary sequence;
- no old-way-versus-modern framing, no stakes beyond the evidence;
- write as the real speaker, with specifics a reader can check;
- stop when the content is finished instead of restating the thesis;
- invent nothing; when revising, keep every fact, quotation, link, and disclosure;
- make no authorship or detector claims.

It also points the agent at the `humanization` skill for full rewrites and audits. That line is configurable.

## Install

In DeepSeek Harness: **Plugins → Add plugin**, then choose the `plugin/` directory of this repository. Or, with the plugin manager tool available:

```
plugin_manager install_bundle /absolute/path/to/humanization/plugin
```

The install links the directory into the profile, so edits you make in the repository take effect after a restart. The plugin appears in the Plugins list as **Humanization writing standard**.

## Configuration

Edit the `humanization-always` row in the profile's `cordis.patch.yml`, or change the defaults in `plugin/cordis.patch.yml` before installing.

| Key | Default | What it does |
|---|---|---|
| `scope` | `all` | `all` covers replies and documents. `documents` exempts conversational replies. |
| `skillPointer` | `true` | Appends the line that sends the agent to the skill. |
| `order` | `8000` | Section position. Tool guidance ends at 5000; deliverable file references sit at 9000. |

An unknown key or a wrong type stops the plugin at activation with a message naming the key, rather than silently registering something else.

To change the rules themselves, edit `plugin/prompt/always-on.md` and restart. The file is read once, when the plugin starts.

## Check it

```sh
node plugin/verify/check.mjs
```

That runs offline against a stand-in prompt registry: it checks the section name, order, text, the pointer, config validation, and that the disposer removes the section. It prints the character and token estimate.

After installing, ask a fresh agent to quote the first line of its writing standard. A subagent that answers “Writing standard. Applies to prose you write or revise for a human reader” has the section; one that cannot find it does not, and the likely cause is a preset whose persona replaces the whole prompt.

## Limits

- A prompt section is an instruction, not enforcement. A preset that marks its persona `complete` replaces every other section, this one included.
- The rules are the study’s, in English. For other languages the skill says to treat them as hypotheses; the plugin says the same.
- The plugin contains no copy of the skill. It points at the installed one, so there is one file to edit and one place to fix a mistake.
- Turning it off removes the section from the next request; nothing is stored.
