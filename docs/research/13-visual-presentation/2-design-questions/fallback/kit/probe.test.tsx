import { expect, test } from 'claude-code/testing'
// What the kit's own drawing of a reply holds, with no hook drawing it.
test('the engine node', async ($) => {
  const ui = await $.ui.mount({ plugin: 'hive-look', component: 'AssistantMessage', requestId: 'p', surface: 'terminal',
    props: { text: 'Plain reply text.', isFirstOfReply: true } } as const)
  expect(JSON.stringify(await ui.drawn())).toBe('show')
})
