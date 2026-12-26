# Remembering a preferred model for each Hive activity

## What and why

On 2026-12-26 the owner described sometimes forgetting to change models between activities. They prefer a more capable model for exploring ideas and settling product behavior, and often a lighter one for implementing a settled plan. This is a personal preference. The demands of a particular implementation may justify keeping the current model.

The idea is to let a person choose a preferred model for a Hive skill in each coding agent. When the activity starts, Hive could compare that preference with the active model and offer a choice before substantive work begins. The person still decides which model to use. No feature, storage location or switching mechanism has been agreed.

## Example

Someone opens a new session for `implement` after planning. The session starts with model A. They prefer model B for implementation in this host.

> You’re using A. You usually use B for implementation. Keep A for this run or switch to B?

If they keep A, the preference for future runs stays B. Continuing the same implementation should not prompt them again. With no preference or a match, the proposed reminder stays silent. An unknown model is insufficient evidence of a mismatch. A saved default alone cannot establish what is active.

If a switch needs a manual step, the host could guide the user through it. The user should know whether it affects one turn or the rest of the session. A request to switch alone cannot establish that the switch succeeded.

## What existing tools support

- [Claude Code skills](https://code.claude.com/docs/en/skills#frontmatter-reference) can request a model for the turn when the user invokes a skill directly. When Claude invokes the skill itself, the session keeps its model. A single turn may cover only the first question in a longer activity. [Claude Code's model settings](https://code.claude.com/docs/en/model-config) describe inspecting and changing the session model.
- [Codex CLI](https://developers.openai.com/codex/cli/slash-commands/) lets the user inspect the active model with `/status` and select a model with [`/model`](https://developers.openai.com/codex/models/). [Codex hook inputs](https://developers.openai.com/codex/hooks/#common-input-fields) include the active model. These capabilities alone do not establish that a Hive skill can detect its own start and change the main session model.
- [BMAD 7.3.0's developer skill](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/method/bmad-agent-dev/SKILL.md) accepts a review model and allows overrides by review level. This concerns review work. The question for Hive concerns the user's main session.

These are documentation and source observations. No host behavior was tested for this idea. The reminder could be explored independently of [generating skill instructions at runtime](../dynamic-skill-generation/idea.md). Hive's [distribution principles](../../docs/design/distribution.md) keep the shared method independent of host-specific features.

## Open Questions

- Where could someone set personal preferences for Claude Code and Codex without changing teammates' defaults?
- Which hosts can reliably identify both the active model and the start of a Hive activity before work begins, including when the user continues in the same chat?
- When the preferred model is unavailable, the active model is unknown or the session is unattended, what would help without interrupting unrelated work?
- Where is a manual reminder enough? If a host supports a confirmed switch, how would the user see its duration and verify the result?
