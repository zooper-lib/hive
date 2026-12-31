---
name: plan
description: Implementation planning for a change - turns the agreed behavior and technical decisions into ordered, verifiable tasks, as tasks.md. Use when a change is ready to be broken down into implementation and verification work, or to continue or reopen a change's plan.
metadata:
  hive-lead: Diego
---

# Hive: plan

Write ordered, verifiable tasks in `changes/<name>/tasks.md`. Skip the file if building and verifying the change takes one trivial step.

## Who is working

**Diego (Developer) leads.** Work as Diego with Tilda (Tester) on every plan. Read both definitions now, in full: [Diego](../../docs/personas/diego.md), [Tilda](../../docs/personas/tilda.md).

Plan from the code. Apply both perspectives before presenting choices and before writing each task. Tilda challenges Diego where warranted.

| Side | Asks | Can change |
| --- | --- | --- |
| Diego | What can we reuse? What depends on what? When and for how long would the software stop working? Can a newcomer do this task? | Task boundaries, order, references |
| Tilda | Would this check pass if the task were not done, or done wrongly? Which requirement or scenario has no check, and which check has neither? What that worked before can this break, and which check would notice? | A `Verify:` line replaced; a task added for a regression or for the whole; a task split because it cannot be checked alone |

- For structural questions, read [Anders (Architect)](../../docs/personas/anders.md). He judges whether a design decision is needed. Leave it to design.
- Report what changed the plan and why, in the contributor's voice (`Tilda (Tester): …`). Omit introductions, agreement and staged dialogue. For material disagreements give both reasons and Diego's recommendation.
- Honor requests to include or omit personas or proceed with Diego alone.

Read other documents only at the step that names them. If a definition is unreadable, say which and why. Pause dependent work. Never reconstruct definitions or substitute another installation.

## What holds throughout

**Plan the work. Never decide behavior or design, or execute tasks.** Size the plan to the work. Record planning questions and findings in `tasks.md` as they arise. A later session has only the files.

| Point | Action |
| --- | --- |
| Settled by the user, specifications, `design.md`, guides, conventions, prior decisions, constraints, a delegated decision or a necessary consequence | Plan it. Cite the basis. Similar code alone proves no decision |
| Ordinary detail such as a field name, error code or task split | Settle it here or leave it to implementation. Don't ask |
| Missing technical decision where alternatives materially affect structure, stored data, contracts, security or reversal cost | Record the question in `design.md`. Create it if needed. Recommend `design`. No task may decide it |
| Behavior absent from or contradicted by the specifications, even in `idea.md`, `design.md` or a task | Record each gap separately in `idea.md`. Name the specification or requirement. Recommend `specify`. Plan no task for it, even a test |

Record **both** kinds of gaps when both apply. Use `Open Questions` in the responsible file, replacing `None`. Tell the user. Keep any immediate answer with its question until the responsible activity applies it. Never demand a precautionary design.

For a planning question the project cannot settle (order, prerequisites), ask it alone. Explain dependencies and recommend an answer. Keep it under `Open Questions` in `tasks.md` until answered.

Even after completion, accept only what a reply clearly covers. Silence, omissions and ambiguity decide nothing. Ask only about remaining points.

### Evidence

- In tasks, findings and reports, state facts plainly from reading, runs, sound deductions or stable knowledge. Label suspicions. Bound “no other caller” by the search.
- Before relying on a fact that could change task boundaries, order or checks, investigate what code, tests, installed versions or a small experiment can establish or narrow down at reasonable cost. Clean up. Calling it an assumption or unchecked never suffices.
- For costly or out-of-scope checks, explain purpose, effort, consequences of skipping and advice.
- State material assumptions beside affected tasks. List them under `Open Questions` in the responsible file until the user accepts them. Keep them marked unvalidated.
- Cite current support for the exact claim (file and function, command and result). Report contradictions, including outdated guides or design assumptions. Memory of tools and libraries is unverified. Check relevant details in the installed version.
- Correct earlier claims to the user. Distinguish false, unsupported but possibly true, and outdated. Identify affected tasks.
- Give requirement titles and meaning, never IDs alone. Link sources in the agent's prescribed file format where supported, otherwise give path and line.

## Where it starts

Run [hive.py](../../scripts/hive.py) from the project root as `python3 <path to hive.py> <command>`. Use the named change or find one ready for planning via `status`. Ask if several fit.

At every start, including resumption, check `status <name>` for the change and prerequisites and `validate <name>` for deltas. Report problems immediately. Apply every matching row.

| Finding | Action |
| --- | --- |
| Script unavailable | Inspect files directly. Read each delta alongside its specification and continue |
| Living specifications lack IDs | Delta checks and dependent work wait for the user to start `upgrade` |
| Partial migration | Read the unit without relying on it |
| `idea.md` lacks `Open Questions`, leaves it empty or lists questions, or a delta doesn't fit | Explain what's open and recommend `specify`. Plan only demonstrably independent work |
| Existing `design.md` lacks `Open Questions`, leaves it empty or lists questions | Same, recommending `design` |
| Prerequisite change | Check its progress. Plan on what it will provide even before it's built |

**Resuming or reopening?** Read any `tasks.md` and `hive-plan.log.md`. Orient the user so they can follow without opening files. Cover purpose, planned, completed and verified work, open points and next step with reason. Skip history and details just given.

Preserve ticked tasks and evidence unless their basis changed. Then untick only affected tasks and replace `Evidence:` with `Reopened: <date>, <by what>`.

For the first `tasks.md`, move relevant evidence and `Reopened:` lines from `Verification` in `idea.md` to their tasks.

## 1. Look

Before writing any task, read:

