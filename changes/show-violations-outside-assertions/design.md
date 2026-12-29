# Show violations outside assertions: design

## Decisions

### The record is a file of its own beside the grades

Decided by the owner on 2026-12-28.

- **`prepare.py submit` puts the grader's `observations.json` beside the copy of the grades,** byte for byte. `run.py check` reads the record that lies beside the grades file it was given. The command stays as it is. Where the two lie was corrected after the owner's review of the plan: see "A submission lies in a folder of its own".
- **The file of grades keeps its strict form** (`FILE_FIELDS` in `evals/checks.py`), and the record lies where the earlier decision D117 has it: beside the grades of the same assessment.
- **`check` alone judges the record,** in every state. `submit` interprets nothing: a record whose content is malformed arrives as it is and is reported as one that cannot be used. A file that cannot be read from the disk is something else and stops the submission (`Grader's file that cannot be read`, delta for `specs/tooling/evaluation-verdicts.md`).
- **The record stays out of the calculation of the verdict.** It is read after `checks.assess` has returned, by a function that `assess` and `verdict` never call. Whatever goes wrong while reading it, an error of the code included, ends in "the record cannot be used" with the reason, never in a check without a verdict.

Not chosen: the record as a further field of the file of grades, which opens the strict file for a field no grader may write and splits the judgment of the record between two scripts; and an option `check --observations <file>`, with which a later check of the same grades without the option would say that there is no record.

### A submission lies in a folder of its own

Decided on 2026-12-28 under the owner's delegation, after his review of the plan asked for the smallest reliable correction of the paths, without a rule about names that is not shown to be needed.

- **What was found.** `_record_path` in `evals/prepare.py` puts the record of a preparation at `prepared/<folder name>.json`, and `submit` writes its copy of the grades to `prepared/<folder name>.grades.json`. Every file `prepared/X.json` is therefore the place of the record of a folder named `X`. The copy of the grades of `g1` lies where the record of the preparation of a folder `g1.grades` lies. The copy of the grader's record as first designed, `prepared/g1.observations.json`, would have lain where that of `g1.observations` lies.
- **Reproduced on the code as it is,** with the synthetic run of `tests/tooling/test_prepare.py` and two folders prepared for it:
  - **`g1` and `g1.grades` prepared, then `g1` submitted:** the record of the preparation of `g1.grades` is replaced by the grades of `g1`, and nothing says so.
  - **Then `g1.grades` submitted:** `submit` takes the grades of `g1` for the record of its own preparation, writes `prepared/g1.grades.grades.json` with the run and the expected output from it, and ends in a `KeyError`. `check` accepts the file it left and gives a verdict.
  - **`g1` submitted, then `g1.grades` prepared:** refused, "exists already", and nothing is lost.
  - **With the order of submitting again as first designed,** a submission of `g1` would also have removed or replaced the record of the preparation of `g1.observations`.
- **`submit` writes into `submitted/<folder name>/` in the run:** `grades.json`, the copy of the grades, and `observations.json`, the copy of the grader's record. `prepared/` holds the records of preparations and nothing else. They stay where they are, so a folder prepared before this change can still be submitted. A name leads to one file under `prepared/` and to one folder under `submitted/`, and two names never lead to the same place. No name is refused.
- **`submit` writes nothing until the file at the place of the record of the preparation is shown to be one:** a JSON object with the fields `prepare` writes, which a file of grades does not hold. Otherwise it stops, names the file and changes nothing. `main()` reads `kept` from the record that was established so, not from the file a second time.
- **What an earlier version of `submit` left stays as it is.** A copy `prepared/<name>.grades.json` is never removed or replaced by a later submission: by its place it cannot be told from the record of a preparation. `check` still accepts it as a file of grades, and it has no record, because its submission carried none. `prepare` still refuses a folder whose record's place is taken, whatever lies there.

Not chosen: refusing folder names that end in `.grades` or `.observations`, which forbids names for a reason that lies only in the tooling's own layout, needs a further forbidden ending for every further file of a submission, and does nothing for folders that are prepared already. And telling the files apart by their content inside the one directory, with which a folder whose place is taken could not be submitted at all until the grader's work is moved to a folder of another name.

