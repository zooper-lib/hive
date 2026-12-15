import type { On, RenderSurface } from 'claude-code'

import { personas } from './personas'
import { isShown, partsOf, withTargets } from './reply'

// Where a reply with asides was seen complete and readable. Elsewhere it is left to Claude Code.
const SURFACES: readonly RenderSurface[] = ['terminal', 'desktop', 'vscode']

// Below this width the longest name and role no longer fit on a line. The role is left out; the name never is.
const COLUMNS_FOR_ROLE = 30

/**
 * A reply with contributions in the form `Name (Role): …`, drawn with each of them as an aside. The module
 * either draws the whole reply or leaves it to Claude Code as it came. It never hands Claude Code a changed
 * text: that is what would be shown if the drawing failed, and the rest of the reply would be lost.
 */
export function registerConversation(on: On): void {
  on('ui.render', { component: 'AssistantMessage' }, async ($, e, next) => {
    if (!SURFACES.includes(e.surface) || e.props.isSummary) return next(e)
    const parts = partsOf(e.props.text, await personas($))
    if (!parts) return next(e)
    const { Box, Markdown, Text } = $.ui.resolve(e)
    const hasRole = (e.viewport?.columns ?? COLUMNS_FOR_ROLE) >= COLUMNS_FOR_ROLE
    // The terminal shows links with a target elsewhere as they are written, target and all; the others resolve them.
    const drawn = e.surface === 'terminal' ? parts : withTargets(e.props.text, parts)
    return (
      <Box flexDirection="column" gap={1} marginTop={1} paddingLeft={2}>
        {drawn.filter(isShown).map(part =>
          part.type === 'text' ? (
            <Box flexDirection="column" paddingLeft={part.indent}>
              <Markdown text={part.text} />
            </Box>
          ) : (
            // The bar is a filled column. A border brings empty rows of its own.
            <Box flexDirection="row" paddingLeft={part.indent}>
              {part.number ? <Text>{part.number} </Text> : null}
              <Box width={1} flexShrink={0} backgroundColor={part.persona.color} />
              <Box flexDirection="column" flexGrow={1} paddingLeft={1}>
                <Text>
                  <Text bold>{part.persona.name}</Text>
                  {hasRole ? <Text dimColor> {part.persona.role}</Text> : null}
                </Text>
                <Markdown text={part.body} />
              </Box>
            </Box>
          ),
        )}
      </Box>
    )
  })
}
