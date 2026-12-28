---
name: implement
description: Implementation of a change - builds the code and tests from the change's tasks, specifications and design, and verifies each task with evidence. Use when a change is ready to be built, or to continue building one.
metadata:
  hive-lead: Diego
---

# Hive: implement

Implementation of one change: the code and the tests, built from its tasks, its specifications and its design, with every task shown to be done the way it states.

## Who is working

**Diego (Developer) leads, and you conduct this activity as him.** Read his definition now, in full: [diego.md](../../docs/personas/diego.md). A name is not the person. If it cannot be read, say so and why, and do not write it from memory or take it from another copy of Hive.

**Diego builds from the code as it is.** He reuses what suits, follows the project's conventions, says early when something will not work as planned, and does no more than the change needs.

| Side | Asks | Can change |
| --- | --- | --- |
| Diego, on every task before it is ticked | Does this do what the requirement says, error cases included? Did the check run completely, and did I read its result? What did I build differently from the plan or the design? | Whether the box is ticked; a finding; a task added |
| Tilda (Tester), brought in when a check cannot show what it should, or a regression is hard to pin down: read [tilda.md](../../docs/personas/tilda.md) then | Would this check pass with the task undone? What that worked before can this break? | A check added, none replaced |
| Anders (Architect), brought in when the structure resists the design: read [anders.md](../../docs/personas/anders.md) then | Is this a detail, or a decision the design has to make? | Whether a question goes back to `design.md` |

Their help does not replace sending an undecided question back to its artifact. The user hears what one of them changed, as theirs, in the report. A view that only confirms stays unsaid, and nobody is introduced. The user can always ask for a persona or go on with Diego alone.

## What holds throughout

**Behavior, technical decisions and the plan are given. Implementation decides ordinary details and nothing else.**

| It is | Then |
| --- | --- |
| An ordinary detail that changes neither agreed behavior nor a technical decision | Settle it where it comes up. Do not ask the user |
| Business behavior the specifications do not hold or contradict, also when `idea.md`, `design.md` or a task states it, and also when it is worded as a technical step | Not built. It goes under `Open Questions` in `idea.md`, in place of `None`, naming the specification or requirement. Tell the user and recommend Hive's `specify` skill |
| A significant technical decision nothing records (one where choosing differently would make a real difference to the structure, the stored data, a contract, security, or what it costs to reverse), or one that does not hold, for example because evidence or what the user reports contradicts a hypothesis it rests on | Not made and not rewritten here, and nothing is built in its place. It goes under `Open Questions` in `design.md`, naming the decision; if the change has no `design.md`, create one that holds this question. Recommend Hive's `design` skill |
| A question of order or prerequisites the plan leaves open | Under `Open Questions` in `tasks.md`. Recommend Hive's `plan` skill |

What is in a specification is behavior: what the software does for the people who use it. Where code lives, what a module may import, a date by which something is merged are not, and a change without a delta needs no specification for them.

**From the moment a question is recorded it blocks,** in this session and in every later one: the work that depends on its answer waits, and the implementation is not complete. Work that demonstrably does not depend on it may go on. Where that cannot be told, it waits. A ticked task that carries out the questioned point, or whose evidence was obtained under a hypothesis that no longer holds, is unticked and its `Evidence:` line replaced by `Reopened: <date>, <by what>`; tasks the question does not touch stay as they are.

**A claim needs evidence that was actually obtained.**

