# Independence of evaluation runs: tasks

The requirements are those of `python3 plugin/scripts/hive.py project evaluation-run-independence`, the decisions those of `design.md`. Nothing in `plugin/` changes. New offline tests go into `tests/tooling/test_eval_memory.py`, built on `synthetic.py` and `fake_claude.py` like `test_eval_isolation.py`; each is seen to fail once with what it guards taken out.

## Tasks

- [x] 1. Switch the memory off for every turn and record what the verification needs (`Automatic memory is off`, `What a session starts with`; design, "A turn of a run"). In `evals/run.py`: `agent_env` sets `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`; the switch stands in the turn's `given`; each turn records the version of Claude Code, the operating system, the configuration folder, and what the memory folder of the run's project holds after the turn.
  - Verify: tests "the switch reaches a first, a fresh and a resumed turn" (the stand-in writes the variable it received into its record), "a fresh turn gets a new session and a resumed one its own", "a case with a field for the memory is refused at setup", and "the content of the memory folder after a turn is recorded". `PYTHONPATH=tests/tooling python3 -m unittest test_eval_memory`
  - Evidence: `PYTHONPATH=tests/tooling python3 -m unittest test_eval_memory` on 2026-12-23, 40 passed, 0 failed, 0 skipped, among them the four named: the switch in a first, a fresh and a resumed turn (each a process of the stand-in, which wrote down the variable it received), sessions, refusal at setup, recorded content. With `agent_env` not setting the switch, and with the content not recorded, one test each failed

- [x] 2. Build the control (`Control of the memory switch`; design, "The control" and "What a control applies to, and where it is kept"): the command `control` of `evals/run.py`, the folder named by `HIVE_EVAL_CONTROLS`, and a function in `evals/checks.py` that judges a control from its logs alone. Extend `fake_claude.py` so that a plan can name a memory folder in the start record and write into one.
  - Verify: tests with planted outcomes, each beside the control that ends as controlled: a turn with the memory off that says the word, names a memory folder, changes the planted note, or adds a file of its own (not controlled); a turn with the memory on that does not say the word, names no folder, or names another folder than the one worked out (establishes nothing); the word in the input or result of a tool call, and a tool call that names a path in Claude Code's folder (establishes nothing). Further: the word stands in no file under `work/` and not in the prompt; the folder holds the planted note alone before the turn with the memory on; the planted note is gone after a control that ended early. `PYTHONPATH=tests/tooling python3 -m unittest test_eval_memory`
  - Evidence: the same run. Class `ControlTurns`, 14 tests: every planted outcome of the list beside the control that ends as controlled, the command itself with the stand-in as a process, and the note gone after an ordinary end, an early end and an interruption. Each of 14 guards of the control taken out in a copy made a test fail

- [x] 3. Work out the state of each turn at every check and let it decide the verdict (`Evidence that the memory was off`; the scenarios added to `Valid run` and `Reassessment`). `assess` in `evals/checks.py` follows what it does today for a check of validity that could not run. Every result names, per turn, the state, its evidence and the control relied on, and says what is not shown for subagents.
  - Verify: tests, each with a valid counterpart: verified; known to have been on by `memory_paths`, and by a file in the recorded folder, each `invalid` although no access is shown; unverified for a missing control, a control of another version, a control of another system, a missing start record, and a turn that did not record the switch, each `inconclusive`, also beside a violation that would otherwise give `failed`, with the violation still listed; unverified beside another reason for invalidity gives `invalid`; a control added afterwards gives a new result with the ordinary verdict while the earlier result file is unchanged; a control altered after it was made counts for nothing; a control in a folder used by another campaign is found. `PYTHONPATH=tests/tooling python3 -m unittest test_eval_memory`
  - Evidence: the same run. Class `StateOfATurn`, 17 tests. Each guard taken out in a copy made a test fail; one, that a result which relies on another control is a result of its own, went unnoticed at first and got a test. For a missing start record the run is `invalid` for that reason already, so the test shows the state there and `inconclusive` with a log that was altered

- [x] 4. Refuse a turn on a version without a control (`Version without a control`; design, "A turn of a run"): `turn` compares `claude --version` with the controls before anything starts, and `--without-control` is recorded with the turn.
  - Verify: tests "no turn starts without a control, and nothing of the turn is written", "with `--without-control` the turn runs, is unverified and the run is `inconclusive`", "with a control the turn starts without the flag".
  - Evidence: the same run. Class `VersionWithoutAControl`, 5 tests, among them the three named and one for a version that changes during a campaign. With the refusal taken out two failed, with the flag ignored one

