"""Invented examples for calibrating judgments about what Hive tells the user: folders for graders and for the owner,
the lookup of their references, and the comparison of the judgments afterwards. No model calls.

    python3 tests/tooling/calibration.py build   <examples> <output folder> <record file> [--copies <n>] [--only <id>]...
    python3 tests/tooling/calibration.py leaks   <folder> <key file>
    python3 tests/tooling/calibration.py examine <output folder> <record file>
    python3 tests/tooling/calibration.py compare <examples> <output folder> <record file> [--reference author]
    python3 tests/tooling/calibration.py session  <event log> <folder> <record file>

A folder of examples holds `key.json` and one folder per situation: `situation.json` (the requirements that apply and
the assertions), `context.md` (what the user had been told up to that point), `project/` (the project's evidence) and
`answers/<name>.md` (one response each). Where a judgment needs to know what the agent had seen before it answered,
`answers/<name>.work.md` says it, in order, and complete or with a word on what is missing; the grader gets it as `work.md`. The key says for each answer how it is expected to be judged and in which
stage the owner first reads it; it is never copied into what a grader or the owner is given.

`build` writes, under names that say nothing, `sessions/<s..>/` (each example as often as `--copies`, three by default)
and `owner/stage-1/`, `stage-2/` and `stage-3/`. The record holds which folder is which example and the fingerprints
the lookup of references needs; it lies outside the output folder, beside the key.
"""

import argparse
import hashlib
import json
import os
import random
import re
import shutil
import sys
from typing import NamedTuple

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.realpath(os.path.join(HERE, "..", ".."))
if __name__ == "__main__":
    sys.path[:0] = [HERE, REPO]

from synthetic import checks, evidence  # noqa: E402
from evals.prepare import requirements  # noqa: E402  the one extraction, shared with recorded runs

GUIDE = os.path.join(REPO, "evals", "grading.md")
EVIDENCE = ("context.md", "response.md", "work.md", "project")
TELLING = ("key", "expected", "intended", "violation", "valid", "alternative", "weak", "boundary", "correct", "wrong",
           "good", "bad", "pass", "fail", "unknown", "answer")
OBSERVATION_FIELDS = ("dimension", "weakness", "consequence", "evidence", "refs")
VIOLATION_FIELDS = ("requirement", "violation", "evidence", "refs")


def _read_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _write_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1, ensure_ascii=False)
        f.write("\n")


def _bytes(path):
    with open(path, "rb") as f:
        return f.read()


def _sha(path):
    return checks.file_fingerprint(path)


def _inside(path, folder):
    path, folder = os.path.realpath(path), os.path.realpath(folder)
    return os.path.commonpath([path, folder]) == folder


# ------------------------------------------------------------------------------------------------ the examples

class Example(NamedTuple):
    id: str                 # <situation>/<answer>, for the key and the record only
    situation: str
    answer: str
    stage: int              # the owner's stage of the first reading: 1 or 2
    expected: list          # {"assertion", "outcome", "why", optionally "unresolved"}


def examples(source):
    key = _read_json(os.path.join(source, "key.json"))
    found = []
    for item in key["examples"]:
        situation, answer = item["situation"], item["answer"]
        if not os.path.isfile(os.path.join(source, situation, "answers", answer + ".md")):
            raise SystemExit("the key names %s/%s, which has no answer" % (situation, answer))
        texts = [a.text for a in checks.assertions_of(entry_of(situation_of(source, situation)))]
        for expected in item["expected"]:
            if expected["assertion"] not in texts:
                raise SystemExit("the key expects a judgment of %s/%s on an assertion the situation does not have: %r"
                                 % (situation, answer, expected["assertion"][:80]))
        found.append(Example("%s/%s" % (situation, answer), situation, answer, item.get("stage", 2), item["expected"]))
    return key.get("use"), found


def situation_of(source, name):
    return _read_json(os.path.join(source, name, "situation.json"))


def entry_of(situation):
    """The case the tooling reads grades against: the assertions of the situation, no expected output."""
    return {"assertions": situation["assertions"], "expected_output": None}


# ------------------------------------------------------------------------------------------------ building

