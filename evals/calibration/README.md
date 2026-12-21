# Calibration examples

Invented examples for calibrating judgments about what Hive tells the user, built and compared with [calibration.py](../../tests/tooling/calibration.py) and graded with the [grading guide](../grading.md).

- `development/` holds the examples used to develop and refine the criteria. A judgment of them is no independent assessment of the method.

Each folder of examples holds `key.json`, how each answer is expected to be judged, and one folder per situation: `situation.json` (the requirements that apply, by specification and name, and the assertions), `context.md` (what the user had been told up to that point), `project/` (the project's evidence) and `answers/` (one response each). A grader is never given the key: `calibration.py build` copies what a grader may see into folders outside the repository, under names that say nothing.

```bash
python3 tests/tooling/calibration.py build evals/calibration/development <output folder> <record file>
```