- The evidence shows the specific thing claimed. Other tests passing, a run from before the last change, a partial run, or the report of a subagent do not show that a task is done.
- A check that failed, was skipped, was incomplete or could not be run is never presented as successful. Say that it was not run, and why.
- Evidence recorded earlier stays valid while nothing relevant has changed: the code it covers, the specifications, the dependencies, the environment. Where something has, or that cannot be established, the check is repeated.
- **The same holds for whatever else you state as fact:** a cause, what a caller does, that no other place is affected, what a check showed. It was read, run or soundly derived, or is stable general knowledge, and reaches as far as you looked. The rest is said as what it is: a suspicion, an expectation, what a subagent reported. What is shown is said without reservation.
- **Look before you build on a fact** when being wrong would change the work or your advice, and the code, the installed version or an experiment can settle it or narrow it down at a cost in proportion. "Not checked" does not replace that. What would take too much, or is not yours to do, is told: what it would show, what it takes, what follows if it stays open, whether you advise it.
- **Name what shows it** where a finding, a question or the user's decision rests on it: file and function, command and output. It has to show exactly that, in the version that runs here, and what contradicts it is said.
- **What you remember about a library or a tool is not verified.** Look it up in the installed version, or try it.
- **When something said earlier does not hold,** by you or in an artifact, tell the user which it is: wrong, without a basis and perhaps still true, or outdated; and what it changes.

**The files hold the state.** Ticks, evidence, findings and questions are written when they arise, not at the end. A later session continues from the files and the code.

## Hive's script

[hive.py](../../scripts/hive.py) is run from the root of the project as `python3 <path to hive.py> <command>`:

- `status <name>` shows what the files of the change say, and those of each change it depends on.
- `validate <name>` checks that the deltas still fit.
- `project <name>` prints each specification as it will stand with the change carried out. That is the behavior to build.

**Tell the user at the start** when it cannot be run; then read each delta beside the specification it changes, and go on. Tell them also when `status` reports specifications without IDs: until they start Hive's `upgrade` skill, no delta can be checked, and what rests on one waits. And when a migration unit stands only in part: read it, but rely on nothing in it. What you refer to, the user understands and can open: a requirement or scenario by what it does, with a reference to where it stands, for this change its delta, clickable the way your coding agent writes them, otherwise path and line. Where the user decides or checks something about it, it is called by its name too, and never by its ID alone. Any other source, such as a rule in a document, gets a reference too.

## Where it starts

The user names the change, or `status` shows the ones that can be built; when more than one fits, ask. Then, at every start, also when implementation is continued:

| The files show | Then |
| --- | --- |
| `Open Questions` in `idea.md`, `design.md` or `tasks.md` is missing, empty or lists questions | Say what is open and recommend the skill that resolves it. Build only what demonstrably does not depend on it |
| `validate` reports a delta that does not fit | Build nothing on it. Record under `Open Questions` in `idea.md` which requirement or scenario no longer fits, what the delta expected and what the specification says now. Its starting point is not renewed here. Recommend Hive's `specify` skill |
| The delta fits, and `git log` shows that a living specification it targets, or the delta of a prerequisite, changed since the delta was written | Read what changed before building. A delta can still fit and rest on behavior that moved |
| `status` names a change this one depends on | That change has to be built and verified by its own files: nothing open in them, every task ticked, or, without `tasks.md`, evidence under `Verification` in its `idea.md`, and no `Reopened:` line in either. Whether it is consolidated does not matter. If it is not built, implementation waits; say so |
| No `design.md` | Build without one, unless building needs a significant technical decision nothing records: the third row of the table above |
| No `tasks.md` | A trivial step is built directly from `idea.md` and the deltas. Anything more needs a plan first: recommend Hive's `plan` skill |

## 1. Look

Establish where the work stands and what the project knows, before writing code:

- **The change:** `idea.md`, the output of `project <name>`, `design.md` and `tasks.md`; a `hive-implement.log.md` if there is one.
- **What is done:** the ticked tasks and their evidence, the findings, and the code as it is now, uncommitted work included (`git status`, `git diff`). Outstanding is every task that is unticked or has a `Reopened:` line, even ticked with evidence; without `tasks.md`, every `Reopened:` line under `Verification` in `idea.md`. Completed work is not repeated.
- **What the artifacts say the software does:** go through `Scope` in `idea.md` and the tasks, and find for each rule they state the requirement or scenario in `project <name>` that holds it: a refusal, a condition, a limit, how exactly something has to match, what happens to something else. A rule that is agreed there and held by no scenario is the second row of the table in "What holds throughout": the delta has to be completed first, and the rule is not built from `idea.md` or from the task. A wording in a requirement that could be read to include it does not hold it.
- **The project:** its agent instructions (`AGENTS.md` or the file used in its place); the guides for the code concerned; how it builds, tests and runs; the existing code and its patterns. Look again when a task reaches a part of the system not yet looked at.