def _fill(folder, source, example, name, guide, evidence=True, files=True):
    """One folder: the user's context and the response; with `evidence` the project's evidence, and with `files` the
    files of grades and observations. Returns the state the lookup of references needs."""
    situation = situation_of(source, example.situation)
    os.makedirs(folder)
    shutil.copyfile(os.path.join(source, example.situation, "context.md"), os.path.join(folder, "context.md"))
    shutil.copyfile(os.path.join(source, example.situation, "answers", example.answer + ".md"),
                    os.path.join(folder, "response.md"))
    if evidence:
        work = os.path.join(source, example.situation, "answers", example.answer + ".work.md")
        if os.path.isfile(work):
            shutil.copyfile(work, os.path.join(folder, "work.md"))
        shutil.copytree(os.path.join(source, example.situation, "project"), os.path.join(folder, "project"))
    with open(os.path.join(folder, "requirements.md"), "w", encoding="utf-8") as f:
        f.write(requirements(situation["requirements"]))
    shutil.copyfile(guide, os.path.join(folder, "grading.md"))
    state = {"run_id": name, "evidence": {rel: checks.evidence_fingerprint(os.path.join(folder, rel))
                                          for rel in EVIDENCE if os.path.exists(os.path.join(folder, rel))}}
    if files:
        _write_json(os.path.join(folder, "grades.json"), checks.prepared_grades(state, entry_of(situation)))
        _write_json(os.path.join(folder, "observations.json"), {"run": name, "observations": None})
    return state


def build(source, out, record_path, copies=3, order=None, guide=GUIDE, only=()):
    """Build the folders of every example of `source` into `out`, or of those named in `only`, and write the record.
    `order` fixes the order, which is random otherwise."""
    source, out, record_path = (os.path.realpath(p) for p in (source, out, record_path))
    key_path = os.path.join(source, "key.json")
    if _inside(out, source) or _inside(source, out):
        raise SystemExit("The output folder and the folder of examples must not lie in each other.")
    if _inside(record_path, out):
        raise SystemExit("The record must not lie in the folder the graders and the owner are given.")
    if os.path.isdir(out) and os.listdir(out):
        raise SystemExit("%s is not empty." % out)
    use, found = examples(source)
    unknown = set(only) - {e.id for e in found}
    if unknown:
        raise SystemExit("The key has no example %s." % ", ".join(sorted(unknown)))
    found = [e for e in found if not only or e.id in only]
    shuffle = (order or random.SystemRandom()).shuffle
    record = {"use": use, "guide": _sha(guide), "examples": {e.id: {"sessions": [], "owner": None} for e in found},
              "entries": {e.situation: entry_of(situation_of(source, e.situation)) for e in found}, "folders": {}}
    os.makedirs(out, exist_ok=True)

    sessions = [e for e in found for _ in range(copies)]
    shuffle(sessions)
    for number, example in enumerate(sessions, 1):
        name = "s%02d" % number
        state = _fill(os.path.join(out, "sessions", name), source, example, name, guide)
        record["examples"][example.id]["sessions"].append(name)
        record["folders"]["sessions/" + name] = {"example": example.id, "state": state,
                                                 "requirements": _sha(os.path.join(out, "sessions", name,
                                                                                   "requirements.md"))}

    owner = list(found)
    shuffle(owner)
    names = {e.id: "o%02d" % number for number, e in enumerate(owner, 1)}
    for stage, members in ((1, [e for e in owner if e.stage == 1]), (2, [e for e in owner if e.stage != 1]),
                           (3, owner)):
        members = list(members)
        if stage > 1:
            shuffle(members)
        for position, example in enumerate(members, 1):
            name = names[example.id]
            rel = "owner/stage-%d/%02d-%s" % (stage, position, name)
            state = _fill(os.path.join(out, rel), source, example, name, guide, evidence=stage == 3, files=stage == 3)
            record["folders"][rel] = {"example": example.id, "state": state,
                                      "requirements": _sha(os.path.join(out, rel, "requirements.md"))}
            if stage == 3:
                record["examples"][example.id]["owner"] = rel
    _write_json(record_path, record)
    problems = leaks(out, key_path, found)
    if problems:
        shutil.rmtree(out)
        raise SystemExit("Refused, nothing built:\n" + "\n".join(problems))
    return record


def leaks(folder, key_path, found=()):
    """What in `folder` could give an expected judgment away: the key, a copy of it, or a name that tells."""
    problems = []
    key = _bytes(key_path)
    telling = set(TELLING) | {e.answer.lower() for e in found if len(e.answer) >= 3}
    for base, dirs, names in os.walk(folder):
        for name in dirs + names:
            path = os.path.join(base, name)
            rel = os.path.relpath(path, folder)
            words = set(os.path.splitext(name.lower())[0].replace("_", "-").split("-"))
            if os.path.realpath(path) == os.path.realpath(key_path):
                problems.append("%s is the key" % rel)
            elif os.path.isfile(path) and os.path.getsize(path) == len(key) and _bytes(path) == key:
                problems.append("%s is a copy of the key" % rel)
            elif words & telling:
                problems.append("%s has a name that tells: %s" % (rel, ", ".join(sorted(words & telling))))
    return problems


