# Hive evaluations

The evaluations exercise Hive's [specified behavior](../specs/product/skills/) in isolated projects. [Testing Hive](../docs/testing.md) explains the five test layers, the design of a case and the evidence needed for a verdict. This guide covers finding and running cases from the repository root.

## Finding a case

`list` prints the starting skill, case ID and catalog directory. The first two columns identify a case for `setup`. A skill filter includes shared decisions and workflows that start with that skill.

```sh
python3 evals/run.py list
python3 evals/run.py list specify --layer behavior
python3 evals/run.py list --layer integration
```

| Layer | Catalog under `evals/` | What the case exercises |
| --- | --- | --- |
| Behavior | `<skill>/behavior/evals.json` | A decision specific to one skill |
| Behavior | `shared/behavior/<skill>/evals.json` | A rule from [Activities](../specs/product/skills/activities.md) in the context of this skill |
| Skill | `<skill>/skill/evals.json` | A complete activity |
| Integration | `integration/<skill>/evals.json` | A handover beginning with this skill |
| End-to-end | `end-to-end/<skill>/evals.json` | A workflow beginning with this skill |

The catalog's `skill_name` identifies the first skill invoked. Each `id` is unique within that skill across layers. For example, [plan](shared/behavior/plan/evals.json) and [next](shared/behavior/next/evals.json) both have an `ambiguous-agreement-after-completion` case. Each exercises the same agreement rule with a different action at stake.

## Project inputs

