import { describe, expect, test } from 'claude-code/testing'

import { partsOf, withTargets } from '../claude-code/reply'
import type { Persona } from '../claude-code/personas'
import { FILES } from './plugin-files'
import { REPLIES } from './sample-replies'

const KNOWN = new Map<string, Persona>()
for (const [path, definition] of Object.entries(FILES)) {
  if (!path.startsWith('docs/personas/')) continue
  const name = definition.match(/^# (.+)$/m)?.[1] ?? ''
  KNOWN.set(name, { name, role: definition.match(/^\*\*Role:\*\* (.+)$/m)?.[1] ?? '', color: 'text', definition })
}

/** The parts in short, as drawn: text, an aside as `[Name] body`, with its number before it and the columns it stands in. */
const short = (...lines: string[]) =>
  partsOf(lines.join('\n'), KNOWN)?.map(part => {
    const inside = part.indent ? `${part.indent}| ` : ''
    return inside + (part.type === 'aside' ? `${part.number ? `${part.number} ` : ''}[${part.persona.name}] ${part.body}` : part.text)
  })

const joined = (reply: string) => (partsOf(reply, KNOWN) ?? []).map(part => part.source).join('')

// Every letter and digit, so that what Markdown uses as marks does not count.
const words = (text: string) => text.replace(/[^\p{L}\p{N}]+/gu, ' ').trim()

describe('whole replies', () => {
  test('the parts put back together are the reply', () => {
    const divided = REPLIES.filter(reply => partsOf(reply, KNOWN))
    for (const reply of divided) expect(joined(reply)).toBe(reply)
    // The last one holds no contribution.
    expect(divided).toEqual(REPLIES.slice(0, -1))
  })

  test('an aside holds all its words but the attribution', () => {
    for (const reply of REPLIES) {
      for (const part of partsOf(reply, KNOWN) ?? []) {
        if (part.type === 'aside') expect(words(part.source)).toBe(words(`${part.number ?? ''} ${part.persona.name} (${part.persona.role}): ${part.body}`))
      }
    }
  })

  test('every attribution that opens a paragraph or a list item is found, and nothing else', () => {
    // Read without the scanner: these replies hold no code, quotes or tables.
    const opening = /(?:^|\n\n *|\n(?=(?:[-*]|\d+\.) ))(?:(?:[-*]|\d+\.) )?(?:\*\*)?(?:Priya \(Product Owner\)|Cora \(Customer\)|Anders \(Architect\)|Diego \(Developer\)|Tilda \(Tester\))(?::|\*\*:)/g
    for (const reply of REPLIES) {
      const found = (partsOf(reply, KNOWN) ?? []).filter(part => part.type === 'aside').length
      expect(found).toBe(reply.match(opening)?.length ?? 0)
    }
  })
})

describe('attributed contributions', () => {
  test('a paragraph, plain or bold', () => {
    expect(short('Before.', '', 'Cora (Customer): Keep it', 'short.', '', 'After.')).toEqual(['Before.\n\n', '[Cora] Keep it\nshort.', '\nAfter.'])
    expect(short('**Cora (Customer):** Short.')).toEqual(['[Cora] Short.'])
    expect(short('**Cora (Customer)**: Short.')).toEqual(['[Cora] Short.'])
    expect(short('**Priya (Product Owner):**', 'On the next line.')).toEqual(['[Priya] On the next line.'])
  })

  test('a list item, with everything that belongs to it', () => {
    expect(short('- One', '- **Diego (Developer):** Queue it.', '', '  Second paragraph.', '  - nested', '- Three')).toEqual([
      '- One\n',
      '[Diego] Queue it.\n\nSecond paragraph.\n- nested',
      '- Three',
    ])
  })

  test('the items of a numbered list keep their numbers', () => {
    expect(short('1. One', '2. Tilda (Tester): Two', '3. Three')).toEqual(['1. One\n', '2. [Tilda] Two', '3. Three'])
  })

  test('a list numbered otherwise is given the numbers Claude Code shows', () => {
    expect(short('1. One', '1. Tilda (Tester): Two', '1. Three')).toEqual(['1. One\n', '2. [Tilda] Two', '3. Three'])
    expect(short('1. One', '', '1. Tilda (Tester): Two', '', '1. Three', '1. Four')).toEqual(['1. One\n\n', '2. [Tilda] Two', '\n3. Three\n4. Four'])
    expect(short('4) Tilda (Tester): One', '4) Two')).toEqual(['4) [Tilda] One', '5) Two'])
    // Another sign, or a paragraph between, begins another list.
    expect(short('1. Tilda (Tester): One', '1) Two')).toEqual(['1. [Tilda] One', '1) Two'])
    expect(short('1. Tilda (Tester): One', '', 'Text.', '', '1. Two')).toEqual(['1. [Tilda] One', '\nText.\n\n1. Two'])
    expect(short('1. Tilda (Tester): One', '- Two', '1. Three')).toEqual(['1. [Tilda] One', '- Two\n1. Three'])
  })

  test('what belongs to an item still does when its number grows or shrinks', () => {
    expect(short('9. Tilda (Tester): One', '9. Two', '', '   More.', '', '   ```', '     code', '   ```')).toEqual([
      '9. [Tilda] One',
      '10. Two\n\n    More.\n\n    ```\n      code\n    ```',
    ])
    expect(short('1. Tilda (Tester): One', '100. Two', '', '     More.')).toEqual(['1. [Tilda] One', '2. Two\n\n   More.'])
  })

  test('a contribution inside a list item, with the rest of the item in its place', () => {
    expect(short('- One', '', '  Cora (Customer): Keep it.', '', '  More.', '- Two')).toEqual(['- One\n\n', '2| [Cora] Keep it.', '2| \nMore.\n', '- Two'])
    expect(short('1. One', '', '   Cora (Customer): Keep it.', '1. Two')).toEqual(['1. One\n\n', '3| [Cora] Keep it.', '2. Two'])
    expect(short('- One', '  - Cora (Customer): Keep it.', '  - Two', '    - Three')).toEqual(['- One\n', '2| [Cora] Keep it.', '2| - Two\n  - Three'])
    expect(short('- One', '  - Two', '    - Cora (Customer): Keep it.')).toEqual(['- One\n  - Two\n', '4| [Cora] Keep it.'])
    expect(short('- One', '', '\tCora (Customer): Keep it.')?.[1]).toBe('2| [Cora] Keep it.')
    expect(short('- One', '\t- Cora (Customer): Keep it.')?.[1]).toBe('2| [Cora] Keep it.')
  })

  test('only the item that could not be kept whole is left as written', () => {
    const after = ['', 'Tilda (Tester): Test it.']
    const CASES = [
      // Claude Code shows these numbers as letters.
      ['- One', '  1. Cora (Customer): Keep it.', '  2. Two'],
      ['- One', '  1. Cora (Customer): Keep it.'],
      ['- One', '', '  Cora (Customer): Keep it.', '', '  1. Two'],
      // Its marker would be gone.
      ['- > Cora (Customer): Keep it.'],
      ['- - Cora (Customer): Keep it.'],
      // The rest would not stand behind the quote's bar.
      ['> - One', '>', '>   Cora (Customer): Keep it.'],
    ]
    for (const lines of CASES) expect(short(...lines, ...after)).toEqual([`${lines.join('\n')}\n\n`, '[Tilda] Test it.'])
  })

  test('links whose target stands elsewhere are kept as written', () => {
    expect(short('Cora (Customer): See [the guide][1].', '', '[1]: https://example.com')).toEqual(['[Cora] See [the guide][1].', '\n[1]: https://example.com'])
  })

  test('a quote', () => {
    expect(short('> **Tilda (Tester):** A case', '> is missing.', '', 'After.')).toEqual(['[Tilda] A case\nis missing.', '\nAfter.'])
    expect(short('> Before.', '>', '> Tilda (Tester): One.', '>', '> Not hers.')).toEqual(['> Before.\n>\n', '[Tilda] One.', '>\n> Not hers.'])
    expect(short('> - Tilda (Tester): One.', '> - Two.')).toEqual(['[Tilda] One.', '> - Two.'])
  })

  test('contributions on the lines after each other are not mixed up', () => {
    expect(short('Cora (Customer): Keep it.', 'Tilda (Tester): Test it.')).toEqual(['[Cora] Keep it.', '[Tilda] Test it.'])
  })

  test('a contribution ends where another block begins', () => {
    expect(short('Cora (Customer): Keep it.', '## Next', 'Text.')).toEqual(['[Cora] Keep it.', '## Next\nText.'])
    expect(short('Cora (Customer): Keep it.', '```', 'code', '```')).toEqual(['[Cora] Keep it.', '```\ncode\n```'])
    expect(short('Cora (Customer): Keep it.', '- one')).toEqual(['[Cora] Keep it.', '- one'])
  })
})

test('whatever blocks follow each other, nothing is lost, repeated or moved', () => {
  const BLOCKS = [
    'Text.',
    'Cora (Customer): Keep it',
    '## Head',
    '1. One',
    '1. **Tilda (Tester):** Two',
    '- Alpha\n\n  Diego (Developer): Queue it.\n\n  Beta.',
    '- Gamma\n  1. Cora (Customer): Nested',
    '> Quoted\n>\n> Anders (Architect): Split it.\n>\n> Rest',
    '```\nCora (Customer): code\n\n1. code\n```',
    '| a | b |\n| - | - |\n| Cora (Customer): | c |',
    '\t- Tabbed',
  ]
  // Numbers of items are compared by the tests above.
  const plain = (text: string) => words(text.replace(/^[\s>]*\d+[.)]/gm, ''))
  let divided = 0
  for (const a of BLOCKS) for (const b of BLOCKS) for (const c of BLOCKS) for (const gap of ['\n', '\n\n']) {
    const reply = [a, b, c].join(gap)
    const parts = partsOf(reply, KNOWN)
    if (!parts) continue
    divided += 1
    expect(parts.map(part => part.source).join('')).toBe(reply)
    const drawn = parts.map(part => (part.type === 'aside' ? `${part.persona.name} ${part.persona.role} ${part.body}` : part.text))
    expect(plain(drawn.join('\n'))).toBe(plain(reply.replace(/^([\s>]*)\d+[.)]/gm, '$1')))
  }
  expect(divided).toBeGreaterThan(1500)
})

