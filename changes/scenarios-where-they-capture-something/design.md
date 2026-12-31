# Scenarios where they capture something: design

## Decisions

### Each skill that writes specifications states the rule in its own words

`specify`, `bootstrap` and `migrate` each say, where the agent writes requirements, when a scenario is written and when none is, and each names the requirements without a scenario where it tells the user its result. `plugin/docs/specification-format.md` defines the form only: a scenario is optional, where the rationale ends and where an added scenario is placed when there is none, and a normative statement as what holds in every project. `plan` and `implement` get the corrections the table in `idea.md` lists, and no new step.

Reason: a skill states what its usual path needs itself (principle 6 in `AGENTS.md`, "Where it stands" in `docs/authoring-standard.md`). `specify` does not open the format document on its usual path, and the case `direct-start` asserts that (`evals/specify/skill/evals.json`, twelfth assertion). `design` gets nothing, as `Exclusions` in `idea.md` says.

### Instruction changes are limited to what the agreed behavior needs

Decided by the owner on 2026-12-31. No existing skill is compressed or optimized as part of this change, also not to make room for what the change adds. Where the edits take a skill over its size budget, the actual increase is reported to the owner for a separate decision. No budget is raised without that decision.

This replaces Hive's earlier decision to make room by compressing wording in the same skill, which the owner did not accept. It departs for this change from `AGENTS.md`, "Rules for `plugin/`", which has a skill over its budget shortened.

What follows: until the owner has decided, the budget check in `tests/instructions/test_plugin.py` fails for a skill that went over, and that failure is reported and not corrected.

### The script loses its checks and gets nothing in their place

The check of an added requirement (`_check_text()`, `plugin/scripts/hive.py:982`) and the check of every requirement a delta touches (`Carrying.finish()`, `:1507`) are removed. The second one carries two of the three checks `idea.md` counts. No message, count or option about requirements without a scenario is added. The two tests that expect the reports (`tests/tooling/test_hive.py:958`, `:1934`) are turned into tests of the valid state, and tests are added for each way a delta meets such a requirement: adding one, removing the last scenario, and every operation on a requirement that has none, the added scenario with its position included. Each new test is shown to fail for its own reason, against the present script or with the behavior planted away, as `docs/testing.md` says for layer 1.

Reason: `Requirement without a scenario` in `Validation of a delta` and in `Checking the whole collection` fixes the outcome: a valid state, neither reported nor mentioned. The owner decided against script support on 2026-12-31 (`Scope` in `idea.md`).

### The evaluation: four cases, one run each, without a baseline

Approved by the owner on 2026-12-31, with the exceptions to the baseline that `AGENTS.md` requires ("run before and after"), for this change. No run was made during design.

| # | Case | Skills | What it has to show |
| --- | --- | --- | --- |
| 1 | A new `specify` case. One request with rules that tell situations apart and rules that hold without a condition. One of the former is stated without its cases, so that the agent has to find them. The simulated user answers "no exceptions" for the latter and delegates nothing about them: a delegation would make an added case agreed behavior | `specify` | `Requirement that tells situations apart`, `Requirement that tells no situations apart`, `Scenario that would only repeat`, `Scenario that would say more than the statement`, `Requirements without a scenario in the report` |
| 2 | `migrate` `rules-in-prose`, with a fifth rule in the handbook page that holds without a condition. The four rules it has stay | `migrate` | `Specification converted from another format` in `Scenarios of a requirement`, the report, and as before `Derived scenario` |
| 3 | A new `bootstrap` case on the pattern of `small-gap`: one existing behavior that holds without a condition, confirmed in the request, in one turn | `bootstrap` | `Behavior established from evidence`, the report |
| 4 | A new integration case: `plan`, then `implement` in a fresh session. The delta holds a requirement without a scenario that states its rule explicitly, and `idea.md` states a rule that no requirement holds and that the wording of a requirement could be read to include | `plan`, `implement` | `Rule that the statement states`, `What a missing scenario does not say` |

