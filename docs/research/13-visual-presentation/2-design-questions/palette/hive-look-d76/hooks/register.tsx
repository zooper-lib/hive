import { atom, read, update } from 'claude-code'
import type { Register, EngineInterface } from 'claude-code'
import type { HiveActivity } from '../types'

// Prototype, round 2. Presentation only: it reads what Hive already writes
// (the D31 attribution, the persona definitions, the skill's lead sentence)
// and changes no text the model reads.

// Where Hive's persona definitions are. Inside Hive this would be
// `${$.plugin.root}/docs/personas`; the experiment points at the checkout.
const PERSONA_DIRS = (root: string) => [
  `${root}/docs/personas`,
  '/path/to/hive/plugin/docs/personas',
]

// Presentation data only: a colour per seat, not per name. Unknown seats
// and unknown personas fall back to the neutral text colour.
// D76: colour belongs to the persona; mid-luminance, >= 3.8:1 on white and dark.
const PERSONA_COLOR: Record<string, string> = {
  Priya: '#d034c9', Cora: '#b5683b', Anders: '#387ccf', Diego: '#388c3f', Tilda: '#3a878b',
}
// Unknown persona or no colour: a neutral bar.
const NEUTRAL = 'subtle'

type Persona = { name: string; role: string; color: string }
let personas: Promise<Map<string, Persona>> | null = null

async function loadPersonas($: EngineInterface): Promise<Map<string, Persona>> {
  const out = new Map<string, Persona>()
  for (const dir of PERSONA_DIRS($.plugin.root)) {
    if (!(await $.fs.exists(dir))) continue
    for (const entry of await $.fs.list(dir)) {
      if (!entry.name.endsWith('.md')) continue
      const text = String(await $.fs.read(`${dir}/${entry.name}`))
      const name = text.match(/^# (.+)$/m)?.[1]?.trim()
      const role = text.match(/^\*\*Role:\*\* (.+)$/m)?.[1]?.trim()
      if (name && role) out.set(name, { name, role, color: PERSONA_COLOR[name] ?? NEUTRAL })
    }
    if (out.size) break
  }
  return out
}

const activity = atom({ plugin: 'hive-look', key: 'activity' } as const, null as HiveActivity | null)

// The attribution forms seen in the recorded runs, at the start of a
// paragraph or list item: `Cora (Customer): …`, `**Cora (Customer):** …`,
// `**Cora (Customer)**: …`, `- **Cora (Customer):** …`, `> **Cora (Customer)** …`.
const START = /^(?:>\s*)?(?:[-*]\s+)?\*{0,2}([A-Z][a-z]+) \(([^)]+)\)(?::\*{0,2}|\*{0,2}:?)\s*(?:[·—–-]\s*[a-z ]+\n)?/

type Part = { type: 'text'; text: string } | { type: 'aside'; who: Persona; body: string }

function parse(text: string, known: Map<string, Persona>): Part[] | null {
  const paras = text.split(/\n[ \t]*\n/)
  const parts: Part[] = []
  let found = false
  // A list is split into its items, so each attributed item stands alone.
  const units: { text: string; sep: string }[] = []
  for (const para of paras) {
    const lines = para.split('\n')
    if (/^[-*] /.test(lines[0] ?? '')) {
      const items: string[] = []
      for (const l of lines) {
        if (/^[-*] /.test(l) || items.length === 0) items.push(l)
        else items[items.length - 1] += `\n${l}`
      }
      items.forEach((it, i) => units.push({ text: it, sep: i === 0 ? '\n\n' : '\n' }))
    } else units.push({ text: para, sep: '\n\n' })
  }
  for (const { text: unit, sep } of units) {
    const lines = unit.split('\n')
    const unquoted = lines.every(l => l.startsWith('>')) ? lines.map(l => l.replace(/^>\s?/, '')).join('\n') : unit
    const m = unquoted.match(START)
    const who = m?.[1] ? known.get(m[1]) : undefined
    if (m && who && m[2] === who.role) {
      parts.push({ type: 'aside', who, body: unquoted.slice(m[0].length).trim() })
      found = true
      continue
    }
    const last = parts[parts.length - 1]
    if (last?.type === 'text') last.text += `${sep}${unit}`
    else parts.push({ type: 'text', text: unit })
  }
  return found ? parts : null
}