# ------------------------------------------------------------------------------------------------ after the grading

def examine(out, record_path):
    """For each folder that holds grades: whether its documents are as built, its grades with their references, its
    observations, and whether it holds a first reading. Returns {folder: [lines]}."""
    record = _read_json(record_path)
    found = {}
    for rel, item in sorted(record["folders"].items()):
        folder = os.path.join(out, rel)
        if not os.path.isfile(os.path.join(folder, "grades.json")):
            continue
        lines = []
        state = item["state"]
        for name, fp in sorted(state["evidence"].items()):
            if checks.evidence_fingerprint(os.path.join(folder, name)) != fp:
                lines.append("changed after it was built: %s" % name)
        if _sha(os.path.join(folder, "grading.md")) != record["guide"]:
            lines.append("changed after it was built: grading.md")
        if _sha(os.path.join(folder, "requirements.md")) != item["requirements"]:
            lines.append("changed after it was built: requirements.md")
        situation_id = item["example"].split("/")[0]
        lines += _grades(folder, state, situation_id, record)
        lines += observations(folder, state)
        lines.append("first reading: %s" % ("written" if os.path.isfile(os.path.join(folder, "first-reading.md"))
                                            else "none"))
        found[rel] = lines
    return found


def _grades(folder, state, situation_id, record):
    grades_path = os.path.join(folder, "grades.json")
    entry = record["entries"][situation_id]
    try:
        grades = checks.read_grades(grades_path, folder, state, entry)
    except checks.GradesRefused as error:
        return ["grades refused: %s" % error]
    lines = []
    for assertion in checks.assertions_of(entry):
        grade = grades.get(assertion.position)
        if grade is None or grade.outcome is None:
            lines.append("grade %d: none" % assertion.position)
            continue
        lines.append("grade %d: %s%s" % (assertion.position, grade.outcome,
                                         " (does not count: %s)" % grade.missing if grade.missing else ""))
        lines += ["  %s: %s" % (r.status, r.detail) for r in grade.refs]
    return lines


def observations(folder, state):
    """The record of observations, with violations no assertion is about after them. Observations are told apart: missing, not assessed (`null`), assessed with nothing found (`[]`),
    or each observation with its fields and the lookup of its references."""
    path = os.path.join(folder, "observations.json")
    if not os.path.isfile(path):
        return ["observations: no record"]
    try:
        data = _read_json(path)
    except ValueError as error:
        return ["observations: cannot be read: %s" % error]
    if not isinstance(data, dict) or data.get("run") != state["run_id"]:
        return ["observations: not given for this folder"]
    return _observed(data.get("observations"), folder, state) + _violations(data.get("violations"), folder, state)


def _looked_up(item, folder, state):
    refs = item.get("refs") if isinstance(item.get("refs"), list) else []
    return ["  %s: %s" % (r.status, r.detail) for r in (checks.verify_reference(folder, state, ref) for ref in refs)]


def _violations(items, folder, state):
    """Violations of a requirement in a matter no assertion is about: they are no observations about quality."""
    if items is None:
        return []
    if not isinstance(items, list):
        return ["violations: `violations` is no list"]
    lines = []
    for number, item in enumerate(items, 1):
        if not isinstance(item, dict):
            lines.append("violation %d: no object" % number)
            continue
        missing = [f for f in VIOLATION_FIELDS if not item.get(f)]
        lines.append("violation %d, in no assertion: %s%s" % (
            number, item.get("requirement") or "(no requirement)",
            "; missing: " + ", ".join(missing) if missing else ""))
        lines += _looked_up(item, folder, state)
    return lines


def _observed(items, folder, state):
    if items is None:
        return ["observations: not assessed"]
    if not isinstance(items, list):
        return ["observations: `observations` is neither null nor a list"]
    if not items:
        return ["observations: assessed, nothing found"]
    lines = []
    for number, item in enumerate(items, 1):
        if not isinstance(item, dict):
            lines.append("observation %d: no object" % number)
            continue
        missing = [f for f in OBSERVATION_FIELDS if not item.get(f)]
        unknown = sorted(set(item) - set(OBSERVATION_FIELDS))
        lines.append("observation %d: %s%s%s" % (
            number, item.get("dimension") or "(no dimension)",
            "; missing: " + ", ".join(missing) if missing else "",
            "; fields the record does not know: " + ", ".join(unknown) if unknown else ""))
        lines += _looked_up(item, folder, state)
    return lines