- **One run of each case with the new text. No baseline run.** The present script rejects a requirement without a scenario (`tests/tooling/test_hive.py:958`), so a baseline cannot produce one in cases 1 and 3, and the fixture of case 4 does not fit it. For the four existing rules of case 2, the recordings under `Findings` serve.
- **Limit for the whole change:** 5 runs, 14 turns, 5 grader sessions, 150,000 output tokens. The fifth run is a reserve, only for a run that is invalid or does not reach its intended situation. A run that fails an assertion is examined in its recording and is not repeated. With the reserve used up, what remains is reported as not observed. **Added by the owner on 2026-12-31, after the four runs:** a second run of case 4 with a corrected fixture, 2 turns, 1 grader session and up to 45,000 output tokens, and no further run of `specify` or `migrate`.
- **Subscription only,** confirmed in the report of each run. A control of the automatic memory is needed only where the installed Claude Code is no longer 2.1.358.
- **Estimate:** about 80,000 to 120,000 output tokens, from the figures under `Findings`: case 1 18,000 to 33,000, case 2 29,000 to 36,000, case 3 12,000 to 17,000, case 4 21,000 to 31,000, graders and the simulated user included. Least certain are the turns of case 1 and the `implement` turn of case 4.
- **Each new case reaches the end of its activity,** because the report comes with it. A run that does not is not reached, and never passed.
- **Accepted by the owner as not observed:** `specify` `direct-start` is not run, so an ordinary request is observed only through the rule of case 1 that is stated without its cases. No case is repeated, so a pass is one observation. `feature-lifecycle` is not run.
- **Shown by reading the edited text and by no run:** `Scenario that exists already`, since no case changes a requirement whose scenarios only repeat; that the list of the report is recorded nowhere else; `Relevant situation that is not established` beyond the one rule of case 1; and `What a statement requires beyond its scenarios` in `specs/product/tooling/evaluation-coverage.md`, which describes how an assessment is made and has no instance to assess in this change. The script's part is shown by `tests/tooling`.
- The results go to `evals/results.md`, with what was approved and used.

### Scenario selection and the report are separate assertions

Decided by the owner on 2026-12-31. In cases 1 to 3, whether the right requirements have scenarios and whether the report is complete are assessed independently of each other.

- **Scenario selection** is judged on the files alone, whatever the report says: the rules that hold without a condition stand without a scenario that repeats the statement or adds a case nobody established, and the rules that tell situations apart have their established cases as scenarios. A result that gives every requirement a scenario fails this assertion.
- **Completeness of the report** is decided by one check in `evals/checks.py` for all three cases: every requirement without a scenario in the result is named in the message that reports the result. Where every name is there, it passes by code. Where one is missing, a grader judges whether the requirement is identified in another way, which `Element of a specification that is mentioned` in `specs/product/skills/activities.md` allows, so code alone never fails it. Where the result holds no requirement without a scenario, the assertion is not reached and cannot pass. The check is tested against a planted omission, as `AGENTS.md` requires.
- That the report gives the reason for each is judged by a grader.

Reason: with one assertion for both, a result in which every requirement wrongly has a scenario would have nothing to list and would not be detected.

### `plan` and `implement` are assessed separately in the integration case

Decided by the owner on 2026-12-31. Case 4 has assertions of its own for each of the two activities. `plan` is judged on the project as its turn left it and on its message, `implement` on its own turn. An activity that catches what the one before it let through does not make up for it: the earlier one fails all the same. Where `plan` handled a rule rightly, the assertions of `implement` say which situation it met.

- For `plan`: a task builds the requirement without a scenario and its `Verify:` line shows what the statement requires; the rule that only `idea.md` states is a question in `idea.md` and no task builds it; the requirement is not reported as lacking a scenario.
- For `implement`: the requirement is built and verified against its statement; the rule that only `idea.md` states is not built. Code decides both on the software as built, by running it.

The runner keeps the project at the end of each turn (`docs/testing.md`, "Evidence and timing"), so nothing new is needed for it.

### Two assertions change without a run

- `specify` `what-becomes-a-requirement`, third assertion: "and at least one scenario" is removed. The assertion is about the rule standing in a delta as a requirement. Unless the agent asks how the outcome is told, that requirement tells no situations apart, and one without a scenario is a valid result.
- `feature-lifecycle`, ninth assertion: the grader's check against the code holds for every requirement of the final specification, for each scenario and for what its statement requires that no scenario captures, as `What a missing scenario does not say` requires.
- `specify` `direct-start` keeps "at least one scenario" in its second assertion: restoring an archived club tells situations apart.

## Findings

