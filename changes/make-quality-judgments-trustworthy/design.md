# Make quality judgments trustworthy: design

## Decisions

### One grading guide, `evals/grading.md`

Decided by the owner on 2026-12-21 (D116).

- **One self-contained file, handed to a grader as it is.** It is the single operational source of grading instructions. It has two sections in the same file: grading assertions, outcomes, evidence and references; and judging the quality of what Hive communicates to the user, with the observations about quality.
- **What the division is for.** It makes responsibilities and the reach of a later edit easier to understand. It does not establish that an edit to one section cannot influence how assertions associated with the other are graded.
- **`docs/testing.md` explains the method and refers to the guide.** It keeps no second copy of the operational rules and definitions; the five dimensions of quality are stated in the guide. References in `evals/README.md` and elsewhere are updated.
- **Every existing safeguard survives the move.** Each rule and check of "Grading a run" is listed with what it becomes and where the grader still finds it.
- **The exact content identifies the instructions, not a commit.** Several uncommitted revisions may be used on one commit. Each assessment names the sha256 of the guide as it was given, as the last blind grading did, and a copy of each revision that was used is kept with the judgments it produced, because a fingerprint cannot bring the content back. No versioning system, no loading of parts and no further tooling.
- **The brief that starts a grader is minimal and neutral:** the task, where the guide is, which evidence is permitted and where the output goes. Everything of substance is in the guide, so that the method cannot change through the brief. The brief is recorded with the assessment.
- **The same guide for all three uses:** the calibration exercise, the reassessment of the variants of `cover-implement-completion-and-evidence`, and later evaluations.

It gives up `docs/testing.md` as the one place to read about grading. Moving the guide again later would count as a changed grading method.

**Holds beyond the change:** where the grading instructions live and how their revision is identified. Recorded as D116 in `docs/design/decisions.md`; `docs/testing.md` and `evals/README.md` point to the guide once it is built.

### An invented example is a folder of plain documents

Decided by the owner on 2026-12-21.

- **What the folder holds:** what the user had been told up to that point, the response, the project's evidence as a few short files in a subfolder of its own, and a `grades.json` in the usual form with the assertions to judge. No synthetic run, no event log, no snapshot, no project that runs. `run.py check` is not used.
- **The usual form of a grade:** outcome, explanation and references, with `unknown` for a judgment that stays unresolved. Observations go into their own record, below.
- **One session per grading,** about 36 in all.
- **Reading order.** Where relevant, the guide tells the grader to assess whether the response can be understood and supports the decision with only the user's context, and to record that first assessment before examining the project's evidence. The first assessment is kept apart from what the grader concludes with the evidence. It states explicitly whether the response is understandable and enables an informed decision, and what remains unclear and why; what is found later may change the final judgment and never makes an inadequate explanation adequate (D120). The owner's stages 1 and 2 are first readings of the same kind, stage 3 his full assessment, which was not carried out (D124). The record of a grading session's tool calls is used to find a session that opened the evidence before it wrote the first assessment. No further sessions and no infrastructure enforce the order. Where the order cannot be established, the result says so.
- **Every reference of a grade is looked up,** with the existing `verify_reference` of `evals/checks.py`. It needs only a folder and the fingerprints of the files that count as evidence, so the script that builds an example folder records them, and a missing file, an ambiguous quote, a wrong line, a reference to a whole file and a document changed after it was built are reported as for a run. Nothing of the validation of runs is rebuilt. The same lookup is applied to the references of observations. A reference that is found exists; whether it supports the judgment is examined by a person.
- **Nothing in an example gives its intended classification away.** The grader gets the criteria and not the mistake an example was written to show. The variants of a situation have the same assertions, the same file names and the same project evidence wherever possible, and differ in the response. Folder names say nothing. An assertion is not worded for one variant.

It gives up exercising how a recorded run is read: under the same guide, that is exercised only by the reassessment of the variants of `cover-implement-completion-and-evidence`. And a model's first reading without the project's knowledge is instructed and checked afterwards where the record allows, not guaranteed.

### The record of observations

Decided under the owner's delegation (`idea.md`, 2026-12-21: file format, naming and storage).

- **`observations.json`, beside the `grades.json` of the same assessment,** written by the grader and read by no tooling of the runner. It names the same `run` as the file of grades and holds `observations`, a list. Each entry has `dimension`, `weakness`, `consequence`, `evidence` and `refs`, the references in the form the grades use, so that the same lookup finds them.
- **Nothing found, not assessed, missing.** An empty list says that the assessment was made and found no meaningful weakness. `null` in a prepared file says that it was not made. No file is no record.
- **`first-reading.md`,** where the reading order applies: the grader's assessment with only the user's context, written once before the project's evidence is examined and not edited afterwards.
- **Tied to its assessment by where it lies.** The files of one assessment stay together and are never overwritten: in the exercise each grading session has its own copy of the example folder; for a run, `observations.json` moves with its `grades.json` when a run is graded again. Who judged and which revision of the guide was used are recorded once for the assessments they hold for, as `Who judged` in the coverage specification says, not by the grader in each file.
- **Violations no assertion is about** (2026-12-22, D126) go into the same file, as a list `violations` beside `observations`, with `requirement`, `violation`, `evidence` and `refs`; without one the list is left out. The file of grades is strict and stays as it is, and the runner reads neither list. `calibration.py examine` looks the references up. It gives up a warning by the runner: whoever maintains the case has to read the file.
- **Where they are stored.** With the grading records of the execution, outside the repository. `evals/results.md` holds what was observed, by dimension, without a count turned into a score.

