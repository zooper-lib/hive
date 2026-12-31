# Specification curation

## What and why

An activity, provisionally `curate`, that keeps the living specifications of a project good over time: it looks at specifications that already exist, says what is wrong or in the way, and carries out maintenance that does not change what the product is meant to do.

Today no activity may do this. `specify` changes behavior, `review` accepts only the work products of a change, `improve` is barred from the specifications, and `specs/product/specifications.md` forbids every activity to move, split or merge existing specifications or to clean up a duplicate it comes across. Specifications therefore only ever grow.

The owner brought the idea with a detailed handover on 2026-12-16 and asked that nothing in it be treated as settled. What is taken from it here is marked as the owner's preference where it is one.

Not part of it: the identity and reference model, which `ideas/specification-model/` defines, and specifications of technical intent.

## What the owner prefers

Stated in the handover, open to challenge:

- One focused activity, interactive, started on whatever area is in question. A look without any modification is possible.
- Maintenance that keeps the meaning goes directly into `specs/`, without a delta, tasks and implementation.
- Product intent never changes silently. The agent's own certainty is no criterion for what it may do.
- No registry, findings archive, scores, mandatory report or pipeline stage. No scheduler or CI integration in Hive.

## What the repository shows

Checked on 2026-12-16 at commit cf95651. Of the three changes of `specification-model`, only `broaden-specifications` is built and closed. IDs, references, `Before`/`After` and consolidation during implementation do not exist.

**A trial on Hive's own collection.** The specifications were read for what a curation would raise, all in full except `presentation/activity-band.md` and `presentation/conversation.md`, which were read in part:

| Found | Where | What it takes |
| --- | --- | --- |
| A contradiction: `specs/` changes only when a change is closed, for every skill; `migrate` writes there directly | `skills/activities.md`, "Who writes specifications"; `skills/migrate.md`, "Only verified conversions enter the specifications" | A decision. `consolidate-while-implementing` revises the rule anyway |
| "Capability" still used for what is now a specification | `tooling/specification-tooling.md`, throughout | Rewording. `identify-specification-elements` rewrites this file anyway |
| Requirements about the finished rebuild: "Skill that is not rebuilt yet", "Smaller than before" | `skills/activities.md` | A decision whether they still hold |
| The rule "reopen only what no longer holds" stated in several specifications in different words | `skills/activities.md`, `specify.md`, `design.md`, `fix.md`, `implement.md` | Judgment: part repetition, part what is distinct to the skill |

None of them calls for moving, renaming, splitting or merging a file. The collection is days old, so this says nothing about how an older one decays. The trial needed no skill: what is missing today is the right and the means to change something, not the ability to look.

**Identical text does not guarantee identical meaning.** The requirements under `specs/product/skills/` begin "The skill SHALL …" and get their subject from the file they are in. Moved to `skills/activities.md` word for word, such a requirement would bind every skill. A script can show that no text was lost or altered in a move. Whether the text still says the same in its new place has to be read.

**What has to exist first.** Names and paths are the identity today. Moving a specification makes a pending delta for it be read as one for a new specification (reproduced, see `ideas/specification-model/idea.md`). Safe moves, splits and merges therefore need `identify-specification-elements`. Looking and reporting needs nothing.

**What it would change:** in `specs/product/specifications.md` the requirement "Organization that grows" and the scenario "Duplicate that already exists"; in `specs/product/skills/activities.md` the scenario "Who writes specifications"; the deferral in D14 of renaming a capability and relocating its file.

## Research

Done on 2026-12-16 by one research agent. Read by this exploration itself: the W3C rule and the OpenSpec issues. Everything else is as the agent reported it; the text of ISO/IEC/IEEE 29148 is paywalled and was not read.

- **Where editorial and substantive changes are told apart, the line is strict.** W3C: a change is not editorial once there is any doubt or disagreement whether it affects interpretation, and clearing up an ambiguity counts as affecting conformance ([Process, classes of changes](https://www.w3.org/policies/process/#correction-classes)). NASA's handbook names no lighter path for requirement changes at all ([6.2](https://www.nasa.gov/reference/6-2-requirements-management/)). No source was found that calls for curation as an activity of its own.
- **Position and text carry different risk.** Doorstop's review fingerprint covers the text of a requirement and not its place: moving within a document needs no new review, any rewording does ([item reference](https://doorstop.readthedocs.io/en/latest/reference/item.html)).
- **Nobody else has it.** No collection-wide maintenance was found in OpenSpec, Spec Kit or Kiro. Their analyses cover one feature or one specification.
- **Reports of decay exist, each from a single project:** requirements that grow and gather several obligations, which the reporter puts down to agents copying the surrounding style ([OpenSpec #2139](https://github.com/Fission-AI/OpenSpec/issues/2139)); superseded specifications that nothing marks as such ([Spec Kit user](https://dev.to/alfredoperez/living-specs-in-speckit-3a3j)). The first is a matter of how requirements are written, which curation alone does not cure.
- **OpenSpec wants to go the other way round:** its maintainers have announced, not built, direct editing of specifications in a branch, reviewed as a Git diff, in place of mandatory deltas ([#2348](https://github.com/Fission-AI/OpenSpec/issues/2348)). Curation would do the same for maintenance only. Hive's own decision for deltas is not touched by this idea.
- **Finding is unreliable enough that it can only propose.** Against ISO 29148 criteria a model reached a precision of 0.50 and 0.13 in two projects ([study](https://arxiv.org/pdf/2408.10886)).
- **Rewording goes wrong now and then.** In one study of 75 requirements 92% of the suggested rewordings kept the meaning ([abstract only](https://se.jku.at/?p=16290)). In another, on scientific prose, altered meaning was approved more often when the surrounding text had been rewritten too ([preprint](https://arxiv.org/pdf/2611.37726)).

## Proposals, not decided

- **Three exits, told apart by what can be shown and not by how certain the agent is:**
  1. *Moved:* every requirement and scenario is unchanged character by character, which the script shows. The user approves the new arrangement once, with everything that follows from it mechanically.
  2. *Reworded:* the text changes, and equal meaning cannot be proven. The user sees old and new side by side and approves. Joining two definitions of a rule is always this, never the first. Only what nobody could read differently afterwards belongs here: settling an ambiguity, or any doubt about it, makes it the third.
  3. *Changed:* anything that needs a decision about behavior. It leaves the activity, to `specify`.
- **Moving and rewording are never done in one step,** so that a changed meaning is not hidden among moved text.
- **A text that a pending delta modifies is not reworded.** It waits until that change is closed, or is taken up there. The delta's `Before` then never has to be touched.
- **A split leaves the specification ID with the file that keeps the original subject;** the others get new ones. Every reference to the old specification is read, because its subject has become narrower.
- **Left out at first:** a separate read-only mode (a look that the user does not follow up is one), calls from other activities, CI and machine-readable output, curating deltas, and a checklist of quality dimensions.

## Open Questions

- Which problems have really occurred in specification collections that have grown for months? This decides whether the weight lies on finding contradictions and duplicates or on reorganizing files, and whether the activity is worth having now.
- Is the activity justified by the look at the specifications, by the right to change them directly, or only by both together?
- Does it wait for `identify-specification-elements` and `consolidate-while-implementing`, or does a first part come earlier?
- Which of the proposals above does the owner take up?
