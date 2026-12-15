# Add reviewer identity: design

## Decisions

### Identification at the start of the subagent

An `agent.spawn` hook reads the prompt and compares it with the persona definitions `personas.ts` read: a persona is present when the prompt holds its `# <Name>` line and its `**Role:** <Role>` line, each as a whole line. Exactly one present persona identifies the subagent; none or several identify nothing. The id comes from the spawn's result (`agentId`), which is also the row's `id` (documented, API declarations 2.1.346), and the pair is stored with `lasts: 'transcript'`.

Whether a matching definition establishes the reviewer's identity, and not only appears as context, is an acceptance check (task 3), not a design assumption (D79).

### The row keeps Claude Code's own drawing

The `AgentRow` hook draws the bar and the name, then the node `next(e)` answers, with the props as received. Rows of unidentified subagents get `next(e)` alone. Because nothing altered is handed to Claude Code, a failure leaves the native row (the fallback findings of D82).

### A row is only ever drawn when Claude Code draws it

The hook answers Claude Code's request to draw a row and does nothing else (D83). The stored pairs say who a subagent works as, not what it is doing, and nothing is drawn from them outside such a request. Whether a finished row stays or goes is therefore Claude Code's.

### Surfaces

As for the band: a list of surfaces where the identity was observed to keep the row whole: the terminal and the VS Code extension. The desktop app draws the row as one line and takes no presses in a tree (documented), so whether its interactions survive is checked there before it is added. The identity was not conclusively seen there, so the app stays off the list (D88).

## Findings

## Open Questions

None
