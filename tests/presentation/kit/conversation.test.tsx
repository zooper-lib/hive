import { expect, test } from 'claude-code/testing'
import type { Engine } from 'claude-code/testing'
import type { RenderSurface } from 'claude-code'

import { REPLIES } from './recorded-replies'
import { serveFiles } from './support'

const REPLY = [
  '## Removal',
  '',
  'Two ways remain, see [the guide](https://example.com/guide).',
  '',
  '| Way | Cost |',
  '| --- | --- |',
  '| Request | high |',
  '',
  '```js',
  'queue(job)',
  '```',
  '',
  'Cora (Customer): Owners tidy their lists once a year.',
  '',
  '- **Diego (Developer):** Queue it.',
  '- Nothing else.',
].join('\n')

type Tree = { type: string; props?: Record<string, unknown>; children?: unknown[] }

/** Every text drawn, in order: Markdown sources and the words of Text elements. */
function textsOf(node: unknown): string[] {
  if (typeof node === 'string') return [node]
  if (Array.isArray(node)) return node.flatMap(textsOf)
  if (typeof node !== 'object' || node === null) return []
  const { type, props = {}, children = [] } = node as Tree
  if (type === 'Markdown') return [String(props['text'])]
  return textsOf(children.length > 0 ? children : props['children'])
}

async function reply($: Engine, text: string, { surface = 'terminal' as RenderSurface, columns = 110, isSummary = false } = {}) {
  const ui = await $.ui.mount({
    plugin: 'hive',
    component: 'AssistantMessage',
    requestId: 'message-1',
    surface,
    viewport: { columns, rows: 40 },
    props: { text, isFirstOfReply: true, ...(isSummary ? { isSummary: true } : {}) },
  } as never)
  const isNative = await ui.keepsBeneath()
  const texts = isNative ? [] : textsOf(await ui.drawn())
  const indents = isNative ? [] : (await ui.findAll({ type: 'Box' })).map(box => box.props['paddingLeft']).filter(indent => Number(indent) > 2)
  const bars = isNative ? [] : (await ui.findAll({ type: 'Box' })).map(box => box.props['backgroundColor']).filter(Boolean)
  await ui.unmount()
  return { isNative, texts, bars, indents, all: texts.join('\n') }
}

const NATIVE = { isNative: true, texts: [], bars: [], indents: [], all: '' }

test('a reply with contributions is drawn whole, every passage once and in order', async ($, on) => {
  serveFiles(on)
  const { isNative, texts, bars, all } = await reply($, REPLY)
  expect(isNative).toBe(false)
  expect(bars).toEqual(['#cb592f', '#3a849a'])
  expect(texts[0]).toBe(`${REPLY.split('Cora')[0]}`)
  const passages = ['## Removal', '[the guide](https://example.com/guide)', '| Request | high |', 'queue(job)', 'Cora', 'Customer', 'Owners tidy', 'Diego', 'Developer', 'Queue it.', '- Nothing else.']
  let from = 0
  for (const passage of passages) {
    expect(all.split(passage).length - 1).toBe(1)
    expect(all.indexOf(passage)).toBeGreaterThan(from - 1)
    from = all.indexOf(passage)
  }
  expect(all.includes('Cora (Customer):')).toBe(false)
})

test('every recorded reply is drawn whole or left to Claude Code', async ($, on) => {
  serveFiles(on)
  const words = (text: string) => text.match(/[\p{L}\p{N}]+/gu) ?? []
  let drawn = 0
  for (const recorded of REPLIES) {
    const { isNative, all } = await reply($, recorded)
    if (isNative) continue
    drawn += 1
    expect(words(all)).toEqual(words(recorded))
  }
  expect(drawn).toBeGreaterThan(30)
})

test('one empty line stands between any two parts, also between two contributions', async ($, on) => {
  serveFiles(on)
  const ui = await $.ui.mount({
    plugin: 'hive', component: 'AssistantMessage', requestId: 'message-1', surface: 'terminal', viewport: { columns: 110, rows: 40 },
    props: { text: 'Before.\n\nCora (Customer): One.\nTilda (Tester): Two.\n\n- Diego (Developer): Three.\n\nAfter.', isFirstOfReply: true },
  } as never)
  const tree = (await ui.drawn()) as Tree
  await ui.unmount()
  expect(tree.props?.['gap']).toBe(1)
  expect((tree.children ?? []).map(part => textsOf(part)[0]?.trim())).toEqual(['Before.', 'Cora', 'Tilda', 'Diego', 'After.'])
})

test('the terminal shows a target once, where it is written', async ($, on) => {
  serveFiles(on)
  const { texts } = await reply($, 'Cora (Customer): See [the guide][1].\n\n[1]: https://example.com')
  expect(texts).toEqual(['Cora', ' ', 'Customer', 'See [the guide][1].', '\n[1]: https://example.com'])
})

test('where links are resolved, each part gets the targets it names', async ($, on) => {
  serveFiles(on)
  for (const surface of ['desktop', 'vscode'] as const) {
    const { texts } = await reply($, 'Cora (Customer): See [the guide][1].\n\n[1]: https://example.com', { surface })
    expect(texts).toEqual(['Cora', ' ', 'Customer', 'See [the guide][1].\n\n[1]: https://example.com'])
  }
})

test('every established surface draws the same asides', async ($, on) => {
  serveFiles(on)
  const terminal = await reply($, REPLY)
  expect(terminal.bars.length).toBeGreaterThan(0)
  for (const surface of ['desktop', 'vscode'] as const) {
    expect(await reply($, REPLY, { surface })).toEqual(terminal)
    expect(await reply($, REPLY, { surface, isSummary: true })).toEqual(NATIVE)
    expect(await reply($, 'Nothing is open.', { surface })).toEqual(NATIVE)
  }
})

test('the number of an attributed item and the place of a contribution inside an item are drawn', async ($, on) => {
  serveFiles(on)
  const { texts, indents } = await reply($, '1. One\n1. Cora (Customer): Two\n1. Three\n\n   Tilda (Tester): Inside.\n\n   More.')
  // Tilda's contribution and what follows it, under the text of the third item.
  expect(indents).toEqual([3, 3])
  expect(texts).toEqual(['1. One\n', '2.', ' ', 'Cora', ' ', 'Customer', 'Two', '3. Three\n\n', 'Tilda', ' ', 'Tester', 'Inside.', '\nMore.'])
})

test('a reply without contributions, and a summary, are left to Claude Code', async ($, on) => {
  serveFiles(on)
  expect(await reply($, 'Nothing is open. Next: `design`, led by Anders (Architect).')).toEqual(NATIVE)
  expect(await reply($, REPLY, { isSummary: true })).toEqual(NATIVE)
})

test('the role is shown from 30 columns on, the name always', async ($, on) => {
  serveFiles(on)
  for (const columns of [20, 29]) {
    const narrow = await reply($, REPLY, { columns })
    expect(narrow.texts.includes('Cora')).toBe(true)
    expect(narrow.all.includes('Customer')).toBe(false)
  }
  for (const columns of [30, 48, 110]) expect((await reply($, REPLY, { columns })).all.includes('Customer')).toBe(true)
})

test('a surface where asides are not established is left to Claude Code', async ($, on) => {
  serveFiles(on)
  expect(await reply($, REPLY, { surface: 'mobile' })).toEqual(NATIVE)
})

test('unreadable definitions leave the reply to Claude Code', async ($, on) => {
  serveFiles(on, {}, ['docs/personas'])
  expect(await reply($, REPLY)).toEqual(NATIVE)
})
