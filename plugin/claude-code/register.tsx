import type { Register } from 'claude-code'

import { registerBand } from './band'
import { registerConversation } from './conversation'
import { registerReviewers } from './reviewers'

// How Hive is presented in Claude Code. The module only reads what exists already: the skills' metadata,
// the persona definitions and Claude Code's own events. It changes nothing the model reads or writes, and
// Hive works the same without it. Each capability has a file and a line here; without its line it is off.
export const register: Register = on => {
  registerBand(on)
  registerReviewers(on)
  registerConversation(on)
}