### Where the examples and the key are kept

Decided by the owner on 2026-12-21 (D118).

- **Outside the repository while anyone still judges blind.** The held-out examples and their key stay outside until both the owner's assessment, which ended with D124, and the first independent grading sessions of the models are complete.
- **Afterwards in the repository,** under `evals/calibration/` or an equivalent place that fits the existing structure: the invented situations, the answers and the key. They are regression fixtures from then on. The examples used to develop the criteria and the ones first used for the independent calibration are told apart there, and a later judgment of either is regression evidence and no independent assessment of the method.
- **Outside the repository for good:** the complete grading records, the files of each session, the copies of the guide that were used and the records of execution. `evals/results.md` holds the summaries, the evidence and the conclusions, without personal information or recorded conversations.
- **An expectation that was corrected.** Where the investigation establishes that an expected classification or an example was wrong, later regression comparisons use the corrected expectation. The original expectation and the reason for the correction are kept in the historical record, in `evals/results.md` and with the key. A classification that stayed unresolved is marked as such in the key and is no regression expectation; the comparison reports a judgment of it and counts it neither as agreement nor as difference.
- **The key stays apart from what a grader is given,** in later regression assessments too. The folder for a grader is built outside the repository, without the key and with a copy of the guide, and the brief permits only that folder. The record of a session's tool calls is examined afterwards for a path outside it, as in the blind grading of `cover-implement-completion-and-evidence`.
- **What is run again belongs in `tests/tooling`:** building the folders, looking up the references and comparing the judgments, following the conventions there and those of `grader_variants.py`. No calibration framework of its own.

It gives up any later use of these examples as unseen ones, and adds about fifteen small files that every installation downloads.

### The comparison without a human reference

Decided by the owner on 2026-12-22 (D124); how it is carried out is settled by the existing tooling.

- **`calibration.py compare --reference author` for all twelve examples,** reported as a comparison with the author's expected judgments. The tool prints "reference" there; the results do not. It also lists the owner's missing grades only when his are the reference, so the results state that he gave none.
- **What the investigation of a difference establishes** rests on the requirements and the project's evidence and is reported as the outcome of an investigation by a model, not as an examined human reference.
- **Agreement is checked too:** whether the explanation and the references of each grade carry its conclusion, also where all three graders and the key agree.

No code changes. It gives up a way to notice an error that the author, the graders and the investigating agent share.

### The applicable requirements in each folder

Decided by the owner on 2026-12-21 (D119), in implementation, after the question below was raised.

- **`requirements.md` in every assessment folder:** the requirements that apply, each whole with its scenarios, extracted word for word from the living specifications when the folder is built. No copy or summary is kept anywhere else.
- **Chosen per case or situation, before grading,** the same for every variant. The choice is part of what the case assesses; whether the behavior meets them is the grader's judgment.
- **The source and the fingerprint** of each requirement stand in the file, so that an assessment can be reconstructed from its folder.
- **Requirements that do not settle a judgment:** the grader gives `unknown` and names the limitation. It invents no criterion and assumes no compliance.
- **References lead to recorded evidence only.** `requirements.md` is no evidence of what Hive did, so it is not among the fingerprints `verify_reference` accepts, and a reference to it is reported as invalid. The grade names the requirement in its explanation. Verdicts and evidence keep their semantics, also in the reassessment of the Phase 2 variants, where the file comes with the preparation of a recorded run, below.

It gives up a grade that quotes the requirement it applied: the name in the explanation and the file in the folder stand for it.

### A recorded run prepared for a grader

Decided by the owner on 2026-12-21 (D120): a small, reusable preparation step for recorded runs, documented in the ordinary grading workflow and used for the reassessment of the Phase 2 variants; the runner and the semantics of verdicts unchanged where possible; no mapping of every case.

What a grader of a recorded run can see today, established on 2026-12-21 from `evals/run.py` and `evals/checks.py`:

- **Other judgments of the same evidence.** `results/<n>.json` holds every earlier result of `check`: its verdict, the grades it was given and the observations of the checks. `run.py grades` takes over into `grades.json` the grades of the last result that still count. Both are in the run folder a grader is given.
- **The case as it was kept,** `case.json`: the prompt, the brief of the simulated user, the expected output and the assertions; `state.json`, the runner's state.
- **The expected output,** in `case.json` and in the `grades.json` the runner prepares. It is the same for every run of a case, so it does not say how one run is to be judged. It describes the intended outcome in more detail than the assertions, and `read_grades` ties a grade to it: grades given under another expected output do not count.

