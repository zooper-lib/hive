import type { Register } from 'claude-code'
const KEYS = ['text','inactive','subtle','suggestion','promptBorder','permission','planMode']
export const register: Register = on => {
  on('ui.render', { component: 'AbovePrompt' }, ($, e) => {
    const { Box, Text } = $.ui.resolve(e)
    return <Box flexDirection="column">{KEYS.map(k => <Text key={k} color={k as never}>▎{`key-${k}-end`}</Text>)}</Box>
  })
}