describe('links whose target stands elsewhere, where they are resolved', () => {
  const linked = (...lines: string[]) => {
    const reply = lines.join('\n')
    return withTargets(reply, partsOf(reply, KNOWN) ?? []).map(part => (part.type === 'aside' ? part.body : part.text))
  }

  test('each part gets the targets it names, and no others', () => {
    expect(linked('Cora (Customer): See [the guide][1].', '', 'Also [notes].', '', '[1]: https://example.com/1', '[Notes]: https://example.com/2', '[3]: https://example.com/3')).toEqual([
      'See [the guide][1].\n\n[1]: https://example.com/1',
      '\nAlso [notes].\n\n[1]: https://example.com/1\n[Notes]: https://example.com/2\n[3]: https://example.com/3',
    ])
  })

  test('upper and lower case do not matter', () => {
    expect(linked('Cora (Customer): See [Guide].', '', 'Text.', '', '[guide]: https://example.com')[0]).toBe('See [Guide].\n\n[guide]: https://example.com')
    expect(linked('Cora (Customer): See [guide].', '', 'Text.', '', '[GUIDE]: https://example.com')[0]).toBe('See [guide].\n\n[GUIDE]: https://example.com')
  })

  test('a part of nothing but targets is left out', () => {
    expect(linked('Cora (Customer): See [the guide][1].', '', '[1]: https://example.com/1')).toEqual(['See [the guide][1].\n\n[1]: https://example.com/1'])
  })

  test('the first target of a label counts, also one in a quote or a list item, and none inside code', () => {
    expect(linked('Cora (Customer): See [a] and [b] and [c].', '', '```', '[a]: code', '```', '', '> [a]: first', '', '- Text.', '', '  [b]: item', '', '[a]: second')[0]).toBe('See [a] and [b] and [c].\n\n[a]: first\n[b]: item')
  })

  test('a reply without such targets stays as it is', () => {
    expect(linked('Cora (Customer): See [the guide](https://example.com) and [1].', '', 'Text.')).toEqual(['See [the guide](https://example.com) and [1].', '\nText.'])
  })
})

