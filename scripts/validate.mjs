#!/usr/bin/env node
import assert from 'node:assert/strict'
import { mkdirSync, readdirSync, readFileSync, writeFileSync } from 'node:fs'
import { join, resolve } from 'node:path'

const ROOT = resolve('.')
const FORBIDDEN_RE = new RegExp('\\b' + ['P', 'L', 'E'].join('') + '\\b')
const PRIVATE_RE = /\/Users\/[a-zA-Z0-9._-]+|:1153[01]\b|mbp_live/

function checkClean(label, text) {
  assert.equal(FORBIDDEN_RE.test(text), false, `Disallowed token in ${label}`)
  assert.equal(PRIVATE_RE.test(text), false, `Local/private path or ops string in ${label}`)
}

const seedDir = join(ROOT, 'experiments/exp-001-collective-alphabet-slm/seeds')
const seeds = readdirSync(seedDir)
  .filter(f => f.endsWith('.json'))
  .sort()
  .map(f => {
    const raw = readFileSync(join(seedDir, f), 'utf8')
    checkClean(f, raw)
    const d = JSON.parse(raw)
    assert.ok(d.id && d.author && d.text, `Missing fields in ${f}`)
    assert.ok(d.text.length >= 20 && d.text.length <= 280, `Seed length out of bounds in ${f}`)
    if (d.url) assert.match(d.url, /^https:\/\//, `Non-HTTPS url in ${f}`)
    return d
  })

const manifests = ['exp-002-shared-lora-cartridges', 'exp-003-kardashev-pareto-runs'].map(dir => {
  const p = join(ROOT, 'experiments', dir, 'manifest.json')
  const raw = readFileSync(p, 'utf8')
  checkClean(dir, raw)
  const d = JSON.parse(raw)
  assert.ok(d.experiment && d.title && Array.isArray(d.entries) && d.entries.length >= 1)
  for (const e of d.entries) {
    assert.ok(e.slug && e.creator && e.provenance)
    for (const l of e.links || []) assert.match(l.url, /^https:\/\//)
  }
  return d
})

const classDir = join(ROOT, 'classes')
const classes = readdirSync(classDir)
  .filter(f => f.endsWith('.json'))
  .sort()
  .map(f => {
    const raw = readFileSync(join(classDir, f), 'utf8')
    checkClean(f, raw)
    const d = JSON.parse(raw)
    assert.ok(d.slug && d.title && d.author && Array.isArray(d.steps) && d.steps.length >= 2)
    assert.ok(d.check && Array.isArray(d.check.options) && Number.isInteger(d.check.answerIndex))
    return d
  })

mkdirSync(join(ROOT, 'dist'), { recursive: true })
writeFileSync(
  join(ROOT, 'dist/atlas-showcase.json'),
  JSON.stringify(
    {
      repo: 'https://github.com/kvnloo/neural-commons',
      inspiredBy: {
        creator: '@poetengineer__',
        title: 'The Culture · Collective Model Cultivation',
        codexUrl: 'https://culture.poet.engineer/codex',
        postUrl: 'https://x.com/poetengineer__/status/2132520681569161534',
      },
      collectiveSeedsCount: seeds.length,
      experiments: manifests.map(m => ({ id: m.experiment, title: m.title, atlasHash: m.atlasHash, entries: m.entries.length })),
      classes: classes.map(c => ({ slug: c.slug, title: c.title, author: c.author, durationMin: c.durationMin })),
    },
    null,
    2,
  ) + '\n',
)

console.log(
  `Neural Commons validation PASS: ${seeds.length} collective seeds, ${manifests.length} group manifests, ${classes.length} micro-classes`,
)