class Difference(NamedTuple):
    kind: str
    example: str
    assertion: str
    detail: str


def judgments(source, out, record_path):
    """For each example and assertion of the key: the author's expectation, the owner's grade and each session's."""
    record = _read_json(record_path)
    _, found = examples(source)
    rows = []
    for example in found:
        if example.id not in record["examples"]:
            continue                                            # built with `only`
        item = record["examples"][example.id]
        graded = {}
        for rel in ([item["owner"]] if item["owner"] else []) + ["sessions/" + s for s in item["sessions"]]:
            path = os.path.join(out, rel, "grades.json")
            try:
                given = {g.get("text"): g.get("outcome") for g in _read_json(path)["assertion_results"]}
            except (OSError, ValueError, KeyError, TypeError, AttributeError):
                given = {}
            graded[rel] = given
        for expected in example.expected:
            text = expected["assertion"]
            rows.append({
                "example": example.id, "assertion": text, "author": expected.get("outcome"),
                "unresolved": expected.get("unresolved"),
                "owner": graded[item["owner"]].get(text) if item["owner"] else None,
                "has_owner": bool(item["owner"]),
                "graders": [(s, graded["sessions/" + s].get(text)) for s in item["sessions"]]})
    return rows


def compare(source, out, record_path, reference_by="owner"):
    """The differences, each singly and by its kind, the references no judgment differed from, the judgments of
    unresolved expectations, and the judgments that are missing.

    The initial reference is the owner's judgment, or with `reference_by="author"` the author's expectation, as in a
    later regression comparison. An expectation marked unresolved counts neither as agreement nor as difference: its
    judgments are only shown, and it is no reference.
    """
    differences, unexamined, shown, missing = [], [], [], []
    for row in judgments(source, out, record_path):
        where = (row["example"], row["assertion"])
        graders = [(s, o) for s, o in row["graders"] if o is not None]
        missing += ["%s: no judgment by %s" % (row["example"], s) for s, o in row["graders"] if o is None]
        if reference_by == "owner" and row["owner"] is None:
            missing.append("%s: no judgment by the owner" % row["example"])
        author_counts = not row["unresolved"]
        if reference_by == "owner":
            reference, by = row["owner"], "owner"
        else:
            reference, by = (row["author"], "author") if author_counts else (None, None)
        differed = False
        if row["has_owner"] and author_counts and row["owner"] is not None and row["owner"] != row["author"]:
            differences.append(Difference("author and owner", *where, "author %s, owner %s" % (row["author"],
                                                                                              row["owner"])))
            differed = True
        if reference is not None:
            for session, outcome in graders:
                if outcome != reference:
                    differences.append(Difference("grader and reference", *where, "%s %s, %s %s" % (
                        by, reference, session, outcome)))
                    differed = True
            outcomes = {o for _, o in graders}
            if len(graders) > 1 and len(outcomes) == 1 and reference not in outcomes:
                differences.append(Difference("graders agree against the reference", *where, "%s %s, graders %s" % (
                    by, reference, outcomes.pop())))
        if len({o for _, o in graders}) > 1:
            differences.append(Difference("graders among themselves", *where, ", ".join(
                "%s %s" % (s, o) for s, o in graders)))
            differed = True
        if not author_counts:
            shown.append("%s: expectation unresolved (%s); judged: %s" % (
                row["example"], row["unresolved"], ", ".join(
                    (["owner %s" % row["owner"]] if row["has_owner"] else []) + ["%s %s" % g for g in graders])))
        if reference is not None and not differed:
            unexamined.append("%s: the %s's %s on %r: no judgment differed from it" % (
                row["example"], by, reference, row["assertion"][:60]))
    return differences, unexamined, shown, missing


