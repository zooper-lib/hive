import { expect, test } from 'claude-code/testing'
import type { Engine } from 'claude-code/testing'
import type { On, RenderSurface } from 'claude-code'

import { serveFiles } from './support'

const PROPS = {
  hasSurvey: false,
  isCollapsed: false,
  isWorking: false,
  maxRows: 10,
  bodyColumns: 100,
  scroll: { offset: 0, bodyRows: 10 },
  view: {},
} as const

const command = (name: string, source: 'builtin' | 'plugin', plugin?: string) =>
  ({ name, source, description: '', ...(plugin === undefined ? {} : { plugin }) })

// `design` is also a command of Claude Code's, and `plan` also a skill of another plugin.
const COMMANDS = [
  command('design', 'builtin'),
  ...['design', 'fix', 'plan', 'specify'].map(name => command(`hive:${name}`, 'plugin', 'hive')),
  command('other:plan', 'plugin', 'other'),
  command('other:deploy', 'plugin', 'other'),
]

/** Claude Code beneath the module: the Skill tool answers, a typed prompt enters. */
function claudeCode(on: On): void {
  on('tool.call', (_, e) => {
    const skill = String((e as { skill?: unknown }).skill)
    if (skill === 'hive:missing') return { isError: true as const, result: 'Unknown skill', text: 'Unknown skill' }
    return { result: { success: true, commandName: skill } }
  })
  on('prompt.submit', (_, e) => ({ text: e.text }))
  on('command.list', () => ({ value: COMMANDS }))
}

const invoke = ($: Engine, skill: string, agentId?: string) =>
  $.tool.call({ tool: 'Skill', skill, ...(agentId === undefined ? {} : { agentId }) })

const TYPED = { wait: false, origin: { kind: 'composer' } } as const

const type = ($: Engine, name: string) => $.prompt.submit({ ...TYPED, text: `/${name}`, command: { name, args: '' } })

/** What the band says, or null when the place is left to Claude Code. */
async function band($: Engine, surface: RenderSurface = 'terminal', props: object = {}) {
  const ui = await $.ui.mount({ plugin: 'hive', component: 'AbovePrompt', requestId: 'band', surface, props: { ...PROPS, ...props } })
  const isNative = await ui.keepsBeneath()
  const row = isNative ? undefined : await ui.find({ type: 'Text' })
  const bar = isNative ? undefined : await ui.find({ type: 'Text', text: /^▎$/ })
  await ui.unmount()
  return row === undefined ? null : { text: row.text, bar: bar?.props['color'] }
}

test('nothing is shown before an activity was invoked', async ($, on) => {
  serveFiles(on)
  claudeCode(on)
  expect(await band($)).toBe(null)
})

test('an activity the model invokes is shown with its lead', async ($, on) => {
  serveFiles(on)
  claudeCode(on)
  await invoke($, 'hive:specify')
  expect(await band($)).toEqual({ text: 'Hive · specify · ▎Priya', bar: '#b84ccf' })
})

test('an activity the user types is shown, and replaces an earlier one', async ($, on) => {
  serveFiles(on)
  claudeCode(on)
  await invoke($, 'hive:specify')
  await type($, 'hive:plan')
  expect(await band($)).toEqual({ text: 'Hive · plan · ▎Diego', bar: '#3a849a' })
})

test('every led activity shows the lead of its skill, every other none', async ($, on) => {
  serveFiles(on)
  claudeCode(on)
  const shown: Record<string, string | undefined> = {}
  for (const skill of ['explore', 'specify', 'bootstrap', 'design', 'plan', 'implement', 'fix', 'next', 'review', 'close', 'improve', 'migrate']) {
    await invoke($, `hive:${skill}`)
    shown[skill] = (await band($))?.text
  }
  expect(shown).toEqual({
    explore: 'Hive · explore · ▎Priya',
    specify: 'Hive · specify · ▎Priya',
    bootstrap: 'Hive · bootstrap · ▎Priya',
    design: 'Hive · design · ▎Anders',
    plan: 'Hive · plan · ▎Diego',
    implement: 'Hive · implement · ▎Diego',
    fix: 'Hive · fix · ▎Diego',
    next: 'Hive · next',
    review: 'Hive · review',
    close: 'Hive · close',
    improve: 'Hive · improve',
    migrate: 'Hive · migrate',
  })
})

