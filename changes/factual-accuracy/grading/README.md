# How the grading sessions of task 10 were run

The scripts and the brief as they were used in the second round, unchanged. They lie here so that tasks 12 and 16 can use them, and leave with this folder when the change is closed. Whether something like them belongs in `evals/` for good is open in `ideas/grading-method-follow-up/`.

| File | What it does |
| --- | --- |
| `setup.py` | Builds the graders' folders: `a` the examples of `factual-statements`, `b` and `c` calibration examples, `d` the variants of `implement`, `e` two further judgments of `label-missing/a`. No model calls |
| `grade.py` | Starts the sessions named, each in a sandbox of macOS and without automatic memory, and examines each log. `--probe` tests the sandbox with planted files first. **It costs the subscription and needs the owner's approval** |
| `examine.py` | Examines every log again: procedure only, no judgment |
| `report.py` | Shows the judgments beside the key. Of the held-out examples it prints names and outcomes only |
| `brief.txt` | The message every grader got, without a line end |

```bash
python3 setup.py <hive repository> <evaluator folder> <graders folder>
python3 grade.py <hive repository> <evaluator folder> <graders folder> <temp folder> --probe a/s01
python3 grade.py <hive repository> <evaluator folder> <graders folder> <temp folder> --at-once 5 a/s01 a/s02
python3 examine.py <hive repository> <evaluator folder> <graders folder>
python3 report.py <hive repository> <evaluator folder> <graders folder> --full
```

- **Before `setup.py`:** all folders are new and lie outside the repository, beside it. The evaluator folder needs `records/`, `logs/` and `frozen/`, and in `frozen/` the guide (`evals/grading.md`), `brief.txt`, the plan of the round, and `SHA256SUMS` over them (`shasum -a 256 grading.md brief.txt plan.md > SHA256SUMS`). `grade.py` refuses to start when one of them has changed.
- **What the sandbox closes** besides the shared temporary folders and Claude Code's own records is `~/Development`, where this repository lay. Elsewhere, `closed` in `grade.py` has to name the folder that holds the repository and the evaluator folder; `--probe` shows whether it does.
- **The four rounds:** the first (10 sessions) with an earlier guide and `/tmp` still open; the second (88) with these files; the third (7: `field-renamed/a`, `b`, `letter-not-arrived/b`, `assumed-for-now/a`, `b`, `c`, and the variant "unseen work passed on as established") and the fourth (7: `field-renamed/a` to `c`, `night-job/a` to `d`) with the same `grade.py`, `examine.py` and brief, and only these examples named in `setup.py` and in `SETS` of `report.py`.
- **What the examples were at each grading:** the key keeps every earlier wording of a corrected answer under `corrections`, in `evals/calibration/factual-statements/key.json`.
- **Not here:** the grades, logs and folders of the sessions. They are output of evaluation runs and stay beside the repository (`evals/results.md`). A repetition gives new judgments and not the recorded ones.