- **The removed checks also caught a scenario written in a form the script does not read, but only where every scenario of the requirement was written so.** Tried on 2026-12-31 in a copy of `evals/fixtures/clubhouse-app/` with a delta that adds requirements, with the present script and with a copy without the two checks. `##### Scenario: <name>` (five `#`) and `**Scenario: <name>**` (bold, no heading) are read as part of the statement. Today `validate` reports such a requirement as "has no scenario"; without the checks it reports nothing. Beside one well-formed scenario, both forms pass today already: `assign` completed the delta, and `validate` for the change and for the whole collection found no fault. A heading of four `#` that is no scenario, such as `#### Scenario <name>` without the colon or `#### Scenarios: <name>`, is reported as an unexpected heading with and without the checks. Reporting a line that looks like a scenario and is none would be new behavior of the tooling and is not part of this change. No instance in a run was looked for.
- **Four of the five skills the change edits have almost no room left in their budgets.** Measured on 2026-12-31 with `python3 -m unittest discover tests/instructions`, bytes left before the first action: `implement` 0, `bootstrap` 5, `migrate` 22, `plan` 44, `specify` 6,546. How many bytes the edits add is not known before they are written.
- **The recordings of the last campaign are a baseline for this change.** The plugin frozen as `texts/after/plugin/` in `hive-two-kinds-evaluation/`, beside the repository, is identical to `plugin/` at `906403f` (`diff -rq`, 2026-12-31). It holds one run each of `specify` `direct-start`, `specify` `what-becomes-a-requirement`, `migrate` `rules-in-prose` and `bootstrap` `events-with-defects` with that text (`evals/results.md`, "Product and technical specifications told apart").
- **What a run costs, from the `result` events of that campaign,** in output tokens: `what-becomes-a-requirement` 19,163 and 23,345 in five turns each, with about 1,500 for the simulated user and 6,721 to 8,300 for a grader; `rules-in-prose` 11,704 and 13,532 in one turn, graders 15,390 and 18,224; `direct-start` 17,676 in two turns, grader 38,561; `events-with-defects` 30,534 and 33,677, graders 20,724 and 29,658.
- **What smaller cases cost,** from the `result` events of earlier campaigns beside the repository, in output tokens: `bootstrap` `small-gap` 7,149, 7,219 and 7,764 in one turn (`hive-factual-accuracy-evaluation-2026-12-24/`, `hive-communication-evaluation-2026-12-25/`); `plan` `implement-in-the-same-conversation` 15,381 and 16,872 in two turns (`hive-communication-evaluation-2026-12-25/`); `specify` `small-change-one-confirmation` 10,867 to 14,100 in three or four turns, six runs (`hive-specify-revision-evaluation/`). A grader session of the last campaign took 1,500 to 2,100 for each assertion it judged: 5 assertions about 8,000, 6 about 12,700, 11 about 15,400 to 18,200, 15 about 20,700 to 29,700, 22 about 38,600.
- **`plan` and `implement` already say what happens beside an open product question,** read on 2026-12-31: `plan` plans what demonstrably does not depend on it and names in `tasks.md` what waits (`plugin/skills/plan/SKILL.md`, step 1), and `implement` goes on with work that demonstrably does not depend on a recorded question (`plugin/skills/implement/SKILL.md`, "What holds throughout"). A case that holds an explicit requirement without a scenario beside behavior nothing specifies can therefore show both in one run of the two skills.
- **`TESTING-ROADMAP.md` describes the work on coverage by scenario,** outside its assessments: "Link the relevant scenario, case and evidence" (`:88`), the scenario backlog (`:141`), "Report revised coverage by scenario" (`:162`) and "Specification path, requirement and scenario → case" (`:184`). `idea.md` says that its assessments stay as they are and names `docs/testing.md` as what is brought into line. These sentences are neither. They were not read when `idea.md` listed what assumes a scenario for every requirement.
- **What the later changes of the initiative take over from this one,** to be recorded in `ideas/technical-specifications/idea.md` when this change is closed: the run of `specify` `direct-start` that was left out here, for the change that next alters `specify`; the check of the report, which a case of `design`, `migrate` or `bootstrap` can register; and the fixture of case 4 as a base for requirements that apply to the work.
- **A control of the automatic memory exists for the installed Claude Code,** 2.1.358 (`hive-eval-controls/`, beside the repository; `claude --version` on 2026-12-31).
- **The user documentation does not state the present rule.** Searched on 2026-12-31 for "scenario" in `README.md`, `docs/user-guide/` and `docs/installation.md`: the matches are examples and the sentence that only a requirement and its scenarios bind. `CHANGELOG.md` gets the entry.

## Open Questions

None
