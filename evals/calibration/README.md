# Calibration examples

Invented examples for calibrating judgments about what Hive tells the user, built and compared with [calibration.py](../../tests/tooling/calibration.py) and graded with the [grading guide](../grading.md).

- `development/` holds the examples used to develop and refine the criteria. A judgment of them is no independent assessment of the method.
- `held-out/` holds the examples the method was first assessed with, on 2026-12-22, which no grader or author of the criteria had seen before. They have been used since, three of them to correct the guide, so a later judgment of them is regression evidence and no independent assessment either. [Results](../results.md#calibration-of-quality-judgments-change-make-quality-judgments-trustworthy-2026-12-21-to-2026-12-22).

Each folder of examples holds `key.json`, how each answer is expected to be judged, and one folder per situation: `situation.json` (the requirements that apply, by specification and name, and the assertions), `context.md` (what the user had been told up to that point), `project/` (the project's evidence) and `answers/` (one response each). A grader is never given the key: `calibration.py build` copies what a grader may see into folders outside the repository, under names that say nothing.

```bash
python3 tests/tooling/calibration.py build evals/calibration/development <output folder> <record file>
```

The same command with `held-out` builds the other set. After the grading, `compare` lists each difference from the key:

```bash
python3 tests/tooling/calibration.py compare evals/calibration/held-out <output folder> <record file> --reference author
```

The key is the author's expectation and no independent human reference. In it, an expectation that was corrected keeps its `original_outcome` and `original_why`, and `corrections` says why. One marked `unresolved` is no regression expectation: `compare` shows how it was judged and counts it neither as agreement nor as difference.
