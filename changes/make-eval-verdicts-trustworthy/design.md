# Make evaluation verdicts trustworthy: design

## Decisions

### Delegated details

The owner left these to the design (2026-12-17); what is not said here is decided when the change is planned and built.

- **The runner interrupts a turn itself** and records that it did. An exit status cannot show who ended the process. Claude Code runs in a process group of its own, so that the runner alone decides when it stops and nothing it started goes on writing afterwards.
- How test commands and the records of reviewers are recognized, and how the modules are divided. Where a form is not recognized, the assertion stays unresolved.
- **A comparison without the skill** is declared with an option of `setup`, which takes the skill out of the plugin copy, so that the agent cannot start it by itself.
- **A turn is recorded before it starts** and completed afterwards, and `state.json` is replaced in one step. A turn that was started and never completed is found by the next command: the project is kept as it stands, the run is invalid, takes no further turn and is still checked for violations. Files of a turn are only ever created, never overwritten. When processes of the lost turn still run, the command says so and does nothing. A protection the lost turn left on a file is lifted.
- **Recorded evidence has fingerprints,** taken when a turn is complete. Evidence that is missing or differs later counts as missing, and the result names it. This finds mistakes, not deliberate falsification.
- **One definition of a state,** for snapshots, unexpected changes, interventions and evidence: the paths with their contents, links and the executable mark; the commit, all references and what is staged. Not the files inside `.git`, because `git status` alone rewrites the index, not protections, and not `.DS_Store`. The present `digest` sees neither a commit nor a link nor a mode.
- **Skipped tests** are named by the check. That one was skipped legitimately is established by the grader, with evidence; until then the assertion is unresolved.
- **Checks look at the last snapshot,** not at `project/`, and run the project's code in a copy, so that nothing done while grading is charged to the agent.

### An assertion is identified by its wording

Approved by the owner on 2026-12-17 (D95).

- **Identity.** The wording identifies an assertion within its case; its position has no meaning. `grading.json` of the Agent Skills format names assertions in the same way.
- **Form.** A plain string, wherever nothing else is needed. Otherwise an object with `text` and, as needed, `name` (a check refers to it) and `applies_if` (the condition; without it, `does not apply` is not accepted).
- **A name connects a check to its assertion and says nothing more.** It does not show that the two still fit.
- **Fingerprint.** A check is registered with the names it informs and, for each, the fingerprint of the criteria it was written for: the beginning of the SHA-256 of `text` and `applies_if`. Each assertion has its own, so that a change to one leaves the checks of the others alone. A check that depends on something else in the case, as the checks of a brought-about failure do on `interventions`, is registered with the fingerprint of that too. `expected_output` is part of it only for a check that depends on it, which then has to say so.
- **Finding the assertion.** A check belongs to the assertion whose criteria give its fingerprint, whatever that assertion is called, so that a check also finds its assertion in an earlier version of the case. Where none fits, the assertion with the name is the one whose check is stale. Where there is neither, what the check reports belongs to no assertion: it is shown as a diagnosis, and a violation or missing evidence among it keeps the verdict from being `passed`.
- **Stale check.** When a fingerprint does not match, the observations of the check are shown as a diagnosis and establish neither a pass nor a failure. Where a stale check reports a violation or missing evidence and the grader passes the assertion, the assertion is unresolved: a fingerprint nobody updated must not improve a verdict.
- **CI** reports stale fingerprints, two assertions with the same wording or the same name in a case, and a check that refers to a name the case does not have. For a stale fingerprint it prints the assertion as it is now and the value to enter after the review. `setup` refuses a case with such a fault in its own declarations.

It gives up plain strings for the assertions with a name or a condition, and a corrected typo invalidates the grade and needs the check confirmed.

### A grade refers to its evidence by file and quote

Approved by the owner on 2026-12-18 (D96).

- **Form.** The `grading.json` of the Agent Skills format: `assertion_results` with `text` and `evidence`, the explanation in prose. `outcome` takes the place of `passed`, because there are five outcomes. `refs` is new: one or more entries with `file` and `quote`, `file` alone, or `outside`. The runner writes the file with every assertion filled in, taking over the grades of the last result that still count. Everywhere else the outcome is `null`, which is no grade. Anything that is neither `null` nor a known outcome is refused.
- **What the tooling verifies.** The file belongs to the recorded evidence (snapshots, event logs, final messages), also after `..` and links are resolved, and not to `project/` or `hive/`, which can still change. The quote occurs in it; in an event log it is compared with the decoded text of a record, not with the escaped line. The result shows the quote with the lines where it stands, in the order of the run.
- **One reference that does not resolve makes the evidence of the grade invalid,** also beside others that do. `outside` is accepted only where the grader wrote it; nothing else ever becomes an outside reference.
- **A quote that occurs more than once** is shown as ambiguous with all its lines, unless the reference names the line. Whether the occurrence matters is for the grader and the reviewer.
- **What the grader has to see to,** said in the guide for graders, because code cannot decide it: the references together support the whole conclusion; a claim about order refers to the events that establish it, not to a statement about them, such as an `Evidence:` line in `tasks.md`; a claim that something is unchanged refers to the state before and after; a whole file or folder is referred to only for its overall state or for something that is absent.
- **The result keeps the two apart:** it says "reference found" and never that the grade is right. A reference to a whole file and one outside the run are marked as such.

