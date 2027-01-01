---
name: review
description: Independent review of a change - reviewers with a fresh context assess its product definition, technical design, implementation plan, implementation, or the change as a whole, and their findings are settled with the user. Use when an unbiased second look at a work product is wanted before going on.
---

# Hive: review

Review a change, one work product or consistency across several. Settle every finding with the user. “Nothing to change” is a valid result.

## Who is working

**Nobody leads.** Read no persona at the start. Select reviewers, brief them and bring their findings together. Never add or drop findings.

- Each reviewer works as a persona in a separate agent with fresh context. No reviewer may have seen the discussion behind the work. An agent inheriting this conversation lacks independence. A fresh Diego can review Diego's work.
- On selection read each reviewer's definition in `../../docs/personas/`. Give each agent its full definition as text. If unreadable, say which and why. Never reconstruct it.

## What holds throughout

- Review is optional. Leave no review file or approval status. Reviewers never edit the work. Change nothing under review before presenting findings.
- **The user decides what to do and when, finding by finding.** Grouping authorizes nothing. Silence or ambiguity settles nothing. Even on deferral, record confirmed findings. Never leave a confirmed failure marked passed.
- **Record work without doing it.** No code changes, redesign, replanning or decisions on behavior, design or plan. Reopen required decisions under `Open Questions` in the responsible artifact, replacing `None`. Block dependent work until the responsible activity resolves them.
- Specifications alone state behavior and lasting technical requirements. A rule needs a user decision, established project knowledge or a necessary consequence of either. Accepting work based on a rule leaves the rule itself unsettled unless established separately.
- **Use actual evidence.** Treat the producer's evidence as a claim. It holds only while nothing relevant has changed and no rerun contradicts it. Attribute reviewer reports. Limit your own claims to what you checked. State established facts plainly.

## Establish scope