test('what is not an invocation in the main session changes nothing', async ($, on) => {
  serveFiles(on)
  claudeCode(on)
  await invoke($, 'hive:specify')
  const before = await band($)
  expect(before?.text).toBe('Hive · specify · ▎Priya')

  await invoke($, 'hive:plan', 'agent-1')
  expect(await band($)).toEqual(before)
  await invoke($, 'hive:missing')
  expect(await band($)).toEqual(before)
  await invoke($, 'other:plan')
  await type($, 'other:plan')
  await $.prompt.submit({ ...TYPED, text: 'What does /hive:plan do?' })
  expect(await band($)).toEqual(before)
})

test('the model may call a skill by its short name, where only Hive has it', async ($, on) => {
  serveFiles(on)
  claudeCode(on)
  await invoke($, 'fix')
  const before = await band($)
  expect(before?.text).toBe('Hive · fix · ▎Diego')
  for (const skill of ['design', 'plan', 'deploy', 'unheard-of']) {
    await invoke($, skill)
    expect(await band($)).toEqual(before)
  }
})

test('a skill that was only read, and a prompt that did not enter, change nothing', async ($, on) => {
  serveFiles(on)
  on('tool.call', () => ({ result: { success: true, commandName: 'hive:plan', readOnly: true } }))
  on('prompt.submit', () => ({ drop: 'refused' }))
  await invoke($, 'hive:plan')
  await type($, 'hive:plan')
  expect(await band($)).toBe(null)
})

test('the band yields to a survey of Claude Code', async ($, on) => {
  serveFiles(on)
  claudeCode(on)
  await invoke($, 'hive:specify')
  const before = await band($)
  expect(await band($, 'terminal', { hasSurvey: true })).toBe(null)
  expect(before?.text).toBe('Hive · specify · ▎Priya')
  expect(await band($)).toEqual(before)
})

test('the band is drawn where it was established, and nowhere else', async ($, on) => {
  serveFiles(on)
  claudeCode(on)
  await invoke($, 'hive:specify')
  expect(await band($, 'mobile')).toBe(null)
  for (const surface of ['desktop', 'vscode'] as const) expect((await band($, surface))?.text).toBe('Hive · specify · ▎Priya')
})

test('each of the five personas has a colour of its own', async ($, on) => {
  // Cora and Tilda lead no activity; a changed skill lets the band show them too.
  const asLead = (name: string) => `---\nname: x\nmetadata:\n  hive-lead: ${name}\n---\n`
  const names = ['Priya', 'Cora', 'Anders', 'Diego', 'Tilda']
  serveFiles(on, Object.fromEntries(names.map(name => [`skills/as-${name.toLowerCase()}/SKILL.md`, asLead(name)])))
  claudeCode(on)
  const bars: Record<string, unknown> = {}
  for (const name of names) {
    await invoke($, `hive:as-${name.toLowerCase()}`)
    bars[name] = (await band($))?.bar
  }
  expect(bars).toEqual({ Priya: '#b84ccf', Cora: '#cb592f', Anders: '#516efd', Diego: '#3a849a', Tilda: '#cb517e' })
})

test('a lead without a colour gets a neutral bar', async ($, on) => {
  serveFiles(on, {
    'docs/personas/nora.md': '# Nora\n\n**Role:** Security Officer\n',
    'skills/review/SKILL.md': '---\nname: review\nmetadata:\n  hive-lead: Nora\n---\n\n# Review\n',
  })
  claudeCode(on)
  await invoke($, 'hive:review')
  expect(await band($)).toEqual({ text: 'Hive · review · ▎Nora', bar: 'inactive' })
})

test('unreadable files cost the lead, not the band', async ($, on) => {
  serveFiles(on, {}, ['docs/personas'])
  claudeCode(on)
  await invoke($, 'hive:specify')
  expect(await band($)).toEqual({ text: 'Hive · specify', bar: undefined })
})

test('an unreadable skill costs the lead, not the band', async ($, on) => {
  serveFiles(on, {}, ['skills'])
  claudeCode(on)
  await invoke($, 'hive:specify')
  expect(await band($)).toEqual({ text: 'Hive · specify', bar: undefined })
})