**How often it happened, as far as the recorded runs show.** In the run folders that lie beside the repository, `../hive-*/`, 875 folders with a `state.json`, looked at by the names of their files only: no file under a `prepared/` belongs to a folder with a dot in its name, so none of them was hit. 21 hold more than one prepared folder, so several assessments of one run are usual.

### The folder that is submitted is the one that was prepared

Decided on 2026-12-29 under the owner's delegation of the technical details, on his direction to examine whether what the record of a preparation already holds is enough. It is. The behavior is `Folder that was not prepared for this assessment` in the delta for `specs/tooling/evaluation-verdicts.md`.

- **What was found.** `submit` finds the record of the preparation by the last part of the folder's path and asks no more of the folder than that its `grades.json` carries that name. A folder `campaign-b/g1` prepared for another run of the same case is accepted for a run that was prepared for `campaign-a/g1`, and `check` gives that run a verdict on the other grader's grades (`idea.md`, `Findings`, reproduced there). The same name for folders of different runs is usual: 68 names for 171 of 280 recorded preparations.
- **`submit` goes on only when the folder it is given and `folder` in the record of the preparation lead to the same folder on the disk.** Both are resolved first, so the path may be written relative to another place, with a trailing separator or through a link to a folder above it. Where the recorded path leads nowhere or to another folder, the submission is refused, names the folder it was given and the folder that was prepared, and changes nothing.
- **The name of the assessment stays the last part of the path as it is given,** and the record of the preparation is found by it, as before. A link of another name that leads to the prepared folder finds no record of a preparation under its name and is refused for that.
- **Where it stands in the order:** after the record of the preparation is established and before anything is read from the folder. The test for "this is the record of a preparation" asks for `folder` as a text: `prepare` has written it since the first version of `evals/prepare.py` (`bd8a2c2`).
- **`check` needs nothing for this.** A submission lies under `submitted/` only after `submit` accepted the folder.
- **What it costs:** a folder that was moved or renamed after its preparation is submitted from the place it was prepared at, or through a link put there. Of the 280 recorded preparations beside the repository, every folder is still at the recorded path (`idea.md`, `Findings`).

Not chosen: comparing the evidence in the folder with the fingerprints the run recorded. It would survive a move. It reads and fingerprints every snapshot at every submission, and it accepts every copy of a prepared folder, so two graders who worked in copies of one folder would both pass as the folder of the one assessment. And an identity of its own written into the folder and the record, which the owner ruled out where what exists is enough.

**What this does not establish.** Another folder put at the recorded path under the same name, after the prepared one was removed from there, is taken for the prepared one. That is a replacement by hand, as below.

### What ties a record to an assessment

Worked out on the owner's qualification of 2026-12-28: a run and an assessment of it are different things, and a matching run cannot show that a record belongs to the assessment the grades come from. Only what exists is used: the name of the grader's folder, the `run` value both prepared files carry, the record of the preparation, and that the tooling writes grades and record together into a place that holds neither. The grades of `run.py grades` were first left without a usable record; the owner decided on 2026-12-28, after his review of the plan, that they get one.

