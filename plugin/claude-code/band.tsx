import { atom, read, update } from 'claude-code'
import type { EngineInterface, On, RenderSurface } from 'claude-code'

import { personas } from './personas'
import type { Activity } from './types'

// Where the band was seen to work. Elsewhere the place above the prompt is left to Claude Code.
const SURFACES: readonly RenderSurface[] = ['terminal', 'desktop', 'vscode']

const activity = atom({ plugin: 'hive', key: 'activity' } as const, null as Activity | null)

/** The activity a skill's name stands for, or undefined when the skill is not Hive's. */
async function activityName($: EngineInterface, skill: string): Promise<string | undefined> {
  const [plugin, name, ...rest] = (skill.includes(':') ? skill : await fullName($, skill)).split(':')
  return plugin === $.plugin.name && name && /^[a-z-]+$/.test(name) && rest.length === 0 ? name : undefined
}

/**
 * The model may call a skill by its short name, and Claude Code reports it as called. It is resolved only
 * where that is unambiguous: no command has the short name itself, and one plugin offers it.
 */
async function fullName($: EngineInterface, short: string): Promise<string> {
  const names = (await $.command.list()).map(command => command.name)
  const offered = names.filter(name => name.endsWith(`:${short}`))
  return !names.includes(short) && offered.length === 1 && offered[0] ? offered[0] : short
}

/** The lead the skill's metadata names; empty when it names none or cannot be read. */
async function leadOf($: EngineInterface, name: string): Promise<string> {
  try {
    const text = await $.fs.read(`${$.plugin.root}/skills/${name}/SKILL.md`)
    const frontmatter = text.match(/^---\n([\s\S]*?)\n---\n/)?.[1] ?? ''
    return frontmatter.match(/^metadata:\n(?:  .*\n)*?  hive-lead: (.+)$/m)?.[1]?.trim() ?? ''
  } catch {
    return ''
  }
}

async function invoked($: EngineInterface, skill: string): Promise<void> {
  const name = await activityName($, skill)
  if (!name) return
  const value: Activity = { skill: name, lead: await leadOf($, name) }
  await update($, activity, () => value, { lasts: 'transcript' })
}

/**
 * The band above the prompt: the Hive activity invoked last in the main session, and who leads it. It says
 * nothing about whether the activity is running or complete, which cannot be known.
 */
export function registerBand(on: On): void {
  // Invoked by the model. A call with an agentId comes from a subagent.
  on('tool.call', { tool: 'Skill' }, async ($, e, next) => {
    const answer = await next(e)
    const isDone = answer.deny === undefined && !answer.isError && answer.result.success && !('readOnly' in answer.result && answer.result.readOnly)
    if (isDone && e.agentId === undefined) await invoked($, e.skill)
    return answer
  })

  // Typed by the user.
  on('prompt.submit', async ($, e, next) => {
    const answer = await next(e)
    if (e.command && answer.drop === undefined) await invoked($, e.command.name)
    return answer
  })

  on('ui.render', { component: 'AbovePrompt' }, async ($, e, next) => {
    // Claude Code's own surveys take this place first.
    if (!SURFACES.includes(e.surface) || e.props.hasSurvey) return next(e)
    const current = await read($, activity)
    if (!current) return next(e)
    const lead = current.lead ? (await personas($)).get(current.lead) : undefined
    const { Text } = $.ui.resolve(e)
    return (
      <Text wrap="truncate-end">
        <Text bold>Hive</Text>
        <Text dimColor> · </Text>
        <Text>{current.skill}</Text>
        {lead ? <Text dimColor> · </Text> : null}
        {lead ? <Text color={lead.color}>▎</Text> : null}
        {lead ? <Text>{lead.name}</Text> : null}
      </Text>
    )
  })
}
