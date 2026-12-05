# Humanization writing standard (DeepSeek Harness plugin)

Keeps the humanization defaults in force in every session of a DeepSeek Harness profile. It registers one Host prompt section, `writing:humanization`, in the global layer, so root agents, subagents, and presets that do not replace the whole prompt all receive it.

## What it does

The section is about 445 words and 600–700 prompt tokens. It turns the stable findings of SlopShape v2 into writing defaults — no announced roadmap, no old-way-versus-modern framing, no closing restatement, the real speaker’s voice, specifics a reader can check, nothing invented — and points at the `humanization` skill for full rewrites and audits.

Two v2 findings are deliberately absent: payoff-promising titles and problem placement. The author’s v3 reanalysis excluded both as artifacts of how page titles were extracted.

## Install

**Plugins → Add plugin** and choose this directory, or:

```
plugin_manager install_bundle /absolute/path/to/plugin
```

The profile links the directory; a restart picks up edits to the prompt file.

## Configure

Row id `humanization-always` in the profile’s `cordis.patch.yml`:

| Key | Default | Meaning |
|---|---|---|
| `scope` | `all` | `documents` exempts chat replies. |
| `skillPointer` | `true` | Append the line pointing at the skill. |
| `order` | `8000` | Section position; tool guidance ends at 5000, file references sit at 9000. |

Unknown keys and wrong types fail at activation with the key named.

## Verify

```sh
node verify/check.mjs
```

Offline checks against a stand-in registry: section name, order, text, pointer, config validation, disposal. After installing, a fresh agent that can quote “Writing standard. Applies to prose you write or revise…” has it.

## Limits

A preset whose persona is `complete` replaces the whole system prompt and drops this section. The study covers English B2B blog posts; elsewhere the rules are defaults, not findings. The plugin does not include or register the skill itself.