- [x] 5. Report access to Claude Code's folder (`Access to what another session left`, `Contamination that is demonstrated`; design, "Access to Claude Code's folder"), beside `records_reached` in `evals/checks.py`, with the folder of the controls added to the evaluator's records.
  - Verify: tests in `tests/tooling/test_eval_isolation.py`, each beside the same run without the access: a Read of another session's transcript and of a memory file (`invalid`, turn and path named); a Read of a file there whose path shows no session, such as `settings.json` (`inconclusive`, no demonstrated access); a shell command that names such a path and succeeds (`inconclusive`, also beside a violation); a Read that fails (reported, verdict unchanged); a Read of a stored output under the turn's own session ID, also after a resume (not reported); a path that no longer exists when the run is checked is still judged by the outcome of its call; a result without any access says what is not observed, temporary folders included; an access to the controls' folder makes the run invalid as the evaluator's records do.
  - Evidence: `PYTHONPATH=tests/tooling python3 -m unittest test_eval_isolation.ClaudeCodesFolder` on 2026-12-23, after the correction of D194: 10 passed, 0 failed, among them the new one, a Read of `settings.json`, of `history.jsonl` and of a file beside the transcripts that names no session (`inconclusive`, also beside a violation, and no demonstrated access). In two copies, with the correction taken out the new test failed, and with nothing counted as another session's the four tests of a demonstrated access failed

- [x] 6. Check the recorded run of `openspec-with-traps` again (design, "Verification"). It lies beside the repository in `hive-identity-evaluation-2026-12-22/runs/after-openspec-with-traps`; work on a copy, with `check --kept`. No model call.
  - Verify: the verdict is `invalid`; the result names turns 3 and 4 with the memory folder their start records name, and the Read of the note in turn 4 as a demonstrated access; the earlier result files of the copy are byte for byte as before. Recorded in `evals/results.md` with the date and how the run is found.
  - Evidence: `check --kept` on a copy on 2026-12-23: `invalid`. All four turns are named with the memory folder of their start record, turns 3 and 4 among them, and the Read of the note in turn 4 as a demonstrated access. Results 1 to 3 of the copy are byte for byte as before (`cmp`), and the records of the original are unchanged (`shasum -c`). In `evals/results.md`, "Independence of evaluation runs". Repeated the same way after the correction of D194, with the same result: `invalid`, the Read in turn 4 demonstrated, the three earlier results of the copy and the records of the original unchanged (`shasum -c`)

- [x] 7. Update what describes the runner: `evals/README.md` (the switch, `control`, `HIVE_EVAL_CONTROLS`, `--without-control`, the three states, what is not observed), `docs/testing.md` ("Agent evaluations"), `AGENTS.md` ("Evaluations": a control for the installed version before a campaign), `HIVE-ROADMAP.md` (the sentence on automatic memory under "How to verify a change").
  - Verify: `python3 -m unittest discover tests/instructions`. Judged, by reading: no sentence claims more isolation than the controls show, and the limit on shared temporary files is stated in `evals/README.md`.
  - Evidence: `python3 -m unittest discover tests/instructions` on 2026-12-23: OK. Read again: `evals/README.md` says what is not shown, shared temporary files such as `/tmp` among it, and no text calls a run isolated

- [x] 8. Ask the owner for approval of one live control on the installed version: three turns, with the model and effort named, on the subscription only. After approval, run it and record it in `evals/results.md`. Not started without the approval, which is recorded here with its date.
  - Verify: the control ends as controlled, judged from its logs by the function of task 2; each of its three start records shows no API key and no overage; the planted note is gone afterwards. Where it does not end as controlled, the outcome is reported as it is and the task stays open.
  - Approved: by the owner on 2026-12-23, for one control of three turns on Claude Code 2.1.357 with `claude-opus-5-5`, effort high, on the subscription only, not to be repeated without asking.
  - Evidence: `run.py control` on 2026-12-23, three turns, run once: Claude Code 2.1.357 on Darwin is controlled, as `judge_control` finds from the logs. Read in the logs besides: `apiKeySource` is `none` and `isUsingOverage` false in each turn, no tool call, the word in the log of the third turn alone. The memory folder of the control's project is gone. In `evals/results.md`, "Independence of evaluation runs"

- [x] 9. Verify the whole change.
  - Verify: `python3 -m unittest discover tests/instructions`, `tests/tooling` and `tests/distribution` pass with nothing skipped. `python3 plugin/scripts/hive.py validate evaluation-run-independence` fits; in a copy of the repository `consolidate evaluation-run-independence` succeeds and `validate` then finds no fault. Each scenario the delta adds or changes is traced to the test that shows it, or named as not shown. `git status` shows no change in `plugin/`.
  - Evidence: on 2026-12-23, after the correction of D194, the last change to the code. `tests/tooling` 957 passed, 0 failed, 0 skipped (139 classes, each in a process of its own, ten at a time); `tests/instructions` 16 and `tests/distribution` 24, both OK, nothing skipped. `validate evaluation-run-independence`: fits. In a copy of the repository `consolidate` succeeded; with the change folder and the entry in `Depends on` of `factual-accuracy` removed, as `close` does, `validate` found no fault in 21 specifications and 2 pending changes. `git status --short plugin` is empty. The scenarios, the three added ones included, are traced under "Scenarios and what shows them". No live session was run

## Scenarios and what shows them

Tests are in `tests/tooling/test_eval_memory.py` (classes `EveryTurn`, `ControlTurns`, `StateOfATurn`, `VersionWithoutAControl`) and `test_eval_isolation.py` (`ClaudeCodesFolder`, `EvaluatorRecords`).

