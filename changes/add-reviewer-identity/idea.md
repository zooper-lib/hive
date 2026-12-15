# Add reviewer identity

## What and why

In Claude Code, the native row of a reviewing subagent shows which persona reviews, when that can be established unambiguously from what `review` already hands the reviewer. The second of three independent presentation increments.

Decided by the owner on 2026-12-15: D75, D76, D79, D81, D82 and D83 in `docs/design/presentation.md`.

## Scope

- Identifying the persona from the subagent's prompt, which `review` already gives the full text of the reviewer's persona definition.
- Persona identity on the native subagent row, with everything native kept.

## Exclusions

- No instruction for the model about naming or describing subagents (D79).
- No change to `review`, the persona definitions or Codex.
- No lifecycle information of its own: status, duration and tokens stay Claude Code's.
- No reviewer state of its own, and no row kept or recreated after Claude Code removes it (D83).

## Depends on

- add-activity-band: the presentation module in the plugin and its persona reading (`personas.ts`)

## Findings

- `specify` and `design` were not run as activities; see `add-activity-band`.
- No recorded review run existed to confirm that the persona definition reaches the reviewer verbatim. That is task 3.

## Open Questions

None
