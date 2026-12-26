# Generating skill instructions at runtime

## What and why

**Parked · For consideration only · 2026-12-26**

The owner asked to keep this possibility separate from the current work on [writing better skills](../skill-authoring/idea.md). No decision has been made to adopt it, choose a technology or schedule work.

When the mode of a run is known at the start, a skill could give the agent only the instructions for that mode. For example, an unattended run could omit guidance on how to conduct an interactive conversation. Whether this would save context or improve results in Hive is unknown.

## Where the idea came from

In [BMAD 7.3.0](../../docs/research/16-skill-compression/README.md#bmad-separates-the-common-route-from-the-alternatives), [Amelia](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/method/bmad-agent-dev/SKILL.md) calls a [Python renderer](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/core-tools/bmad/scripts/render_skill.py) at startup. It evaluates conditions in a [workflow template](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/method/bmad-agent-dev/workflow.md#L98-L116) and prints the resulting instructions. BMAD uses this selectively. [Toolsmith](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/SKILL.md) directs the agent to read the routine for the selected task.

## Open Questions

- Does any Hive skill have substantial branches that can be ruled out reliably at startup without losing a safeguard?
- Would the benefit over concise instructions and on-demand references justify the extra dependencies, failure modes and testing effort?
