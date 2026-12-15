import { expect, test } from 'claude-code/testing'

const TEXT = [
  'The rule covers archived clubs. One case is still open.',
  '',
  '> **Tilda (Tester)** · concern',
  '> Nothing says what happens to **pending invitations** when the club is deleted.',
  '',
  'Should pending invitations be withdrawn?',
].join('\n')

const MSG = (text: string) => ({
  plugin: 'hive-look', component: 'AssistantMessage', requestId: 'm1',
  props: { text, isFirstOfReply: true },
}) as const

test('a persona callout draws on every surface', async ($) => {
  for (const surface of ['terminal', 'desktop', 'vscode', 'mobile'] as const) {
    const ui = await $.ui.mount({ ...MSG(TEXT), surface })
    const head = await ui.find({ type: 'Text', text: /Tilda/ })
    expect(head).toBeDefined()
    await ui.unmount()
  }
})

test('a reply without a callout is left to the engine', async ($) => {
  const ui = await $.ui.mount({ ...MSG('Just a normal reply.'), surface: 'terminal' })
  expect(await ui.find({ type: 'Text', text: /Tilda/ })).toBeUndefined()
  await ui.unmount()
})
