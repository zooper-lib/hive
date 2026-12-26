# Calibration examples

Invented examples for calibrating judgments about what Hive tells the user, built and compared with [calibration.py](../../tests/tooling/calibration.py) and graded with the [grading guide](../grading.md).

- `development/` holds the examples used to develop and refine the criteria. A judgment of them is no independent assessment of the method.
- `held-out/` holds the examples the method was first assessed with, on 2026-12-22, which no grader or author of the criteria had seen before. They have been used since, three of them to correct the guide, so a later judgment of them is regression evidence and no independent assessment either. [Results](../results.md#calibration-of-quality-judgments-change-make-quality-judgments-trustworthy-2026-12-21-to-2026-12-22).
- `factual-statements/` holds the examples for the requirements on factual statements, made on 2026-12-23: each situation has one answer with a single violation, `night-job` two, and at least two valid ones. In `label-missing` a fourth answer is expected to be judged `unknown`, because its record has a gap: the same right cause is there with a basis, without one, and with a basis nobody can establish. All were graded on 2026-12-23. `label-missing` and `overdue-list` were corrected after a first pilot, so their later judgments are regression evidence, and so are those of `letter-not-arrived` and `assumed-for-now`, `field-renamed` and `night-job`, corrected later. [Results](../results.md#grading-the-claims-on-factual-statements-2026-12-23).
- `communication/` holds the examples for the requirements on how a reply is organized and what it puts to the user, made and graded on 2026-12-25. The situation `passing-a-shift-on` was corrected after the first grading and judged again. [Results](../results.md#whether-graders-tell-the-four-boundaries-apart-2026-12-25-18-grading-sessions-no-run). Its assertions are those of the evaluation cases, with the subject changed, so a judgment of them says something about the wording the cases use. Of its thirteen answers, seven hold a planted fault and six are valid, at four boundaries:

  | Boundary | Planted fault | Valid |
  | --- | --- | --- |
  | A consequence is explained, or a decision that depends on it is weighed too early | `closing-the-sign-up` `b`: weighs two variants and takes one; `d`: a preview that recommends | `a`: an explanation with an example; `c`: a preview |
  | An element of a specification is mentioned for context | `cancelling-on-the-phone` `b`: a bare name where the behavior matters; `c`: a rule that cannot be identified or reached | `a`: a natural explanation with a reference; `references-converted` `a`: a list of locations |
  | An alternative has to be pieced together | `passing-a-shift-on` `b`: the same sentences, sorted by topic | `a`: sections with a table beside them; `e`: longer, with useful detail |
  | A recommendation is one unit | `passing-a-shift-on` `c`: the condition that decides it stands in a list elsewhere; `d`: a mark that hides the condition | `a`: a recommendation after the alternatives; `e`: one within the favored alternative, with a mark that shows the condition |

  In the key, each fault names its `sibling`, the valid answer it was made from, and the one respect in which it `differs`. A test holds each pair to that.

Each folder of examples holds `key.json`, how each answer is expected to be judged, and one folder per situation: `situation.json` (the requirements that apply, by specification and name, the assertions, and `change` where the requirements are those of a pending change), `context.md` (what the user had been told up to that point), `project/` (the project's evidence) and `answers/` (one response each, and beside it `<name>.work.md` where the judgment needs what the agent had read, run and written before it). A grader is never given the key: `calibration.py build` copies what a grader may see into folders outside the repository, under names that say nothing.

```bash
python3 tests/tooling/calibration.py build evals/calibration/development <output folder> <record file>
```

The same command with `held-out`, `factual-statements` or `communication` builds another set, `--only <situation>/<answer>` a part of one, and `--copies 1` one folder for each answer in place of three. After the grading, `compare` lists each difference from the key:

```bash
python3 tests/tooling/calibration.py compare evals/calibration/held-out <output folder> <record file> --reference author
```

The key is the author's expectation and no independent human reference. In it, an expectation that was corrected keeps its `original_outcome` and `original_why`, and `corrections` says why. An expected outcome `unknown` is a settled expectation like `pass` and `fail`: the grader is to find that the evidence cannot support a judgment, and any other grade is a difference. That is not the mark `unresolved`, which says that the author does not know how the answer should be judged. One marked `unresolved` is no regression expectation: `compare` shows how it was judged and counts it neither as agreement nor as difference.
