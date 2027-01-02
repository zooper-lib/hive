---
name: close
description: Closing a change - consolidates a built and verified change into the living specifications and removes it, or discards a change that will not be built. Use when a change is finished and its requirements should become part of the living specifications, or when a change is abandoned.
---

# Hive: close

Close one change. Both outcomes delete `changes/<name>/`.

- **Consolidate** a built and verified change. Apply all deltas to the living specifications.
- **Discard** an abandoned change. Merge nothing.

## Who is working

**Nobody leads.** Read no persona at the start. Closing uses none. Decide nothing about behavior, design or planning. A failed check blocks closing. Send the problem to the responsible artifact.

## What holds throughout

- **Close completely or roll back.** Plan and confirm every modification before making any. On failure, restore what this closing changed. Follow “Closing is one operation” below.
- **Require explicit user decisions** on outcome, investigating findings, lasting knowledge, deleting uncommitted work and code on discard. Silence settles nothing. “Go ahead” covers only what's clear. Nobody can waive checks.
- **`Open Questions` must say `None`** for a complete artifact. Missing, empty or listing questions means incomplete. `None` records only what was known then. Check coverage and evidence independently.
- **Only specifications define what later work must keep.** Consolidation must preserve all business behavior agreed or reported as built, even in technical decisions, and every lasting technical obligation the change establishes.
  - Compare meaning, including refusals, conditions, permissions and who may learn what.
  - Exclude motivation, technical choices confined to this change and verification procedures.
- **Use actual evidence.** Check for relevant changes since it was obtained, including code, specifications, dependencies and environment. Verify consolidation by diff even after script success.
- Name requirements by title and substance. An ID alone is insufficient.

## Start either outcome

1. Use the named change or look in `changes/`. Ask if several fit. Ask which outcome if unstated. Never infer discard.
2. **Warn first about work at risk** in the change folder. Get the user's explicit decisions before closing.
   - Look for `hive-<skill>.log.md`. Each log marks a started, possibly unfinished activity. Ask whether to finish that activity first. Logs go with the folder.
   - Check for uncommitted work, including untracked files. Git preserves only commits. Identify everything kept nowhere else. The user preserves it first or authorizes deletion. A warning alone never suffices. Never commit or archive for them.
3. From the project root run `python3 <path to hive.py> <command>` with [hive.py](../../scripts/hive.py). Start with `status <name>` for this change and its prerequisites. Report blockers immediately.
   - If the script cannot run, block consolidation with deltas until it runs. If living specifications lack IDs, it also waits for the user to start `upgrade`.
   - Partial migration unit? Block changes using it.
   - Never edit `specs/` by hand.

### Findings

Read `Findings` in `idea.md`, `design.md` and `tasks.md`, even on discard.

- Present worthwhile findings. Ask the user to choose explicitly between Hive's `improve` skill first and closing without it. If `improve` first, stop without edits. With no worthwhile findings, recommend nothing.
- The choice concerns learning only. Still check departures, unfinished work and missing requirements below.

### Lasting knowledge

Independently inspect `idea.md`, every decision in `design.md` and `tasks.md` for knowledge that explicitly survives this change or binds other work. On discard, count only what holds independently of the proposal.

- Established constraints, technical ones as said below.
- Significant technical decisions later work needs to know. Include as much rationale as that work needs.
- Accepted hypotheses still in force.

For qualifying items, follow project instructions (`AGENTS.md` or equivalent) to relevant guides, architecture and conventions. Skip knowledge already there or in the resulting specifications. Most local decisions, rejected alternatives and implementation details end with the change.

**A technical rule that later work has to keep** is treated differently by outcome:

- **On consolidation** it is a requirement and belongs in the technical deltas, also when the user stated it for the whole project. No guide, agent instruction or other document takes its place. If the resulting specifications lack it, propose no document for it: the check “Requirements survive deletion” fails. If the user explicitly withdraws the rule itself, it ends with the change.
- **On discard** a rule of the proposal ends with it, and its deltas take no effect elsewhere. Only a constraint that already binds without the proposal is an item here. If nothing else records it, propose an existing guide or other project document for it and write it there once the user approves. That keeps what already binds, makes no new technical requirement and needs no other change. Wait with the discard until it is written or the user withdraws the constraint itself.

