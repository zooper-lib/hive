# Reusing work across Hive skills

Conclusions from [investigation 18](../18-work-across-skills/README.md), 2027-01-02. The [idea](../../../ideas/artifact-operations/idea.md) records what the owner agreed and leaves the implementation open.

## Share the operation at the point where the answers become the same

Different activities can disagree legitimately about whether a task needs reopening. Once they identify the same task, source version and cause, they need the same edit. A reader can return all verification lines. It cannot vouch for their sufficiency. A search can follow every explicit dependency it recognizes. It cannot rule out an implicit one. This distinction applies to both what Hive shows an agent and what it lets the agent change.

[The audit](../18-work-across-skills/skills.md) suggests starting with exact reads, inventories of changed elements, open work and evidence. Edits with a known target and a way to reject stale input come next in confidence. Questions with more than one possible resolver, confirmation of prior intent and evidence freshness expose gaps in the available information. The benefit of requiring new metadata for all work is unproven.

A skill still needs enough local method to know when the operation matters, how to interpret its limits and what decision follows. A script that prints the entire project moves work into its output. Filtering out uncertain material can hide a binding obligation. A compact index with an exact route to the source preserves both options.

## One public entry point can have several owners inside the code

The strongest reason to consider a split is that distinct parts of [hive.py](../../../plugin/scripts/hive.py) already change for different reasons. Text and identity handling, living and delta parsing, projection, staged migration, safe writes and recovery, conversion of legacy formats, and reporting on work each have their own rules. For scale, the conversion section alone spans lines 3212–3814 of the inspected file. A change to task evidence need not require understanding legacy reference conversion.

| Option | Advantage | Cost or risk |
| --- | --- | --- |
| Keep one source file | Simple to copy and run. No sibling import problem. | Readers and editors share a growing namespace. Boundaries remain informal. |
| Keep the current CLI and use private Python modules | Existing skills keep one path. Common parsing, projection and guarded writes can each have one implementation. | Distribution, imports, isolated execution and replay must include the modules. Dependencies between modules need care. |
| Separate executable per responsibility or skill | Independent helpers can be small and local. | Skills need more paths and shared behavior still needs a library. A script per skill repeats the original ownership problem. |
| Generate one file from separate sources | Existing single-file consumers could keep working. | Another build step, drift risk and harder source attribution in a repository that runs from the working tree. |

The best fit appears to be a small `plugin/scripts/hive.py` entry point delegating to a few modules distributed beside it. Separate by the rules that change together. For example, several commands could consume one representation of a task. Avoid a second parser for a new command or a dependency from the parser back to the CLI. No new runtime, package installation or code generation is needed in principle. The [framework comparison](../18-work-across-skills/comparison.md) shows alternatives. This recommendation has no measured speed or token benefit. The bytes of Python code are normally outside the agent's context.

An illustrative division would put argument handling and output selection at the entry, document parsing and identities together, delta application and projection together, and change records such as tasks and evidence together. Conversion and interrupted migration have distinctive recovery rules. They can use shared file protections without owning the parser. These are reasons to draw boundaries, not a proposed file count.

The [current fallback](../../../specs/product/skills/activities.md#L30) already separates information that an agent can read directly from actions that wait for the script, including assigning IDs, filling delta starting points and writing living specifications. A new edit operation would need an explicit choice about its fallback. Delegation and the availability of Python are independent questions.

### What would break in a naive split

- [The installed-copy test](../../../tests/tooling/test_hive.py#L782) copies only `hive.py` and runs it from another project. This exercises a useful property. A packaged tool must still work outside its own directory.
- [Evaluation replay](../../../evals/checks.py#L864) writes just the recorded `scripts/hive.py` to a temporary directory and runs it. Loading today's helpers alongside a recorded entry would make the verdict about a different implementation. Older one-file records also matter.
- [Evaluation preparation](../../../evals/prepare.py#L42) imports `hive` and uses `Project`, `HiveError` and `parse_living`. [Tooling tests](../../../tests/tooling/test_hive.py#L25) load the file directly by path, including in child processes that interrupt [consolidation](../../../tests/tooling/test_hive.py#L2103) and [migration](../../../tests/tooling/test_hive.py#L4453). A normal command-line launch and a load by path can have different import search paths.
- [Instruction checks](../../../tests/instructions/test_plugin.py#L16) and [recorded command recognition](../../../evals/evidence.py#L540) use the entry path or name. [Distribution checks](../../../tests/distribution/test_distribution.py) concern tracked files. A split must account for the installed contents and any bytecode cache created by importing helpers. The existing Python 3.8 and standard-library constraint still applies.

These are source observations. No split was attempted. They establish compatibility work, without establishing that distributing a single file forever is a product requirement.

## Choose the executor separately

A useful unit of judgment describes the question, authoritative inputs, boundaries, expected result and what remains uncertain. It can be used by the lead or delegated when a separate context helps. A bounded investigation can return findings with locations, scope searched, omissions and uncertainty. A deterministic function can assemble that input or apply a decided edit. A model adds little to copying exact text.

Keep discussion, user decisions, integration of conflicting evidence and responsibility for the result with the lead. Independent reviewers need neutral inputs and their own discovery of applicable requirements. A fresh context is valuable precisely because it lacks the author's reasoning. [Review](../../../plugin/skills/review/SKILL.md#run-the-review) already defines the fallback and disclosure when independence is unavailable. [Implementation](../../../plugin/skills/implement/SKILL.md#L108) requires the lead to inspect and check delegated work. No host feature is required to use the same tools directly.

Consider an investigation into whether an existing rule applies to code outside the named change. A worker could receive the change and scope, access to the authoritative files, a request to look for counterexamples and a limit to read-only work. It could return the passages and affected code, explain the connection, and name unresolved cases and areas it did not inspect. The lead checks decisive sources and takes the next decision. A reviewer still makes its own selection. An implementation task has different authority and needs the agreed design, task and checks.

A less expensive worker may be appropriate where a bounded result can be verified cheaply. Whether it helps depends on quality, the full handoff, elapsed time and the work the lead has to repeat. These questions are independent of how many Python files are distributed.