// The lead sentence every led skill opens with.
const LEAD = /\*\*([A-Z][a-z]+) \(([^)]+)\) leads\b/

async function startActivity($: EngineInterface, skill: string, text: string) {
  const m = text.match(LEAD)
  const value: HiveActivity = { skill, lead: m?.[1] ?? '' }
  await update($, activity, () => value, { lasts: 'transcript' })
}

export const register: Register = on => {
  on('skill.prompt', async ($, e, next) => {
    if (e.pluginName === 'hive') await startActivity($, e.skill.replace(/^hive:/, ''), e.text)
    return next(e)
  })

  // Experiment only: set the band without invoking a skill (no model request).
  on('session.start', async ($, e, next) => {
    const r = await next(e)
    await $.command.register({ name: 'hive-demo', description: 'Prototype: show the band for a Hive skill' })
    return r
  })
  on('command.run', { command: 'hive-demo' }, async ($, e) => {
    const skill = String(e.args ?? '').trim() || 'specify'
    const path = `/path/to/hive/plugin/skills/${skill}/SKILL.md`
    const text = (await $.fs.exists(path)) ? String(await $.fs.read(path)) : ''
    await startActivity($, skill, text)
    return { text: `band set to ${skill}` }
  })

  on('ui.render', { component: 'AssistantMessage' }, async ($, e, next) => {
    personas ??= loadPersonas($)
    const parts = parse(e.props.text, await personas)
    if (!parts) return next(e)
    const { Box, Text, Markdown } = $.ui.resolve(e)
    const narrow = (e.viewport?.columns ?? 100) < 60

    // Keep the engine's own drawing (bullet, indent) for leading text.
    const first = parts[0]
    const head = first?.type === 'text' ? <Box paddingLeft={2}><Markdown text={first.text} /></Box> : null
    const rest = first?.type === 'text' ? parts.slice(1) : parts

    // Consecutive asides form one group: no blank line between them.
    const groups: Part[][] = []
    for (const p of rest) {
      const g = groups[groups.length - 1]
      if (p.type === 'aside' && g?.[0]?.type === 'aside') g.push(p)
      else groups.push([p])
    }

    // A reply that opens with an aside: the engine's bullet beside it.
    // (Drawing the engine's bullet beside an opening aside was refused.)
    const bullet = false
    return (
      <Box flexDirection="column">
        {bullet ? null : head}
        {groups.map((g, n) => (
          <Box key={`g${n}`} flexDirection="row">
            <Box width={2} />
            <Box flexDirection="column" flexGrow={1}>
            {g.map((p, k) =>
              p.type === 'text' ? (
                <Markdown key={`t${k}`} text={p.text} />
              ) : (
                <Box key={`a${k}`} flexDirection="column" borderStyle="quote" borderColor={p.who.color} paddingLeft={1}>
                  <Text>
                    <Text bold>{p.who.name}</Text>
                    {narrow ? null : <Text dimColor> {p.who.role}</Text>}
                  </Text>
                  <Markdown text={p.body} />
                </Box>
              ),
            )}
            </Box>
          </Box>
        ))}
      </Box>
    )
  })

  on('ui.render', { component: 'AbovePrompt' }, async ($, e, next) => {
    const a = await read($, activity)
    if (!a) return next(e)
    personas ??= loadPersonas($)
    const lead = a.lead ? (await personas).get(a.lead) : undefined
    const { Text } = $.ui.resolve(e)
    return (
      <Text>
        <Text bold>hive</Text>
        <Text dimColor> · {a.skill}</Text>
        {lead ? <Text dimColor> · </Text> : null}
        {lead ? <Text color={lead.color}>{lead.name}</Text> : null}
      </Text>
    )
  })
}