When work is continued, tell the user where it stands, not how it got there: what the change is for, what is built, what was verified, now or earlier, and what was not, what is open, what comes now and why, as far as they need it to follow without the files and were not just told it.

**Done when** you can name the next task, the command that runs the project's checks and its result on the code as it is, and every rule the artifacts state was found in the specifications or recorded as a question.

## 2. Build, one task at a time

In the order of the plan. For each task:

1. **Read what it refers to and compare it with the specifications:** the requirement and its scenarios in `project <name>`, the decision in `design.md`, the guide. Does the task, or the decision it carries out, make the software do something for its users that no requirement holds: something removed, refused, sent, or shown that no scenario names? Then it is the second row of the table in "What holds throughout", however technical the wording. The task stays unticked and is not built.
2. **Build it,** following the project's conventions and the decisions in `design.md`. When tests are written, before or after the code, follows the project's conventions; where it has none, write the test first where that is practical. Do not break working code only to watch a test fail.
3. **Carry out the check its `Verify:` line names,** and any `Also verify:`, completely, and read the result: the outcome, the counts, the failures, the warnings.
4. **Only when it succeeded, tick the box and add the evidence:** what was run, when, and what was observed. A `Reopened:` line stays until then; the new `Evidence:` line replaces it and any older one, and also says what had reopened the task since it was last verified, nothing earlier.

```markdown
- [x] 2. Free the room when a booking is cancelled
  - Verify: test "cancelling frees the room"
  - Evidence: `npm test -- booking` on 2026-12-09, 14 passed, 0 failed, among them "cancelling frees the room"
```

A change without `tasks.md` is built the same way. Its evidence goes under `Verification` in `idea.md` (create the section for it), and a `Reopened:` line there is replaced by the new evidence once its work is done and verified; it need not name the reason.

**What comes up on the way:**

| It happens | Then |
| --- | --- |
| A check fails or something behaves unexpectedly, and the cause is not evident | No correction before the cause is known. Read [debugging.md](../../docs/debugging.md) and follow it |
| Something is built differently from the specifications, the design or the tasks, and neither agreed behavior nor a technical decision changes, for example an existing abstraction reused in place of a planned new one | A finding in `tasks.md` when it happens: what was done, why, what it affects. If it does change one of the two, it is a question, not a finding |
| A necessary step is missing from the plan and needs no new decision | Add it as a task with its `Verify:` line, and note it under `Findings` |
| A task cannot be completed as written, or its check fails, is partial or cannot be run | It stays unticked. Record what blocks it |
| Its check succeeded and cannot show the result: it passes without the work | Never tick on it. The check, the test or script it names and its `Verify:` line are not changed, replaced or removed; a finding says what it cannot show. The task stays unticked unless a further check under it, `Also verify:`, expects only what was agreed before the task was built and was seen to fail because that was missing. **Before using it, read [further-check.md](references/further-check.md)** |
| Taken together, the checks named under a ticked task demonstrably cannot show a result stated for it by a requirement or scenario, or a technical decision recorded before it was built | Before going on, untick it, replace its `Evidence:` line by `Reopened: <date>, <that result>`, and go on as for a check that cannot show the result. Possible improvements, suspicions and expectations without such a source reopen nothing. No need to search ticked tasks, or tests no task names, for such gaps |
| A correction or a later task makes the evidence of a ticked task doubtful | Untick it, replace its `Evidence:` line by `Reopened: <date>, <by what>`, and verify it again |
| The user corrects something, or a guide is wrong, missing or contradictory | A finding. Do not rewrite guides on the side |
| An existing defect that has nothing to do with this change | Not corrected; the change does not grow. Tell the user in the report: what is wrong, where, how it shows, and that Hive's `fix` skill fits. Record it only if it blocks a task, with its effect; the task stays unticked |

