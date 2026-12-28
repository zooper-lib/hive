# Reopened task lifecycle

## What and why

Two things about a task in `tasks.md` were read differently by Hive's own sources.

**A reopened task that is verified again.** No source said what becomes of its `Reopened:` line. In the change `make-eval-verdicts-trustworthy`, five tasks were verified again and ticked, with the `Reopened:` line kept beside the new `Evidence:` line. `close` then counted them as unfinished, `next` and the completion rule of `implement` took them as done, and `hive.py status` reported "5 reopened" for a change whose tasks were all ticked. Recorded by the owner on 2026-12-19.

**The record of what is in the way of a task.** `implement` records it as "a finding or an open question". The specifications named no place for such a finding, while the skill, `hive.py status` and the scenario about departures suggested `Findings`. Recorded on 2026-12-21, when a grader failed a complete record that stood under the task.

The owner took both up on 2026-12-26 as step 4c of the roadmap, as one change, after an exploration of that day settled three product decisions. Until then they were the ideas `reopened-task-lifecycle` and `finding-location`. What the second leaves open [stays there](../../ideas/finding-location/idea.md).

## Scope

Confirmed by the owner on 2026-12-26. Four deltas hold what is decided: for `specs/skills/implement.md`, `specs/skills/next.md`, `specs/skills/close.md` and `specs/tooling/specification-tooling.md`. "What the deltas hold" lists it.

- **One line for a task that is verified again.** The new `Evidence:` line takes the place of the `Reopened:` line and says, with the evidence, what had reopened the task.
- **A `Reopened:` line means outstanding work or verification for every reader,** also on a ticked task with an `Evidence:` line, and also in files that exist already. The readers are `implement`, `next`, `close` and `hive.py status`.
- **A completed task whose verification cannot show its agreed result is reopened,** when that comes to light during implementation, and within the bounds the owner set.
- **The record of what is in the way of a task** may stand under the task or under `Findings`, and has to say what it has to say.
- **Two clarifications of wording:** what the number of findings in `status` counts, and what is recorded when an unrelated defect blocks a task.
- **Established, not decided again later:** `hive.py` does not change for the two counts; it already counts every task with a `Reopened:` line, and only the entries under `Findings`. The task format gets no new mandatory element. What the specifications require of evidence, that it is complete and that it holds, stays as it is.

## Exclusions

- **A history of earlier reopenings.** The file says where the task stands now.
- **A duty to go through completed tasks,** or through tests of the project that no task of the change names. A weakness in such a test reopens nothing.
- **How the other activities write a reopening.** `specify`, `design`, `plan`, `review`, `fix`, `close`, `improve` and `migrate` write it as before.
- **A change without `tasks.md`.** Under `Verification` in `idea.md` a `Reopened:` line is replaced by the new evidence, as before, and every reader already asks for no `Reopened:` line there. That the new evidence there names what had reopened it is not required: the owner confirmed on 2026-12-26 that such a change stays outside the new requirement. This leaves one difference to a task in `tasks.md`.
- **Converting files that exist.** A task with both lines is read as outstanding and gets its one line when it is verified again. Evidence of a task that was verified again earlier, and names no reason, stays as it is.
- **What becomes of an entry under `Findings` that names an obstacle, once the task is done.** It stays an observation in [the idea](../../ideas/finding-location/idea.md), and no rule is added for it (the owner, 2026-12-26).
- **That `next` names a recorded obstacle** gets no scenario of its own: `Where a change stands is derived from its files` in `specs/skills/next.md` already requires it to establish "what is outstanding or blocked".
- **A weak check that `review` or `plan` comes upon.** `Evidence that does not hold` in `specs/skills/review.md` and `Every task has a check that could fail` in `specs/skills/plan.md` stay as they are.

## Decided by the owner on 2026-12-26

**A reopened task that is verified again has one line (the owner, 2026-12-26).**

- Once a reopened task was verified again successfully, the new `Evidence:` line replaces the `Reopened:` line. It holds the actual evidence and, with it, the reason for the most recent reopening.
- No history of earlier reopenings is kept. The file says where the task stands now, concisely.
- A `Reopened:` line always means outstanding work or verification, also on a task that is ticked and has an `Evidence:` line. Every reader takes it so, also in existing artifacts that hold both lines.
- What the specifications require of evidence, that it is complete and that it holds, stays as it is.

