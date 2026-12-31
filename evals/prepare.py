"""Prepares a recorded run for a grader, and the grader's file for `run.py check`.

    python3 evals/prepare.py run    <run> <folder> --requirement "<spec>#<requirement>"... [--change <name>] [--kept]
    python3 evals/prepare.py submit <run> <folder>

`run` writes a folder of the grader's own: the run's snapshots, event logs and final messages under the paths the run
has them, the message the user sent to start each turn n, word for word as the runner recorded it, as `prompt<n>.md`,
`requirements.md` with each named requirement of Hive's living specifications taken whole and word for word,
the grading guide, `observations.json` set to null and a `grades.json` with every outcome null. Nothing else of the
run reaches it: no earlier result, no grade taken over, not the case, the expected output, the brief of the simulated
user, the runner's state or the error logs. A user's message is no evidence a reference may lead to: the lookup of
references does not hold it, as it does not hold `requirements.md`. The requirements are named per case, the same for every run of it. With `--change`, they are taken from the
specifications as that pending change leaves them, for behavior that is not consolidated yet. With `--kept`, the folder
is prepared for the case as it was kept at setup.

The record of the preparation lies in the run's `prepared/<folder name>.json`, beside the runner's records: the run,
the case, the place of the folder, the exact expected output that applied, the requirements and the fingerprints of the
guide, of `requirements.md` and of each `prompt<n>.md`. `prepared/` holds these records and nothing else.

`submit`, after the grading, writes into the run's `submitted/<folder name>/`: `grades.json`, a copy of the grader's
file with the run and that expected output put back, and `observations.json`, the grader's record as it is, where the
folder has one. The grader's files are not changed, and the present expected output of the catalog is never put in its
place. It takes a folder only from the place it was prepared at, and submitting it again replaces both copies. Apply
the copy of the grades with `run.py check <run> --grades <copy>` (with `--kept` if the folder was prepared so); its
references resolve against the run, because the paths are the same. `check` reads the record that lies beside the copy.
"""

import argparse
import hashlib
import json
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
if REPO not in sys.path:
    sys.path.insert(0, REPO)
sys.path.append(os.path.join(REPO, "plugin", "scripts"))

from evals import run  # noqa: E402
import hive  # noqa: E402

checks = run.checks
GUIDE = os.path.join(HERE, "grading.md")


def _sha(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def _write_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1, ensure_ascii=False)
        f.write("\n")


def _inside(path, folder):
    path, folder = os.path.realpath(path), os.path.realpath(folder)
    return os.path.commonpath([path, folder]) == folder


def _specification(repo, spec_path, change):
    """The text a requirement is taken from: the living specification, or while `change` is pending, the
    specification as that change leaves it. Once the change is closed, the living specification holds the same."""
    path = os.path.join(repo, spec_path)
    if change and os.path.isdir(os.path.join(repo, "changes", change)):
        try:
            found = hive.Project(repo).carry_out(change).deltas.get(os.path.relpath(spec_path, "specs"))
        except hive.HiveError as error:
            raise SystemExit("The change %s cannot be carried out: %s" % (change, error))
        if found is not None:
            if found.problems or found.result is None:
                raise SystemExit("The change %s leaves no %s: %s" % (change, spec_path, "; ".join(found.problems)))
            return found.result.render()
    if not os.path.isfile(path):
        raise SystemExit("There is no specification %s." % spec_path)
    with open(path, encoding="utf-8") as f:
        return f.read()


def requirements(wanted, repo=REPO):
    """The text of `requirements.md`: each requirement whole, with its scenarios, word for word from the
    specification it names, with that specification's path and sha256. `wanted` holds dicts with `spec` and
    `requirement`, and `change` where a pending change adds or alters the requirement. Raises SystemExit for one that
    is not there."""
    parts = ["# Requirements that apply\n\nTaken word for word from Hive's specifications when this folder was "
             "built. They say what Hive was supposed to do; they are no evidence of what it did.\n"]
    by_spec = {}
    for item in wanted:
        by_spec.setdefault((item["spec"], item.get("change")), []).append(item["requirement"])
    for (spec_path, change), names in by_spec.items():
        text = _specification(repo, spec_path, change)
        spec = hive.parse_living(text)
        parts.append("\n## From %s (sha256 %s)\n\n" % (spec_path, hashlib.sha256(text.encode("utf-8")).hexdigest()))
        for name in names:
            requirement = spec.requirement(name)
            if requirement is None:
                raise SystemExit("%s has no requirement %r" % (spec_path, name))
            parts.append("".join(requirement.lines()).rstrip("\n") + "\n\n")
    return "".join(parts).rstrip("\n") + "\n"