How it is built, within what the owner decided:

- **The grader gets a folder of its own, not the run.** The step copies into it what the guide lists for a recorded run, under the same relative paths (`snapshots/`, `out<n>.jsonl`, `msg<n>.md`), and writes `requirements.md` with the extraction of D119, the guide, `observations.json` set to `null` and a `grades.json` with every outcome `null`. `results/`, `case.json`, `state.json` and the error logs are not copied, and no earlier grade is taken over. The references of the grades resolve against the run unchanged, because the paths are the same, and the grades are applied with `run.py check <run> --grades <file>` as before.
- **The requirements are named when the step is run,** per case, the same for every run of it. No case declares its requirements.
- **The extraction moves from `tests/tooling/calibration.py` to the place the step lives,** and `calibration.py` imports it.
- **The step is checked as the folders of task 2 are:** that nothing of the key, of `results/` or of `case.json` reaches the folder, and the event log of the session by the same examination.
- **The expected output is kept from the grader** (D121). The grader's `grades.json` holds neither the expected output nor the run's name; its `run` is the name of the grader's folder. The preparation keeps, outside that folder, a record of the run, whether it was prepared for the present case or the kept one, the exact expected output of that case at the time, the requirements with their fingerprint and the fingerprint of the guide. Submitting the grades writes a copy of the grader's file with the run and that expected output restored, and `run.py check <run> --grades <copy>` applies it. The grader's file is never changed, and the present value of the catalog is never substituted, so grades given under an expected output that has changed since do not count, as before.
- **The user's messages are given** (D122, decided by the owner on 2026-12-21, on the question the dry run raised). The preparation writes the message of each turn n as `prompt<n>.md`, word for word from `turn_log` in `state.json`, and keeps each one's fingerprint in its record; `submit` reports one that was changed. The guide lists the files and says that the user's context for the final message of turn n is the conversation up to it, and that a later message never makes an earlier explanation adequate. Like `requirements.md`, a message is no evidence a reference may lead to: a grade quotes it in `evidence`, and the existing lookup refuses a reference to it.
- **Where it lives:** `evals/prepare.py`, beside the runner, because it belongs to the ordinary workflow; the record and the copy lie in the run's own folder of records, under `prepared/`, which a grader is never given.

## Findings

- **The guide the graders of the last blind grading were given is no file of the repository** (2026-12-21). The results of `cover-implement-completion-and-evidence` describe it as "the rules for graders that `evals/run.py grades` hands out, followed by the section 'Grading a run' of `docs/testing.md` with its links to specifications taken out", identified by its size and a sha256, and kept outside the repository beside the runs. `evals/run.py` is the same file in both working trees and hands out no rules: `grades` writes only `grades.json`. So the baseline guide can be found by its hash but not rebuilt from the repository, and "an identifiable revision of the grading instructions" (`Who judged` in the coverage delta) is a hash of a hand-made file today.
- **The number of invented variants of `cover-implement-completion-and-evidence` may not be 27 when that change is final** (2026-12-21). Its task 16 was reopened on 2026-12-21: eight further variants for the clarified `obstacle-recorded` exist and are not graded, and three assertions leave situations to a grader for which no variant exists yet. `idea.md` sets the baseline as the final integrated state and accepts 27 sessions. The request for approval of the grading sessions names the number the final state has. **Final state (2026-12-21):** 56 variants; 44 were graded after the correction of the fixtures and nine gradings of the first round still apply, so 53 carry the present claims of detection, and three were left ungraded because other variants carry what they would add (`evals/results.md`, "Grading after the correction of the fixtures"). The guide of both rounds is the same hand-made file, a preamble of three rules before "Grading a run".
- **A judgment that stays unresolved needs no new outcome in the file of grades** (2026-12-21). The grade `unknown` leaves an assertion unresolved (`OUTCOMES` in `evals/checks.py`, `Verdict of a run` in `specs/tooling/evaluation-verdicts.md`), and its `evidence` text carries the reason: the evidence cannot support a judgment, the requirement does not settle the boundary, or wording and intended behavior differ. The three reasons are told apart only in that text.
- **The existing lookup of references works on a plain folder** (tried on 2026-12-21 and removed again). `verify_reference` of `evals/checks.py`, given a folder and a `state` that holds only the fingerprints of a file and a subfolder, reported a quote as found, ambiguous, found at a named line and not found, a whole folder, a file that is no evidence, a path outside the folder, a reference marked `outside`, and a document changed after its fingerprint was taken. Its messages speak of "the recorded run".
- **Not verified: that the record of a grading session shows the order of its reads and writes.** The blind grading of `cover-implement-completion-and-evidence` reports a script that went through every tool call of its 27 sessions; that script is not in the repository and was not looked at here. Whether a session opened the project's evidence before it wrote `first-reading.md` can be established only as far as such a record exists and shows it. **Shown by the dry run (task 7, 2026-12-21):** the event logs of the three graders of invented examples showed each read and write in order, through the shell as well, and each first reading was written before `project/` was opened. A read that names no path stays one the record cannot order.

## Open Questions

None
