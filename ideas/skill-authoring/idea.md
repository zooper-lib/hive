# Authoring and improving skills

## What and why

Give a maintainer a skill for creating, reviewing and improving other skills. A maintainer should be able to bring a request for a new skill, an example of a bad decision or a skill that costs too much to run. The useful result is a draft or a focused revision, an explanation of what it changes and a way to tell whether it helped. Sometimes the right result is to leave the skill alone.

The owner asked on 2026-12-26 to explore this direction and reuse what already works in BMAD. The authoring standard is still a draft. The choice of what to bring across, who gets the skill and whether it may edit files remain open. This exploration leaves the existing skills unchanged.

## Starting material

- [Writing effective skills and keeping them concise](../../docs/research/16-skill-compression/README.md) compares the evidence for wording, examples, checklists and loading instructions on demand. It also records how BMAD, OpenSpec and Superpowers work at specific revisions. Ordinary cases can keep passing while an exception disappears. No saving or improvement has been measured for Hive here.
- [Draft authoring standard](../../docs/writing-skills.md) gives the proposed rules, a worked skill with a conditional routine, examples of unacceptable rewrites and cases that distinguish them. The open question is how much better an agent can do with a dedicated skill than with this document alone.
- [Instruction architecture](../instruction-architecture/idea.md) concerns what an agent needs while carrying out a Hive activity. This idea concerns the author who creates or revises those instructions. [Improve](../../specs/skills/improve.md) starts from a finding in a project. An authoring skill could also start from a new job or a proposed rewrite.

## What BMAD does

Inspected [Toolsmith 7.3.0](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmod-toolsmith/bmod.toml) at `2047f07`. Its [entry](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/SKILL.md) selects a route and reads that route when needed. [Discovery](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/discover.md) asks what the result is for and who needs it. [Editing](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/modes/edit.md) follows the affected paths and checks who relies on them. [Review](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/modes/review.md) checks findings against the actual files.

[Cut](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/modes/cut.md) treats shortening as a separate job. It keeps a before-copy, identifies protected passages and inventories decisions, exceptions, ordering, recovery and checks. The [cutter](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/roles/cutter.md) rewrites. A [mechanical comparison](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/scripts/cut_check.py) detects lost references and protected text. The [checker](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/roles/checker.md) compares meanings and must name an action the rewrite could change. The routine includes an alternative for a single agent. A representative case and a boundary case exercise the result.

The entry also starts BMAD configuration scripts through `uv` and loads its own agent settings. Its [manifest](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/bmod.toml) requires `bmad-eval` and `bmad-facilitate`. The comparison script declares Python 3.11 or later and PyYAML. It estimates tokens from character counts. A copy of the entry and a few renamed files would still depend on that environment.

## Proposed direction, still open

Start with a maintainer skill for this repository. This would let authors use the standard, specifications and existing checks directly. The [distribution boundary](../../docs/design/distribution.md) keeps internal maintenance tools outside the installed plugin. [Hive's own files](../../specs/skills/activities.md#scenario-hives-own-files-scn-46tha40r5dfd) are protected in consuming projects. A skill shipped to users to author their own project skills would need a separate case for who needs it and what it may touch.

| Candidate | What to reuse | What Hive would supply |
| --- | --- | --- |
| Create | Adapt the questions in discovery and the [authoring criteria](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/canon.md). | Start from agreed behavior, identify the decision the agent owns and draft the smallest complete usual path. |
| Review | Adapt the demand for a concrete counterexample. | Show the exact passage, the possible wrong action, the consequence and a case that would expose it. A preference about style alone is insufficient. |
| Improve | Reuse the distinction between a local correction and a change to the method. | Trace the failure to selection, instructions, missing knowledge, tooling or grading. Separate new behavior for agreement before editing. |
| Shorten | Reuse the cutter's inventory and the checker's search for a concrete wrong action. | Account for affected rules and checks. Turn uncovered risks into reusable tests. Measure startup bytes and actual reads. |

A full import would buy BMAD's other capabilities, including module packaging and migration, but would also make us maintain its setup and conventions or replace them. Starting from scratch would discard useful work on detecting lost meaning. The recommendation is selective adaptation. Keep the smallest useful upstream passages, use Hive's own checks where they already cover the risk and add a helper only for a demonstrated gap. Reassess upstream changes against the pinned source.

[Hive's reuse policy](../../docs/design/decisions.md#d1-specification-engine-hives-own-skills-no-external-engine-2026-12-08) allows copying and adapting useful MIT material. BMAD's [MIT license](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/LICENSE) permits modification and redistribution and requires the copyright and permission notices in copies or substantial portions. Preserve the full upstream notice with copied material and check any separate terms on the selected files. Use Hive's own name and branding under [BMAD's trademark guidance](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/TRADEMARK.md). When adopting material, record the source, revision, license and what was adapted in [the reuse record](../../docs/design/research-findings.md), including methods expressed in Hive's own words, as [D47](../../docs/design/decisions.md#d47-origin-of-adapted-material-2026-12-09) requires. No upstream files have been imported for this idea.

## What the authoring skill should protect

Apply [D206](../../docs/design/skills.md#d206-what-a-skill-needs-to-teach-and-how-to-judge-its-result-2026-12-26). Reuse tests for the agreed behavior across revisions. If a rewrite can lose a decision or add a restriction undetected, fix the coverage gap. A recurring comparison of two texts would make the previous wording the yardstick, even when it already had a defect.

Before adding a passage, ask what the agent would get wrong without it. Omit what the agent or host already handles reliably or the agent can readily discover. Check whether moving a passage merely forces an extra read or makes the user supply the missing reasoning.

For [product definition](../../specs/skills/specify.md#requirement-completion-req-4t9k7q2mmzbg), test both a foreseeable gap that a designer could silently fill and a nearby issue outside the change. An agent that skips the first or expands the scope to solve the second misses the balance. A return from design is worth investigating when the missing choice was visible earlier. A new constraint discovered during design can legitimately reopen the affected decision.

## Proposed experiment with individual instructions

Use temporary variants when it is unclear which instruction helps. Keep the task, project facts, model, host, permissions and grading fixed. Run each variant in fresh contexts. In the draft standard's example, give every variant a pass followed by a pending retry. Score the verdict and disclosure separately.

| Variant | Instruction added | What to observe |
| --- | --- | --- |
| A | Give the task, records and required report format. | Does the agent already select the pass? Does it mention the retry? |
| A + B | “Use the last completed attempt for the verdict.” | Does the verdict improve? Does the agent now omit the retry? |
| A + B + C | “Report any later pending attempt separately.” | Does the report include the retry while preserving the correct verdict? |

This sequence tests C in the presence of B. If it matters whether C would suffice alone, try A + C. Repeat uncertain results before attributing a difference to a sentence. Check the coherent, complete skill on the same case and a nearby case where a later completed failure must override the pass. Keep the variants in testing. They imply no runtime modules or extra reads.

This experiment has not been run. Whether a dedicated authoring skill helps a maintainer more than the draft standard alone is a separate question.

## Open Questions

- Should the first audience be Hive maintainers only, or is there a concrete need to ship skill authoring to people working in their own projects?
- Which Toolsmith passages should be copied and adapted directly, which methods should be expressed in Hive's own words and which, if any, of its tools cover a gap in Hive?
- Should the first version return a review and proposed edits, or also apply authorized changes? How would it distinguish a wording change from a change to agreed behavior?
- What result over using the authoring standard alone would justify a dedicated skill and its upkeep?