1. Use the named change or look in `changes/`. Ask if several fit. Read no session logs except `hive-review.log.md` when resuming interrupted settlement. Share no logs, even that one.
2. Use the user's subject or recommend one based on progress, usually the last completed work product needed next. If `Open Questions` lists questions, tell the user the work is unfinished and review it accordingly.
3. From the project root run `python3 <path to hive.py> status <name>` with [hive.py](../../scripts/hive.py) for dependencies. Report script unavailability, missing specification IDs (delta checks wait for Hive's `upgrade` skill) or partial migration units. Continue reading without relying on partial units.

| Subject | Review | Compare with | Suggested reviewers |
| --- | --- | --- | --- |
| Product definition | `idea.md` and product deltas, also what is missing. Outstanding technical work alone is no gap in it | Living product requirements that apply, overlapping pending changes and prerequisites, project business knowledge | Tilda, Cora |
| Technical design | `design.md`, technical deltas and the examination of existing software recorded for them, also what is missing | `idea.md`, product deltas, living technical requirements that apply, project guides, architecture, code and prerequisite designs | Diego, Tilda |
| Implementation plan | `tasks.md` | Deltas, `design.md`, living requirements of both kinds that apply, project testing and verification conventions | Tilda, Anders |
| Implementation | This change's code and tests | Deltas, living requirements of both kinds that apply, `design.md`, `tasks.md` including evidence, project guides and conventions | Tilda, Diego |
| Whole change or consistency | Artifacts and code together | Each other, living requirements of both kinds that apply and applicable authoritative project knowledge | By scope |

**Which living requirements apply, each reviewer establishes independently,** also those the change didn't write. A requirement the work missed is easily missing from your list too. Settle only which kinds count, as the table says. Select no specification or requirement for them.

### Attribute code before reviewing it

For implementation and whole-change reviews, trace tasks, design and specifications to code, commits and modifications. Use Git history and other project evidence. Exclude work you cannot reliably attribute.

> An uncommitted edit in a target file could belong to another change, a defect correction or the user. Its presence proves no connection.

When attribution is uncertain, say with the findings what was reviewed and what could not be attributed. Never claim full coverage then.

### Select reviewers

- Choose by scope, complexity, risk and who is likely to find a real problem. For a whole change choose from its contents instead of combining defaults.
- Include Anders for implementation involving significant architectural changes, system boundaries, security or other significant technical decisions.
- The user may choose, add or exclude reviewers.

| Reviewer | Focus |
| --- | --- |
| Tilda (Tester) | Missing scenarios, contradictions and edge cases in the definition. Failure conditions and verifiability in design. Whether tasks and checks cover specifications. Implementation correctness, coverage, regressions and validity of evidence |
| Cora (Customer) | Whether the definition solves the real problem in actual use |
| Diego (Developer) | Simple, feasible design within conventions. Code quality, readability, avoidable complexity, conventions and established patterns |
| Anders (Architect) | Tasks against design. Architectural integrity, boundaries, maintainability, security and adherence to technical decisions |
| Priya (Product Owner) | In whole-change reviews where needed, whether later work delivers agreed behavior and scope |

## Run the review

### If no separate fresh agent can start

- If this session neither produced the work nor followed its discussion, review here sequentially under the same instructions. Tell the user the reviewers ran here and lacked independence from each other.
- Otherwise explain why review here would lack independence and recommend `review` in a fresh session. If the user still wants it here, review sequentially under the same instructions. Disclose the lack of independence with the findings.
- In both cases establish the living requirements that apply yourself, as the instructions say.

### Announce before starting any reviewer

**Always send a user-visible message first**, even without anyone there to answer. In two or three short sentences name the subject, inclusions, exclusions and reviewers. Internal reasoning or a later report never counts.

Ask no approval. Once scope is sufficiently established, start immediately after the message in the same turn. Adjust if the user requests it.

### Brief each reviewer

Use separate fresh agents where available. Keep findings hidden from other reviewers. Run in parallel where supported. If checks would interfere through a database, port, build output or working tree, use project-supported isolation or run those reviewers sequentially.

Give each agent exactly these items.

1. Its full persona text.
2. Subject, files, attributable code if applicable and what the work must agree with from the table. For living requirements give the kinds that count, the name of the change and the location of [hive.py](../../scripts/hive.py). Name no specification or requirement as applying.
3. Only when specifications are involved, the location of [specification-format.md](../../docs/specification-format.md) and instructions to read it first in full.
4. The complete instructions below.

Omit discussion summaries, reasons, rejected alternatives, opinions, expected results and anybody's judgment of which living requirements apply, yours or another reviewer's.

### Reviewer's instructions

> Review the named work as the persona above. You took no part in producing it and know nothing of the discussion. Judge what is there.
>
> **Understand the change in `changes/<name>/`.**
>
> - `idea.md` gives purpose, scope and exclusions.
> - Read deltas under its `specs/` with the living specifications they target under the project's `specs/`. Those under `product/` state behavior and belong to the product definition. Those under `technical/` state what later work has to keep technically and belong to the design. Only specifications state either. Behavior or a lasting technical obligation stated only elsewhere, or built without a covering requirement, is a gap. A technical choice confined to this change is none.
> - `design.md` holds technical decisions. For each technical requirement the change adds or changes, more than in wording, it has to record what was examined in existing software and what that showed, or how it was established that nothing lies in scope. `None` doesn't replace that record. `tasks.md` gives work with `Verify:` per task and `Evidence:` on completion. `None` under `Open Questions` merely claims nothing is open.
>
> **Establish yourself which living requirements apply** before you judge anything they could govern. They bind the work also where the change didn't write them, doesn't name them or touches them only indirectly.
>
> 1. From the project root run `python3 <path to hive.py> overview <change>`, with `--kind product` or `--kind technical` if only one kind counts. It lists every specification with title and `Purpose`, with the change carried out, and judges nothing. Without the script, read titles and Purposes from the files and say so.
> 2. Exclude a specification or requirement only when it is reasonably established that it doesn't apply.
>    - Unclear whether the work is concerned? Look at the work and the code. Assess again when what you find can change the answer.
>    - Title and `Purpose` don't settle it, e.g. they state only a goal? Go into the specification: the names of its requirements with `overview <change> --names <specification> …`, then the statements that could apply and, where needed, their scenarios and the rules they cite as binding. Stop at each requirement once it's settled.
>    - Still materially unclear? Report it as an open question about that requirement.
> 3. Read what applies with `project <change> <specification>`, including scenarios and rules it cites as binding.
>
> Hold the work and what it affects in components it doesn't change against these requirements. A departure is a defect, also one stated openly or found in the code the work was modeled on. For a plan or an implementation, its checks have to show conformance for everything the work adds, and for all software within the scope of a requirement the change adds or changes, untouched parts included: a check that would fail on a departure, or an inspection, named as one, where none can be run and no executable check is required. Don't go through the rest of the software. If you come across a departure there, list it apart from the findings. Make it a finding if the work rests on it or it affects the work's assumptions, evidence or correctness.
>
> **Read and verify.**
>
> - Read every supplied document, the work and its comparison sources fully. For living specifications the section above says how far. Use a separate call per document, in parallel where possible, to avoid truncation. Read on after any cutoff. If full reading fails, report the gap instead of a dependent review. Never reconstruct missing text.
> - Find project knowledge yourself. Start from agent instructions (`AGENTS.md` or equivalent). Follow their references and read applicable guides and conventions. Never read `*.log.md`.
> - Leave the work untouched. You may run tests, builds and checks. Remove their outputs and leave the project as found.
> - Verify checkable claims. Treat recorded evidence as a claim. Where material, run the complete relevant check yourself and read its result. Partial, unrelated or pre-change runs prove nothing here.
> - State only facts read, tested or soundly derived here, limited to the scope examined. Label unproven causes and effects as suspicions. Verify tools and libraries against the installed version or try them.
> - If a material check costs too much, explain what it would show and the consequences of leaving it open.
>
> **Report findings.** Apply your persona's perspective to this subject. Look beyond rule violations for missing requirements, edge cases, conflicting assumptions, architectural weaknesses, security concerns, inadequate verification and other material gaps.
>
> Include all of the following for each finding.
>
> - Kind — **defect** (wrong or inconsistent with an obligation), **open question** (missing or undecided point needing a decision), or **suggestion** (improvement without an error). Preferences are suggestions.
> - Location — file and section, requirement, scenario or code location.
> - Problem or omission.
> - Basis — relevant requirement, scenario, decision, guide, convention or why the gap matters.
> - Evidence for and against.
> - What would settle it.
>
> Invent nothing. Say if nothing needs changing. End with what you examined, personally checked and left out. Claim only files you opened. Say “all of `src/`” only if you read every file there. Otherwise list the files.

## Check and present findings

1. **Verify each basis yourself.**
   - Confirm cited locations support the report. Check comparisons with code or tests. Look up tool or library behavior in the installed version or try it.
   - Claim only what you checked. Keep unconfirmed findings labeled as such. Explain what would settle each and the consequences while open.
2. **Merge duplicates.** Keep every contributor and both views on any disagreement. Add and drop nothing.
3. **Order by impact** on users, business or completion. An undecided behavior may outweigh a small defect. Put suggestions last.
4. **Present each finding together** so the user can assess it without opening code.
   - Everyone who raised it as `Name (Role)` every time.
   - Kind — violated requirement or decision, technical defect, missing or invalid evidence, undecided question or suggestion.
   - Practical consequences and evidence. For invalid evidence identify the unsupported completion claim.
   - Refer to requirements by title and substance. For each requirement, guide, rule or code location provide a clickable reference in the instructed file format, otherwise path and line.
5. Say what each reviewer examined and left out.
6. Name any departure from a living requirement that has nothing to do with this work: what departs, where, and that Hive's `fix` skill fits. Neither record nor settle it here.

## Settle findings with the user

Only after presentation, discuss substantial decisions separately. You may group independent, evident corrections.

| Finding | Action |
| --- | --- |
| Incorrect or unsubstantiated finding | Dismiss without record or edits |
| Unwanted suggestion | Dismiss without record or edits |
| Accepted suggestion | Record as work |
| Confirmed defect, contradiction or gap | Record even if deferred |
| Evidence shown invalid | Untick the task and replace `Evidence:` with `Reopened: <date>, <by what>`. Likewise replace affected `Verification` entries in `idea.md`, even if deferred |

### Record only established reasons

Later work treats a rule in a task, `Verify:` or any entry as agreed. Give the actual basis (requirement, decision, guide, convention or technical fact). Never justify work with an unsettled behavioral rule, even if the user accepts the work.

- If the change needs the rule, open the question in `idea.md`.
- Otherwise mention the rule as a suggestion or possible later change. Record nothing about it. Block nothing. Omit work lacking any other basis.

### Route each result

| Need | Where and how |
| --- | --- |
| Evident artifact correction | Correct that artifact directly. What a delta requires is no such correction |
| Decision needed by the change | Reopen the activity with a question under `Open Questions` replacing `None`. Use `idea.md` for behavior and product deltas, `design.md` for technical choices and for technical deltas or a record of the examination that are missing or need revision, or `tasks.md` for planning. Create a missing `design.md`. No task replaces a technical delta |
| Work that cannot keep to a living requirement that applies, with no alternative that needs no significant technical decision | Read [requirement-conflict.md](../../docs/requirement-conflict.md) in full and record it as it says. If unavailable, report that and leave the finding unsettled |
| Code work | In `tasks.md` write `- [ ] <n>. <what is done>` with an indented `- Verify: <how it is shown to be done>`. Reopen affected ticked tasks |
| Better project knowledge | Entry under `Findings` in the relevant artifact for `improve` |

**Code work without `tasks.md`**

- **Trivial step.** Add `Reopened:` under `Verification` in `idea.md`, creating the section if missing. Say what to correct and recheck, even without prior evidence. Invent none. Create no question or task list for this.
- **More work.** Create `tasks.md` with headings `# <Name>: tasks`, `## Tasks`, `## Findings` and `## Open Questions`. Add the tasks under `## Tasks`. Omit `None`. Leave completion to `plan`. Move still-relevant `Verification` evidence or `Reopened:` entries from `idea.md` to their tasks.

Trace artifact corrections through later work. Reopen decisions as questions. Reopen tasks needing repeated work or verification. Leave unaffected work alone. Explain both effects and what stays valid. Leave execution to the responsible activity. Another review requires a fresh user decision.

## Complete

- [ ] Every finding dismissed or recorded where it belongs.
- [ ] Report records and locations, dismissals and current state.
- [ ] Recommend the next skill — the activity owning a reopened artifact, `implement` for added tasks or, if nothing changed, the activity that was next before review.

Start nothing else unless the user requests continuation. Then use that activity's skill in this session.

## When the session stops early

Keep unsettled findings in `hive-review.log.md` in the change folder following [session-log.md](../../docs/session-log.md). Preserve artifact entries. Delete the log when the last finding is settled.

## Not part of this activity

- Editing before presentation.
- Approving or blocking the change.
- Reviewing work outside a change.
