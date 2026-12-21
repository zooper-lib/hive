# Structure of the evaluation tooling

## What and why

The second independent review of the change `make-eval-verdicts-trustworthy` (2026-12-19) found duplication and mixed responsibilities in `evals/run.py`, `evals/checks.py` and `evals/evidence.py`. None of it is a defect. The owner kept it out of that change (D109), so that Phase 1 of `TESTING-ROADMAP.md` is completed without growing further.

## What was found

- **Duplicated helpers.** The SHA-256 of a file exists twice (`run.file_digest`, `checks.file_fingerprint`). "Paths whose record differs" is computed in five places (`run.changed_paths`, `checks._changed`, inline in `run.context`, `checks.general`, `checks._difference`). The results of a run are read in two (`run.keep_result`, `run.last_grades`). The Git environment was made one function by that change; the other helpers were not merged.
- **Mixed responsibilities.** `run.py` takes its recording primitives from `checks.py` (`state_of`, `keep`, the fingerprints, `turn_problems`, `request_kind`, `CAPABILITIES`). `checks.py`, about 2,000 lines, holds the model of a run's record, the combination of outcomes into a verdict, which the specification `evaluation-verdicts` governs, and the checks of 18 single cases. The reviewer proposed separating the record model and the verdict from the checks of the cases.

## Directions, not decided

- Merge the helpers, each into the module that owns the concept.
- Separate the record model, the verdict and the checks of the cases into modules of their own.

Either one changes no verdict. The tests of `tests/tooling` show that, and faster tests (`ideas/faster-evaluation-tooling-tests/`) would make such a refactoring cheaper to verify.

## Open Questions

- Whether either direction is worth what it costs, and when.
