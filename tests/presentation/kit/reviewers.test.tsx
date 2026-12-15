import { expect, test } from 'claude-code/testing'
import type { Engine } from 'claude-code/testing'
import type { On, RenderSurface } from 'claude-code'

import { FILES } from './plugin-files'
import { serveFiles } from './support'

const definition = (name: string) => FILES[`docs/personas/${name}.md`] ?? ''

// As `review` briefs a reviewer: the definition, then the task.
const briefing = (...definitions: string[]) => `${definitions.join('\n\n')}\n\nReview the change \`door-check-in\`.\n`

function claudeCode(on: On): void {
  let started = 0
  on('agent.spawn', () => ({ model: 'haiku', agentId: `agent-${++started}` }))
}

const spawn = ($: Engine, prompt: string) =>
  $.agent.spawn({
    prompt,
    description: 'Review the change',
    subagentType: 'general-purpose',
    tool_use_id: 'toolu_1',
    background: true,
  } as Parameters<Engine['agent']['spawn']>[0])

/** Who the row names, and whether Claude Code's own row is in it. */
async function row($: Engine, id: string, surface: RenderSurface = 'terminal', status = 'running') {
  const props = { id, rowIds: [id], label: 'Review the change', status, hasRow: true, agentType: 'general-purpose' }
  const ui = await $.ui.mount({ plugin: 'hive', component: 'AgentRow', requestId: id, surface, props } as never)
  const isNativeKept = await ui.keepsBeneath()
  const bar = await ui.find({ type: 'Text', text: /^▎$/ })
  const name = await ui.find({ type: 'Text', text: /^[A-Z][a-z]+ $/ })
  await ui.unmount()
  if (name) expect(name.props['color']).toBe('text')
  return { name: name?.text.trim(), bar: bar?.props['color'], isNativeKept }
}

const NATIVE = { name: undefined, bar: undefined, isNativeKept: true }

test('a reviewer is named on its row, and the native row is kept', async ($, on) => {
  serveFiles(on)
  claudeCode(on)
  await spawn($, briefing(definition('tilda')))
  for (const surface of ['terminal', 'vscode'] as const) {
    expect(await row($, 'agent-1', surface)).toEqual({ name: 'Tilda', bar: '#cb517e', isNativeKept: true })
    expect(await row($, 'agent-2', surface)).toEqual(NATIVE)
  }
})

test('when Claude Code keeps the row of a finished reviewer, its own row stands beside the name', async ($, on) => {
  serveFiles(on)
  claudeCode(on)
  await spawn($, briefing(definition('tilda')))
  expect(await row($, 'agent-1', 'terminal', 'completed')).toEqual({ name: 'Tilda', bar: '#cb517e', isNativeKept: true })
})

test('two reviewers each have their own row', async ($, on) => {
  serveFiles(on)
  claudeCode(on)
  await Promise.all([spawn($, briefing(definition('diego'))), spawn($, briefing(definition('tilda')))])
  expect((await row($, 'agent-1')).name).toBe('Diego')
  expect((await row($, 'agent-2')).name).toBe('Tilda')
})

test('an unclear or ordinary prompt leaves the row to Claude Code', async ($, on) => {
  serveFiles(on)
  claudeCode(on)
  const prompts = {
    ordinary: 'Find every use of the clock.',
    prose: 'Review this as Tilda (Tester) would. # Tilda is the **Role:** Tester.',
    several: briefing(definition('diego'), definition('tilda')),
    begunToo: briefing(definition('tilda'), '# Diego\n\n**Role:** Developer'),
    otherRole: briefing(definition('tilda').replace('**Role:** Tester', '**Role:** Developer')),
    altered: briefing(definition('tilda').replace('## Principles', '## Rules')),
    shortened: briefing('# Tilda\n\n**Role:** Tester\n\nLooks for missing cases.'),
  }
  let n = 0
  for (const prompt of Object.values(prompts)) {
    await spawn($, prompt)
    expect(await row($, `agent-${++n}`)).toEqual(NATIVE)
  }
})

test("a heading with a persona's name alone is no second definition", async ($, on) => {
  serveFiles(on)
  claudeCode(on)
  await spawn($, `${briefing(definition('tilda'))}\n# Diego\n\nDiego wrote the change under review.\n`)
  expect((await row($, 'agent-1')).name).toBe('Tilda')
})

test('trailing white space does not matter', async ($, on) => {
  serveFiles(on)
  claudeCode(on)
  await spawn($, `${definition('cora').trim().split('\n').join('  \n')}\nReview.`)
  expect((await row($, 'agent-1')).name).toBe('Cora')
})

test('a subagent that was refused leaves nothing behind', async ($, on) => {
  serveFiles(on)
  on('agent.spawn', () => ({ deny: 'too many agents' }))
  await spawn($, briefing(definition('tilda')))
  expect(await row($, 'agent-1')).toEqual(NATIVE)
})

test('a surface where the row is not established is left to Claude Code', async ($, on) => {
  serveFiles(on)
  claudeCode(on)
  await spawn($, briefing(definition('tilda')))
  for (const surface of ['desktop', 'mobile'] as const) expect(await row($, 'agent-1', surface)).toEqual(NATIVE)
})

test('unreadable definitions leave the row to Claude Code', async ($, on) => {
  serveFiles(on, {}, ['docs/personas'])
  claudeCode(on)
  await spawn($, briefing(definition('tilda')))
  expect(await row($, 'agent-1')).toEqual(NATIVE)
})
