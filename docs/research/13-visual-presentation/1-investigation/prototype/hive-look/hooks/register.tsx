import { atom, read, update } from 'claude-code'
import type { HiveActivity } from '../types'
import type { Register } from 'claude-code'

// Prototype only: how far Claude Code's mod API lets Hive mark persona
// contributions without changing what the model writes or reads.

type Persona = { role: string; color: string }
const PERSONAS: Record<string, Persona> = {
  Priya: { role: 'Product Owner', color: 'magenta' },
  Cora: { role: 'Customer', color: 'yellow' },
  Anders: { role: 'Architect', color: 'blue' },
  Diego: { role: 'Developer', color: 'green' },
  Tilda: { role: 'Tester', color: 'cyan' },
}

type Kind = { mark: string; color?: string; isProminent: boolean }
const KINDS: Record<string, Kind> = {
  perspective: { mark: '◇', isProminent: false },
  concern: { mark: '▲', color: 'warning', isProminent: true },
  objection: { mark: '▲', color: 'warning', isProminent: true },
  recommendation: { mark: '◆', isProminent: false },
  decision: { mark: '✓', color: 'success', isProminent: true },
  question: { mark: '?', color: 'permission', isProminent: true },
}

const LEADS: Record<string, string> = {
  explore: 'Priya', specify: 'Priya', bootstrap: 'Priya', design: 'Anders',
  plan: 'Diego', implement: 'Diego', fix: 'Diego',
}

const activity = atom({ plugin: 'hive-look', key: 'activity' } as const, null as HiveActivity | null)

// `> **Tilda (Tester)** · concern` as the first line of a blockquote.
const HEADER = /^>\s*\*\*([A-Z][a-z]+)\s*\(([^)]+)\)\*\*\s*(?:[·—–-]\s*([a-z ]+?))?\s*$/

type Segment =
  | { type: 'text'; text: string }
  | { type: 'callout'; name: string; role: string; kind?: string; body: string }

function split(text: string): Segment[] | null {
  const lines = text.split('\n')
  const out: Segment[] = []
  let plain: string[] = []
  let found = false
  let i = 0
  const flush = () => {
    if (plain.join('').trim()) out.push({ type: 'text', text: plain.join('\n') })
    plain = []
  }
  while (i < lines.length) {
    const line = lines[i] ?? ''
    const m = line.match(HEADER)
    const name = m?.[1]
    if (m && name && m[2] && PERSONAS[name]) {
      const body: string[] = []
      i += 1
      while (i < lines.length && (lines[i] ?? '').startsWith('>')) {
        body.push((lines[i] ?? '').replace(/^>\s?/, ''))
        i += 1
      }
      flush()
      out.push({ type: 'callout', name, role: m[2], kind: m[3]?.trim(), body: body.join('\n') })
      found = true
      continue
    }
    plain.push(line)
    i += 1
  }
  flush()
  return found ? out : null
}

export const register: Register = on => {
  on('skill.prompt', async ($, e, next) => {
    if (e.pluginName === 'hive') {
      const skill = e.skill.replace(/^hive:/, '')
      await update($, activity, () => ({ skill, lead: LEADS[skill] ?? '' }))
    }
    return next(e)
  })

  on('ui.render', { component: 'AssistantMessage' }, async ($, e, next) => {
    const segments = split(e.props.text)
    if (!segments) return next(e)
    const { Box, Text, Markdown } = $.ui.resolve(e)
    // Keep the engine's own drawing (bullet, indent) for the leading text.
    const first = segments[0]
    const head = first?.type === 'text'
      ? await next({ ...e, props: { ...e.props, text: first.text } })
      : null
    const rest = head ? segments.slice(1) : segments

    return (
      <Box flexDirection="column">
        {head}
        {rest.map((s, n) => {
          if (s.type === 'text') return <Box key={`t${n}`} paddingLeft={2} marginTop={1}><Markdown text={s.text} /></Box>
          const p = PERSONAS[s.name] ?? { role: s.role, color: 'text' }
          const k = (s.kind && KINDS[s.kind]) || undefined
          return (
            <Box
              key={`c${n}`}
              flexDirection="column"
              marginLeft={2}
              marginTop={1}
              borderStyle={k?.isProminent ? 'round' : 'quote'}
              borderColor={k?.color ?? p.color}
              paddingX={1}
            >
              <Text>
                <Text color={p.color} bold>{s.name}</Text>
                <Text dimColor> {s.role}</Text>
                {s.kind ? <Text color={k?.color ?? p.color}>  {k?.mark ?? '·'} {s.kind}</Text> : null}
              </Text>
              <Markdown text={s.body} />
            </Box>
          )
        })}
      </Box>
    )
  })

  on('ui.render', { component: 'AbovePrompt' }, async ($, e, next) => {
    const a = await read($, activity)
    if (!a) return next(e)
    const { Text } = $.ui.resolve(e)
    const lead = a.lead && PERSONAS[a.lead]
    return (
      <Text>
        <Text bold>hive</Text>
        <Text dimColor> · {a.skill}</Text>
        {lead ? <Text dimColor> · led by </Text> : null}
        {lead ? <Text color={lead.color}>{a.lead}</Text> : null}
      </Text>
    )
  })
}