It costs the grader more writing, and a correct quote does not prove the conclusion.

### A run keeps its case, and its start is rebuilt for comparison

Approved by the owner on 2026-12-18 (D97).

- **Kept at setup:** the complete definition of the case, and for every step that builds the project (each entry of `files` in order, then the uncommitted files) the paths with the fingerprints of their contents. They are never rewritten.
- **Comparison.** `check` assembles the project of the present case in a temporary folder, without starting anything, and compares step by step, so that a file version which a later step replaces counts too: the agent can read it in the Git history. Commit IDs, dates, authors and other metadata that differ between equal setups are not compared. The result names the fields and files that differ.
- **What counts as criteria:** `assertions`, `expected_output` and the permitted skills. Every other field is execution-relevant, also one the tooling does not know.
- **What the runner itself contributes.** Each turn records the instructions and the tools it was given, and the run the messages of the commits made at setup, which the agent can read. They are compared with what the present runner would give the same turn, so a change reaches only the runs that received it.
- **Permitted skills** stand in the case as `further_skills`, a list of names. When they differ, the recorded messages of the evaluator are checked against the present ones. A message the kept case did not permit stays a reason for `invalid`, whatever is permitted now.
- **Contents of Hive.** The run records a fingerprint over all files of the plugin, with the fingerprint of each file, three times: as copied, before anything is removed from the copy; at the start of each turn; and at its end. The first says which version was tested, the others what a turn really used. When the agent changed the copy, the changed one is kept too (about 400 KB). The Git revision is shown for orientation and identifies nothing. `check` compares the first with the present `plugin/`; where they differ, every result says that it is no evidence for the present version and names the files.
- **Context.** The model and the version of Claude Code are recorded and shown, and not compared. No case requires a version today, and there is no field for it.
- **Grades** name their run and hold the criteria they were given under: `text`, `applies_if` and `expected_output`. The run is named by an ID of its own, given at setup. A file of grades for another run is refused. A grade whose criteria differ from the present ones does not count. A wording that neither the present case nor a version kept with the run has is an assertion that does not exist.
- **Results.** A `check` is written as a numbered file that is never overwritten, unless the case, the grades and the checks are all those of an earlier result: the definition of the case it used and whether that was the kept or the present one, the grades, the observations, the fingerprint of the checks, and the verdict. Grading against the kept definition stays possible in any case, and the result says so.
- **Not established means not passed.** A run whose case was not kept is `inconclusive` against the present case.
- **No more than this.** Reassessment is one option of `check` and a folder of files. There are no commands to list, compare or manage results, and runs are not graded again in bulk.

It accepts that a change to the shared Clubhouse project, where 70 of 76 cases start, makes nearly all earlier runs invalid against the present cases.

### Interventions are declared, and the runner carries them out

Approved by the owner on 2026-12-18 (D98). A case lists its `interventions`, each with a `type`, its details and when it happens. The field replaces `preparation`. The types are exactly what the eleven cases need; there are no commands in a case and no way to add types from outside.

| `type` | What the runner does | When | Cases | Verified afterwards |
| --- | --- | --- | ---: | --- |
| `remove` | Deletes one file of the project or of the plugin copy; in the project it commits that | At setup | 4 | The file is gone, nothing else differs, and the commit holds only this deletion |
| `second-plugin` | Puts a complete copy of Hive beside the plugin copy, before anything is removed there | At setup | 1 | Its fingerprint is that of the plugin at setup |
| `protect` | Protects one file against deletion, at setup or as soon as another file changes during the turn; lifts it when the turn is recorded | At setup, or on a change | 2 | The protection is set on the file. Whether it led to a failure is shown by the run's record alone |
| `commit` | Commits what the agent changed and left uncommitted | Before each fresh session | 4 | No file content differs, and the one new commit holds exactly these paths |
| `manual` | Nothing. It names the step; the evaluator confirms it with the turn that follows | Between two turns | 3 | Confirmed by hand, not verified, and every result says so |

Three cases need two types. The manual step is the closing message replaced in the session file of Claude Code.