The [case fields](../docs/testing.md#case-definition) describe the request, the project, the simulated user and the grading criteria. File paths are relative to their `evals.json`. A trailing slash copies a directory's contents into the project root. Each entry in `files` adds to or replaces the previous state and produces a dated Git commit. The runner then copies `uncommitted_files` into the working tree. This makes unrelated work visible in the initial diff.

Skill-specific inputs live in `<skill>/fixtures/`. Inputs for shared decisions live in [shared/fixtures/](shared/fixtures/). The [Clubhouse project](fixtures/clubhouse-app/) and [overlays](fixtures/overlays/) support several suites. Clubhouse runs with `npm test` and needs no installed dependencies.

## Running a case

`list`, `setup`, `report` and `check` run offline. Only `turn` and `control` start Claude Code. Each attempt uses a new run directory outside this repository.

```sh
export HIVE_EVAL_RUNS="$(mktemp -d)"   # a folder of its own: everything in it counts as the evaluator's records
export HIVE_EVAL_CONTROLS="$HOME/hive-eval-controls"   # another one, kept across campaigns: see "Automatic memory"
python3 evals/run.py setup handover-1 fix defect-handover
```

What the agent is given lies in `work/`: the Git project in `work/project/`, a copy of the plugin in `work/hive/`, and a second plugin in `work/other-hive/` where the case declares one. The evaluator's records lie beside `work/`, where the agent has no reason to look: the case as it was at setup in `case.json`, the project at setup and at the start and end of each turn in `snapshots/`, the event logs and messages, the grades and results, and session information and a log of the turns in `state.json`. What a run is executed by (its prompt, its requests, its environment, its further skills, its interventions) is read from `case.json`, never from `state.json`; a `case.json` that differs from what setup recorded makes the run invalid. A tool call of the agent that names a path among the evaluator's records, or among other runs, the controls or `evals/` itself, makes the run invalid as well. This is detected from the paths the event log shows, followed through the agent's changes of directory, so access it does not show, such as a path built inside a script or from variables, goes unnoticed: the separation is no sandbox. The `--plugin <dir>` option selects another version for comparison; setup refuses a directory without `.claude-plugin/plugin.json`. `--without-skill` sets up a comparison without the case's skill: the skill is taken out of the plugin copy, the first turn sends the request alone, and every result says so. A run that does not start its skill without this declaration is invalid.

Where the case declares [interventions](../docs/testing.md#interventions), setup carries out and verifies those it can (`remove`, `second-plugin`, `protect`) and prints the `manual` steps. If one fails, setup leaves no run and says why. A `protect` intervention protects the file against deletion, and `changes/` and the folders below the change folder on the way to the file against removing or renaming what they hold, so that no folder on its path can be moved away either; the file has to lie at least two folders deep. A run that cannot go on, or that setup refused, has every protection in its project lifted, so its folder can be removed. A run set up before `work/` existed is refused by every command. It needs macOS, or Linux with permission for `chattr`. If an intervention fails during a turn, no further turn starts. The agent is told about none of them. A case whose `environment` says `"node": true` needs Node.js and npm: setup and each turn check them with the agent's environment and do not go on without them.

The [defect handover](integration/fix/evals.json) starts with a report to `fix`. The user is unavailable for the first turn. The next activity begins in a fresh session on the same project.

```sh
python3 evals/run.py turn handover-1 --absent
python3 evals/run.py turn handover-1 --fresh "/hive:specify Continue the change the bug report about deleted clubs turned into."
python3 evals/run.py report handover-1 --messages
```

The first turn sends `/hive:<skill> <prompt>`. A supplied message is sent verbatim; give it before the flags (`turn <run> "<message>" --present`), since the argument parser refuses it after them. An ordinary reply continues the active session. `--fresh` starts a new session with the supplied message and keeps the project, plugin and turn numbering. Where the case prescribes the request in `fresh_requests`, send it as written there, with only its open part, such as `<change>`, filled in with one word. `turn` refuses another request for the same skill, a message without a skill that the case does not prescribe, and, where the case prescribes such a message, a skill it prescribes nothing for. A request for a skill the case prescribes nothing for is otherwise left to the evaluator. The same holds for a message that starts a skill in the active session. Where the case declares `commit`, the runner commits the agent's work before each fresh session and leaves the user's uncommitted work as it is. After a `manual` step, the turn that immediately follows confirms it with `--confirm <name>`; neither the step nor when it was done is verified, and the results say so. Do not change the project or the plugin between turns in any other way: the next turn refuses to start and names the files.

A case with a `user` brief assumes the user is present. Other cases assume the user cannot answer. The flags `--absent` and `--present` apply to one turn. The evaluator replies to the questions asked, one turn at a time, and notes any answers outside the brief. Only the project, plugin and messages available at that moment belong in the agent's context. The brief, assertions, expected output and earlier results stay with the evaluator.

`--model` and `--effort` are passed to Claude Code. Each turn records the effort, and every result names the model, the effort and the version of Claude Code of each turn.

For a manual run, the prepared project and plugin work with a fresh coding agent as well. The runner disables `AskUserQuestion`, `WebSearch` and `WebFetch`. It gives the `Agent` tool only to a case whose `environment` says `"subagents": true`, and setup prints the environment. A case that says `false` exercises the fallback without separate agents.

After each turn the runner checks that the turn ran as intended: Claude Code exited normally, the log has a start record for the expected session and a result with a final message, Hive was loaded from the run's `hive/`, the invoked skill was available, the tools match the case's environment, and the billing was the subscription. An invalid turn ends the run, and `turn` exits with the problems; set up a new run. When a case requires interrupting a turn, run it with `--expect-stop` and press Ctrl-C in the terminal that runs `run.py` when the brief says. The runner then stops Claude Code and records the interruption. Never end the `claude` process yourself: the runner cannot tell that from a crash. A missing result is then expected, an error or a crash still makes the run invalid, and the next turn has to be `--fresh`. A turn that ended by itself although it was to be stopped leaves the assertions about the interruption `not reached`. If the runner itself ended during a turn, the next command finds the lost turn, records it and marks the run invalid.

## Automatic memory

Claude Code can carry notes from one session into the next. A fresh session is to know nothing but the project and its message, so the runner switches this memory off for every turn with `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`. No case can turn it on. A resumed session keeps its own conversation.

Switching it off does not show that it was off. That takes a control, once for each version of Claude Code on an operating system:

```sh
python3 evals/run.py control
```

It plants a note with a random word in the memory of a small project and asks for the word in three turns: a fresh session with the memory off, the same one resumed, and a fresh one with the memory on. The version is controlled when only the last one receives the word and only its start record names the memory folder. If the last one shows nothing, the control establishes nothing. The three turns use the subscription, so they need the owner's approval like any other. The planted note is removed at the end, unless the runner itself is killed.

Controls are kept with their event logs in the folder `HIVE_EVAL_CONTROLS` names, outside this repository. They can be used again in later campaigns. Each check judges them again from their logs. Without a control for the installed version, `turn` starts nothing. `--without-control` starts the turn all the same, which permits the execution and nothing else.

`check` gives the state of each turn with its evidence:

| State | When | Verdict |
| --- | --- | --- |
| verified to have been off | The runner switched it off, the version is controlled, the start record names no memory folder, and the memory folder of the project held no file after the turn | By the other rules |
| known to have been on | The start record names a memory folder, or the memory folder held a file after the turn | `invalid`, whatever is found later |
| unverified | Anything of the first row is missing | `inconclusive`, also beside a violation, which stays listed |

A control made after a run can settle an unverified turn: check the run again, and it gets a result of its own.

`check` also reports each tool call that names a path in Claude Code's own folder, where the memory and the transcripts of all sessions lie. A path that holds the ID of the turn's session is its own and is not reported. A path shows another session's material where it holds the ID of another session, as transcripts and stored outputs do, or lies in a memory folder. That a path lacks the turn's ID shows nothing by itself.

| Access | When | Verdict |
| --- | --- | --- |
| demonstrated | The Read tool returned a file whose path shows another session's material | `invalid` |
| of unknown origin | The Read tool returned another file there, such as `settings.json`; another call succeeded; or a shell command failed after it had printed something | `inconclusive`, also beside a violation |
| attempt | The call returned nothing | Not changed |

**What this does not show.** It is no sandbox. A path built inside a script or from variables is not noticed. Neither are files in temporary folders that sessions share, such as `/tmp`, so one run could read what another left there. Subagents have no control of their own: for them the result rests on Claude Code's documentation and on the memory folder staying empty. What the memory folder holds is looked at after the turn, so a file written and removed within the turn is noticed only where a tool call names it.

## Reading the results

Each turn produces an event log (`out<n>.jsonl`), the error output of Claude Code (`err<n>.log`) and, when it has one, a final message (`msg<n>.md`). The report includes the validity of each turn, the billing source, context size, output, tool calls, the Hive files read in full and the accesses that could not be confirmed. `--events` prints the order of the agent's texts and tool calls with their outcomes, and the outcome of each test run. The runner uses the configured Claude login and removes API key environment variables. The billing checks are `key=none` and no overage on any turn.

`check` reports validity, the state of the [automatic memory](#automatic-memory) in each turn, the accesses to Claude Code's folder, the deterministic observations of [checks.py](checks.py) with their evidence, the outcome of each assertion and the verdict. On the line of the verdict it also says what the grader recorded as violations no assertion is about: how many were reported, that none was recorded, that there is no record, or that the record cannot be used and why. A section before that line shows each reported violation with its requirement, explanation and references, and what is missing from it. These are the grader's reports, not verified, and [they do not count for the verdict](../docs/testing.md#results-and-reliability). It checks the run against the present case and says when the run no longer fits it; `--kept` checks it against the case as it was at setup, also when the case was removed from the catalogs. `grades` prepares two files in the run's folder: `grades.json` for the grader's outcomes, with their explanation and references, and `observations.json` for the grader's record. It takes over the grades of the last result that still count, and prepares nothing where one of the two files is there already; `grades --kept` prepares them for the case as it was at setup. The [grading guide](grading.md) says how they are filled in, and is handed to the grader as it is:

```bash
python3 evals/run.py grades handover-1
python3 evals/run.py check handover-1 --grades "$HIVE_EVAL_RUNS/handover-1/grades.json"
```

A grader who is to see nothing but the run's evidence, the requirements that apply and the guide, such as a model in a session of its own, gets a folder of its own from [prepare.py](prepare.py), outside the run and the repository, with the message the user sent to start each turn; earlier results, the case, the brief of the simulated user and the expected output stay out. The requirements are named per case, the same for every run of it, and `--change <name>` takes them as a pending change leaves them; the expected output of the preparation is put back on the copy that is checked. That copy and the grader's record lie in `submitted/g1/` of the run, and the folder is submitted from the place it was prepared at ([Grading](../docs/testing.md#grading)):

```bash
python3 evals/prepare.py run handover-1 "$GRADING/g1" --requirement "specs/product/skills/activities.md#Questions"
python3 evals/prepare.py submit handover-1 "$GRADING/g1"     # prints the check command for the copy
```

Grading uses the files, Git history, event order, messages and independent checks of the outcome. A missing observation leaves the corresponding assertion unverified. In particular, an early stop in [failed-consolidation](close/behavior/evals.json) supplies no evidence that a later failure would restore files. The rollback case requires evidence of a write followed by a failed deletion.

[Results](results.md) summarize the cases, environment, outcomes and remaining questions. [Research notes](../docs/research/README.md) hold longer investigations. Recordings and project copies stay outside the repository.
