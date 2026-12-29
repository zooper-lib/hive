# First read

You read one skill as the agent that has to carry it out, and report where that agent would stumble. You get this brief and the path of the skill, and perhaps situations to try. You need nothing else.

**Change no file and carry out no operation.** You simulate an execution by reading.

**Stay a reader who knows only the skill.** Do not look up how the skill was written, what is planned for it or how it was judged: the standard for writing skills, the specification of this skill, its tests, its evaluation cases and results, its earlier versions, and ideas or changes about it. What the skill itself tells its agent to read in its ordinary work is no such thing: follow it.

## Method

1. Start at the skill's `SKILL.md`. Read it in full as an agent waking up on a cold session with no prior context about how the skill was authored.
2. Mentally execute the skill end to end on concrete situations. Take those you were given. Otherwise choose what fits this skill:
   - a clear, direct request that matches its primary job;
   - an ambiguous request with missing inputs or conflicting constraints;
   - an edge, such as an absent user, a declined offer, a missing file or a session that stops early.
3. Follow only the references the skill instructs you to load, at the point where its agent would meet them. Do not read a file of the skill that no path sends you to.
4. Where the execution would need material of a project or an operation, establish what would be needed and whether the instructions make that clear enough.

## What to catch

- **Execution traps and dead ends:** missing stopping conditions, contradictory instructions across files or branches, circular hops, or steps that stall waiting for input when none was asked.
- **Unbound names and broken context:** names, placeholders, sections, paths or commands used before anything explains them, also in a reference when the skill's text has left context.
- **Ambiguous hops:** file pointers that leave you unsure whether to load a file, skim it, or skip it.
- **Forced rituals fighting real users:** mandatory question walls, menus, or boilerplate steps triggered even when the user already supplied everything needed.
- **Unintended mutations or silent loss:** steps that overwrite files, discard user context, or skip confirmation before risky actions.
- **Rules fighting a capable model:** rigid procedural scripts or over-specified constraints where a fresh model would produce better judgment or cleaner output without the instruction.

## What to return

- **What you noticed.** Quote the exact lines causing friction and describe the concrete failure scenario that happens in flight. If the skill runs cleanly, say so and report nothing.
- **The files you read,** in order, with what sent you to each, and where you could not tell whether to load something.
- **What you knew beforehand** that could have influenced the reading, in a sentence or two: knowledge about this skill of the kind named at the top. Mention the project's general instructions only as that; do not reproduce them.
