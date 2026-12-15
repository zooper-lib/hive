import type { EngineInterface } from 'claude-code'

export type Persona = { name: string; role: string; color: string; definition: string }

// Presentation data only: who a persona is stands in docs/personas. Each colour reaches 3.8:1 on white and
// on black, because a module cannot tell which theme is active, and the five stay apart for people who
// cannot tell red from green. The name is always shown, so no colour is needed to know who speaks.
const COLORS: Readonly<Record<string, string>> = {
  Priya: '#b84ccf',
  Cora: '#cb592f',
  Anders: '#516efd',
  Diego: '#3a849a',
  Tilda: '#cb517e',
}

// A theme key, for a persona without a colour.
export const NEUTRAL = 'inactive'

export const colorOf = (name: string): string => (Object.hasOwn(COLORS, name) ? COLORS[name] : undefined) ?? NEUTRAL

let known: Promise<ReadonlyMap<string, Persona>> | undefined

/** Hive's personas by name, read once. Empty when the definitions cannot be read; the next call tries again. */
export async function personas($: EngineInterface): Promise<ReadonlyMap<string, Persona>> {
  known ??= load($)
  const found = await known
  if (found.size === 0) known = undefined
  return found
}

async function load($: EngineInterface): Promise<ReadonlyMap<string, Persona>> {
  const found = new Map<string, Persona>()
  const folder = `${$.plugin.root}/docs/personas`
  try {
    for (const entry of await $.fs.list(folder)) {
      if (!entry.name.endsWith('.md')) continue
      const text = await $.fs.read(`${folder}/${entry.name}`)
      const name = text.match(/^# (.+)$/m)?.[1]?.trim()
      const role = text.match(/^\*\*Role:\*\* (.+)$/m)?.[1]?.trim()
      if (name && role) found.set(name, { name, role, color: colorOf(name), definition: text })
    }
  } catch {
    // Without every definition none is used: nobody is shown rather than only some.
    found.clear()
  }
  return found
}