- **The name of the grader's folder is the name of the assessment.** `prepare.py run` refuses a second folder of the same name for a run (`prepare` in `evals/prepare.py`), so within a run the name stands for one prepared folder. Both files of the folder carry it as `run`.
- **The copy of the record keeps that name.** `submit` puts the run back on the copy of the grades, as before, and never on the record.
- **`check` accepts the record of a submitted assessment when all of this holds.** The grades file is `submitted/<name>/grades.json` of the run that is checked, `prepared/<name>.json` of that run is the record of a preparation and names this run, and `observations.json` beside the grades is a JSON object whose `run` is `<name>`. Anything else beside the grades is a record that cannot be used, with the reason.
- **A record that names the run itself is not accepted for a submitted assessment.** It was not the one prepared for that folder, whatever the run it names.
- **`run.py grades` writes the pair for a run that is graded in its own folder** (the owner, 2026-12-28): `observations.json` beside `grades.json`, with the run as its `run` and `"observations": null`, as `prepare.py run` writes it for a folder. It writes nothing when either file lies there already, and says which. The record is written first and the grades last.
- **`check` accepts that record** when the grades file is the `grades.json` of the run that is checked, in the run's folder, and `observations.json` beside it is a JSON object whose `run` is this run. What ties them: the tooling writes the two only together and only into a place that holds neither, so it never puts new grades beside an earlier record. Whoever removes the earlier `grades.json` alone and prepares again is refused until the earlier record is removed too.
- **A `grades.json` written before this change** has no record beside it and reads as "no record". A record that a grader then writes beside it, naming the run, is accepted like any other.
- **Grades taken over bring no record with them.** `run.py grades` takes over the grades of the last result that still count (`prepared_grades` in `evals/checks.py`). The new record starts empty, and the violations of the earlier assessment stay with its result.
- **Grades that lie anywhere else have no usable record.** Where an `observations.json` lies beside a `grades.json` that is neither the run's own nor a submitted one, the result says that the record cannot be used because nothing establishes which assessment it belongs to, and names the file. Where none lies there, the result says that there is no record. A check without grades has no record.
- **The place of a record is `observations.json` in the folder of a grades file named `grades.json`.** A grades file with another name has no place for a record. So a copy an earlier version of `submit` wrote, `prepared/<name>.grades.json`, has none, and a file `prepared/<name>.observations.json` is never read as one: it can only be the record of the preparation of another folder.

What each situation comes to:

| Situation | Outcome |
| --- | --- |
| Two assessments of one run with different records | Two folders, two names, two pairs of files. Each check shows its own record, and each result is kept, also where the grades are the same (see "A result is the same only if it shows the same of the record") |
| The record of one assessment beside the grades of another | Its `run` names the other folder: cannot be used |
| A record put into the wrong grader's folder before submission, also one that names the run itself | Copied as it is; its `run` is not the folder's name: cannot be used |
| A folder submitted again after its record was replaced | The copy is replaced with it |
| A folder submitted again after its record was removed | The copy is removed: no record |
| Grades and record of `run.py grades`, filled in by the grader | The record is shown with the result of these grades |
| An earlier `grades.json` of the run removed, its record left, and `run.py grades` started again | Refused, nothing written: no new grades come to lie beside the earlier record |
| A record from a prepared folder put beside the run's own `grades.json` | Its `run` names the folder, not the run: cannot be used |
| A `grades.json` with a record beside it, checked from a place outside the run's folder and `submitted/` | Cannot be used, never shown as the record of these grades |

**Submitting again, in an order that cannot leave new grades beside an old record.** `submit` establishes the record of the preparation and that the folder is the one it names, reads and checks the grader's grades and reads the bytes of the grader's record before it changes anything, and stops with nothing changed when one of them fails or a file cannot be read from the disk. Then, inside `submitted/<name>/`, which holds nothing of another assessment:

1. it removes the earlier copy of the grades;
2. it removes the earlier copy of the record, and writes the new one where the folder has one;
3. it writes the new copy of the grades, last.

A step that fails stops the submission with its error, and no `check` command is printed. What is left is then the earlier pair untouched, or no complete copy of the grades, so that a check gives no result instead of a wrong one. A complete copy of the grades exists only beside the record state of its own submission. No fingerprint of the pair and no transaction are added.

**What this does not establish.** Somebody who replaces a file by hand, the copy of a record inside `submitted/` or one of the two files in the run's folder, with another that carries the same `run`, is not noticed. The owner accepted this limit: for the submitted copies with the first design, and for the run's folder with his decision of 2026-12-28. An identity of its own for an assessment, written into both files, was not built: it would open the strict form of the file of grades and change when two results are the same, and what it would add is noticing this replacement by hand.

**Holds beyond the change:** where a submission and the record lie, what ties a record to its grades, that `run.py grades` writes the pair, and that a folder is submitted from the place it was prepared at. It belongs in `docs/testing.md` ("Grading"), `evals/README.md` ("Reading the results") and the descriptions at the top of `evals/prepare.py` and `evals/run.py`, which this change updates.

