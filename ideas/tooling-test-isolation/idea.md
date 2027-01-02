# Tests of the evaluation tooling that leave state behind

## What and why

During the change `make-eval-verdicts-trustworthy`, tests in `tests/tooling` twice left state behind for the tests after them. Each time, tests in other modules failed, and only in a full serial run, far from the cause. A leaked replacement of a function can also make a later test pass that should fail. Each leak was corrected where it occurred, but nothing catches the next one. Deferred to separate work by the owner on 2026-12-19 (D111).

## What was found

- **Cleanups that never ran (task 12, 2026-12-18).** `AssertionIdentity.contradicted` built its run through an object made by hand, whose cleanups were never registered with a test. Its run folder, its environment and the replacement of the protection stayed in place for the later tests, and the tests with the real protection failed only in the whole suite. Its cleanups now run with the test that uses it.
- **Patches restored in the wrong order (task 15.49, 2026-12-19).** A test set `GIT_DIR`, `GIT_INDEX_FILE` and `GIT_WORK_TREE` in a `with` block and built its run inside it. The run's own `patch.dict(os.environ, ...)` captured the environment with these variables, and stopping it at cleanup, after the `with` had ended, put them back. Nine tests of other modules failed in the full run. The variables are now lifted after that patch.
- **Protection flags left on disk.** Tests with the real protection that failed during development left `uchg` and `uappnd` flags in temporary folders, which `chflags -R nouchg,nouappnd` had to clear. `shutil.rmtree(..., True)` in the cleanups hides a folder it could not remove. The new tests lift the flags through `run.release` in their cleanup.

- **A race in the test double of the protection (found 2026-12-25, not corrected).** `SyntheticRun.protected` in `tests/tooling/synthetic.py` iterates the set `PROTECTED` while the runner's watcher thread adds to it. `Protect.test_protection_after_a_change_is_set_while_the_turn_runs` then ends with `RuntimeError: Set changed size during iteration`: once in a full run of the suite, and in one of five runs of the test alone. It leaves no state behind and says nothing about what the test checks, but it makes a run of the suite fail by chance. Iterating a copy taken in one step would remove it.
- **The same race seen again (2026-12-30).** It ended one of 1,402 tests in a full run. Repeated 15 times each, the class failed twice on a copy of the committed state and never in the working tree. Three repetitions before that had ended with one error each, which was not read. So any verification that needs the whole suite can fail at random. Going over a copy of the set would remove it.
- **And again (2027-01-02),** while `technical-requirements-in-design` was closed: the one error in a full run of the suite, with six modules at a time. The module passed when it was run again by itself. Not corrected.
- **Failures that depend on how the suite is started (found 2026-12-25).** Started as a background job of a shell, a full run of `tests/tooling` reported three failures that are none: `test_ctrl_c_as_the_signal` in `test_hive.py` and two of `TurnProcess` in `test_eval_record.py` send SIGINT, which such a job ignores. Started in the ordinary way they pass. Nothing says so where the suite is described.
- **A failure of `git commit` with an unknown cause (observed once, 2027-01-02).** In a run of the whole `tests/tooling` during `migrate-technical-requirements`, `git commit` ended with status 128 while `test_eval_implement.CompletedTaskCheckIncomplete` set up a temporary project. The test did not keep the output of Git. The class then passed six times side by side, 27 tests each, and in a full run of all 1,727 tests later that day, with seven classes at a time. Whether it has to do with state that another test left behind is not known.

## Approach proposed, not decided

Let `tests/tooling/synthetic.py` provide `setUpModule` and `tearDownModule`, imported by every module that sets up runs. They would compare the environment variables, the working directory and the functions of `run`, `checks` and `evidence` at the start and end of each module, and fail the module that leaves something behind, naming it. It would be shown to work by putting back the two leaks above.

## Directions, not decided

The owner asked to look first at established mechanisms and practice before a guard that inspects the internals of modules:

- `patch` as a decorator or context manager instead of `start` and `stop` in cleanups, so that patches are undone in the reverse order of being made.
- `addCleanup` registered at the moment each patch or folder is made, and `TestCase.enterContext` where the supported Python versions have it (3.11 and later).
- Cleanups that fail loudly where a folder cannot be removed, instead of `ignore_errors`.
- Running each module in its own process, which keeps a leak from reaching other modules but also hides it.

## Open Questions

- Do these practices remove the causes found, or is a guard still needed, and at what cost to the suite's time?