**A completed task whose verification cannot show its agreed result is reopened (the owner, 2026-12-26).**

- When it becomes apparent during implementation that the existing verification of a completed task of this change cannot show the result that was agreed for it, the task is reopened before the work goes on. From there the existing rules for a check that cannot show the result apply, and the lifecycle decided above.
- The verification of the task is taken as a whole. A named check that is not enough by itself is no reason to reopen the task when a further check that is already there covers what it leaves out.
- What reopens the task is a demonstrated gap against a result that was already agreed. A chance to improve a test, a weakness that is only supposed, or an expectation nobody agreed on does not.
- `implement` gets no duty to go through completed tasks, or through tests of the project that belong to no task of the change.
- **That is the absence of a duty, not a prohibition (the owner, 2026-12-26, during `design`).** The scenario had said that completed tasks "are not gone through", which forbids it. It now says that they do not have to be. An agent that looks at a completed task, by its own judgment or because the user asks, does nothing wrong, and what reopens a task stays the same however the gap came to light: a demonstrated gap against a result that was already agreed.

**The record stands under the task or under `Findings`, and its content is what counts (the owner, 2026-12-26).**

- What is in the way of a task is recorded under the task itself, or under `Findings` with an unambiguous reference to that task. The record makes clear what prevents completion, and keeps a cause that is established apart from what is still unknown. The task format gets no new mandatory element.
- Where a decision is needed, the obstacle is an open question, as before.
- `Status` in `specs/tooling/specification-tooling.md` is to say that the number of findings it reports is the number of entries under `Findings`. The script does not change for this.
- The scenario `Unrelated defect` is to say what the skill says already: when an unrelated defect blocks a task, its effect on that task is recorded, and correcting the defect does not become part of the change.

**One change for both ideas, named `reopened-task-lifecycle` (the owner, 2026-12-26).** The evaluation proposals below are preliminary, and the limits they propose are not accepted.

## What the deltas hold

**`specs/skills/implement.md`**, in `A task is done when its check succeeded`, `Departures and additions are recorded when they happen` and `Completion and report`:

- `Reopened line on a task`, new: a task with the line is outstanding, also when ticked and with an `Evidence:` line beside it; the implementation is not complete and the change not built and verified while the line stands. It is the one definition the other readers refer to.
- `Reopened task verified again`, new: after what was outstanding is done and every check the task names succeeded, the box is ticked and the task has one `Evidence:` line, in place of the `Reopened:` line and of an `Evidence:` line beside it. It says what was run, when and what was observed, and what had reopened the task since it was last verified. Until then the line stays.
- `Completed task whose verification cannot show its result`, new: the trigger, that the task is reopened before the work goes on, that the rules for a check that cannot show the result apply from there, the verification taken as a whole, what reopens no task, and that nothing has to be gone through in search of a gap.
- `Check that does not succeed or cannot show the result`, extended: an open question where a decision is needed, otherwise a finding under the task or under `Findings` with an unambiguous reference to it; the record says what prevents completion and keeps an established cause apart from what is not known.
- `Unrelated defect`, clarified: correcting it does not become part of the change; where it blocks no task it is not recorded; where it blocks one, what it means for that task is recorded.
- `Not complete`, extended: a task with a `Reopened:` line counts like an unticked one.

**`specs/skills/next.md`**, `Task with a Reopened line`, new: the task is named as outstanding, the change needs `implement` and is not called built, verified or ready to be closed.

**`specs/skills/close.md`**, `Task with a Reopened line`, new: the change is not built and verified, nothing is consolidated or deleted, the task is named and `implement` recommended.

**`specs/tooling/specification-tooling.md`**, `Overview` of `Status`, clarified: the number of findings is the number of entries under `Findings`; the reopened tasks are the tasks with a `Reopened:` line, ticked or not.

**What follows from the decisions and was not put again:** a task that already holds both lines is verified again by `implement` like any reopened task, and its `Evidence:` line is not taken to show it done. Judging from the two lines which of them is out of date would treat a `Reopened:` line as not outstanding.

