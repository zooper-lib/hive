import { expect, test } from 'claude-code/testing'

// A reply in Hive's existing attribution forms: lead text, two asides, a list
// item aside, lead text again.
const TEXT = [
  'Two ways of running the deletion remain, and Diego and I judge them differently.',
  '',
  'Cora (Customer): Owners tidy their lists once or twice a year.',
  '',
  '- **Anders (Architect):** Delete in the request.',
  '- **Diego (Developer):** Queue it.',
  '',
  'A half-visible club is worse than a short delay. Which way should it run?',
].join('\n')
const PERSONAS: Record<string, string> = {
  'cora.md': '# Cora\n\n**Role:** Customer\n', 'anders.md': '# Anders\n\n**Role:** Architect\n',
  'diego.md': '# Diego\n\n**Role:** Developer\n',
}
const stubFs = (on: Parameters<Parameters<typeof test>[1] & Function>[1]) => {
  on('fs.exists', ($, e) => ({ value: e.path.endsWith('docs/personas') }))
  on('fs.list', () => ({ value: Object.keys(PERSONAS).map(name => ({ name, kind: 'file' as const })) }))
  on('fs.read', ($, e) => ({ value: PERSONAS[e.path.split('/').pop() ?? ''] ?? '' }))
}
const PHRASES = ['Two ways of running', 'tidy their lists', 'Delete in the request', 'Queue it', 'half-visible club']

for (const surface of ['terminal', 'desktop', 'vscode', 'mobile'] as const) {
  test(`every passage is drawn on ${surface}`, async ($, on) => {
    stubFs(on)
    const ui = await $.ui.mount({
      plugin: 'hive-look', component: 'AssistantMessage', requestId: 'm1', surface,
      props: { text: TEXT, isFirstOfReply: true },
    } as const)
    const drawn = JSON.stringify(await ui.drawn())
    const missing = PHRASES.filter(p => !drawn.includes(p))
    const asides = await ui.findAll({ type: 'Text', text: /^(Cora|Anders|Diego)$/ })
    expect({ surface, missing, asides: asides.length }).toEqual({ surface, missing: [], asides: 3 })
    await ui.unmount()
  })
}