def named(given):
    """`<spec>#<requirement>` as the dict `requirements` takes."""
    spec, sep, name = given.partition("#")
    if not sep or not spec or not name:
        raise SystemExit("Name a requirement as <spec>#<requirement>, such as "
                         "\"specs/product/skills/activities.md#Questions\", not %r." % given)
    return {"spec": spec, "requirement": name}


def _name(folder):
    """The name of the assessment: the last part of the path to the grader's folder, as it is given."""
    return os.path.basename(os.path.abspath(folder))


def _entry(root, state, kept):
    """The case the folder is prepared for, as `run.py grades` takes it."""
    if kept:
        case = run.kept_case(root)
        problem = "the run kept no case" if case is None else state.get("kept_problem")
        if problem:
            raise SystemExit("Nothing was prepared: %s." % problem)
        return case["entry"]
    if not any(c.skill == state["skill"] and c.entry["id"] == state["case"] for c in run.cases()):
        raise SystemExit("The present catalogs no longer have the case %s/%s: prepare the folder for the case as it "
                         "was kept at setup, with --kept." % (state["skill"], state["case"]))
    return run.case_of(state["skill"], state["case"]).entry


def evidence_of(state):
    """The recorded evidence of a run that a grader is given: what a reference may lead to, without the error logs."""
    found = dict(state.get("evidence", {}))
    for turn in state.get("turn_log", []):
        found.update(turn.get("evidence", {}))
    return sorted(rel for rel in found if not rel.startswith("err"))


def prepare(root, folder, wanted, kept=False, guide=GUIDE):
    """Write the grader's folder for the run in `root`, and the record of the preparation. Returns the record."""
    root, folder = os.path.realpath(root), os.path.abspath(folder)
    if _inside(folder, root) or _inside(root, folder):
        raise SystemExit("The grader's folder and the run must not lie in each other.")
    if os.path.isdir(folder) and os.listdir(folder):
        raise SystemExit("%s is not empty." % folder)
    name = _name(folder)
    record_path = os.path.join(root, checks.PREPARED, name + ".json")
    if os.path.exists(record_path):
        raise SystemExit("%s exists already: the run was prepared for a folder of this name." % record_path)
    if not wanted:
        raise SystemExit("Name the requirements that apply to the case, with --requirement.")
    text = requirements(wanted)
    state = run.read_state(root)
    entry = _entry(root, state, kept)
    os.makedirs(folder, exist_ok=True)
    for rel in evidence_of(state):
        source, target = os.path.join(root, rel), os.path.join(folder, rel)
        if os.path.isdir(source):
            shutil.copytree(source, target, symlinks=True)
        elif os.path.isfile(source):
            os.makedirs(os.path.dirname(target), exist_ok=True)
            shutil.copyfile(source, target)
    prompts = {}
    for turn in state.get("turn_log", []):
        rel = "prompt%d.md" % turn["turn"]
        with open(os.path.join(folder, rel), "w", encoding="utf-8") as f:
            f.write(turn["message"])
        prompts[rel] = _sha(os.path.join(folder, rel))
    with open(os.path.join(folder, "requirements.md"), "w", encoding="utf-8") as f:
        f.write(text)
    shutil.copyfile(guide, os.path.join(folder, "grading.md"))
    grades = checks.prepared_grades(state, entry)
    del grades["expected_output"]
    grades["run"] = name
    _write_json(os.path.join(folder, "grades.json"), grades)
    _write_json(os.path.join(folder, checks.VIOLATIONS_FILE), {"run": name, "observations": None})
    record = {"run": state["run_id"], "folder": folder, "kept": kept, "case": "%s/%s" % (state["skill"], state["case"]),
              "expected_output": entry.get("expected_output"), "requirements": list(wanted),
              "requirements_sha": _sha(os.path.join(folder, "requirements.md")), "guide": _sha(guide),
              "prompts": prompts}
    os.makedirs(os.path.dirname(record_path), exist_ok=True)
    _write_json(record_path, record)
    return record


