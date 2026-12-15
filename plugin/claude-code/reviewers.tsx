import { atom, read, update } from 'claude-code'
import type { On, RenderSurface } from 'claude-code'

import { personas } from './personas'
import type { Persona } from './personas'
import type { Reviewers } from './types'

// Where the row was seen to stay whole. Elsewhere it is left to Claude Code; in the desktop app it was not seen yet.
const SURFACES: readonly RenderSurface[] = ['terminal', 'vscode']

const reviewers = atom({ plugin: 'hive', key: 'reviewers' } as const, {} as Reviewers)

const linesOf = (text: string) => text.split('\n').map(line => line.trimEnd())

/**
 * The persona a subagent works as: the one whose full definition its prompt holds, word for word. None when
 * the prompt also holds the beginning of another definition, because it is then unclear who is meant.
 */
function personaIn(prompt: string, known: Iterable<Persona>): Persona | undefined {
  const lines = linesOf(prompt)
  const present = [...known].filter(({ name, role }) => lines.includes(`# ${name}`) && lines.includes(`**Role:** ${role}`))
  const [only, ...others] = present
  if (!only || others.length > 0) return undefined
  return lines.join('\n').includes(linesOf(only.definition).join('\n').trim()) ? only : undefined
}

/** On Claude Code's own row of a reviewing subagent, who reviews. Everything else in the row stays as it is. */
export function registerReviewers(on: On): void {
  on('agent.spawn', async ($, e, next) => {
    const started = await next(e)
    if (started.deny !== undefined || started.agentId === undefined) return started
    const id = started.agentId
    const persona = personaIn(e.prompt, (await personas($)).values())
    if (persona) await update($, reviewers, all => ({ ...all, [id]: persona.name }), { lasts: 'transcript' })
    return started
  })

  on('ui.render', { component: 'AgentRow' }, async ($, e, next) => {
    if (!SURFACES.includes(e.surface)) return next(e)
    const name = (await read($, reviewers))[e.props.id]
    const persona = name === undefined ? undefined : (await personas($)).get(name)
    if (!persona) return next(e)
    const { Box, Text } = $.ui.resolve(e)
    return (
      <Box flexDirection="row">
        <Text color={persona.color}>▎</Text>
        {/* Claude Code dims a row that is not selected; the name stays readable. */}
        <Text color="text">{persona.name} </Text>
        {await next(e)}
      </Box>
    )
  })
}
