---
name: upgrade
description: Upgrade of a project's Hive files - brings the existing living specifications and delta specifications into the format the installed Hive works with, with the same meaning, the same IDs and the work in progress kept. Use after an update of Hive or a merge of older files, or when Hive's script reports specifications without IDs or references by title and path.
---

# Hive: upgrade

Convert living specifications and pending deltas to the installed Hive format. Preserve meaning, IDs and work in progress. Use `migrate` for other frameworks.

## Who is working

**Nobody leads.** Read no persona at the start. Hive's script handles what the files settle. Read the sentences it cannot decide.

If conversion would require deciding behavior, read [Priya (Product Owner)](../../docs/personas/priya.md) in full to frame it. If unavailable, say so. Never reconstruct her definition.

## What holds throughout

- **Format only.** Add missing IDs and IDs after titles or paths that refer to elements. Never alter existing IDs, even damaged ones. No rewording, cleanup, moves, splits, merges or improvement proposals.
- **No guesses.** Matching words alone establish neither a reference nor an ordinary mention. If conversion requires deciding behavior, leave the affected work untouched. Explain what's open for `specify`.
- **Only the script writes the conversion**, in one operation. Never edit specifications or deltas manually or invent IDs. Preserve all other documents, including `idea.md`, `design.md` and `tasks.md` with ticks and evidence.
- **Approval covers exactly the conversion shown**, identified by its fingerprint. Change no project files before approval. Silence, postponement and unclear replies grant none.
- **Use the files**, even after skipped updates. Read or write no version stamp or upgrade history.
- Say “up to date” only about format and only if the script finds nothing in an earlier format. This proves neither correctness nor completion.

## Start

From the project root run [hive.py](../../scripts/hive.py) as `python3 <path to hive.py> <command>`. If the script cannot run, tell the user immediately and convert nothing.

Run `upgrade`. Always report each remaining item and what it needs.

- Nothing convertible now? Say so and stop. Read no specifications for references, ask nothing and change nothing.
- Otherwise prepare the conversion. None of the following blocks other safe conversions.

| Script reports | Leave untouched and explain |
| --- | --- |
| Unresolved title and path | Name the reference and cause. Once resolved, the next run converts it |
| Earlier delta modifying, renaming or removing | Name the change. `specify` defines it again against current specifications. Its original starting point is missing. Never reconstruct from current files or Git |
| Specification of a unit staged in `changes/.<name>.hive-migrate/` | Name specification and unit. `migrate` settles it before the next conversion. Never finish, withdraw, clean up or suggest bypassing the unit |
| Unrecognized form | Report it separately. It doesn't count as an earlier format |

Damaged IDs, unfinished drafts and missing rationales alone never trigger conversion.

## Prepare the conversion

1. Run `upgrade --prepare <file>` with a file you name outside the project, e.g. in a temporary directory. The script draws IDs, resolves title-and-path references and lists possible references (title or path alone) in that file.
2. Read every listed occurrence in its sentence in the specification or delta. For each settled place, set `answer` in the preparation file to a listed ID or `leave as written`.

   | Meaning | Answer |
   | --- | --- |
   | Refers to or relies on an element, e.g. “refused as `Room taken` says” | Element ID |
   | Relies on a whole specification, e.g. “within the limits of `specs/product/booking/limits.md`” | Specification ID |
   | Ordinary mention or file location, e.g. “section `Cancellation` of the handbook” | `leave as written` |
   | Reference to an element no longer under that title, e.g. “as `Late arrival` in `specs/product/booking/stays.md` says” when that title is gone | `leave as written`. Never substitute the specification ID. Report the place because the script cannot rediscover it |

   Reuse an answer only for the same meaning and target. Identical sentences can differ in context.
3. For uncertainty, check specifications and project documents first. Ask only what remains. Make answers possible without looking anything up. Give the sentence, possible target, its meaning and the consequences. Ask consequential questions singly, simple ones together. Accept “leave as written”.

   > The guest rules say “Bookings end as `Closing time` describes”. The requirement *Closing time* closes rooms at 22:00. The handbook has a section of that name too. Do you mean the requirement? If so, I'll link it. Otherwise I'll leave the sentence unchanged.

4. Once every place is settled, repeat `upgrade --prepare <file>` with the same file. The script checks that exactly the intended additions appear in the right places, name the intended targets and preserve delta fit. On any fault, report it and write nothing. Otherwise keep the summary and fingerprint.

## Show the conversion

Give one summary in proportion to the project, before writing.

- Reason, affected specifications and changes, and what pending issues become visible or resolve.
- Counts of heading IDs and title-and-path references, by file if useful. Give detail on request.
- Each reference settled by reading, with sentence, intended element and addition.
- Uncommitted work in affected files from version control (`git status` for Git), or say when unknown. Preserve it. No commit required or made.
- What stays untouched and needs attention. For drafts, say in one sentence that upgrade completes none and `assign <change>` does.
- For new heading IDs, count potentially affected links from other documents. Name files and search scope. Report possible effects only. Never assert that a link is broken or edit it here.
- For new element IDs, mention any known conversion elsewhere first. Independent conversions assign different IDs. Recommend converting shared work once, bringing that conversion to other branches, then converting branch-specific work there. Never search branches for this.

Ask only for approval. If the user explicitly waived this question at the start, show the same summary and proceed. This delegates no unresolved reference or behavior decision. On refusal or postponement, delete the preparation file and leave the project unchanged.

## Write and verify

1. Run `upgrade --write <file> --prepared <fingerprint>` with the approved fingerprint. The script writes all files or none and removes the preparation file on success.
2. If changed files prevent writing, nothing was overwritten. Prepare again with the same file and settle open places. Reuse approval only if the script confirms identical files and additions. Otherwise show differences and ask again before writing.
3. After writing, run `validate` on the whole collection and `upgrade` again. Report all unexpected results.

## Complete

Finish after writing and checking, when nothing can be converted, or when the user declines. Report briefly as applicable.

- [ ] Converted files and additions, nothing committed. If no write, no files changed.
- [ ] Every remaining item and next step. Partial conversion leaves the project out of date.
- [ ] Each pending change after conversion. Distinguish continued fit, changed result with cause, previously unassessable and now fitting, or previously unassessable with a problem. Attribute earlier problems only with script or file evidence. Say when cause is unknown.
- [ ] If you settled references by reading, explain that verification confirms insertion as intended. It cannot prove your interpretation correct. Otherwise omit this.
- [ ] Unknown or missing IDs after separate branch conversions. Report script findings. Reconciliation is outside upgrade. Never infer identity from names or prefer a branch.

Identify requirements by title and meaning, never ID alone. Name each waiting change and the skill that continues it. Start another activity only on user request, in this session under its own skill.

## When the session stops early

- **Before writing**, no conversion occurred. Another run rediscovers the need. Only to save otherwise lost user answers, keep `changes/<name>.hive-upgrade.log.md` per [session-log.md](../../docs/session-log.md). Never depend on it. Delete it at completion.
- **Interrupted write** may leave partial conversion. Rerun `upgrade` for what remains detectable. It cannot rediscover places settled only by reading. Never claim they all converted.

## Not part of this activity

- Deciding or correcting behavior or redefining changes (`specify`).
- Completing drafts (`assign <change>`) or updating the plugin.
- Fixing links from other documents unless requested as a separate task.