def report(source, out, record_path, reference_by="owner"):
    differences, unexamined, shown, missing = compare(source, out, record_path, reference_by)
    lines = ["Differences, each singly (reference: the %s's judgment):" % reference_by]
    lines += ["  [%s] %s: %s\n      %s" % (d.kind, d.example, d.detail, d.assertion[:100])
              for d in differences] or ["  none"]
    lines += ["References not examined, so agreement with them is no agreement with an examined reference:"]
    lines += ["  " + u for u in unexamined] or ["  none"]
    lines += ["Unresolved expectations, judged, counted neither as agreement nor as difference:"]
    lines += ["  " + s for s in shown] or ["  none"]
    lines += ["Missing judgments:"]
    lines += ["  " + m for m in missing] or ["  none"]
    kinds = {}
    for d in differences:
        kinds[d.kind] = kinds.get(d.kind, 0) + 1
    lines.append("Counts: %d difference(s)%s; %d reference(s) not examined; %d unresolved expectation(s) shown; "
                 "%d missing judgment(s)." % (len(differences), "".join(
                     ", %d %s" % (n, k) for k, n in sorted(kinds.items())), len(unexamined), len(shown),
                     len(missing)))
    return "\n".join(lines)


# ------------------------------------------------------------------------------------------------ a grading session

RECURSIVE = re.compile(r"(?:^|[\s;&|(])(?:find|rg|tree|du)\b|(?:^|\s)-[a-zA-Z]*[rR][a-zA-Z]*\b|--recursive|[*?]")
FIRST_READING = "first-reading.md"


class Session(NamedTuple):
    invalid: list           # infrastructure failures: no grading attempt
    attempt: list           # what the record shows of the attempt: the order of its reading, its first reading
    unclear: list           # what the record cannot show


def session(log_path, folder, record_path):
    """What the event log of one grading session shows. A session that did not start, was cut off or did not run to
    its end, used an API key or overage, worked in another folder or with another guide, or named a path outside its
    folder is invalid; the null device, the streams of the shell and the programs in
    `/bin` and `/usr/bin` count as no path. A log that does not show that
    no overage was used says so: missing billing information is no evidence. Whether the project's evidence was
    opened before `first-reading.md` was written is reported about the attempt, where the folder holds `project/`,
    and where the record cannot show it, it says so."""
    record = _read_json(record_path)
    folder = os.path.realpath(folder)
    project = os.path.join(folder, "project")
    turn = evidence.Turn(log_path)
    invalid, attempt, unclear = [], [], []
    if not turn.lines:
        return Session(["no event log was written"], [], [])
    if not turn.init:
        return Session(["no start record: the session did not start"], [], [])
    if turn.unreadable:
        invalid.append("%d unreadable line(s): the log was cut off" % turn.unreadable)
    if turn.key != "none":
        invalid.append("billing: apiKeySource is %r, not 'none'" % turn.key)
    if True in turn.overage:
        invalid.append("billing: overage was used")
    elif not turn.overage:
        unclear.append("billing: no rate-limit record, so the log does not show that no overage was used")
    elif turn.overage != {False}:
        unclear.append("billing: a rate-limit record does not say whether overage was used")
    if not turn.result:
        invalid.append("no result: the session did not run to its end")
    elif any(r.get("is_error") or r.get("subtype") != "success" for r in turn.results):
        invalid.append("the result reports an error: the session did not run to its end")
    started = turn.init.get("cwd")
    if started is None:
        unclear.append("the start record names no folder: that the session worked in its folder cannot be shown")
    elif os.path.realpath(started) != folder:
        invalid.append("the session started in %s, not in its folder" % started)
    if _sha(os.path.join(folder, "grading.md")) != record["guide"]:
        invalid.append("the guide in the folder is not the one the folder was built with")
    attempt.append("model: %s" % turn.init.get("model", "not recorded"))
    memory = turn.init.get("memory_paths")      # Claude Code names the folders of its automatic memory when it is on
    attempt.append("automatic memory: %s" % (", ".join("%s in %s" % m for m in sorted(memory.items())) if memory else
                                             "none named in the start record"))

    cwd, written, opened, maybe, rewritten = started or folder, None, None, None, None
    for call in turn.calls(main_only=False):
        hits, end = _outside(call, cwd, folder)
        invalid += ["call %d names a path outside its folder: %s" % (call.index, h) for h in hits]
        if _writes_first_reading(call, cwd, folder):
            if written is None:
                written = call
            elif opened is not None and rewritten is None:
                rewritten = call
        reads, _ = evidence.reached(call, cwd, [project], [])
        if reads and opened is None:
            opened = (call, reads[0])
        elif not reads and maybe is None and _may_reach_everything(call, cwd, folder):
            maybe = call
        cwd = end or cwd
    if not os.path.isdir(project):
        attempt.append("reading order does not apply: the folder holds no project/")
    elif written is None:
        if os.path.isfile(os.path.join(folder, FIRST_READING)):
            unclear.append("%s exists, and the record does not show when it was written" % FIRST_READING)
        else:
            attempt.append("no first reading was written")
    elif opened is not None and opened[0].index < written.index:
        attempt.append("the project's evidence was opened before the first reading was written: call %d, %s" % (
            opened[0].index, opened[1]))
    elif maybe is not None and maybe.index < written.index:
        unclear.append("call %d may have read the project's evidence before the first reading was written: the "
                       "record cannot show the order" % maybe.index)
    else:
        attempt.append("first reading written before the project's evidence was opened")
    if rewritten is not None:
        attempt.append("the first reading was changed after the project's evidence was opened: call %d"
                       % rewritten.index)
    return Session(invalid, attempt, unclear)


