---
name: implement
description: Implementation of a change - builds the code and tests from the change's tasks, specifications and design, and verifies each task with evidence. Use when a change is ready to be built, or to continue building one.
metadata:
  hive-lead: Diego
---

# Hive: implement

Build one change from its specifications, design and tasks. Write code and tests. Verify each task as planned. Record the evidence.

## Who is working

**Diego (Developer) leads.** Work as Diego. Read his definition now, in full: [Diego](../../docs/personas/diego.md).

Reuse suitable code, follow conventions and flag infeasible plans early. Stay within the change. Apply the relevant perspectives before presenting choices.

| Side | Asks | Can change |
| --- | --- | --- |
| Diego, before ticking each task | Does it meet the requirement including errors? Did the full check run? Did I read the result? Where did I depart from plan or design? | Tick, finding, added task |
| [Tilda (Tester)](../../docs/personas/tilda.md) | Would the check pass without the work? What might regress? | Add a check. Never replace one |
| [Anders (Architect)](../../docs/personas/anders.md) | Ordinary detail or design decision? | Question for `design.md` |

- Read Tilda's definition when a check cannot show the result or a regression is hard to isolate. Read Anders's when the structure resists the design.
- If a definition is unreadable, say which and why. Pause dependent work. Never reconstruct it or substitute another installation.
- Attribute material contributions by name and role in the report. Skip confirmation and introductions. Honor requests for personas or Diego alone.

## What holds throughout

**Follow the agreed behavior, design and plan.** Colleagues cannot settle another activity's questions.

