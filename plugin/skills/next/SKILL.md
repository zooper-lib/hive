---
name: next
description: Guidance on where things stand - reads the ideas and changes of a project and says what is finished, unfinished and blocked, which activities are available and which skill starts them. Use when unsure what to do next, for an overview of the pending work, or to find the right skill for a new request.
---

# Hive: next

Show what is settled, what blocks progress and which Hive skill can help next.

## Who is working

**Nobody leads.** Read no persona. The user chooses what happens next.

## What holds throughout

- Read and report only. Change no files, start no activity and keep no state or log.
- Derive progress from file contents each time. A folder, a checked box or `Open Questions` set to `None` alone proves no activity complete.
- Before naming design, planning, implementation or closing as next, [compare agreed behavior with the specifications](#compare-agreed-behavior-with-the-specifications). Only the specifications define behavior and lasting technical requirements.
- Call work ready only after confirming every condition. Otherwise say what appears true and what would confirm it. Point to the evidence in the form your coding agent uses for files.
- Leave business priorities and choices to the user. Impose only the order the work requires.

## Read for the request

Distinguish a project overview, a handover for one idea or change, a question about relationships and a [new request](#requests-without-artifacts).

From the project root run `python3 <path to hive.py> status` using [hive.py](../../scripts/hive.py). Use `status <name>` for one change. If unavailable, tell the user and read the same facts from the files. The script reports facts and delta fit. Judge readiness yourself.

**Report these first** whenever found.

| Finding | What can proceed |
| --- | --- |
| Specifications lack IDs | Explore and draft. Changes with deltas wait for the user to start `upgrade` |
| Migration unit only partly in place | Changes targeting or referring to it wait for `migrate` to settle it. Others continue |
| Earlier delta format or starting point no longer matches | Direct the user to `specify` to settle what should hold, or to `design` if only technical work is needed. In doubt `specify` |

Read further as needed for a reliable answer. An overview usually needs artifacts and deltas, rarely code or Git history. A focused question may need both.

## Identify available work

For **each** idea or change, establish what is settled, outstanding and blocked. Apply every matching condition. Several activities can be available at once.

### Open questions

In the files below, `Open Questions` must say `None` for the artifact to be complete. Missing or empty sections don't count. Treat listed questions as open. `None` records only that no open question was known.

| In | Resolve with | Dependent work blocked |
| --- | --- | --- |
| `idea.md` | `specify` | Design, planning, implementation, consolidation |
| `design.md` | `design` | Planning, implementation, consolidation |
| `tasks.md` | `plan` | Implementation, consolidation |

Name the question, what it blocks and what stays available. Allow affected activities only for work the artifacts show is independent. Questions in `idea.md` still allow exploration and product definition.

### Artifacts and evidence

| Finding | Candidate activity |
| --- | --- |
| Exploring or parked under `ideas/` | Continue with `explore` or take up with `specify` |
| Behavior settled, no `design.md` | `design` if significant technical decisions remain or the change needs technical deltas |
| Technical deltas needed or present | [Check them](#check-technical-deltas) before naming work that depends on them |
| Behavior and design settled or unnecessary, no `tasks.md` | `plan` if needed, `implement` for a trivial step |
| Unticked task or **any** task with `Reopened:`, even ticked with `Evidence:` | Name each outstanding task. Use `implement` |
| No `tasks.md` and `Verification` in `idea.md` has `Reopened:` or lacks evidence for work done | `implement` to finish or verify. In a change that documents existing behavior, as in the next row |
| Outstanding items in a change that documents existing behavior, also if it corrects something as well | [Determine for each item](#existing-behavior-not-shown-or-different) which skill takes it up |
| Insufficient or stale verification | `implement`, or for existing behavior as in the row above |
| `Findings` entries | Flag for closing review. Offer `improve` if the user wants to investigate |
| Any completed work product | Optional independent `review` |
| All work settled and verified, agreed behavior covered, no remaining dependency | `close` |

If a missing design or plan could mean either “still to come” or “unnecessary”, explain both.

**Built and verified** requires all of these.

- [ ] Nothing open, no `Reopened:` in any artifact, no required design or plan missing.
- [ ] Every task ticked with supporting evidence. Without `tasks.md`, compare actual work with `Verification` in `idea.md`. If no implementation was needed, judge by that evidence alone.
- [ ] Evidence still holds. Check whether anything relevant changed since it was recorded.
- [ ] Evidence covers every [living requirement that applies](#find-the-living-requirements-that-apply), also those the change didn't write. A recorded check would fail on a departure, or an inspection, named as one, establishes conformance. Missing coverage is insufficient verification. If you didn't examine this, say so and don't call the change ready.

### Existing behavior: not shown or different

A change that documents existing behavior can have two kinds of `Reopened:` line under `Verification`, also both at once. Go through the lines one by one. Name each part with its kind and the skill that takes it up. What one line needs says nothing about another. Either kind keeps the change from being ready for `close`, even with `None`.

| Kind | What it says | Taken up by |
| --- | --- | --- |
| Conformance not shown | Nothing shows that the software differs. Only verification is outstanding. The requirement stands as it is meant | `bootstrap`, also if the evidence has to come from outside the project or the change corrects something else. If it stands in a task, `implement` with the tasks |
| Discrepancy | The software was shown to differ. It needs a correction and is not verified | `design`, `plan` or `implement` |

If the change gets tasks for a correction, the outstanding verification can move there. That decides no further correction.

### Unfinished sessions

- `hive-<skill-name>.log.md` in a folder marks a started activity that may need resuming. A missing log proves nothing.
- `changes/<name>.hive-<skill-name>.log.md` marks unfinished work without a folder, e.g. defect resolution, knowledge consolidation or migration. Name the activity and its skill. Never count it as a change.

## Compare agreed behavior with the specifications

Skip changes already needing `specify`. In a large overview, compare every change you recommend continuing. Mark any others you could not compare as unexamined. Never call them ready.

1. Collect agreed behavior wherever recorded. Check `Scope` and `Exclusions` in `idea.md`, design decisions, tasks, findings and project documents the change relies on.
2. Compare **each detail by meaning** with the living specifications after applying the change and its unconsolidated declared prerequisites. `python3 <path to hive.py> project <name>` prints that projection for the specifications the change targets. Compare with the living requirements that apply in any other specification too, found as below.
3. Include constraints, permissions, validation, refusals, conditions, who can act and who can learn what, even when settled during design. Exclude motivation, technical choices themselves and verification procedures. Seek no new requirements or cases. This comparison does not assess code or artifact quality.

> “Only the curator can see rejected entries” and “The curator can see rejected entries” differ. The second leaves everyone else's access open.

| Result | Consequence |
| --- | --- |
| Any part missing, or contradicted by a requirement, also one the change doesn't target | Name it and where agreed. Recommend `specify` even with `None`. Block dependent work as for an open product question. Never qualify it as ready |
| Equivalence unclear | Say what is unclear and what depends on it |
| All parts covered | Check the activity's remaining conditions separately |

### Check technical deltas

Does the change establish, change or remove something later work has to keep technically? Before you recommend work that depends on it, check that:

- the deltas under `specs/technical/` of the change hold it,
- `design.md` records for each added or changed requirement what was examined in existing software and what that showed, or how it was established that nothing lies in scope. A mere rewording needs no record,
- the design is complete: `None` under `Open Questions`, no significant decision missing, and the deltas fit.

Name what is missing and recommend `design`, whatever `Open Questions` says. Don't call the dependent work ready. A choice confined to this change needs no delta.

### Find the living requirements that apply

Requirements in `specs/`, product and technical, bind a change also where it didn't write them, doesn't name them or touches them only indirectly.

1. Run `python3 <path to hive.py> overview <name>`. It lists every specification with title and `Purpose`, with the change and prerequisites applied, and judges nothing. Without the script, read titles and Purposes from the files.
2. Exclude a specification or requirement only when it is reasonably established that it doesn't apply. If it's unclear whether the change is concerned, look at its artifacts and, where needed, the code. If title and `Purpose` don't settle it, go into the specification: the names of its requirements with `overview <name> --names <specification> …`, then the statements that could apply and, where needed, their scenarios and the rules they cite as binding. Stop at each requirement once it's settled. If it stays materially unclear, say so and what depends on it.
3. Read what applies with `python3 <path to hive.py> project <name> <specification>`, including scenarios and rules it cites as binding.

If a design decision or a task departs from a technical requirement that applies, report it with where it stands. Recommend `design` for a decision and `plan` for a task, and block dependent work as for an open question. If only a changed technical requirement would resolve it, say exactly that. Neither kind outranks the other. Record nothing.

Don't go through the software for departures. If you come across one that has nothing to do with the change, name what departs, where, and that `fix` fits.

## Relationships between changes

- **Dependencies.** Follow `status` through declarations in `idea.md` and individual delta operations. Report cycles. Name each prerequisite, what it needs next and who waits. Implementation waits until it is built and verified. Consolidation waits until it is consolidated.
- **Overlap.** Deltas targeting the same specification overlap. Report overlaps from `status`. If conflict analysis is outside scope, say it remains unchecked.
- **Conflict.** To judge one, first read [specification-format.md](../../docs/specification-format.md). Compare operations and affected requirements. If unavailable, report the gap and leave the conflict undecided. Identify requirements by title and meaning, never ID alone.
- **Stale assumptions.** Report deltas that no longer fit. When relevant, check Git history even for a fitting delta. Did its target specification or a prerequisite delta change since it was written?

## Requests without artifacts

| Need | Hive skill |
| --- | --- |
| Shape an idea or assess its worth | `explore` |
| Add or change behavior or a technical requirement, or make a technical change | `specify`, then `design` for the technical side |
| Restore something that should already work | `fix` |
| Document existing behavior before or without changing it | `bootstrap` |
| Transfer what the team already works by: specifications from another format or framework, or technical rules its documents already state as binding | `migrate` |
| Bring older Hive files up to date | `upgrade` |
| Learn from a correction, lesson or repeated mistake | `improve` |

When several fit, explain the distinction and let the user choose.

## Complete

Lead with what matters for the question. For one change, give a short handover. Check that the answer covers the following.

- [ ] What is settled, outstanding or uncertain, with confirmed and apparent progress separate.
- [ ] What blocks what, how to unblock it and what can proceed independently.
- [ ] Every available activity and skill, new or resumed. For unfinished work, say what remains and where its log says to resume.
- [ ] Where justified, one recommended next step, why, prerequisites and how to start a new session with the skill and change. Otherwise explain what the choice depends on.

Stop after the recommendation. Avoid a second offer that makes a short answer ambiguous. Silence or ambiguity settles nothing. Only when the user clearly asks to proceed, continue in this session under the chosen skill.

## When the session stops early

Keep nothing. Read the files again next time.

## Not part of this activity

- Correcting artifacts. Report problems.
- Performing another activity or maintaining a status, registry, backlog or log.
