# Faster tests of the evaluation tooling

## What and why

`python3 -m unittest discover tests/tooling` took about 37 s before the change `make-eval-verdicts-trustworthy` and about five minutes after it. `AGENTS.md` asks for it after every change to `plugin/`, so the time is paid often. Kept out of that change by the owner on 2026-12-19 (D102): an optimization is work of its own, and no coverage is given up for it.

## What was found

Measured on 2026-12-19 on macOS with Node v25.2.1, with the working tree of that change (391 tests, all passing, 279 s; the reviewers of the change measured 326 s):

- **Subprocesses take about 90 %** of a typical test. Profiled with `cProfile` on `SuiteAfterCorrection.test_whole_suite_still_counts` in `tests/tooling/test_eval_testruns.py` (2.1 s):
  - About half is Git. `checks.git_state` runs four Git commands for every recorded state, and `check` computes the fingerprint of every snapshot again (`Run._verify`; `state_of` ran 63 times in this one test).
  - About a quarter is real `node --test` runs, which the checks of the fix case make on a copy of the project.
  - Copying snapshots takes about a tenth.
- **Per module:** `test_eval_checks` 83 s, `test_eval_controls` 40 s, `test_eval_interventions` 38 s, the others 13 to 24 s.
- **Two tests that go through every case** take 28 s together: `AssertionIdentity.test_reversed_assertions_keep_every_observation_on_its_wording` (15 s) and `EveryRegisteredCheck.test_names_an_existing_case_and_assertion_and_never_passes_an_untouched_run` (13 s).
- The rest is spread evenly: 0.5 to 2.5 s for each test that builds a run through `run.py`.

Nothing was measured on Linux.

**Two tests are sensitive to load** (2026-12-19, during the second round of corrections). `TurnProcess.test_a_interrupted_as_announced` and `test_b_interrupted_without_announcement` in `tests/tooling/test_eval_record.py` time out after 30 s in `communicate` when the modules run in five parallel processes; they did so 3 times of 3 on an untouched copy of the commit before that round, and pass alone and in a serial run. Running the modules in parallel, as suggested below, needs this solved first.

**`tests/tooling/detection.py` took eight and a half minutes on 2026-12-24,** where its header says about two (change `complete-task-with-added-check`). It runs the tests of a case once for each changed check, and `check-shows-nothing` has 30 tests since that change, 11 before. Neither the time nor the header was corrected.

## Directions, not decided

- Compute a state's fingerprint once per `check` instead of once per use, or read the Git state with fewer commands.
- Share one set-up project between tests that only read it.
- Run the modules in parallel.

Whatever is chosen, the real `node --test` runs and the runs through `run.py` stay: they are what makes the tests show what the maintainer runs.

## Open Questions

- Which of these is worth its complexity, measured against the time saved.