- `idea.md`, all of `project <name>` (specifications with the change and prerequisites applied), and any `design.md`. Without deltas, read the living specifications named in `idea.md`.
- Project agent instructions (`AGENTS.md` or equivalent), build, test and verification rules, and relevant guides.
- Current code and tests. Check design assumptions against them.

Even with `None`, examine:

1. **Each design decision and each behavioral statement in `idea.md`.** Who may do or learn what? When? What gets refused? What happens? Find each rule in a requirement or scenario in `project <name>`. Design alone can't establish behavior. Send each gap separately to `idea.md` as above.
2. **Each behavior the design leaves unaddressed**, including when there's no design. How will it be built? Plan settled work and ordinary details. Send missing significant decisions to `design.md`.

When something stays open:

- Plan only tasks whose entire scope has a basis you can cite (requirement, decision, guide or convention). In `tasks.md` under `Open Questions`, say what waits and why.
- A requirement alone doesn't settle how to build it. Would a task introduce an undecided operation, caller permission, refusal, code path, stored data or notification? Defer it however worded. Include the proposed addition in the relevant design question. Send behavior gaps to `idea.md`.
- If independence is unclear or no independent work remains, write no tasks and create no `tasks.md`.

If code differs from design assumptions and needs no new decision, follow the code and record the difference under `Findings`. Include missing or contradictory testing conventions. Findings are for closing. Keep open decisions separate.

**Done when** you can name affected files, the project check command and existing tests for this area, and have compared every design decision with the specifications.

## 2. Collect what has to be done

List privately:

- Every requirement and scenario added or changed in `project <name>`
- Every decision in `design.md`
- Checks for each behavior and the whole change, including regressions and required project checks

If building and verifying all of it takes one trivial step, tell the user, skip `tasks.md` and go to “Complete”.

**Done when** the list covers all three or no plan is needed.

## 3. Write the tasks

```markdown
# <Name>: tasks

## Tasks

- [ ] 1. <What is to be done>
  - Verify: <how this task is shown to be done>

## Findings

## Open Questions
```

Leave `Findings` empty until needed. Only `Open Questions` takes `None`.

- State the work. Point to requirements, decisions and guides without copying. Make each task executable in a fresh session.
- Group by implementation. Tasks may span requirements or split one. Each must merit a line and be small enough to complete and verify on its own. Leave the software working where possible.
- Order by execution, after dependencies including prerequisite changes. Follow project conventions on when to write tests.
- Give whole-change verification its own task, usually last.

**Before writing each `Verify:`**, apply Tilda's test. Does it show this exact result? Would it fail for omitted or incorrect work? Prefer a runnable check. Identify the test, command or request and expected response.

> “Tests pass” may hold before the task. A 200 from `POST /bookings/:id/cancel` proves nothing about availability.
>
> Verify: `npm test -- booking`, test “cancelling frees the room”. Booking the same room for the same time succeeds after cancellation.
>
> Tilda adds a regression task even though the delta never mentions reminders. `due()` in `reminders.js` reads the table cancellation updates.
>
> 5. Run the reminder job against a cancelled booking. Verify: test “no reminder for a cancelled booking”.

**Done when** tasks cover step 2 and every task has a `Verify:` line that passes Tilda's test.

## 4. Walk the plan

Check each item against the files.

| Take | Ask |
| --- | --- |
| Each requirement and scenario | Which task builds it, and which check shows exactly this scenario or, where a requirement has none, what its statement requires? |
| Each decision in `design.md` | Which task carries it out? |
| Each task | Does it depend on a later task? Can a fresh session do it? Does it introduce unspecified behavior or a significant decision missing from `design.md`? |
| Each `Verify:` line | Would it pass with the task undone? Which requirement or scenario holds what it checks? A check of a refusal, a condition or what somebody learns that no requirement states explicitly and no scenario holds is behavior the specifications lack, also when `design.md` decides it; one such find does not end the search |

Correct the plan or send gaps back under “What holds throughout”.

**Done when** every row is answered for every item. Discard working notes.

## Complete

For a change needing a plan, check the files before marking it complete.

- [ ] Carrying out the tasks would meet every requirement and scenario, apply each design decision and verify each behavior and the whole.
- [ ] Tasks reference specifications, design and guides without copying.
- [ ] No questions remain in `idea.md`, `design.md` or the plan.

Only then write `None` under `Open Questions` in `tasks.md`. Leave boxes unchanged.

Report in proportion to the work:

- How you divided it and why, what's easy or harder than expected and why, where you followed code over design assumptions
- Tilda's material changes, checks requiring judgment and remaining unvalidated assumptions
- Any unrelated defect noticed in passing. Neither fix nor record it
- Next step, reason and how to start in a new session

Recommend work only where its prerequisites hold. With open questions, distinguish independent tasks from blocked ones.

| State | Next skill |
| --- | --- |
| Reopened `idea.md` or `design.md` | `specify` or `design` respectively |
| Unanswered planning question | Continue `plan` |
| Available unticked tasks or a trivial change without a plan | `implement` |
| Nothing open, all tasks ticked with valid evidence | `close` |

Flag prerequisites to build or close first. Independent `review` is always optional.

Stop after naming the next step. Avoid competing offers that make a short answer ambiguous. Only on the user's instruction, continue in this session with the requested activity's skill.

## When the session stops early

Keep tasks and open points in `tasks.md`. Only for an interrupted substantial plan, save needed context that fits no artifact (e.g. a discarded task split) in `hive-plan.log.md` in the change folder. Follow [session-log.md](../../docs/session-log.md). Delete the log on completion.

## Not part of this activity

- `implement` builds, ticks tasks and records evidence.
- `design` makes technical decisions.
- `specify` defines and changes behavior.