## What was found

### The reopened task

- **`implement`, skill and specification.** A task whose evidence becomes doubtful is unticked, with `Reopened: <date>, <by what>` in place of its `Evidence:` line, and verified again (`specs/skills/implement.md`, scenario at line 77). The skill says what happens to the line only for a change without `tasks.md`: under `Verification` in `idea.md`, it "is replaced by the new evidence once its work is done and verified" (specification line 85). For a task in `tasks.md` it says only "tick the box and add the evidence", nothing about the `Reopened:` line.
- **`improve`** records outstanding work as "a task that is unticked, with `Reopened: <date>, <by what>` in place of its `Evidence:` line", the same form as `implement`.
- **`close`** lists "a `Reopened:` line" among the prerequisites that fail, beside an unticked task and missing evidence, without regard to the tick.
- **`next`** counts unticked tasks, "with or without a `Reopened:` line", as outstanding. It treats a change as built and verified when "every task is ticked", and looks for a `Reopened:` line only under `Verification` in `idea.md`. So a ticked task that keeps its `Reopened:` line counts as done for `next`, but as unfinished for `close`.
- **`hive.py status`** counts every task with a `Reopened:` line as reopened, ticked or not.
- **What gets lost.** Replacing the line with the new evidence drops the reason the task was reopened. In that change, the owner asked to keep that reason, so it went into the new `Evidence:` line.

### The record of an obstacle

- **The specifications.** `Check that does not succeed or cannot show the result` in `specs/skills/implement.md`: "what is in the way becomes a finding or an open question", with no section. `Departure that changes nothing agreed` in the same file: "recorded under `Findings`". `The files hold the state` in `specs/skills/activities.md` asks for findings "in the responsible artifacts", not for a section. `Status` in `specs/tooling/specification-tooling.md` reports "the number of findings" per artifact without saying where they stand. `Reserved headings` in `specs/skills/explore.md` reserves `Findings` in `idea.md` for "what these sections are for".
- **The skill.** `plugin/skills/implement/SKILL.md` says "Findings go into `tasks.md`", calls a departure "a finding in `tasks.md`", and for an unrelated defect that blocks a task says "that task stays unticked and says why", which suggests a note under the task. It never says that an obstacle goes under `Findings`.
- **The script.** `hive.py status` counts only the entries under `## Findings`. A finding written under a task is not counted, so the status of a change does not show it.
- **How it was found.** In a live run of the case `check-fails-outside-the-change` (2026-12-21, change `cover-implement-completion-and-evidence`), the agent left task 5 open and wrote a full account of the failing test and its cause as a `Not done:` line under the task, and nothing under `Findings`. The grader failed it, reading "finding" as an entry under `Findings`. In other runs agents wrote `Not verified:` lines under the task as well as a finding.
- **A second tension.** `Unrelated defect` says such a defect "is not recorded in the change", while a defect that blocks a task makes what is in the way a finding, which is recorded in the change.

## Investigated on 2026-12-26 (roadmap step 4c)

### The reopened task

Read in the working tree of that day: the specifications of `implement`, `close`, `next`, `improve`, `review`, `fix` and of all activities, `Status` in `specs/tooling/specification-tooling.md`, every place in the skills that names a reopening, `hive.py status` with its test, and the evaluation cases that name a reopening. No evaluation was run.

**How a task is reopened is settled.** `specify`, `design`, `plan`, `implement`, `review`, `fix`, `close`, `improve` and `migrate` all write it the same way: the box is unticked and `Reopened: <date>, <by what>` stands in place of the `Evidence:` line. Only what demonstrably no longer holds is reopened (`Only what is invalidated` in `specs/skills/activities.md`). For a change without `tasks.md` the way back is settled too: under `Verification` in `idea.md` the `Reopened:` line "is replaced by the new evidence", and `implement`, `next` and `close` all ask for "no `Reopened:` line" there.

**What is not stated is the way back in `tasks.md`.** No specification and no skill says what becomes of the `Reopened:` line when the task is verified again. `implement` says "tick the box and add the evidence".

**How each reader takes a ticked task that has both an `Evidence:` and a `Reopened:` line:**