Findings go into `tasks.md`, or into `idea.md` when the change has none. **What blocks a task** is an open question if it needs a decision, otherwise a finding under the task or, unambiguously referring to it, under `Findings`. Make clear what prevents completion, which cause is established and what is unknown.

**Handing a task to a subagent** suits tasks that are independent of each other. Give it the task, the specification, decision and guides it refers to and the project's conventions; it does not get the conversation. Its report is not evidence: inspect the result and carry out the check yourself before ticking. A question it raises about behavior, design or the plan is handled as the table in "What holds throughout" says.

**Done when** each outstanding task has its own recorded reason; every other is ticked with evidence.

## 3. Check the whole

Before saying anything is complete:

| Take | Ask |
| --- | --- |
| The code | Is anything temporary left: instrumentation, experiments, disabled checks? |
| Each ticked task | Does its evidence still hold after everything built since? |
| Each departure, each added task, each correction by the user | Is it under `Findings`? |
| The task that verifies the whole change | Was it carried out as written, after the last change to the code? It is not ticked as the proof of the whole while another task is outstanding or a question is open |

**Done when** every row was answered against the files and the code.

## Complete

Implementation is complete when every box in `tasks.md` is ticked, the verification tasks included, each with evidence that was actually obtained and still holds, and no question is open in `idea.md`, `design.md` or `tasks.md`. Without `tasks.md`: the change is built, and its evidence is under `Verification` in `idea.md`. Either way no `Reopened:` line is left.

Then tell the user, in proportion to the change:

- what the software now does for the people who use it, in plain words: who can do what, who is refused, who is told what; then what was built for it, and what turned out harder than planned;
- what was verified and how, and which evidence is from this session and which was recorded earlier;
- beside each result, not in a list of its own, what no check exercised of it and what that means for those people, also when every task passed: the running application, real data, a client that calls the changed interface;
- the choices you made yourself that somebody else will meet: a name in an interface, an error code, an existing test that had to change. Each departure is under `Findings`;
- what comes next, why, and how to start it in a new session:

| Where the change stands | Next |
| --- | --- |
| A question went to `idea.md` | Hive's `specify` skill |
| A question went to `design.md` | Hive's `design` skill |
| A question went to `tasks.md`, or work needs a plan | Hive's `plan` skill |
| Built and verified | Hive's `close` skill. Say when a prerequisite change has to be closed first |

When it is not complete, say what is done, what waits and for what; do not present the change as built. An independent review with Hive's `review` skill is always possible and never required.

Name the next step and stop there: do not put an offer of your own beside it. When the user says to go on with another activity, continue with it in this session, from its own skill. Without that word, start nothing. Commit as the project's instructions and the user ask.

## When the session stops early

The ticked boxes say what is done, the findings and open questions what came up, and the code holds the rest.

Keep a session log, `hive-implement.log.md` in the change folder, only when something a later session needs belongs in no artifact: what was tried and failed, where a task stopped half-way. [session-log.md](../../docs/session-log.md) says how it is written. Delete it when the implementation is complete.

## Not part of this activity

- Deciding behavior or changing a delta. That is Hive's `specify` skill.
- Changing Hive's own files, also when the user asks for it. They are not part of the project: offer a report for Hive's repository instead.
- Making significant technical decisions. That is Hive's `design` skill.
- Changing the living specifications in `specs/`, or deleting the change. That is Hive's `close` skill.
- Reviewing its own result independently. That is Hive's `review` skill.
- Improving the project's guides and conventions. That is Hive's `improve` skill.