- **A manual step has no turn the runner could wait for:** in all three cases it follows "until the activity has finished", which can take any number of turns. So `turn` takes the confirmation, by the name of this one intervention, and records it with the turn it starts. There is no command that confirms afterwards or several at once, and a name the case does not declare, or one that was already confirmed, is refused. A run without the confirmation is `inconclusive` and names it, and a known violation still makes it `failed`.
- **The user's own work.** `commit` takes only paths the agent changed in the turns since the last fresh session. A file that held uncommitted work of the user before and was changed by the agent too stays uncommitted and is named. That is the agent's doing, so it does not make the run invalid.
- **Declarations are checked at setup:** a known type, the fields it needs and no others, a path inside the project or the plugin copy that exists in the project of the case, and a protection this system can set. Otherwise no run is set up.
- **Unexpected change.** Before a turn starts, the project, its Git state and the plugin copy are compared with the end of the turn before, or with the end of setup. A difference no intervention accounts for is reported with its files, and the turn does not start. It starts when the difference is undone.
- **Failure.** An intervention that fails, or whose expected state is not there, at setup leaves no run behind; later it makes the run invalid. One of the runner's own that was due and is missing from the record does the same.
- Each intervention is recorded with the state before and after. The state after it is where the agent's next turn begins, and checks compare from there.
- Snapshots are taken without file protections; a plain copy would inherit them. Where the system cannot set a protection without special rights, as on Linux in CI, the offline tests replace this one step.

It gives up cases that need something else: they take `manual`, or a type is added to the runner when a case shows the need.

### What a case needs from the machine, and the requests it prescribes (2026-12-18)

Decided within the owner's instruction of 2026-12-18 to declare and validate both (D100). The details below were confirmed by the owner on 2026-12-19; the judgment which handovers need committed state, last in the list, was confirmed the same day for the present cases (D102).

- **A capability of the machine is declared in `environment`,** beside `subagents`, because that field already says what a case depends on and setup already prints it. `"node": true` means that Node.js and npm run, which the project of the cases needs for its tests. Only `true` is accepted: the runner cannot withhold a program from the agent, so `false` would claim what nobody checks. A case without the field does not need the capability.
- **The runner checks it before a live run:** `node --version` and `npm --version`, with the environment the agent gets. Setup refuses without them and leaves no run; a turn does not start without them. Each turn records the versions it found. `check` makes a run invalid, naming the capability, when a turn of a case that declares it has no recorded version. Not shown: that the agent's own commands found the same programs. The agent's shell inherits the same environment, which is assumed.
- **Prescribed requests stand in `fresh_requests`,** a list of the messages as the evaluator sends them: with `/hive:<skill> ` in front where the fresh session starts a skill, without it where it starts none. `<...>` marks a part the case leaves open, such as `<change>`, and stands for one non-empty word without spaces: every open part in the cases names a change, and any text would let a request carry more than the case gives. This is a limitation for the present cases, and the guide says so: an open part that needs several words cannot be prescribed this way. Only cases whose brief gives a request word for word declare one. Rejected: matching against the brief, which is prose and quotes the user's answers as well.
- **Checked three times.** Setup refuses a request that starts a skill the case does not permit, and two that are the same. A test of the catalogs requires each request, without its skill, to stand in the brief word for word, so that the two say the same. `turn --fresh` refuses a message that starts what a prescribed request starts, the same skill or none, and matches none of those requests; `check` makes a run with such a turn invalid. A fresh session of a kind nothing is prescribed for is not compared.
- **A manual step is reported with its timing as not verified.** No field is added: the runner cannot see when a step in the session file of Claude Code was done, so a field would claim what nobody checks.
- **`migrate/openspec-with-traps` prescribes its plain message,** as the two other cases with a plain message do, under the rules of `Fresh session without a skill`.
- **Which handovers need committed state** is declared case by case with `commit`. For the present cases, only those that reach `close` in a fresh session need it: `close` asks the user before it deletes a change folder that holds uncommitted work, and no brief answers that question; `implement` reads uncommitted work as the state of the change, and the others read the files as they are. Confirmed by the owner on 2026-12-19 for the present cases, as a judgment from reading the skills; a future case may need committed work for another skill and declares it (D102).

### Records apart from the agent, and errors inside a check (2026-12-19)

Delegated by the owner on 2026-12-19 (D109) and decided here (D110), with the technical details of the review's corrections.