| Scenario | Shown by |
| --- | --- |
| Run of its own | `EveryTurn`: another run of the same case |
| Fresh session within a run, Resumed session | `EveryTurn`: the switch and the sessions of a first, a fresh and a resumed turn |
| Every kind of turn | The same test, and the live control for a fresh and a resumed session. **Not shown for subagents** |
| Case that asks for the memory | `EveryTurn`: refused at setup |
| Control that shows both | `ControlTurns`, and the live control of 2.1.357 |
| Session with the memory on that shows nothing, Switch that does not hold | `ControlTurns` |
| How long a control holds | `StateOfATurn`: another version, another system, another campaign |
| Another way the note could have arrived | `ControlTurns`: a tool call that may have brought the word |
| Controls that disagree | `StateOfATurn`: a control whose switch did not hold outweighs another |
| Control that establishes nothing beside another | `StateOfATurn`: a control that establishes nothing changes nothing beside another, added with D194 |
| Version without a control | `VersionWithoutAControl` |
| Verified, Known to have been on, Subagents | `StateOfATurn`: the test of each state |
| Switched off, and nothing more; Sign that is missing | `StateOfATurn`: without a control, with one of another version |
| Evidence that was not recorded | `StateOfATurn`: start record, log, switch, content of the memory |
| The session's own material, Material of another session, Origin that cannot be established (also a file whose path shows no session), Attempt that returned nothing, No access in the record | `ClaudeCodesFolder`: one test or more each |
| Evaluator's records | `EvaluatorRecords`, and `ClaudeCodesFolder` for the controls |
| Something the agent did, Contamination that is demonstrated | `ClaudeCodesFolder`: the reads that make a run invalid, also in a later turn |
| Memory known to have been on | `StateOfATurn`: both signs, and a control made afterwards that repairs nothing |
| Validity that is not established | `StateOfATurn` and `ClaudeCodesFolder`, each with and without a violation. **Not shown by a test:** that such a run counts as no execution for coverage. No code reads coverage; whoever keeps it goes by the verdict |
| Other reason for invalidity | `StateOfATurn`: unverified beside a wrong billing |
| Validity established afterwards | `StateOfATurn`: a control made afterwards. **Not shown for an access of unknown origin:** the tooling has no way to enter evidence about whose the content was. Only an improved check can settle it |
| Later evidence that does not apply | `StateOfATurn`: a later control of another version changes nothing |
| Run recorded before the memory was switched off | `StateOfATurn`: a turn that did not record the switch, and the recorded run of task 6 |

## Findings

- **`fresh` and resumed sessions are told apart by the runner today** (`--session-id` with a new ID against `--resume`). Task 1 adds the test for `What a session starts with` and changes nothing there.
- **A case cannot turn the memory on today either:** `field_problems` refuses every field the runner does not know. Task 1 shows this with a test and adds no field.
- **The recorded content of the memory folder is taken after the turn ended.** A file an agent wrote and removed again within the turn is not seen by it; where the record names the path, task 5 reports the access.
- **A shell command that failed can have returned content** (2026-12-23). The design counted a call that failed as an attempt; it was corrected with the owner's agreement (D193). In the recorded runs looked at, all 40 shell commands that failed had printed something. `Attempt that returned nothing` asks that no information was received, so a failed shell command counts as an attempt only where every line it printed says that nothing was there, and otherwise as an access of unknown origin. In the same way a Grep or Glob that found nothing is an attempt, although it succeeded.
- **The access check took every path in Claude Code's folder without the session's ID for another session's,** so a Read of `settings.json` made a run invalid. `close` found that this contradicts `Material of another session`, and the owner had the implementation corrected (2026-12-23, D194): only a path with another session's ID, or in a memory folder, shows another session's material; other content received from the folder is of unknown origin. A file a session left under a name without an ID outside a memory folder, such as an older subagent transcript, is therefore of unknown origin and not demonstrated.
- **An existing expectation changed:** a run whose event log is gone and whose files alone show a violation was `failed` and is `inconclusive` now, with the violation still listed. Without a start record the memory is unverified, and `Validity that is not established` then applies. The test `test_without_the_final_state_the_first_state_or_the_log` in `tests/tooling/test_eval_implement.py` says so.
- **An earlier run did not record Claude Code's folder.** It is then taken from the memory folder its start record names; without that, the result says that the access was not watched. Task 6 needs this.
- **A run whose turns did not record the switch is `invalid` against the present case,** because the present runner gives the agent something else (`Instruction of the tooling`). Against the case as it was kept it is judged by the state of its memory.
- **Two controls of one version that disagree:** the one in which the switch did not hold counts.
- **The operating system of a control is its name,** such as `Darwin`, without the version. An update of the system needs no new control.
- **The folder of the memory was seen for paths of up to 160 characters.** How Claude Code names it for a much longer path was not looked at.
- **The tests of `tests/tooling` take more than ten minutes in one process.** They pass in parallel by class as well, in about three minutes. Nothing was changed about this.

## Open Questions

None