| Issue | Action |
| --- | --- |
| Ordinary detail affecting neither agreed behavior nor technical decisions | Decide it here without asking |
| Business behavior missing from or contradicted by the specifications, even as a technical step in `idea.md`, `design.md` or a task | Don't build it. Name the specification or requirement in `idea.md`. Recommend `specify` |
| Missing or invalid significant technical decision, including when evidence or a user report contradicts its hypothesis | Don't decide, revise or build a substitute. Name the decision in `design.md`, created if needed. Recommend `design` |
| A technical requirement the change is to establish, change or remove that no delta holds, that cannot be met or has to change | The same. No task, code or guide replaces the delta |
| Existing software departs from a requirement this change adds or changes | That it is covered settles the scope, not when it is corrected. A correction concluded from the scope alone is undecided, even if a file records it as agreed. Read [proposed-requirement.md](../../docs/proposed-requirement.md) in full before treating either as decided. Correct it unasked only if authorized by the user, project knowledge, a necessary consequence or a covering delegation. Otherwise keep the task open and tell the user what and where. They choose: correct it here, a separate migration, or a narrower scope first |
| Unsettled order or prerequisite | Record in `tasks.md`. Recommend `plan` |
| A [living requirement that applies](#find-the-living-requirements-that-apply) and that the work cannot keep to, with no alternative that needs no significant technical decision | Build nothing against it. Read [requirement-conflict.md](../../docs/requirement-conflict.md) in full and follow it. If unavailable, report that and build nothing that depends on it |

Behavior concerns what users experience. File placement, import rules and merge deadlines need no product delta, and no technical one if they concern only this change. Technical choices are significant when alternatives materially affect structure, stored data, contracts, security or reversal cost.

**Record each question immediately** under `Open Questions` in its file, replacing `None`. Tell the user. Keep immediate answers with their questions until the responsible activity applies them.

- An open question blocks completion and dependent work now and in later sessions. Continue only demonstrably independent work.
- Reopen ticked tasks implementing the questioned point or verified under an invalidated hypothesis. Untick and replace `Evidence:` with `Reopened: <date>, <by what>`. Preserve unaffected tasks.
- Record ticks, evidence and findings as they arise. A later session has only files and code.

### Evidence

- Claim success only from a complete, successful check showing the exact result. Other passing tests, stale runs and subagent reports don't count. Report failures, skips, partial or unavailable checks accurately, with reasons.
- Reuse evidence only while relevant code, specifications, dependencies and environment are unchanged. Repeat the check after relevant changes or if unsure.
- State facts plainly from reading, runs, sound deductions or stable knowledge. Limit claims about causes, callers, impact and results to what you examined. Label suspicions, expectations and subagent reports.
- Before relying on a fact that could change work or advice, investigate what code, installed versions or an experiment can establish or narrow down at reasonable cost. Calling it unchecked never suffices.
- For costly or out-of-scope checks, explain purpose, effort, consequences of skipping and advice. Verify remembered tool and library details against the installation or try them.
- For findings, questions and user decisions, cite exact support in the running version (file and function, command and output). Report contradictions.
- Tell the user when earlier claims in conversation or files no longer hold. Say whether false, unsupported but possibly true, or outdated, and what changes.
- Explain cited requirements and scenarios. Reference their location (this change's delta for changed behavior). For decisions and checks, include names, never IDs alone. Link all cited sources in the agent's prescribed file format where supported, otherwise give path and line.

## Where it starts

Run [hive.py](../../scripts/hive.py) from the project root as `python3 <path to hive.py> <command>`. Use the named change or find a buildable one via `status`. Ask if several fit.

At every start, including resumption, check `status <name>` for the change and prerequisites and `validate <name>` for deltas. Report problems immediately. Apply every matching row.

| Finding | Action |
| --- | --- |
| Script unavailable | Inspect files directly. Read each delta alongside its specification and continue |
| Living specifications lack IDs | Delta checks and dependent work wait for the user to start `upgrade` |
| Partial migration | Read the unit without relying on it |
| An existing `idea.md`, `design.md` or `tasks.md` lacks `Open Questions`, leaves it empty or lists questions | Explain what's open. Recommend the corresponding skill above. Build only demonstrably independent work |
| Delta doesn't fit | Build nothing that depends on it, also where `project` shows the product specifications for inspection only: that is no validated state. Never renew it here. Name the requirement or scenario, expected starting point and current specification under `Open Questions`. If only technical work is needed, in `design.md` for `design`. Otherwise or in doubt, in `idea.md` for `specify` |
| Delta fits | Check `git log`. A fitting delta can still rely on changed behavior. Before building, read any changes since it was written to targeted specifications or prerequisite deltas |
| Prerequisite change | Wait for its implementation and verification. Consolidation can follow later. Explain any wait |
| No `design.md` | Proceed without it unless a significant decision is missing or the change needs a technical delta. Then record that for `design` as above |
| `design.md` doesn't record what was examined in existing software for a technical delta | The same |
| No `tasks.md` | Build a trivial step directly from `idea.md` and deltas. Anything more needs `plan` first |

Check each prerequisite's own files. Nothing may be open. Require all tasks ticked or, without `tasks.md`, evidence under `Verification` in `idea.md`. Neither may have a `Reopened:` line.

## 1. Look

Before writing code:

- Read `idea.md`, `project <name>` (specifications with the change and prerequisites applied), and any `design.md`, `tasks.md` and `hive-implement.log.md`.
- Inspect ticked tasks, evidence, findings and current code, including uncommitted work (`git status`, `git diff`). Skip completed work. Unticked tasks remain open. **Any `Reopened:` overrides a tick and evidence.** Without `tasks.md`, check `Verification` in `idea.md`.
- **What the artifacts say the software does:** for each rule that `Scope` in `idea.md` and the tasks state, find the requirement or scenario in `project <name>` that holds it: a refusal, a condition, a limit, how exactly something has to match, what happens to something else. A rule agreed there that no requirement states and no scenario holds is the second row under "What holds throughout": the delta has to be completed first. Never build it from `idea.md` or the task. A requirement that could be read to include it does not hold it.
- Read project agent instructions (`AGENTS.md` or equivalent), relevant guides, build, test and run instructions, code and patterns. Repeat for new areas.

### Find the living requirements that apply

The requirements in `specs/`, product and technical, bind the code even if the change and its tasks don't name them. Establish for yourself which apply before writing code they could govern. A task that names some may not name all.

1. Run `overview <name>` for every specification with title and `Purpose`, with the change and prerequisites applied. It judges nothing. Without the script, read titles and Purposes from the files.
2. Exclude a specification or requirement only when it is reasonably established that it doesn't apply.
   - Unclear whether the work is concerned? Look at the work and the code. If they can't say yet, keep the specification in view.
   - Title and `Purpose` don't settle it, e.g. they state only a goal? Go into it: the names of its requirements with `overview <name> --names <specification> …`, then the statements that could apply and, where needed, their scenarios and the rules they cite as binding. Stop at each requirement once settled.
   - Still materially unclear? Tell the user. Record a question about that requirement, in `idea.md` for a product one, in `design.md` for a technical one.
3. Read what applies with `project <name> <specification>`, including scenarios and rules it cites as binding.

Assess again on resumption or when the work reaches into something new, such as payments, as far as that can change the answer. If a requirement turns out to apply late, reopen only what no longer holds.

On resumption, orient the user without retelling history. Cover purpose, built work, current and earlier verification, gaps, open points and next step with reason. Give enough to follow without files. Skip details just given.

**Done when** you know the next task, project check command, current result and which living requirements apply, and each rule has a specification basis or recorded question.

## 2. Build, one task at a time

Follow plan order.

1. **Read what it refers to and compare it with the specifications:** the requirement and its scenarios in `project <name>`, the decision in `design.md`, the guide. Does the task, or the decision it carries out, make the software do something for its users that no requirement states and no scenario names, such as remove, refuse, send or show something? Then it is the second row under "What holds throughout", however technical the wording. Leave it unbuilt and unticked.
2. **Build** to `design.md`, the living requirements that apply and project conventions, including test order. If the first way would depart from a requirement, take one that keeps to it, without asking. Existing code that departs is no model. Without a convention, write tests first where practical. Never break working code just to see a failure.
3. **Run** `Verify:` and every `Also verify:` completely. Read outcomes, counts, failures and warnings.
4. **Tick only after success demonstrating the result.** Keep `Reopened:` until then. Replace it and any older evidence with one `Evidence:` line. Record what ran, when, what you observed and what reopened the task since its last verification only.

```markdown
- [x] 2. Free the room when a booking is cancelled
  - Verify: test "cancelling frees the room"
  - Evidence: `npm test -- booking` on 2026-12-09, 14 passed, 0 failed, among them "cancelling frees the room"
```

Without `tasks.md`, do the same under `Verification` in `idea.md`. Create the section if needed. Replace `Reopened:` after completing and verifying the work. The reason may be omitted.

### When a task or check falls short

- **Cause unclear after a failed check or unexpected behavior.** Read and follow [debugging.md](../../docs/debugging.md). Establish the cause before correcting anything.
- **Task cannot finish as written, or check failed, skipped, partial or unavailable.** Keep unticked. Record the blocker. No substitute check.
- **Correction or later task casts doubt on earlier evidence.** Untick, replace `Evidence:` with `Reopened: <date>, <by what>` and verify again.
- **Ticked task's named checks together demonstrably miss an agreed result.**
  - Require a result stated for this task by a requirement or scenario, or by a technical decision recorded before building it.
  - Before proceeding, untick and replace `Evidence:` with `Reopened: <date>, <that result>`. Follow the procedure below.
  - Suspicions, improvements and unsupported expectations reopen nothing. No need to search completed tasks or unnamed tests for gaps.

**Check succeeded but would pass without the work?** Keep the original check, its test or script and `Verify:` unchanged. Record the gap under `Findings`.

- Count all named checks together. If an existing `Also verify:` already covers the gap, don't add another.
- Otherwise leave the task unticked. Before adding a check, read [further-check.md](references/further-check.md) in full. If unavailable, report the gap and leave the task unticked.
- To tick, require an `Also verify:` check for a result agreed before building, seen to fail because that result was missing.

### Findings and decisions

Use `tasks.md` or, without it, `idea.md`. Record blockers needing decisions as open questions. Otherwise record the blocker under the task or identify it unambiguously under `Findings`. Explain the obstacle and distinguish known causes from unknowns.

| Event | Action |
| --- | --- |
| Departure from specifications, design or tasks (e.g. reuse instead of planned new abstraction) | If agreed behavior or a technical decision changes, send back the question. Otherwise record what changed, why and effects under `Findings` |
| Necessary step omitted, no new decision, e.g. no check would fail if the work departed from a living requirement that applies | Add task with `Verify:` and note under `Findings` |
| User correction or wrong, missing or contradictory guide | Record a finding. Leave guides alone |
| Unrelated existing defect, including code that departs from a living requirement | Keep outside the change. Report what's wrong, where and how it shows. Recommend `fix`. Record only if blocking a task, including impact. Leave that task unticked |
| Such a departure that the work rests on, or that affects its assumptions, evidence or correctness | Record it as a finding or an open question with what it means for the work |

**Delegating independent tasks?** Supply task, referenced specifications, decisions, guides and project conventions. Omit conversation. Route questions as above. Inspect the result and run checks yourself before ticking.

**Done when** each outstanding task has a recorded reason and every other task is ticked with evidence.

## 3. Check the whole

Before claiming completion, verify against code and files:

- [ ] Nothing temporary left, including instrumentation, experiments or disabled checks
- [ ] Each ticked task's evidence still holds after all later work
- [ ] For each requirement the change adds or changes, also only through a scenario or a rule it cites as binding, the evidence names what lies in its scope and shows that all of it conforms, untouched software included. If the scope can't be narrowed reliably, all it may reach. If nothing lies in it, the evidence shows that and claims no conformance. What design examined beforehand doesn't count. A mere rewording needs nothing. For a relaxed or removed one, check the consequences and what still holds, never the part that ceased
- [ ] The evidence shows that everything the work added, and what it affects in components it didn't change, keeps to every living requirement that applies. One case doesn't show it for all. The rest of the software is not examined. Without tasks, this evidence stands under `Verification`. If no check can run, an inspection, named as one, has to establish the property. It never replaces a required executable check
- [ ] `Findings` includes each departure, added task and user correction
- [ ] Any whole-change task ran as written after the final code change. Never tick it as proof while another task or question remains open

**Done when** every item has an answer.

## Complete

Call implementation complete only if step 3 holds and both criteria below are met.

- [ ] No open questions in `idea.md`, `design.md` or `tasks.md`. No `Reopened:` remains.
- [ ] All tasks, including verification, ticked with actual, current evidence. Without tasks, work built and evidence recorded under `Verification` in `idea.md`.

If incomplete, never claim the change is built. Say what's done, what waits and why. Report in proportion to the work:

- User outcomes in plain words first (who can act, who's refused, who learns what), then what you built and what proved harder than planned
- Beside each result, verification method, evidence from now versus earlier, untested parts and consequences for users, even if all passed. Consider the running app, real data and clients of a changed interface
- Choices others will encounter, such as interface names, error codes or changed tests, and departures from plan or design
- Next step, reason and how to start in a new session

| State | Next skill |
| --- | --- |
| Question in `idea.md`, `design.md` or `tasks.md` | `specify`, `design` or `plan` respectively |
| Missing necessary plan | `plan` |
| Built and verified | `close`. Flag prerequisites to close first |

Independent `review` is optional. Commit as project instructions and the user ask. Stop after naming the next step without competing offers. Continue in this session only on the user's instruction, with the requested activity's skill.

## When the session stops early

Resume from tasks, findings, questions and code. Only if needed context fits no artifact (failed attempts, where a task stopped), save it in `hive-implement.log.md` in the change folder. Follow [session-log.md](../../docs/session-log.md). Delete the log on completion.

## Not part of this activity

- `specify` decides behavior and writes product deltas. `design` makes significant technical decisions and writes technical deltas.
- `close` changes living specifications in `specs/` and deletes the change.
- `review` checks independently. `improve` addresses guides and conventions.
- Never edit Hive's own files, even on request. They're outside the project. Offer a report for Hive's repository.
