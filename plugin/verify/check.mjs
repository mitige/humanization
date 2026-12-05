// Offline checks for the bundle: config validation, section text, and the
// effect registered against a stand-in prompt registry. Run with the Node
// that runs dsh:  node verify/check.mjs
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { apply, buildSection, inject, name } from '../index.js'

function fakeContext() {
  const sections = new Map()
  const ctx = {
    disposers: [],
    sections,
    systemPrompt: {
      section(section) {
        assert.ok(!sections.has(section.name), 'duplicate section name')
        sections.set(section.name, section)
        return () => sections.delete(section.name)
      },
    },
    effect(create) {
      const dispose = create()
      assert.equal(typeof dispose, 'function', 'effect callback must return a disposer')
      ctx.disposers.push(dispose)
      return dispose
    },
  }
  return ctx
}

assert.equal(name, 'humanization-always')
assert.deepEqual(inject, ['systemPrompt'])

// Defaults: undefined config and the shipped patch config give the same section.
const base = fakeContext()
apply(base, undefined)
const section = base.sections.get('writing:humanization')
assert.ok(section, 'section registered')
assert.equal(section.order, 8000)
assert.equal(section.interpolate, false)
assert.ok(!section.text.includes('{{'), 'no interpolation groups')
assert.ok(section.text.startsWith('Writing standard. Applies to prose you write or revise'))
assert.ok(section.text.includes('replies, documents, READMEs'))
assert.ok(section.text.endsWith('load the `humanization` skill and follow it.'))
for (const dispose of base.disposers) dispose()
assert.equal(base.sections.size, 0, 'disposer removes the section')

const shipped = fakeContext()
apply(shipped, { scope: 'all', skillPointer: true, order: 8000 })
assert.equal(shipped.sections.get('writing:humanization').text, section.text)

// Options.
const documents = buildSection({ scope: 'documents', skillPointer: false })
assert.ok(documents.includes('Conversational replies are exempt.'))
assert.ok(!documents.includes('load the `humanization` skill'))
const ordered = fakeContext()
apply(ordered, { order: 9500 })
assert.equal(ordered.sections.get('writing:humanization').order, 9500)

// Invalid config fails loudly instead of registering something else.
for (const bad of [{ scope: 'chat' }, { skillPointer: 'yes' }, { order: Number.NaN }, { order: '8000' }, { colour: 'red' }, [], 'all']) {
  assert.throws(() => apply(fakeContext(), bad), TypeError, `should reject ${JSON.stringify(bad)}`)
}

// The standing rules must carry the integrity constraints, not only style advice.
for (const phrase of ['Never invent', 'keep every fact', 'human-written or undetectable', 'not a template']) {
  assert.ok(section.text.includes(phrase), `rules mention: ${phrase}`)
}

const manifest = JSON.parse(readFileSync(new URL('../package.json', import.meta.url), 'utf8'))
const locale = JSON.parse(readFileSync(new URL('../locale/en.json', import.meta.url), 'utf8'))
assert.equal(manifest.dsh.bundle.patch, './cordis.patch.yml')
assert.ok(locale.meta.title && locale.meta.description)

const words = section.text.split(/\s+/).length
console.log(`ok: section ${section.text.length} chars, ${words} words, ~${Math.round(section.text.length / 4)} tokens at 4 chars/token`)