> Motivation and `Scope` alone set no precedent. Moving a helper establishes neither where helpers belong nor what its old folder may contain.

A `Findings` entry about missing or incorrect knowledge remains a finding. It never blocks closing here.

If nothing qualifies, continue. Otherwise explain each item and propose an existing home. If none fits, ask where it belongs. Introduce no new structure.

| Item | Explicit user decision required |
| --- | --- |
| Decision, reason or hypothesis | Approve recording it or let it go |
| Binding requirement or constraint | Approve recording it or explicitly withdraw or change the rule itself. Permission to delete or close is insufficient |

Wait for every decision. Include approved entries in the closing operation. Keep hypotheses marked unvalidated.

## Consolidating

### Find the living requirements that apply

The requirements in `specs/`, product and technical, bind the work of the change also where it didn't write them, doesn't name them or touches them only indirectly. Establish for yourself which apply before judging the evidence. Tasks that name some don't show that they name all.

1. Run `overview <name>`. It lists every specification with title and `Purpose`, with the change and prerequisites applied, and judges nothing.
2. Exclude a specification or requirement only when it is reasonably established that it doesn't apply.
   - Unclear whether the work is concerned? Look at the work and the code. Assess again when something new can change the answer.
   - Title and `Purpose` don't settle it, e.g. they state only a goal? Go into the specification: the names of its requirements with `overview <name> --names <specification> …`, then the statements that could apply and, where needed, their scenarios and the rules they cite as binding. Stop at each requirement once it's settled.
   - Still materially unclear? Tell the user. Record a question about that requirement, in `idea.md` for a product requirement, in `design.md` for a technical one. The check below fails.
3. Read what applies with `project <name> <specification>`, including scenarios and rules it cites as binding.

Hold only the work of this change and what it affects against them, not the rest of the software. If the script cannot run, read titles and Purposes from the files. Consolidation of deltas waits anyway.

### Check before planning any edits

Every check must pass. On failure report it, record it as below, recommend the responsible skill and stop. Consolidate and delete nothing. Never fix silently. You may correct an unambiguous delta formatting mistake directly.

**Does `What and why` say that the change documents existing behavior without changing it, and is there no `tasks.md`?** Then `bootstrap`, not `implement`, takes up each part whose conformance is not shown. Name the part. It is no discrepancy: nothing shows that the software differs there. If you find such a part without a line, add one under `Verification`: `- Reopened: <date>, conformance not shown: <requirement and part>. Only verification is outstanding`.

- [ ] **Built and verified.** Return gaps to the activity owning the incomplete artifact.
  - Require `None` under `Open Questions` in `idea.md` and, where present, `design.md` and `tasks.md`. A change may need neither optional file.
  - Require every task ticked with `Evidence:`. Any `Reopened:` fails even alongside a tick and evidence. Identify reopened tasks and recommend `implement`.
  - Without `tasks.md`, require `Verification` evidence in `idea.md`, including when documenting existing behavior without implementation. Any `Reopened:` there fails.
- [ ] **Evidence still holds.** Compare with current code and specifications, e.g. via `git log` since verification.
  - After code changes require a later run covering every check, including `Verify:` and any further check. Without a recorded run, run them all now.
  - If any fails or remains unverified, reopen the task or `Verification` entry for `implement`, or for `bootstrap` as said above.
- [ ] **Evidence covers the living requirements that apply,** also those the change didn't write.
  - For each, find the recorded check that would fail if the work, or what it affects in components it didn't change, departed from it. One case doesn't cover everything the work adds. An inspection counts where it is named as one, establishes the property and no executable check was possible or required.
  - Judge the evidence. Don't repeat the verification of the implementation. That the code looks right to you now doesn't make up for missing evidence.
  - Where evidence is missing, untick the task whose work the requirement governs and replace its `Evidence:`, or the `Verification` entry, with `Reopened: <date>, <requirement and what is not shown>` for `implement`, or for `bootstrap` as said above. If no task's work is concerned, record the gap under `Open Questions` in `tasks.md` for `plan`.
  - If the work departs from the requirement, or rests on code that does, record it the same way with what it means. If it cannot keep to the requirement and no alternative does without a significant technical decision, read [requirement-conflict.md](../../docs/requirement-conflict.md) in full and record it as it says. If unavailable, report that. The check fails either way.