def _same_folder(one, other):
    """Whether two paths lead to the same folder on the disk, however they are written."""
    try:
        return os.path.isdir(one) and os.path.samefile(one, other)
    except OSError:
        return False


def _grades_of(folder, name):
    try:
        with open(os.path.join(folder, "grades.json"), encoding="utf-8") as f:
            graded = json.load(f)
    except (OSError, ValueError) as error:
        raise SystemExit("The grader's grades.json cannot be read: %s" % error)
    if not isinstance(graded, dict) or graded.get("run") != name:
        raise SystemExit("The grader's grades.json is not the one prepared for %s." % name)
    if "expected_output" in graded:
        raise SystemExit("The grader's grades.json holds an expected output, which the grader was never given.")
    return graded


def _record_of(folder):
    """The grader's record byte for byte, or None where the folder has none. What it holds is judged by `check`."""
    path = os.path.join(folder, checks.VIOLATIONS_FILE)
    if not os.path.lexists(path):
        return None
    try:
        with open(path, "rb") as f:
            return f.read()
    except OSError as error:
        raise SystemExit("The grader's %s cannot be read: %s" % (checks.VIOLATIONS_FILE, error))


def _replace(target, grades, violations):
    """Put the two files of a submission in the place of an earlier one. The grades go first and come last, so that a
    complete copy of the grades never lies beside a record that did not come with them, wherever this stops."""
    os.makedirs(target, exist_ok=True)
    path, record_path = os.path.join(target, "grades.json"), os.path.join(target, checks.VIOLATIONS_FILE)
    for earlier in (path, record_path):
        if os.path.lexists(earlier):
            os.remove(earlier)
    if violations is not None:
        with open(record_path, "wb") as f:
            f.write(violations)
    _write_json(path, grades)
    return path


def submit(root, folder):
    """Copy the grader's grades, with the run and the expected output of the preparation put back, and the grader's
    record into the run. Returns the path of the copy of the grades, which `run.py check` takes, what differs in the
    folder from what was prepared, and whether it was prepared for the kept case. Until everything is established and
    read, nothing is changed."""
    root, name = os.path.realpath(root), _name(folder)
    record, why = checks.read_preparation(root, name, run.read_state(root)["run_id"])
    if why:
        raise SystemExit("Nothing was submitted: %s." % why)
    if not _same_folder(folder, record["folder"]):
        raise SystemExit("Nothing was submitted: %s is not the folder that was prepared, which is %s. Submit a folder "
                         "from the place it was prepared at." % (
                             os.path.realpath(folder), os.path.realpath(record["folder"])))
    copy = dict(_grades_of(folder, name), run=record["run"], expected_output=record["expected_output"])
    violations = _record_of(folder)
    given = [("grading.md", record["guide"]), ("requirements.md", record["requirements_sha"])]
    given += sorted(record.get("prompts", {}).items())
    changed = [rel for rel, sha in given
               if not os.path.isfile(os.path.join(folder, rel)) or _sha(os.path.join(folder, rel)) != sha]
    return _replace(os.path.join(root, checks.SUBMITTED, name), copy, violations), changed, record["kept"]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("run")
    p.add_argument("run")
    p.add_argument("folder")
    p.add_argument("--requirement", action="append", default=[], metavar="SPEC#NAME")
    p.add_argument("--change", metavar="NAME", help="take the requirements as this pending change leaves them")
    p.add_argument("--kept", action="store_true")
    p = sub.add_parser("submit")
    p.add_argument("run")
    p.add_argument("folder")
    args = parser.parse_args(argv)
    root = run.existing_run(args.run)
    if args.command == "run":
        record = prepare(root, args.folder, [
            dict(named(r), change=args.change) if args.change else named(r) for r in args.requirement], args.kept)
        print("%s prepared for %s (%s case), guide sha256 %s" % (
            record["folder"], record["case"], "kept" if record["kept"] else "present", record["guide"]))
    else:
        path, changed, kept = submit(root, args.folder)
        for rel in changed:
            print("changed in the grader's folder since it was prepared: %s" % rel)
        print("python3 evals/run.py check %s --grades %s%s" % (args.run, path, " --kept" if kept else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