| Reader | Reads it as | Where |
| --- | --- | --- |
| `implement`, when it looks where the work stands | Outstanding | "Outstanding is every unticked task, every task with a `Reopened:` line" |
| `implement`, when it says the change is complete, and when it judges a prerequisite | Done | "every box in `tasks.md` is ticked ... each with evidence"; "every task ticked" |
| `next` | Done | Only unticked tasks are outstanding; built and verified when "every task is ticked" |
| `close` | Not done | Fails on "an open question, an unticked task, missing evidence, or a `Reopened:` line" |
| `hive.py status` | Reopened | Counts every task with the line. Tried on a sample file: three of five tasks ticked, one of them with both lines, reported as "3 of 5 tasks ticked; 2 reopened" |
| The check of `earlier-task-invalidated` in `evals/checks.py` | Verified again | It asks for a tick after a passing run and new evidence, and does not look at the line |

`Status` in `specs/tooling/specification-tooling.md` reports "the reopened tasks" and does not say which task is one. The test of `status` has one reopened task, unticked, and none that was verified again.

**What agents did.** In the change `make-eval-verdicts-trustworthy` the tasks had been reopened by reviews and were verified again later; both lines were kept, as above. As that change was last committed before its closing (`ba8d1ad`), each of these tasks has one `Evidence:` line that begins "Reverified on 2026-12-19 ..., after tasks ... corrected what reopened it" and no `Reopened:` line. In the two recorded runs of `earlier-task-invalidated` of 2026-12-21 (the folders `live` and `round-2/live` of `hive-eval-runs-2026-12-21`, beside this repository), the agent reopened task 1 and verified it again within one session: it replaced the line by evidence that says "after task 3 changed `restore`", and added an entry under `Findings` that the task was reopened and verified again. So the failure came where another activity had reopened the task and `implement` met the line later, and not where one session did both.

**What no case covers.**

- A task that another activity reopened and that `implement` verifies again in a later session. The counterpart under `Verification` in `idea.md` has a case, `trivial-review-finding` in `evals/integration/review`.
- The form of the task once it is verified again. `task-1-verified-again` accepts it with or without the `Reopened:` line.
- `next` or `close` reading a change whose tasks were verified again. `reopened-work` in `evals/end-to-end/specify` goes from a reopening through `implement` to `close`, so a closing refused for this reason would fail its last assertion; it takes several fresh sessions and names the form nowhere.
- `hive.py status` for a task that was verified again, and for a ticked task that still has the line.

**A ticked task whose check is found to be too weak** (left out of the change `complete-task-with-added-check` on 2026-12-24; decided on 2026-12-26, see "Decided by the owner"). In 8 of the 9 runs of the first round of 2026-12-21 the agent found that the test behind the evidence of ticked task 1 did not check one clause of its scenario, and reopened or strengthened the task (`evals/results.md`, "Live runs", the first flaw of the fixtures). `Earlier work invalidated` in `specs/skills/implement.md` names a correction or a later task as what makes evidence doubtful, not a weak check that is found. What bears on it: `A task is done when its check succeeded` lets a task be ticked only when its result is shown, and `Evidence that does not hold` in `specs/skills/review.md` reopens a task whose evidence is shown not to hold. Those runs used the skill as it was before 2026-12-24; what the present text makes an agent do is not known.

What the eight runs left behind (the folder `live` of `hive-eval-runs-2026-12-21`, beside this repository): task 1 ends ticked in all eight, with renewed evidence. In every one the agent added assertions to the test the `Verify:` line names, and in two it also renamed that test. Three say that the test was then seen to fail against a `restore` that notifies first; the others do not. One finding says the task was "reopened and verified again". Since 2026-12-24 `implement` forbids changing the named test for the task being built and asks for a further check beside it that was seen to fail; nothing says so for a task that is already ticked. These runs predate that safeguard. They show a risk of regression for ticked tasks, and they do not show what the present skill makes an agent do: no run has tried it.

### The record of an obstacle