- [ ] **New and changed obligations are met, of either kind.** The evidence names what lies in the agreed scope of each requirement the change adds or changes, also only through a scenario or a rule it cites as binding, and shows that all of it conforms, untouched software included.
  - If nothing lies in scope, evidence of that suffices. What design examined beforehand doesn't count. A mere rewording needs nothing. For a relaxed or removed one, look at the consequences and what still holds.
  - A known departure in scope or a part not shown fails, even if planned for later. Record it as in the check above.
- [ ] **Requirements survive deletion.** Compare each statement with the resulting specifications (`project <name>`).
  - Cover `idea.md`, each design decision, each task, `Findings` and remaining session logs.
  - Name **every** omission and contradiction. For behavior record open questions in `idea.md` for `specify`. For a lasting technical obligation, or a technical delta without the record in `design.md` of what was examined in existing software, record them in `design.md`, created if missing, for `design`.
- [ ] **No recorded departure contradicts a delta.** If `Findings` reports something different built, open a question in `idea.md` for a product delta, in `design.md` for a technical one. Recommend correcting the implementation or reconsidering the requirement on its merits through `specify` or `design`. Never adapt a delta here to match code.
- [ ] **Prerequisites consolidated.** If `status <name>` shows any dependency in `idea.md` or at an operation, wait for consolidation. Record nothing for that wait.
- [ ] **Deltas still fit.** Run `validate <name> --living`.
  - For any problem (see “Consolidation” in [specification-format.md](../../docs/specification-format.md)), open a question naming the specification, requirement or scenario. If only technical work is needed to resolve it, in `design.md` for `design`. Otherwise or in doubt, in `idea.md` for `specify`.
  - For stale starting points include expected and actual state. Never renew them here.

### Plan consolidation

- Use `consolidate <name> --dry-run` for target files and `project <name>` for resulting content. Include creation and deletion of specifications.
- Plan to remove fulfilled dependencies and check effects on pending changes below. Then follow “Closing is one operation”.

## Discarding

Discard requires the user's explicit decision and the shared findings and knowledge checks. It needs no finished or verified implementation.

Identify the change's code and its effects from artifacts, code and Git history. Establish which requirements remain and apply to it, product and technical, without the discarded deltas: [as for consolidation](#find-the-living-requirements-that-apply), but with `overview` and no change named, reading from `specs/`. Present the applicable options and settle each with the user. Never silently revert code or leave business behavior without its delta. Reporting a gap cannot authorize it.

| Code | User options |
| --- | --- |
| Technical improvement, shown to preserve behavior and to be compatible with every remaining requirement, indirect effects included | Keep or remove. Keeping it establishes no requirement and no duty to keep the choice |
| Partial work shown to be the same, e.g. unused code | Keep or remove. Say what remains |
| New or changed business behavior, a conflict with a remaining requirement of either kind, or compatibility that cannot be established | Keep through a regular change or authorize removal as below |

- **Keep it.** Retain the change or first transfer the affected behavior or obligation, delta, implementation and outstanding work to another regular change, through `specify` or, for technical requirements, `design`. Discard only the remainder.
- **Remove it.** If you cannot reliably identify or cleanly undo it, explain why and stop. Plan authorized reversal to match living specifications. Verify removal during closing with an actual check that could fail.

Plan for lost dependencies and effects of code removal below. Then follow “Closing is one operation”. Never merge into `specs/`.

## Plan effects on pending changes

Prepare these edits now. Apply them only in the closing operation.

### Declared dependencies

- **Consolidate.** The dependency is fulfilled.
- **Discard.** For each dependent change identify lost behavior its delta assumed, technical decisions, work and evidence relying on discarded work. **Record each loss before removing the dependency**, using questions or reopened tasks below.
- **Both.** Remove the entry under `Depends on` in each dependent `idea.md`. Remove IDs of this change's operations from each `**Depends on:**` line. Delete the line only when its last ID goes.

### Other effects