describe('what is left as written', () => {
  const CASES: Record<string, string[]> = {
    'middle of a sentence': ['This holds, as Tilda (Tester) found last week.'],
    'a sentence about a persona': ['Tilda (Tester) has found a related case.'],
    'a bold sentence about a persona': ['**Tilda (Tester)** tested the options:'],
    'another role': ['Cora (Tester): Keep it.'],
    'nobody of Hive': ['Nora (Customer): Keep it.'],
    'no contribution': ['Cora (Customer):', '', 'Keep it.'],
    'a later line of a paragraph': ['This is what I heard:', 'Cora (Customer): Keep it.'],
    'a fence': ['```', 'Cora (Customer): Keep it.', '', 'Cora (Customer): Keep it.', '```'],
    'a fence of tildes with backticks in it': ['~~~md', '```', 'Cora (Customer): Keep it.', '```', 'Cora (Customer): Keep it.', '~~~'],
    'a longer fence': ['````', '```', '', 'Cora (Customer): Keep it.', '````'],
    'a fence that is never closed': ['```', '', 'Cora (Customer): Keep it.'],
    'a fence in a list item': ['- Like this:', '', '  ```', '  Cora (Customer): Keep it.', '  ```'],
    'a fence in a quote': ['> ```', '> Cora (Customer): Keep it.', '> ```'],
    'indented code': ['Like this:', '', '    Cora (Customer): Keep it.'],
    'a heading': ['Cora (Customer): Keep it', '---', 'Text.'],
    'a main heading': ['Cora (Customer): Keep it', '===', 'Text.'],
    'a heading of two lines': ['Cora (Customer): Keep it', 'short.', '---', 'Text.'],
    'a table': ['Cora (Customer): a | b', '--- | ---', '1 | 2'],
    'a table cell': ['| Who | What |', '| --- | --- |', '| Cora (Customer): | Keep it |'],
  }
  for (const [name, lines] of Object.entries(CASES)) test(name, () => expect(short(...lines)).toBeUndefined())

  test('only the block concerned becomes an aside', () => {
    const lines = ['# Title', '', '| a | b |', '|---|---|', '| 1 | 2 |', '', '```js', 'x', '', 'y', '```', '', 'Cora (Customer): Keep it.', '', '1. One', '', '   More.', '2. Two']
    expect(short(...lines)).toEqual([`${lines.slice(0, 12).join('\n')}\n`, '[Cora] Keep it.', `\n${lines.slice(14).join('\n')}`])
    expect(joined(lines.join('\n'))).toBe(lines.join('\n'))
  })
})