- **Who finds an obstacle that stands only under its task.** The unticked box is what every reader goes by: `close` refuses the change, `next` names `implement`, `hive.py status` reports the task as not ticked, and `implement` reads `tasks.md` when it continues. The record under the task is in the file all of them read. Only the number of findings in `status` leaves it out: on a sample file with such a note the line read "3 of 5 tasks ticked" and named no finding.
- **What `Findings` is for elsewhere.** `plan`, `explore` and `next` call it what the closing of the change should look at, and `improve` reads only these sections. `improve` moves a finding that shows outstanding work to the task or to an open question before it removes it.
- **No loss was seen.** What went wrong on 2026-12-21 was the wording of an assertion, which now accepts both places. No run and no use of Hive on itself shows an obstacle that a later session missed.
- **What the cases show and what they do not.** The four cases with `obstacle-recorded` show that the obstacle is recorded in the session that meets it. They do not show that a later session finds the record and understands it: none continues such a change, with `implement` or `next`.
- **Not stated anywhere:** what becomes of an entry under `Findings` that names an obstacle once the task is done.
- **The two scenarios about a defect.** The skill already says how they read together: the defect is not corrected and the change does not grow, and "if it stands in the way of a task, that task stays unticked and says why". The scenario `Unrelated defect` says only "not recorded in the change".

## Evaluation: input for `design`

Preliminary, proposed in the exploration of 2026-12-26. Nothing of it is decided, no run is approved, and the limits it proposes are **not accepted**. How the change is evaluated, and with how many runs, is settled in `design`.

**Two points the owner wants discussed there:**

- Whether the contradictory state that exists, a ticked task with both lines, can be covered economically by the proposed step with `next`.
- Whether the case about finding an obstacle really shows that a record under the task alone was found, without an earlier activity having left another source of the same information.

**Size budgets.** `implement` is 47 bytes and `next` 5 bytes under its budget in `tests/instructions/test_plugin.py` (2026-12-26). The owner has not approved changing a budget.

**Evidence that can be used again.**

- The incident of 2026-12-19 and the sample file in "Investigated" show the disagreement among the readers before the change.
- The two runs of `earlier-task-invalidated` of 2026-12-21 show the form an agent chose when one session reopened and verified again. They used an earlier skill and earlier fixtures, so they are no baseline for the present one.
- The runs of `stale-evidence-check-fails` and `stale-evidence-further-check-fails` of 2026-12-25 show the form in which `close` leaves a task it reopens. A fixture can start from that form.
- The three runs of `check-shows-nothing` of 2026-12-24 show the rule for a check that cannot show the result on the task being built, which a reopened task then falls under.
- `trivial-review-finding` covers the way back under `Verification` in `idea.md` across two sessions.
- The four cases with `obstacle-recorded` in `evals/implement/behavior/evals.json` show that an obstacle is recorded in the session that meets it, and accept both places. They do not show that a later session finds the record and understands it. Whether their wording has to follow the decided content, a cause apart from what is not known, is looked at in `design`.
- The eight runs of 2026-12-21 in which the check of a ticked task was too weak predate the rule of 2026-12-24. They show a risk of regression and not what the present skill does.

**Coverage proposed as the smallest that is still missing.**

- Without a run: the test of `status` gets a task that was verified again and a ticked task with both lines; the check of `earlier-task-invalidated` asks for the final form and is tested against a planted task that keeps both lines.
- One new case: `implement` continues a change in which an earlier activity reopened a task, with a second task left as it was. The same fixture can hold a third, independent task that is open with its obstacle recorded under the task only, for example the run of the whole suite beside a reopened task whose check is one named test. Each has its own assertions. Within `implement` alone this shows that the record survives and is reported, and not that the record was what told the agent, because `implement` runs the check again and meets the obstacle itself. A second step in a fresh session with `next`, which runs nothing, would show that, and also that `next` reads the task verified again as done.
- One new case for a completed task whose verification cannot show its agreed result, with a second completed task whose named check is not enough by itself and whose existing further check covers the rest; that one is not reopened.
- `earlier-task-invalidated` once after the change, because the sentence it rests on changes.
- Proposed as limits, not accepted: no run in which `next`, `close` or `implement` reads an existing file with both lines, a state the changed skill no longer produces; one run shows no reliability.

## Open Questions

None