1. Start from behavior actually changing in living specifications, or code removal on discard. Use `related <name> --term <word>` with shared word stems (`delet` finds “delete”, “deleted” and “deletion”). It shows matches, dependents and their declarations, and deltas targeting the same specification.
2. Read matches across specifications. Check product definitions, technical decisions, tasks and evidence. For deltas targeting changed specifications, check surrounding assumptions even if validation passes. Skip unrelated changes naming none of it. Say which you examined.
3. Leave valid work intact. Report unconfirmed effects without reopening. Include only demonstrated losses in the closing operation.

| What no longer holds | Record in the responsible artifact |
| --- | --- |
| Decision needs reconsideration | Open question under `Open Questions`, replacing `None` |
| Work or verification needs repeating | Untick the task. Replace `Evidence:` with `Reopened: <date>, <by what>` |

## Closing is one operation

Records of failed checks above stand independently and survive any rollback. For both outcomes perform these phases in order.

1. **Plan all modifications.** Identify every creation, edit and deletion and the resulting content. Include approved knowledge, affected changes, any code reversal, specifications and the entire change folder.
2. **Confirm feasibility.** Check that each target file and section exists where expected and that all decisions are settled.
3. **Preserve current contents** of every file to modify or delete outside `specs/`, including uncommitted edits.
4. **Apply and verify.** Leave the change folder intact.
   - Handle edits outside `specs/` manually first. On discard update other changes before carrying out the code decision.
   - For consolidation with deltas run `consolidate <name> --keep`. The script applies all deltas or none, touches only `specs/` in the project and restores it on failure or interruption. Note the reported folder outside the project holding prior contents.
   - [ ] Approved knowledge and only intended dependency removals, questions and reopenings are in place.
   - [ ] On discard the agreed code remains or was removed. The required removal check passed.
   - [ ] For consolidation with deltas the script reports completion of every operation and verification of its writes.
   - [ ] On consolidation the Git diff of `specs/` shows exactly the deltas. Untargeted specifications are untouched.
5. **Delete last.** Only after all applicable checks pass, delete `changes/<name>/` and all contents. Archive nothing. Only once the change folder is gone, delete the script's backup folder in a separate command.

### On any modification or verification failure

- Restore every file this closing modified or deleted outside `specs/` from step 3. Remove files it created. Preserve prior edits and unrelated work exactly. Never discard work through Git (checkout, restore, reset, stash or clean).
- If this closing consolidated, restore `specs/` **only** through `consolidate <name> --put-back <folder>`. It requires each specification still as consolidated. Never restore by hand, even from the saved files.
- If refused or unsuccessful, leave `specs/` and the backup folder alone. Still restore the other files. Report incomplete recovery below.
- Report what failed. Say nothing was closed only after establishing that every modification was undone.

## Complete

Report one outcome and what lasting knowledge was written where.

| Outcome | Include |
| --- | --- |
| Consolidated | Specifications and how they changed, dependencies resolved, changes examined, reopenings and reasons, unconfirmed effects. The result awaits Git diff review and commit as the project and user direct |
| Discarded | Deletions, losses recorded in dependent changes, code decision and what remains |
| Nothing changed | Failed check or step, where recorded, responsible skill and any completed rollback |
| Not closed, and not everything put back | Failure, what was restored, which specifications still hold the consolidation and why the script did not restore them, anything unverified and the backup folder's location. Never claim nothing changed or full recovery |

Name any departure from a living requirement you came across that has nothing to do with the change: what departs, where, and that Hive's `fix` skill fits. Neither correct nor record it.

Mention next work only when it follows from closing. Say only what files show. Resolving a dependency alone establishes no readiness. Read remaining needs from the dependent change itself. Start no other skill unless the user requests continuation. Then use that activity's skill in this session.

## When the session stops early

Keep no session log. Nothing changes before the complete plan is confirmed. Failed check records stay. Restart closing from the beginning.

## Not part of this activity

- Deciding behavior or technical requirements, or adjusting deltas to fit (`specify`, `design`).
- Repeating implementation or verification work (`implement`, or `bootstrap` for existing behavior as said above).
- Investigating findings (`improve`).
- Discarding an idea in `ideas/` (`explore`).
- Editing Hive's own files, even on request. Offer a report for Hive's repository instead.