### How an entry is read

Follows from the deltas and the owner's confirmation of 2026-12-28 (`idea.md`, `Scope`).

- **Only two fields of the record are read:** `run` and `violations`. `observations` is never read, shown, counted or stored in a result.
- **States:** no file at the record's place: no record. A file that cannot be read, is no JSON object, is not tied to the assessment as above, or holds `violations` with something else than a list, `null` included: cannot be used, with the reason. Otherwise the record is available; without `violations`, or with an empty list, no violation was recorded.
- **An entry is a report** when it is an object whose `violation` or `requirement` is a string that holds more than whitespace. Another type, an empty or a whitespace-only value establishes neither.
- **What a report can lack:** `requirement`, `violation`, the explanation (the field `evidence`), references (`refs` missing, empty or no list), and a reference that resolves (one whose lookup is `invalid`). Each is named with the entry.
- **References** are looked up with `verify_reference` of `evals/checks.py` against the run, as for a grade, and shown with its five outcomes.
- **Further fields of an entry** are neither checked nor shown.

### Where the result shows it

Decided under the owner's delegation of 2026-12-28 (the remaining decisions, routine details included).

- **On the verdict line itself,** in what `check` prints and in the `report` of the stored result: the verdict, a space, then the statement in brackets, such as `verdict: passed (outside the assertions: 2 violations reported by the grader, not verified, not counted for the verdict; 1 entry of the record conveys no report)`. Whoever collects the verdict lines of several runs gets the statement with each. The verdict stays the first word after `verdict:`.
- **The four statements:** violations reported, with their number; no violation was recorded; no record; the record cannot be used, with the reason. Where entries convey no report, their number stands there too, and with no report beside them the line says that none was reported, never that none was recorded.
- **A section of its own before the verdict line,** named for what it holds, violations the grader reported outside the assertions, and never "observations": that name is taken by what the checks observed. It shows each report with the requirement as the grader named it, what violated it, the explanation, each reference with its lookup, and what is missing; then each entry that conveys no report, as a problem of the record. A reference that was found says that the passage is there and that the judgment is for a reviewer, as the grades do.
- **In the stored result, one field directly after `verdict`.** `verdict` stays the plain word it is in every earlier result.

```json
"verdict": "passed",
"outside_assertions": {
 "statement": "2 violations reported by the grader, not verified, not counted for the verdict; 1 entry of the record conveys no report",
 "record": "available",
 "why": null,
 "reported": 2,
 "no_report": 1,
 "entries": [
  {"report": true, "given": {"requirement": "…", "violation": "…", "evidence": "…", "refs": [{"file": "msg1.md", "quote": "…"}]},
   "refs": [{"given": {"file": "msg1.md", "quote": "…"}, "status": "found", "detail": "…"}], "missing": []},
  {"report": true, "given": {"requirement": "…"}, "refs": [], "missing": ["violation", "explanation", "references"]},
  {"report": false, "given": null}
 ]
}
```

- **`record`** is `available`, `none` or `unusable`; `why` holds the reason for `unusable`. `entries` holds each entry of the list `violations` as the grader gave it, with what the tooling established. For `none` and `unusable` it is empty.
- **Nothing else of the grader's record enters a result.** The observations about quality stay in the grader's file and in its copy under `submitted/`, which lies with the run's records and is no result.
- **When the grades are refused,** the refusal adds that a record lies at the record's place, with its path, and that it was neither assessed nor reported with a result. The file is not opened. Where none lies there, nothing is added.

### A result is the same only if it shows the same of the record

Decided under the same delegation; nothing else fits the deltas.

- **`outside_assertions` joins what `keep_result` in `evals/run.py` compares.** Two assessments with the same grades and different records give two results. Without this the second check would print its record and store nothing.
- **Left as established:** two assessments that agree in everything, record included, still give one result. The name of the assessment is not part of a result.
- **A result stored before** has no such field. It is not changed, equals no new result, and nothing reads the missing field as "no violation was recorded".