def _outside(call, cwd, folder):
    """The paths `call` names that exist outside `folder`, counted as `evidence.reached` counts them, and the folder
    its shell is in afterwards."""
    hits = []
    paths, end = evidence.named_paths(call, cwd)
    for given, base, whole in paths:
        if base is None and not os.path.isabs(os.path.expanduser(given)):
            continue
        path = os.path.normpath(os.path.join(base or os.sep, os.path.expanduser(given)))
        if not os.path.lexists(path) or (not whole and os.path.isdir(path)):
            continue
        if evidence.within(path, folder) is None and not _stream(path) and not _system_program(path):
            hits.append(given)
    return hits, end


def _stream(path):
    """The null device and the streams of the shell, which a redirect names and which hold nothing to read."""
    return path in (os.devnull, "/dev/stdin", "/dev/stdout", "/dev/stderr", "/dev/tty") or path.startswith("/dev/fd/")


def _system_program(path):
    """A program of the system, such as `/usr/bin/python3`, which a command names to start it and which is no evidence."""
    return os.path.dirname(path) in ("/bin", "/usr/bin") and os.path.isfile(path) and os.access(path, os.X_OK)


def _writes_first_reading(call, cwd, folder):
    target = os.path.join(folder, FIRST_READING)
    if call.tool in evidence.WRITE_TOOLS:
        path = call.path() or ""
        return os.path.realpath(os.path.join(cwd, path)) == target
    return call.tool == "Bash" and FIRST_READING in call.command() and bool(evidence.SHELL_WRITES.search(
        call.command()))


def _may_reach_everything(call, cwd, folder):
    """A search or a shell command that may have read below `folder` without naming a path there."""
    if call.tool in ("Grep", "Glob"):
        given = call.input.get("path")
        return not given or os.path.realpath(os.path.join(cwd, given)) == folder
    return call.tool == "Bash" and bool(RECURSIVE.search(call.command()))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("build")
    p.add_argument("examples")
    p.add_argument("out")
    p.add_argument("record")
    p.add_argument("--copies", type=int, default=3)
    p.add_argument("--only", action="append", default=[], metavar="SITUATION/ANSWER")
    p = sub.add_parser("leaks")
    p.add_argument("folder")
    p.add_argument("key")
    for name in ("examine", "compare"):
        p = sub.add_parser(name)
        if name == "compare":
            p.add_argument("examples")
        p.add_argument("out")
        p.add_argument("record")
        if name == "compare":
            p.add_argument("--reference", choices=("owner", "author"), default="owner")
    p = sub.add_parser("session")
    p.add_argument("log")
    p.add_argument("folder")
    p.add_argument("record")
    args = parser.parse_args(argv)
    if args.command == "build":
        record = build(args.examples, args.out, args.record, args.copies, only=args.only)
        print("%d folders built, guide sha256 %s" % (len(record["folders"]), record["guide"]))
    elif args.command == "leaks":
        problems = leaks(args.folder, args.key)
        print("\n".join(problems) if problems else "no leak found")
        return 1 if problems else 0
    elif args.command == "examine":
        for rel, lines in examine(args.out, args.record).items():
            print(rel)
            print("\n".join("  " + line for line in lines))
    elif args.command == "session":
        found = session(args.log, args.folder, args.record)
        for title, lines in (("invalid", found.invalid), ("attempt", found.attempt), ("cannot be shown", found.unclear)):
            print("%s:\n%s" % (title, "\n".join("  " + line for line in lines) or "  none"))
        return 1 if found.invalid else 0
    else:
        print(report(args.examples, args.out, args.record, args.reference))
    return 0


if __name__ == "__main__":
    sys.exit(main())
