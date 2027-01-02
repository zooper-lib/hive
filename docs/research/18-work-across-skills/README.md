# 18. Work shared across Hive skills

2027-01-02. Which parts of an activity can Hive carry out once in code, which judgments recur, and when does a separate agent help?

The strongest case for reuse is work on the project files. For example, eleven skills mention reopening work. They have different reasons to reopen it. They need the same facts about the task and the same care when changing it. One program can supply those facts and perform a precisely requested edit. That leaves the question of what invalidated the evidence with the activity that discovered it.

- [Audit of all thirteen skills](skills.md) covers the operations, limits of today's formats, two measurements and the implications for technical specifications.
- [Tools and agent contexts](comparison.md) compares source revisions of nine projects, documented failures, host capabilities and research on cost and quality.
- [Where the Python tool can be divided](tool-boundaries.md) traces which parts of the implementation depend on each other and why.
- [Conclusions for future work](../findings/work-across-skills.md) separate the durable findings from the [owner's direction and open choices](../../../ideas/artifact-operations/idea.md).

## Scope and versions

Static inspection of the Hive working tree on 2027-01-02. Both plugin manifests said 0.1.0. The first four steps of [Technical specifications](../../../ideas/technical-specifications/idea.md) were closed. Step 5, `migrate-technical-requirements`, was in implementation. Step 6, `bootstrap-technical-intent`, was paused in design. Its proposals are distinguished from installed behavior below. The [Python entry point](../../../plugin/scripts/hive.py) had 4,291 lines, SHA-256 `ddb5ec18c34b7591b7563b5aac34645d3791183d1570509dc00d5d31cd4ed3d1`. Links into the working tree follow later edits. A closed change loses its folder, so the relevant observations are recorded here.

The comparison used the [framework description](../../../Hive-Framework-Description.md), [decisions](../../design/decisions.md), [initial comparison](../../design/research-findings.md), [living specifications](../../../specs/product/), [skills and references](../../../plugin/skills/), [shared documents and personas](../../../plugin/docs/), implementation, test and evaluation source, and earlier reports. The [authoring standard](../../authoring-standard.md) and [guidance](../../authoring-guidance.md) already treat reading and following instructions as work. No Hive activity, test, evaluation, external framework or model comparison was run for this investigation. It establishes what is written and what the files contain. Runtime reliability, token savings, time and price remain unmeasured.

## What earlier Hive work established

| Evidence | Observation | Bearing on this question |
| --- | --- | --- |
| [D7, D39, D42 and D65](../../design/decisions.md#d7-how-personas-are-used-2026-12-08) and [personas](../../design/personas.md) | Hive distinguished discussion in one context, independent review and delegated investigation. Broad shared documents once supplied common rules. | A perspective, a procedure and a separate agent are different choices. Discussion benefits from the exchange that a fresh reviewer must be spared. |
| [D67 and D68](../../design/decisions.md#d67-supporting-scripts-for-deterministic-operations-2026-12-12) | The owner chose scripts for artifact operations. The first four commands went into `hive.py`. The search for related work locates places to inspect. | A common entry point already exists. Neither decision gives each new operation its own executable or requires all source to stay in one file. |
| [D69–D71](../../design/decisions.md#d69-specify-in-the-new-shape-2026-12-12) and [persona trials](../7-persona-behavior/README.md) | Reading definitions did not reliably produce useful collaboration. In one fresh case reasoned challenges rose from 0/2 to 3/3. The resumed case did not improve. First-message output rose by 10–26%. | Naming a reusable responsibility or injecting a persona cannot demonstrate its effect. The trial changed instructions, with small samples on one model. |
| [Exploration and planning](../8-framework-rebuild/README.md), [building](../9-building-activities/README.md), [concluding](../10-concluding-activities/README.md), [adoption](../11-adopting-activities/README.md), [batches 12–15](../../../evals/results.md#batch-12-explore-design-and-plan-in-the-new-shape-d72-2026-12-14-claude-opus-55) | Rebuilt skills often read less. Mean Hive file bytes for `implement` on `stale-delta` fell from 98,700 to 2,700. The planning correction that stopped undecided work also stopped independent work. Both review variants missed a trigger for a handover. | Several things changed together. Check both what must stop and what can proceed. A smaller input or passing downstream check can hide lost work. |
| [D73](../../design/decisions.md#d73-the-shared-documents-are-reduced-to-what-is-read-on-demand-2026-12-14), [rule audits](../12-shared-documents/README.md) and [batch 16](../../../evals/results.md#batch-16-the-shared-documents-reduced-d73-2026-12-14-claude-opus-55) | Five documents were removed. Fourteen obligations had to be put back within reach. Reference bytes outside personas fell from 100,200 to 26,400. One revised `specify` run drafted a delta too early. Most cells had one run. | Moving a rule out of sight can lose it. A computed result has different failure modes, including an incomplete parser and an invocation that never happens. |
| [Evaluation costs](../15-skill-evaluation/README.md) and [skill compression](../16-skill-compression/README.md) | 208 folders and 266 turns accounted for 2,309,200 reported output tokens. First turns accounted for 92.5%. Grading and a full input breakdown were missing. Reference loading studies found effects in both directions. | These totals cannot estimate the savings of scripts, context isolation or a different model. Compare the whole successful outcome including retries. |
| [D148](../../design/decisions.md#d148-sources-deductions-delegated-investigations-and-where-the-requirement-stands-2026-12-23), [delegated investigation](../../../plugin/docs/delegated-investigation.md) | The lead checks the evidence a consequential conclusion depends on. | Returning the source and limits of a claim allows targeted checking. Repeating an entire investigation would erode the benefit. |

The earlier [instruction architecture idea](../../../ideas/instruction-architecture/idea.md) already called for moving mechanical work into programs. Its initial counts describe the earlier system. The experiments above did not hold the task fixed and compare a local judgment, an executable operation and an isolated worker. They give reasons to preserve local triggers and verify behavior. They leave that comparison open.

## What can be shared

| Form | What it saves | What can still go wrong |
| --- | --- | --- |
| Shared rule book read at entry | Maintaining copies | Every reader pays for irrelevant rules. A reader can miss the relevant one. |
| Reference opened on demand | Reading uncommon branches | A missed trigger hides a necessary instruction. Hive uses this for [debugging](../../../plugin/docs/debugging.md), [logs](../../../plugin/docs/session-log.md), [conflicts](../../../plugin/docs/requirement-conflict.md) and [proposed requirements](../../../plugin/docs/proposed-requirement.md). |
| Local wording with identical passages checked | A lookup during work | Each copy still consumes context. Equality cannot check placement or use. |
| Generated passages from one source | Updating copies by hand | The delivered size remains. Generated files need a reliable build and drift check. This was not trialled here. |
| Reusable procedure with a stated input and result | Rediscovering a method | It still needs a trigger and enough context. A procedure in prose can still be interpreted differently. |
| Deterministic operation | Searching, reconstructing or editing by hand | A parser can ignore malformed text. The skill still needs to know when the result is sufficient. |
| Delegated work in a separate context | Carrying intermediate material in the lead session | The handoff can omit information or bias a reviewer. The worker and lead both consume resources. |

These forms can coexist. One skill can make a local choice, fetch a precise input, use a method directly or give it to a worker, and use the same operation to record the outcome. No evidence here establishes a benefit from turning every step into a separate command, prompt or agent.