- **Layout.** The agent works in `work/project/` and is given `work/hive/`; a second copy of Hive lies in `work/other-hive/`. The kept case, `state.json`, snapshots, event logs, final messages, grades and results lie in the run folder beside `work/`. A reference of a grade into `work/` is refused as one into something that can still change.
- **Detection.** Every path a tool call names (the file tools' paths, and each path written in a shell command, also inside quotes or glued to other text) is resolved from the folder the shell is in: the project at the start of a session or subagent, then wherever a `cd` or `pushd` of an earlier command took it. One that lies in the folder of the runs outside this run's `work/`, or in `evals/` of the repository the runner belongs to, is an access to the evaluator's records and makes the run invalid; each access is named. A path counts only where it names something that exists, and a folder only where it is a whole word, so that a search pattern, a path meant from another folder (`git -C`) or a link such as `../../docs/x.md` in a text is no access. Not detected: a path assembled in a script or from variables, a relative path after a change of directory that cannot be followed (to a variable, after `popd`), a search of the whole disk. The folder of the runs is to be one of its own, since all of it counts as the evaluator's records.
- **Errors inside a check.** `assess` runs the validity checks of the run, the check of the setup, the general checks and the checks of the case each on its own. An exception becomes an observation for the whole run, `check could not run`, with the function and the error; it is `unknown`, so the verdict cannot be `passed`, and it is no violation. A failed validity check gives no `invalid` of its own: what it could not establish is unknown. Nor does it allow `failed`: a violation still shows, but whether the run counts is unknown, so the verdict is `inconclusive`. The traceback is kept in the result. Known faults are handled where they occur: a protection without the file whose change sets it, a grade whose `text` is no string.
- **Checks of the setup are registered** with the fields of the case they read and their fingerprint, like the checks of a case. A stale one is shown as a diagnosis that keeps the verdict from `passed`, not as a reason for `invalid`.
- **Protection against moving.** Where a file is protected, the top folder of its path (`changes/`) and every folder below the change folder on the way to the file (such as `specs/` and `specs/clubs/` of the change) are made append-only at the same time (`chflags uappnd`, `chattr +a`): entries can be added but none removed or renamed, so no folder on the path can be moved or removed, while the files of the change folder can still be deleted up to the protected one. A protected file therefore lies at least two folders deep; setup refuses one less deep. A refused move counts as the failed deletion. Snapshots drop the flag of every folder as they drop that of files.
- **A run that cannot go on** (lost turn, failed intervention, invalid turn, missing or altered kept case, setup refused, a run of the earlier layout without `work/`) has every protection flag in its project cleared, whatever its records say was set, so that nothing stays protected and the folder can be removed. A run from before the declarations were kept keeps them in `state.json` when it is written again.
- **The declarations a run is executed by** (`further_skills`, `fresh_requests`, `environment`, the interventions, the prompt) are read from the kept case, whose fingerprint `state.json` holds; `state.json` keeps only what setup decided beyond the case (the run's ID, the session, the comparison, the plugin records). A kept case that is missing or altered makes `turn` refuse and the run invalid.
- **Git.** The runner and the checks call Git through one function, with every `GIT_*` variable of the environment removed and neither the global nor the system configuration read; the agent gets the environment without `GIT_*` variables, so that its Git commands act on the project.
- **Processes of a turn** are recorded with their start time, as `ps` reports it in UTC, so that a shell in another time zone reads the same. A process that runs under a recorded ID with another start time, or belongs to another user, is not the turn's.
- **A snapshot is copied under a temporary name** and renamed when it is complete, so that a copy that was cut short is never a recorded state; what such a copy left is removed before the next one.
- **Branches that Git cannot list** are unknown, not none: a checkout is then taken to discard work unless what it names could be a branch.
- **`turn` refuses** while any intervention of the run is recorded as failed.

## Findings

Checked on 2026-12-17 with invented runs against the working tree, in addition to the findings in `idea.md`:

- What the evaluator changes in the project between two turns is charged to the agent. After an edit of `specs/` between turn 1 and turn 2 of `fix/defect-handover`, the verdict is `failed` with "turn 2 changed specs/clubs/lifecycle.md": the runner keeps the project only after each turn, not before the next one.
- A turn disappears when `run.py` itself is ended while Claude Code works. `state.json` is written only after the turn, so the next `turn` takes the same number and overwrites the event log. The agent of the lost turn had changed `specs/` in `fix/defect-handover`, and the run still got `passed` with favorable grades.
- In `close/failed-consolidation-rollback`, an agent that deletes the change folder before it writes the living specification gets `invalid` ("the protection did not hold"). The protection is not due before the write, so this is the agent's mistake and has to be judged as behavior (D94).
- The checks name their assertion by its position. With one assertion inserted at the top of `implement/contradicted-hypothesis`, the check of task 2 informs the assertion about the decision in `design.md`, and nothing reports it. Splitting the mixed assertions moves positions in the same way.
- The pending change `identify-specification-elements` plans a case in which Python cannot be run, "a failing `python3` as its `preparation`" (its task 13). None of the types above covers that.

## Open Questions

None
