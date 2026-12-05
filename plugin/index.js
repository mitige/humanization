/**
 * Always-on writing standard for DeepSeek Harness.
 *
 * Registers one static system-prompt section in the global layer, so every
 * agent in the profile (root agents, subagents, every preset that does not
 * replace the whole prompt) applies the humanization defaults to prose it
 * writes. The rules live in prompt/always-on.md; the full procedure stays in
 * the user's `humanization` skill, which this section points to.
 */
import { readFileSync } from 'node:fs'

/** Stable Loader identity. */
export const name = 'humanization-always'

/** The prompt registry this plugin contributes to. */
export const inject = ['systemPrompt']

const SECTION = 'writing:humanization'

const SCOPES = {
  all: 'Writing standard. Applies to prose you write or revise for a human reader: replies, documents, READMEs, reports, posts, emails, and commit or pull-request descriptions.',
  documents: 'Writing standard. Applies to documents and copy you write or revise for a human reader: articles, posts, pages, READMEs, reports, and emails. Conversational replies are exempt.',
}

const EXEMPT = 'It does not apply to code, commands, logs, data, quoted text, or output whose shape the user or another instruction fixes; those instructions take precedence.'

const POINTER = 'For a full rewrite or audit of supplied text, load the `humanization` skill and follow it.'

/**
 * Validate the row config by hand; the bundle has no dependencies, so it
 * declares no schema object.
 * @param {unknown} raw - the row's `config` value from the patch.
 * @returns {{ scope: 'all' | 'documents', skillPointer: boolean, order: number }}
 */
function resolveConfig(raw) {
  const config = raw ?? {}
  if (typeof config !== 'object' || Array.isArray(config)) throw new TypeError('humanization-always: config must be a mapping')
  const known = new Set(['scope', 'skillPointer', 'order'])
  for (const key of Object.keys(config)) {
    if (!known.has(key)) throw new TypeError(`humanization-always: unknown config key "${key}" (expected scope, skillPointer, order)`)
  }
  const scope = config.scope ?? 'all'
  if (!Object.hasOwn(SCOPES, scope)) throw new TypeError(`humanization-always: scope must be "all" or "documents", got ${JSON.stringify(scope)}`)
  const skillPointer = config.skillPointer ?? true
  if (typeof skillPointer !== 'boolean') throw new TypeError('humanization-always: skillPointer must be true or false')
  const order = config.order ?? 8000
  if (typeof order !== 'number' || !Number.isFinite(order)) throw new TypeError('humanization-always: order must be a finite number')
  return { scope, skillPointer, order }
}

/**
 * Build the section text from the rules file and the row config.
 * @param {{ scope: 'all' | 'documents', skillPointer: boolean }} config - resolved config.
 * @returns {string} the complete section text.
 */
export function buildSection(config) {
  const rules = readFileSync(new URL('./prompt/always-on.md', import.meta.url), 'utf8').trim()
  if (rules === '') throw new Error('humanization-always: prompt/always-on.md is empty')
  const parts = [`${SCOPES[config.scope]} ${EXEMPT}`, rules]
  if (config.skillPointer) parts.push(POINTER)
  return parts.join('\n\n')
}

/**
 * Register the writing-standard section.
 * @param ctx - context carrying the prompt registry.
 * @param config - optional `scope`, `skillPointer`, and `order`.
 */
export function apply(ctx, config) {
  const resolved = resolveConfig(config)
  const text = buildSection(resolved)
  ctx.effect(() => ctx.systemPrompt.section({
    name: SECTION,
    order: resolved.order,
    text,
    interpolate: false,
  }), 'humanization.section()')
}