### Verified with prepared grading data

Agreed by the owner on 2026-12-28 (`idea.md`, `Findings`). Deterministic tests in `tests/tooling`, with the synthetic runs and `prepare.py` as `tests/tooling/test_prepare.py` uses them: each state of the record, each kind of entry, each situation of the table above, a submission whose removal or write fails, the folders whose names collided, the refusal, and for every state that the verdict and the outcome of each assertion are what they are without a record. No live run and no grading session.

**The pair of `run.py grades`:** that both files are written, that nothing is written where either lies already, that the record is shown through `check`, and each row of the table that is about it.

**The folder of the same name has a regression of its own.** Two runs of one case, each prepared for a folder `g1` in a place of its own. The folder of the first is submitted for the first run, through a path written another way than at its preparation: accepted. Then the folder of the second is submitted for the first run: refused, and the submission of the first, the records of both preparations and everything under the second run are byte for byte what they were. On the code as it was the second submission is accepted and replaces the first. Beside it: a folder moved after its preparation is refused, and accepted again from the place it was prepared at.

**The collision has a regression of its own.** Three folders, `g1`, `g1.grades` and `g1.observations`, are prepared for one run before any is submitted. They are then submitted in every order, and one of them again after its record was replaced and after it was removed. After each step the three records of the preparations are byte for byte what `prepare` wrote, and each folder under `submitted/` holds the files of its own grader's folder and of no other. The test fails on the code as it was, as reproduced above. Beside it: where a copy of grades from an earlier version lies at the place of the record of a preparation, `submit` for that folder stops and writes nothing, and the copy is there byte for byte.

## Findings

- **The grading guide told every grader to write the record, and only a prepared folder had one** (2026-12-28). `prepare.py run` writes `observations.json` into the grader's folder with its `run` filled in (`prepare` in `evals/prepare.py`). `run.py grades` wrote only `grades.json`, into the run's folder (`grades` in `evals/run.py`). The guide says to write the record "beside `grades.json`" and to "keep its `run` as it is" (`evals/grading.md`, "Observations about quality"), which fitted only the prepared folder. With the owner's decision of 2026-12-28 `run.py grades` writes the file too, so the guide fits both ways of grading and stays unchanged.
- **How the way of grading without a prepared folder was used** (2026-12-28). In the run folders that lie beside the repository, `../hive-*/`, looked at by the names of their files only: 211 hold a `grades.json` of their own and none an `observations.json` beside it. 94 of them lie in folders dated 2026-12-19 and 2026-12-21, before the list `violations` existed (`git log -S"violations" -- evals/grading.md`), and the other 117 in folders dated 2026-12-22 and 2026-12-23. No folder of a campaign dated 2026-12-24 or later holds one. Every "Who judged" entry of `evals/results.md` from the reassessment of 2026-12-22 on names fresh sessions that each had a folder of their own. So the need for a record there is not shown by use; it follows from the documentation, which presents this way of grading first, and from the guide. `tests/tooling/grader_variants.py` builds its run folders with `run.py grades`, so they get the record as well.
- **A second reader of the list exists for invented examples** (2026-12-28). `_violations` in `tests/tooling/calibration.py` prints every entry that is an object as a violation and names its missing fields, also an empty object. It serves `calibration.py examine`, which gives no verdict and is no check of a run, so the new requirement does not reach it. It is left as it is.
- **No specification describes `prepare.py` or how `run.py grades` prepares its file** (2026-12-28). Looked for in `specs/tooling/*.md`: nothing names the preparation of a folder or of a file of grades, or the submission. When `submit` and `run.py grades` refuse was therefore first decided here as part of the tooling. The owner corrected that on 2026-12-29: a condition under which an operation is refused is behavior. The requirement `Grades and record of one assessment` in the delta for `specs/tooling/evaluation-verdicts.md` now holds these refusals, and this file how each is established. The rest of what `prepare.py` does stays without a specification, as the owner excluded it (`idea.md`, `Exclusions`).

## Open Questions

None
