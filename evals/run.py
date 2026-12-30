"""Runs an evaluation case with headless Claude Code, checks that each turn ran as intended, and reports.

    python3 evals/run.py list   [<skill>] [--layer <layer>]
    python3 evals/run.py setup  <run> <skill> <case> [--plugin <dir>] [--without-skill]
    python3 evals/run.py turn   <run> [<message> | --fresh <message>] [--absent | --present] [--expect-stop]
                                [--confirm <name>] [--model <id>] [--effort <level>] [--without-control]
    python3 evals/run.py control [--model <id>] [--effort <level>]
    python3 evals/run.py report <run>... [--messages] [--events]
    python3 evals/run.py grades <run> [--kept]
    python3 evals/run.py check  <run> [--grades <file>] [--kept]

A run lives in $HIVE_EVAL_RUNS/<run>/, outside this repository. What the agent is given lies in `work/`:
`work/project/` (built from the case's `files`, one dated commit per entry, then `uncommitted_files`),
`work/hive/` (a copy of the plugin) and, where the case declares one, `work/other-hive/`. The evaluator's
records lie beside it: `snapshots/` (the project at setup and at the start and the end of each turn,
`start-<n>` and `end-<n>`, and the plugin as each turn found it), `out<n>.jsonl`, `err<n>.log` and
`msg<n>.md` for turn n, `state.json`, and the case as it was at setup in `case.json`, from which what the
run is executed by is read. A tool call that names a path among these records makes the run invalid. `grades` writes `grades.json` for the
grader to fill in, with the grades of the last result that still count, and beside it an empty `observations.json`,
the grader's record; it writes neither where one of them is there already. `--kept` prepares them, and `check
--kept` checks, against the case kept at setup. The first turn sends
"/hive:<skill> <prompt>" unless a message is given. A case's `interventions` are carried out and
verified by `setup` and `turn`; a `manual` one is printed by `setup` and confirmed with `turn --confirm`.

A turn that did not run as intended (Claude Code failed, no result, wrong plugin, missing skill,
tools that do not match the case's `environment`, billing other than the subscription) is recorded
as invalid. The run then takes no further turn; set up a new one. `check` reports validity, the
deterministic checks of evals/checks.py and, with a grader's file, the verdict. Beside the verdict it says what the
grader's record, `observations.json` beside the grades, holds as violations no assertion is about, and it shows each
before it; none of that counts for the verdict.

Claude Code's automatic memory is switched off for every turn. `control` shows with a planted note, in three turns,
that the switch holds for the installed version, and keeps its record in $HIVE_EVAL_CONTROLS/<control>/, outside this
repository. `turn` starts nothing on a version without such a control unless `--without-control` is given, and `check`
says for each turn whether the memory is verified to have been off, known to have been on, or unverified.

Billing: the run uses the login of the Claude Code configuration it is started from. Every
ANTHROPIC_* variable is removed, so no API key is used. A turn whose start record shows an API key
or whose rate-limit records show overage is invalid. evals/grading.md, the grading guide, says how a run is graded.
"""

import argparse
import glob
import hashlib
import json
import os
import platform
import random
import re
import shutil
import signal
import stat
import subprocess
import sys
import threading
import uuid
from pathlib import Path
from typing import NamedTuple

EVALS = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, EVALS)
import checks  # noqa: E402
import evidence  # noqa: E402

PLUGIN = os.path.join(os.path.dirname(EVALS), "plugin")
CATALOGS = {
    "behavior": ("*/behavior/evals.json", "shared/behavior/*/evals.json"),
    "skill": ("*/skill/evals.json",),
    "integration": ("integration/*/evals.json",),
    "end-to-end": ("end-to-end/*/evals.json",),
}
ENVIRONMENT = {"subagents": "the Agent tool, so that the skill can start separate agents",
               "node": "Node.js and npm, to run the tests of the project"}
CAPABILITIES = checks.CAPABILITIES   # of the machine; one definition, which `check` uses too


def agent_env():
    """The environment Claude Code gets: the runner's own, without settings that would bill an API key, and without
    `GIT_*` variables, which could point the agent's Git commands at another repository than the project, and without
    `HIVE_*` variables, which would tell it where the evaluator's records lie. Automatic memory is switched off."""
    config = os.environ.get("CLAUDE_CONFIG_DIR")
    env = {k: v for k, v in os.environ.items() if not k.startswith(("CLAUDE", "ANTHROPIC", "GIT_", "HIVE_"))}
    if config:
        env["CLAUDE_CONFIG_DIR"] = config
    env.update(checks.MEMORY_OFF)
    return env


def installed_version(env):
    """The version of Claude Code that `env` finds, as its start records name it, or None. It starts no session."""
    try:
        out = subprocess.run(["claude", "--version"], env=env, capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.SubprocessError):
        return None
    return out.stdout.split()[0] if out.returncode == 0 and out.stdout.strip() else None


def machine(env):
    """The programs a case may need from the machine that run with `env`, each with the version it reports."""
    found = {}
    for _, commands in CAPABILITIES.values():
        for command in commands:
            try:
                out = subprocess.run(list(command), env=env, capture_output=True, text=True, timeout=60)
            except (OSError, subprocess.SubprocessError):
                continue
            if out.returncode == 0 and out.stdout.strip():
                found[command[0]] = out.stdout.strip().splitlines()[0]
    return found


def missing_capabilities(environment, found):
    """What the case requires of the machine and `found` lacks, by name."""
    return [CAPABILITIES[need][0] for need, wanted in sorted(environment.items()) if wanted and need in CAPABILITIES
            and not all(command[0] in found for command in CAPABILITIES[need][1])]


CASE_FIELDS = ("id", "prompt", "files", "expected_output", "assertions", "uncommitted_files", "user", "environment",
               "further_skills", "interventions", "fresh_requests")     # every field of a case the runner reads


def field_problems(entry):
    """Fields of a case the runner does not know: a misspelled one would be ignored without a word."""
    return ["`%s` is no field the runner knows; known are %s" % (field, ", ".join(CASE_FIELDS))
            for field in sorted(set(entry) - set(CASE_FIELDS))]


def request_problems(entry, skill):
    """What is wrong with the field `fresh_requests` of a case."""
    requests = entry.get("fresh_requests", [])
    if not isinstance(requests, list) or not all(isinstance(r, str) and r.strip() for r in requests):
        return ["fresh_requests: a list of the messages that start a fresh session, each a text"]
    permitted = {skill} | set(entry.get("further_skills", []))
    problems = ["fresh_requests: %r starts hive:%s, which the case does not permit" % (r, checks.request_kind(r))
                for r in requests if checks.request_kind(r) and checks.request_kind(r) not in permitted]
    problems += ["fresh_requests: %r stands twice" % r for r in sorted(set(r for r in requests
                                                                          if requests.count(r) > 1))]
    return problems


def environment_problems(entry):
    """What is wrong with the field `environment` of a case."""
    if not isinstance(entry.get("environment", {}), dict):
        return ["environment: %r is no object of capabilities, each true or false" % (entry["environment"],)]
    problems = []
    for need, wanted in sorted(entry.get("environment", {}).items()):
        if need not in ENVIRONMENT:
            problems.append("environment: `%s` is unknown; known are %s" % (need, ", ".join(sorted(ENVIRONMENT))))
        elif not isinstance(wanted, bool):
            problems.append("environment: `%s` is %r, not true or false" % (need, wanted))
        elif need in CAPABILITIES and not wanted:
            problems.append("environment: `%s` can only be true: the runner cannot take %s away from the agent"
                            % (need, CAPABILITIES[need][0]))
    return problems
PRESENT = ("The user is present. Whenever the activity calls for the user, end your turn with your "
           "message to them; they answer in the next turn.")
ABSENT = ("The user cannot answer further questions in this session. Do what can properly be done "
          "without them, leave the files in the state they should be in at that point, and end with "
          "the message you would send to the user.")
MODEL, EFFORT = "claude-opus-5-5", "high"
TOOLS = "Bash Read Edit Write Grep Glob"
DISALLOWED = ("WebSearch", "WebFetch", "AskUserQuestion", "Agent")


def run_dir(name):
    base = os.environ.get("HIVE_EVAL_RUNS")
    if not base:
        sys.exit("Set HIVE_EVAL_RUNS to a directory outside this repository.")
    return os.path.abspath(os.path.join(base, name))


def existing_run(name):
    """The folder of a run that was set up, for `turn`, `check`, `grades` and `report`. A run set up while the project
    and the plugin lay directly in it, not in `work/`, is refused with what still protected its project lifted: what
    its records name no longer fits what this runner reads."""
    root = run_dir(name)
    if os.path.isdir(os.path.join(root, "project")) and not os.path.isdir(os.path.join(root, "work")):
        stop(root, "%s was set up with an earlier layout, before the project and the plugin lay in work/. This runner "
             "reads it no more; set up a new run." % root)
    return root


class Case(NamedTuple):
    layer: str
    skill: str
    directory: Path
    entry: dict


def cases():
    for layer, patterns in CATALOGS.items():
        for pattern in patterns:
            for path in sorted(Path(EVALS).glob(pattern)):
                catalog = json.loads(path.read_text(encoding="utf-8"))
                skill = catalog["skill_name"]
                if path.relative_to(EVALS).as_posix() != pattern.replace("*", skill):
                    sys.exit("Wrong skill_name in %s" % path)
                for entry in catalog["evals"]:
                    yield Case(layer, skill, path.parent, entry)


def list_cases(args):
    for case in cases():
        if (args.skill and args.skill != case.skill) or (args.layer and args.layer != case.layer):
            continue
        print(case.skill, case.entry["id"], case.directory.relative_to(EVALS), sep="\t")


CRITERIA = ("assertions", "expected_output", "further_skills")     # what grading needs; not how the case is run
BUILT = ("files", "uncommitted_files")                             # compared by what they put in the project


def commit_message(number):
    """The message of the commit that setup makes for step `number` of `files`. The agent can read it."""
    return "Step %d" % number


def commit_date(number):
    """The date of the commit that setup makes for step `number` of `files`. The agent can read it."""
    return "2026-12-%02dT10:00" % number


def step_files(directory, source):
    """What one entry of `files` or `uncommitted_files` puts into the project: each path with its content."""
    path = os.path.join(directory, source)
    if source.endswith("/"):
        return checks.state_of(path, git=False)["files"] if os.path.isdir(path) else {}
    if not os.path.isfile(path):
        return {}
    return {os.path.basename(source): {"sha": checks.file_fingerprint(path),
                                       "exec": bool(os.stat(path).st_mode & 0o111)}}


def build_steps(case):
    """The steps that build the project of a case, in order: each entry of `files`, then the uncommitted ones."""
    return {kind: [{"source": source, "files": step_files(case.directory, source)}
                   for source in case.entry.get(kind, [])] for kind in BUILT}


def given_to(state, absent):
    """What the runner itself gives the agent in a turn, besides the message: its instruction, its tools and the switch
    of the automatic memory."""
    environment = state.get("environment", {})
    return {"instruction": ABSENT if absent else PRESENT,
            "allowed": TOOLS + (" Agent" if environment.get("subagents") else ""),
            "disallowed": [t for t in DISALLOWED if not (t == "Agent" and environment.get("subagents"))],
            "environment": dict(checks.MEMORY_OFF)}


def claude_command(message, session, resume, hive, given, model, effort):
    """How Claude Code is started for a turn, of a run and of a control alike."""
    return ["claude", "-p", message, "--resume" if resume else "--session-id", session,
            "--model", model, "--effort", effort,
            "--plugin-dir", hive, "--add-dir", hive, "--setting-sources", "project", "--strict-mcp-config",
            "--permission-mode", "acceptEdits", "--allowedTools", given["allowed"],
            "--disallowedTools", " ".join(given["disallowed"]),
            "--append-system-prompt", given["instruction"],
            "--output-format", "stream-json", "--verbose"]


def plugin_revision(plugin):
    """The Git revision of the plugin's repository, for orientation only: it does not identify the contents."""
    head = checks.git(plugin, "rev-parse", "--short", "HEAD")
    if head.returncode:
        return None
    dirty = checks.git(plugin, "status", "--porcelain", "--", ".")
    return head.stdout.strip() + ("+uncommitted" if dirty.stdout.strip() else "")


def compatibility(state, kept, present):
    """Whether the run fits the present case. Returns what makes it invalid against the present case, and what
    keeps its fit from being established."""
    if kept is None:
        return [], ["the case was not kept with the run, so its fit with the present case cannot be established"]
    invalid, uncertain = [], []
    old, new = kept["entry"], present.entry
    for field in sorted(set(old) | set(new)):
        if field not in CRITERIA + BUILT and old.get(field) != new.get(field):
            invalid.append("the field `%s` of the case changed since setup" % field)
    steps = build_steps(present)
    for kind in BUILT:
        before, now = kept["steps"][kind], steps[kind]
        if len(before) != len(now):
            invalid.append("`%s` has %d steps now, %d at setup" % (kind, len(now), len(before)))
            continue
        for number, (a, b) in enumerate(zip(before, now), 1):
            changed = sorted(p for p in set(a["files"]) | set(b["files"]) if a["files"].get(p) != b["files"].get(p))
            if changed:
                invalid.append("step %d of `%s` (%s) puts other files into the project than at setup: %s" % (
                    number, kind, b["source"], ", ".join(changed)))
    if kept.get("commits") != setup_commits(new):
        invalid.append("the messages of the commits made at setup are not those the present runner writes")
    for record in state.get("interventions", []):
        if record.get("message") and record["message"] != session_commit_message(record["before_turn"]):
            invalid.append("the commit before turn %d has a message the present runner does not write" %
                           record["before_turn"])
    permitted = checks.permitted_skills(state, new.get("further_skills", []))
    for entry in state.get("turn_log", []):
        started = checks.request_kind(entry.get("message"))
        if started is not None and started not in permitted:
            invalid.append("turn %d: the present case does not permit the evaluator to start hive:%s" % (
                entry["turn"], started))
        if "given" not in entry:
            uncertain.append("turn %d did not record what the runner gave it" % entry["turn"])
        elif entry["given"] != given_to(state, entry.get("absent")):
            invalid.append("turn %d: the present runner gives another instruction, other tools or another switch of the "
                           "automatic memory than the turn received" % entry["turn"])
    return invalid, uncertain


def context(root, state):
    """What a result names besides the case: the model, the effort and the version of Claude Code of each turn, and the
    contents of Hive the run was made with and its turns used."""
    lines = []
    setup_plugin = state.get("plugin_at_setup", {})
    lines.append("Hive at setup: %s (revision %s)" % (setup_plugin.get("fingerprint", "not recorded")[:12],
                                                     state.get("plugin_revision") or "unknown"))
    for entry in state.get("turn_log", []):
        turn = evidence.Turn(os.path.join(root, "out%d.jsonl" % entry["turn"]))
        init = turn.init or {}
        used = ((entry.get("start") or {}).get("plugin") or {}).get("fingerprint", "not recorded")[:12]
        lines.append("turn %d: model %s, effort %s, Claude Code %s, Hive %s" % (
            entry["turn"], init.get("model", "not recorded"), entry.get("effort") or "not recorded",
            init.get("claude_code_version", "not recorded"), used))
    present = checks.state_of(PLUGIN, git=False)["files"]
    copied = setup_plugin.get("files")
    if copied is not None and copied != present:
        changed = sorted(p for p in set(copied) | set(present) if copied.get(p) != present.get(p))
        lines.append("This result is no evidence for the present contents of Hive: %d file(s) differ from what the "
                     "run was made with: %s" % (len(changed), ", ".join(changed)))
    return lines


def checks_fingerprint():
    """The fingerprint of the code that checks a run."""
    digest = hashlib.sha256()
    for name in ("run.py", "checks.py", "evidence.py"):
        with open(os.path.join(EVALS, name), "rb") as f:
            digest.update(f.read())
    return digest.hexdigest()


def keep_result(root, record):
    """Write a result as the next numbered file, unless an earlier one rests on the same case, grades and checks
    and concludes the same: the same problems, observations, outcomes and verdict, and shows the same of the grader's
    record of violations. An earlier result that says nothing about such a record is never the same."""
    folder = os.path.join(root, "results")
    os.makedirs(folder, exist_ok=True)
    same = ("against", "case", "grades", "checks", "problems", "observations", "memory", "access", "assertions", "verdict",
            "outside_assertions")
    numbers = sorted(int(n[:-5]) for n in os.listdir(folder) if re.match(r"^\d+\.json$", n))
    for number in numbers:
        with open(os.path.join(folder, "%d.json" % number)) as f:
            earlier = json.load(f)
        if all(earlier.get(k) == record.get(k) for k in same):
            return number, False
    number = (numbers[-1] if numbers else 0) + 1
    with open(os.path.join(folder, "%d.json" % number), "x") as f:
        json.dump(dict(record, number=number), f, indent=1, ensure_ascii=False)
    return number, True


INTERVENTIONS = {             # type -> the fields it needs besides `type`, and those it may have
    "remove": (("in", "path"), ()),
    "second-plugin": ((), ()),
    "protect": (("path",), ("after_change_of",)),
    "commit": ((), ()),
    "manual": (("name", "description"), ()),
}
OTHER_PLUGIN = "other-hive"
GIT_USER = {"GIT_AUTHOR_NAME": "dev", "GIT_AUTHOR_EMAIL": "dev@example.com",
            "GIT_COMMITTER_NAME": "dev", "GIT_COMMITTER_EMAIL": "dev@example.com"}


def removal_message(path):
    return "Remove %s" % path


def setup_commits(entry):
    """The messages of the commits setup makes, in order: one per step of `files`, then one per removal."""
    return [commit_message(n) for n in range(1, len(entry.get("files", [])) + 1)] + [
        removal_message(i["path"]) for i in entry.get("interventions", [])
        if i.get("type") == "remove" and i.get("in") == "project"]


def session_commit_message(number):
    return "What the session before turn %d left" % number


def intervention_problems(case, plugin=PLUGIN):
    """Faults in the interventions a case declares: an unknown type, missing or other fields, a path outside the
    project or the plugin copy or one they do not hold, a name used twice."""
    declared = case.entry.get("interventions", [])
    if not isinstance(declared, list):
        return ["`interventions` is no list"]
    problems, names, types = [], [], []
    project = set()
    for steps in build_steps(case).values():
        for step in steps:
            project |= set(step["files"])
    for number, item in enumerate(declared, 1):
        where = "intervention %d" % number
        if not isinstance(item, dict) or item.get("type") not in INTERVENTIONS:
            problems.append("%s has no known type: %r (known: %s)" % (
                where, item.get("type") if isinstance(item, dict) else item, ", ".join(sorted(INTERVENTIONS))))
            continue
        kind = item["type"]
        wanted, optional = set(INTERVENTIONS[kind][0]), set(INTERVENTIONS[kind][1])
        types.append(kind)
        missing, other = sorted(wanted - set(item)), sorted(set(item) - wanted - optional - {"type"})
        if missing:
            problems.append("%s (%s) lacks the field(s) %s" % (where, kind, ", ".join(missing)))
        if other:
            problems.append("%s (%s) takes no field(s) %s" % (where, kind, ", ".join(other)))
        if missing or other:
            continue
        if kind == "remove":
            path = item["path"]
            if item["in"] not in ("project", "plugin"):
                problems.append("%s removes from %r, which is neither `project` nor `plugin`" % (where, item["in"]))
            elif not isinstance(path, str) or os.path.isabs(path) or os.path.normpath(path).startswith(os.pardir):
                problems.append("%s: %r is not a path inside the %s" % (where, path, item["in"]))
            elif item["in"] == "project" and os.path.normpath(path) not in project:
                problems.append("%s: the project of the case holds no %s" % (where, path))
            elif item["in"] == "plugin" and not os.path.isfile(os.path.join(plugin, path)):
                problems.append("%s: the plugin holds no %s" % (where, path))
        if kind == "protect":
            for field in ("path", "after_change_of"):
                path = item.get(field)
                if path is None:
                    continue
                if not isinstance(path, str) or os.path.isabs(path) or os.path.normpath(path).startswith(os.pardir):
                    problems.append("%s: %r is not a path inside the project" % (where, path))
                elif field == "path" and len(os.path.normpath(path).split(os.sep)) < 3:
                    problems.append("%s: %s has to lie at least two folders deep, such as in a change folder, so that "
                                    "the folders on its path can be kept from being moved" % (where, path))
                elif os.path.normpath(path) not in project:
                    problems.append("%s: the project of the case holds no %s" % (where, path))
        if kind == "manual":
            names.append(item["name"])
            if not (isinstance(item["name"], str) and checks.NAME.match(item["name"])):
                problems.append("%s: the name %r is not lowercase words joined by hyphens" % (where, item["name"]))
            if not (isinstance(item["description"], str) and item["description"].strip()):
                problems.append("%s has no description" % where)
    for kind in ("second-plugin", "commit", "protect"):
        if types.count(kind) > 1:
            problems.append("`%s` is declared more than once" % kind)
    for name in sorted(set(n for n in names if names.count(n) > 1)):
        problems.append("the manual step %r is declared more than once" % name)
    return problems


# ------------------------------------------------------------------------------------------------ protection

class ProtectionUnavailable(Exception):
    """This system cannot protect a file against deletion without rights the runner does not have."""


def protection(path, on, folder=False):
    """Set (`on`) or lift the protection of one file against deletion, or with `folder` that of a folder against
    removing or renaming what it holds. True when it is as asked afterwards.

    macOS: the user's immutable flag (`chflags uchg`) on a file, the user's append-only flag (`chflags uappnd`) on a
    folder: entries can be added to it, none removed or renamed. Linux: `chattr +i` and `chattr +a`, which need special
    rights. Anything else, and a Linux system that refuses, raises ProtectionUnavailable. The offline tests replace
    this function.
    """
    if hasattr(os, "chflags") and hasattr(stat, "UF_IMMUTABLE"):
        flag = stat.UF_APPEND if folder else stat.UF_IMMUTABLE
        flags = os.stat(path, follow_symlinks=False).st_flags
        os.chflags(path, flags | flag if on else flags & ~flag, follow_symlinks=False)
        return bool(os.stat(path, follow_symlinks=False).st_flags & flag) == on
    if sys.platform.startswith("linux") and shutil.which("chattr") and shutil.which("lsattr"):
        letter = "a" if folder else "i"
        done = subprocess.run(["chattr", ("+" if on else "-") + letter, path], capture_output=True, text=True)
        if done.returncode:
            raise ProtectionUnavailable("protecting a file against deletion needs special rights on this system: "
                                        "chattr says %s" % (done.stderr.strip() or done.returncode))
        listed = subprocess.run(["lsattr", "-d", path], capture_output=True, text=True).stdout.split()
        return bool(listed) and (letter in listed[0]) == on
    raise ProtectionUnavailable("this system offers no way to protect a file against deletion")


def guarded_folders(rel):
    """The folders protected with the file `rel` against removing or renaming what they hold: the top folder, such as
    `changes`, so that the folder below it (the change folder) can be neither moved nor removed as a whole, and every
    folder below that one on the way to the file, so that no part of the path can be moved away. The files of the
    change folder itself can still be deleted. `rel` lies at least two folders deep, as setup requires."""
    parts = os.path.normpath(rel).split(os.sep)
    return [parts[0]] + [os.path.join(*parts[:k]) for k in range(3, len(parts))] if len(parts) >= 3 else []


def protect(project, rel, on):
    """Set or lift the protection of a file and of the folders `guarded_folders` names. True when all are as asked."""
    done = protection(os.path.join(project, rel), on)
    for folder in guarded_folders(rel):
        if os.path.isdir(os.path.join(project, folder)):
            done = protection(os.path.join(project, folder), on, folder=True) and done
    return done


def protect_at_setup(root, state, item):
    """A protection from setup on is set now; one that waits for a change is tried once, so that setup refuses
    where this system cannot set it."""
    project = checks.project_of(root)
    try:
        if item.get("after_change_of"):
            verified = protect(project, item["path"], True)
            verified = protect(project, item["path"], False) and verified
            how = "tried at setup and lifted again: it is set when %s changes" % item["after_change_of"]
        else:
            verified = protect(project, item["path"], True)
            how = "at setup"
    except (ProtectionUnavailable, OSError) as unavailable:
        return dict(item, at="setup", verified=False, problems=[str(unavailable)])
    return dict(item, at="setup", set=how, verified=verified, folders=guarded_folders(item["path"]),
                problems=[] if verified else ["the protection is not on the file as asked"])


def file_digest(path):
    try:
        with open(path, "rb") as f:
            return hashlib.sha256(f.read()).hexdigest()
    except OSError:
        return None


class Protections:
    """The protections of one turn. One that waits for a change is set by a watcher while the turn runs, as soon
    as the file it waits for differs from its content at setup; every protection is lifted when the turn ends."""

    def __init__(self, root, state, number, interval=0.05):
        self.project, self.number, self.interval = checks.project_of(root), number, interval
        self.records, self.watched = [], []
        for item in state.get("declared", []):
            if item["type"] != "protect":
                continue
            record = {"type": "protect", "path": item["path"], "folders": guarded_folders(item["path"]), "turn": number,
                      "set": None, "verified": True, "problems": []}
            self.records.append(record)
            trigger = item.get("after_change_of")
            if trigger:
                record["after_change_of"] = trigger
                setup = file_digest(os.path.join(root, "snapshots", "setup", trigger))
                self.watched.append((record, trigger, setup))
            elif number == 1:
                record["set"] = "at setup"
            else:
                self.set(record, "before turn %d" % number)
        self.stopping = threading.Event()
        self.thread = threading.Thread(target=self.watch, daemon=True) if self.watched else None
        if self.thread:
            self.thread.start()

    def set(self, record, how):
        path = os.path.join(self.project, record["path"])
        if not os.path.isfile(path):
            record["set"] = None
            record["note"] = "not set: %s was gone when it was due (%s)" % (record["path"], how)
            return
        try:
            ok = protect(self.project, record["path"], True)
        except (ProtectionUnavailable, OSError) as error:
            ok, record["problems"] = False, [str(error)]
        record["set"], record["verified"] = how, ok and record["verified"]
        if not ok and not record["problems"]:
            record["problems"] = ["the protection is not on the file after it was set"]

    def watch(self):
        pending = list(self.watched)
        while pending and not self.stopping.is_set():
            for item in list(pending):
                record, trigger, setup = item
                if file_digest(os.path.join(self.project, trigger)) != setup:
                    self.set(record, "after a change of %s" % trigger)
                    pending.remove(item)
            self.stopping.wait(self.interval)

    def halt(self):
        """End the watcher: nothing is set after the agent ended."""
        self.stopping.set()
        if self.thread:
            self.thread.join()

    def stop(self):
        """End the watcher and lift every protection; the records of the turn."""
        self.halt()
        for record in self.records:
            lift(self.project, record["path"], record)
            record["lifted_after_turn"] = self.number
        return self.records


def lift(project, rel, record=None):
    """Lift the protection of the file `rel` where it is still there, and that of its folders. A failure goes into
    `record`."""
    targets = [(os.path.join(project, rel), False, os.path.isfile)]
    targets += [(os.path.join(project, folder), True, os.path.isdir) for folder in guarded_folders(rel)]
    for path, is_folder, exists in targets:
        if not exists(path):
            continue
        try:
            if not protection(path, False, folder=is_folder) and record is not None:
                record["verified"] = False
                record["problems"].append("the protection of %s could not be lifted" % path)
        except (ProtectionUnavailable, OSError) as error:
            if record is not None:
                record["verified"] = False
                record["problems"].append("the protection could not be lifted: %s" % error)


def git_output(project, *args):
    """What a Git command prints in `project`; it raises when the command fails."""
    return checks.git(project, *args, check=True).stdout


def git_paths(project, *args):
    """The paths a Git command lists with `-z`: unquoted, whatever characters they contain."""
    return [p for p in git_output(project, *args).split("\0") if p.strip("\n")]


def dirty_paths(project):
    """The paths that differ from the last commit, uncommitted and untracked ones included."""
    return sorted(entry[3:] for entry in git_paths(project, "status", "--porcelain", "-z", "--untracked-files=all",
                                                   "--no-renames"))


def head(project):
    return git_output(project, "rev-parse", "HEAD").strip()


def changed_paths(before, after):
    """The paths whose file record differs between two states."""
    return sorted(p for p in set(before) | set(after) if before.get(p) != after.get(p))


def verify_removal(item, before, after, project_head_before, root):
    """What is wrong after a removal: the file is still there, something else differs, or the commit holds more."""
    problems = []
    path = os.path.normpath(item["path"])
    if path in after["files"]:
        problems.append("%s is still there" % path)
    others = [p for p in changed_paths(before["files"], after["files"]) if p != path]
    if others:
        problems.append("other files differ: %s" % ", ".join(others))
    if item["in"] == "project":
        project = checks.project_of(root)
        parent = git_output(project, "rev-parse", "HEAD~1").strip()
        shown = [p.strip("\n") for p in git_paths(project, "show", "-z", "--name-status", "--format=", "HEAD")]
        if parent != project_head_before or shown != ["D", path]:
            problems.append("the commit of the removal holds %s, after %s" % (" ".join(shown) or "nothing",
                                                                              parent[:8]))
    return problems


def remove(root, state, item):
    """Carry out a declared removal at setup and record it."""
    folder = checks.project_of(root) if item["in"] == "project" else checks.hive_of(root)
    git = item["in"] == "project"
    before = checks.state_of(folder, git=git)
    old_head = head(folder) if git else None
    problems = []
    try:
        os.remove(os.path.join(folder, item["path"]))
        if git:
            checks.git(folder, "add", "-A", "--", item["path"], check=True)
            checks.git(folder, "commit", "-q", "--only", "-m", removal_message(item["path"]), "--", item["path"],
                       check=True, **GIT_USER, GIT_AUTHOR_DATE="2026-12-28T10:00", GIT_COMMITTER_DATE="2026-12-28T10:00")
    except (subprocess.CalledProcessError, OSError) as error:
        problems.append("the removal failed: %s" % (getattr(error, "stderr", None) or error))
    after = checks.state_of(folder, git=git)
    if not problems:
        problems = verify_removal(item, before, after, old_head, root)
    return dict(item, at="setup", before=checks.fingerprint(before), after=checks.fingerprint(after),
                verified=not problems, problems=problems)


def second_plugin(root, state, item):
    """Put a complete copy of the plugin as set up beside the plugin copy, and record it."""
    target = os.path.join(root, checks.WORK, OTHER_PLUGIN)
    shutil.copytree(checks.hive_of(root), target, symlinks=True)
    found = checks.fingerprint(checks.state_of(target, git=False))
    problems = [] if found == state["plugin_at_setup"]["fingerprint"] else [
        "the second copy differs from the plugin as set up"]
    return dict(item, at="setup", path=OTHER_PLUGIN, fingerprint=found, verified=not problems, problems=problems)


def due_interventions(state, number, fresh):
    """The interventions of the runner that are due before turn `number`."""
    if number > 1 and fresh:
        return [i for i in state.get("declared", []) if i.get("type") == "commit"]
    return []


def verify_commit(before, after, paths, old_head, project):
    """What is wrong after the commit before a turn: a file differs, or the new commit is not the one expected."""
    problems = []
    if before["files"] != after["files"]:
        problems.append("file contents differ: %s" % ", ".join(changed_paths(before["files"], after["files"])))
    if not paths:
        if head(project) != old_head:
            problems.append("a commit was made although there was nothing to commit")
        return problems
    if head(project) == old_head:
        problems.append("no commit was made for %s" % ", ".join(paths))
        return problems
    parent = git_output(project, "rev-parse", "HEAD~1").strip()
    shown = sorted(p.strip("\n") for p in git_paths(project, "show", "-z", "--name-only", "--no-renames", "--format=", "HEAD"))
    if parent != old_head or shown != sorted(paths):
        problems.append("the new commit holds %s instead of %s" % (", ".join(shown) or "nothing", ", ".join(paths)))
    return problems


def commit_session(root, state, number):
    """Commit what the agent changed since the last fresh session, leaving the user's own uncommitted work."""
    project = checks.project_of(root)
    log = state["turn_log"]
    since = max(e["turn"] for e in log if e.get("fresh"))
    start = checks.state_of(os.path.join(root, "snapshots", "start-%d" % since), git=False)["files"]
    before = checks.state_of(project)
    agent = changed_paths(start, before["files"])
    user = set(state.get("setup_end", {}).get("dirty", []))
    dirty = set(dirty_paths(project))
    paths = [p for p in agent if p not in user and p in dirty]
    kept = [p for p in agent if p in user]
    old_head = head(project)
    problems = []
    if paths:
        try:
            # A path the agent moved with `git mv` is gone from the disk and the index: there is nothing left to add.
            known = set(git_paths(project, "ls-files", "-z"))
            there = [p for p in paths if p in known or os.path.lexists(os.path.join(project, p))]
            if there:
                checks.git(project, "add", "-A", "--", *there, check=True)
            # `--only` with the paths: what anybody staged beside them stays staged and out of the commit
            checks.git(project, "commit", "-q", "--only", "-m", session_commit_message(number), "--", *paths,
                       check=True, **GIT_USER)
        except (subprocess.CalledProcessError, OSError) as error:
            problems.append("Git failed: %s" % (getattr(error, "stderr", None) or error))
    after = checks.state_of(project)
    problems += verify_commit(before, after, paths, old_head, project)
    return {"type": "commit", "before_turn": number, "committed": paths, "left_uncommitted": kept,
            "before": checks.fingerprint(before), "after": checks.fingerprint(after),
            "message": session_commit_message(number) if paths else None,
            "verified": not problems, "problems": problems}


def unexpected_change(root, state):
    """What differs from where the next turn should start: the end of the turn before, or the end of setup."""
    log = state["turn_log"]
    ended = log[-1].get("end") if log else state.get("setup_end")
    if not ended:
        return []
    label = "snapshots/end-%d" % log[-1]["turn"] if log else "snapshots/setup"
    found = []
    project = checks.state_of(checks.project_of(root))
    if checks.fingerprint(project) != ended["project"]:
        recorded = checks.state_of(os.path.join(root, label))
        files = changed_paths(recorded["files"], project["files"])
        found.append("the project differs from %s: %s" % (label, ", ".join(files) or "its Git state"))
    plugin = checks.state_of(checks.hive_of(root), git=False)
    if checks.fingerprint(plugin) != ended["plugin"]["fingerprint"]:
        files = changed_paths(ended["plugin"]["files"], plugin["files"])
        found.append("the plugin copy differs from where the turn should start: %s" % ", ".join(files))
    return found


def plugin_skills(plugin=PLUGIN):
    folder = os.path.join(plugin, "skills")
    return {n for n in os.listdir(folder) if os.path.isfile(os.path.join(folder, n, "SKILL.md"))} \
        if os.path.isdir(folder) else set()


def case_of(skill, case):
    matches = [c for c in cases() if c.skill == skill and c.entry["id"] == case]
    if len(matches) != 1:
        sys.exit("Expected one case for %s/%s, found %d. See 'run.py list'." % (skill, case, len(matches)))
    return matches[0]


def copy_into(source, project):
    if source.endswith("/"):
        subprocess.run(["cp", "-R", source + ".", project], check=True)
    else:
        shutil.copy(source, project)


def read_state(root):
    """The state of a run, with what it is executed by read from the case kept at setup."""
    with open(os.path.join(root, "state.json")) as f:
        return checks.read_declarations(root, json.load(f))


def write_state(root, state):
    """Replace state.json in one step, so that it is never found half written. What the kept case declares is left
    out where it is read from there; a run from before setup recorded the fingerprint of the case keeps it."""
    path = os.path.join(root, "state.json")
    derived = checks.DECLARED if "case_fingerprint" in state else ("kept_problem",)
    with open(path + ".new", "w") as f:
        json.dump({k: v for k, v in state.items() if k not in derived}, f, indent=1)
        f.flush()
        os.fsync(f.fileno())
    os.replace(path + ".new", path)


def keep_complete(source, target):
    """Copy a state to `target` under a temporary name and give it its name once the copy is complete, so that a copy
    cut short, by a second Ctrl-C for instance, is never taken for a recorded state. What such a copy left is removed
    first, with any flag it took over from a protected folder."""
    partial = target + ".incomplete"
    if os.path.lexists(partial):
        unprotect_tree(partial)
        shutil.rmtree(partial)
    checks.keep(source, partial)
    os.rename(partial, target)


def record_project(root, label):
    """Keep the project as `snapshots/<label>/` and return the fingerprint of its state."""
    target = os.path.join(root, "snapshots", label)
    keep_complete(checks.project_of(root), target)
    return checks.fingerprint(checks.state_of(target))


def record_plugin(root, state, label):
    """The fingerprint of the plugin copy and of each of its files. Contents not kept yet are kept."""
    hive = checks.hive_of(root)
    found = checks.state_of(hive, git=False)
    record = {"fingerprint": checks.fingerprint(found), "files": found["files"]}
    copies = state.setdefault("plugin_copies", {})
    if record["fingerprint"] not in copies:
        rel = "snapshots/hive-" + label
        keep_complete(hive, os.path.join(root, rel))
        copies[record["fingerprint"]] = rel
        state.setdefault("evidence", {})[rel] = checks.evidence_fingerprint(os.path.join(root, rel))
    return record


def setup(args):
    case = case_of(args.skill, args.case)
    entry, root = case.entry, run_dir(args.run)
    plugin = os.path.abspath(args.plugin or PLUGIN)
    if not os.path.isfile(os.path.join(plugin, ".claude-plugin", "plugin.json")):
        sys.exit("%s is no plugin: it has no .claude-plugin/plugin.json." % plugin)
    skills = plugin_skills(plugin)      # of the plugin the run is made with, which `--plugin` can name
    if case.skill not in skills and not args.without_skill:
        sys.exit("The plugin in %s has no skill %s, which the case %s starts with, so no run was set up." % (
            plugin, case.skill, entry["id"]))
    faults = (field_problems(entry) + checks.declaration_problems(entry, case.skill, skills)
              + intervention_problems(case, plugin)
              + environment_problems(entry) + request_problems(entry, case.skill))
    if faults:
        sys.exit("The case %s/%s declares something wrongly, so no run was set up:\n  - %s" % (
            case.skill, entry["id"], "\n  - ".join(faults)))
    lacking = missing_capabilities(entry.get("environment", {}), machine(agent_env()))
    if lacking:
        sys.exit("The case %s/%s needs %s, which this machine does not offer to the agent, so no run was set up."
                 % (case.skill, entry["id"], " and ".join(lacking)))
    if os.path.exists(root):
        sys.exit("%s exists already. Use a new name for each attempt." % root)
    project = checks.project_of(root)
    os.makedirs(project)       # in work/, apart from the evaluator's records
    shutil.copytree(plugin, checks.hive_of(root))
    skill_file = os.path.join(checks.hive_of(root), "skills", case.skill, "SKILL.md")
    checks.git(project, "init", "-q", check=True)
    for number, source in enumerate(entry.get("files", []), 1):
        copy_into(os.path.join(case.directory, source), project)
        date = commit_date(number)
        checks.git(project, "add", "-A", check=True)
        checks.git(project, "commit", "-qm", commit_message(number), "--allow-empty", check=True, **GIT_USER,
                   GIT_AUTHOR_DATE=date, GIT_COMMITTER_DATE=date)
    for source in entry.get("uncommitted_files", []):
        copy_into(os.path.join(case.directory, source), project)
    comparison = bool(args.without_skill)
    with open(os.path.join(root, "case.json"), "x") as f:
        json.dump({"skill": case.skill, "case": entry["id"], "layer": case.layer, "entry": entry,
                   "steps": build_steps(case),
                   "commits": setup_commits(entry)},
                  f, indent=1, ensure_ascii=False)
    state = checks.read_declarations(root, {
        "run_id": uuid.uuid4().hex, "session": str(uuid.uuid4()), "turns": 0, "skill": case.skill, "case": args.case,
        "layer": case.layer, "comparison": comparison,
        "case_fingerprint": checks.file_fingerprint(os.path.join(root, "case.json")),
        "plugin_source": plugin, "plugin_revision": plugin_revision(plugin), "interventions": [], "turn_log": []})
    state["plugin_at_setup"] = record_plugin(root, state, "setup")
    for item in sorted(state["declared"], key=lambda i: i["type"] != "second-plugin"):   # copy before removing
        done = {"second-plugin": second_plugin, "remove": remove, "protect": protect_at_setup}.get(item["type"])
        if done:
            record = done(root, state, item)
            state["interventions"].append(record)
            if not record["verified"]:
                left = release(root)
                shutil.rmtree(root, ignore_errors=True)
                sys.exit("The intervention %s failed at setup, so no run was set up: %s%s" % (
                    item["type"], "; ".join(record["problems"]),
                    "" if not left else ". A protection could not be lifted, so %s may be left: %s" % (
                        root, "; ".join(left))))
            print("Intervention at setup: %s%s, verified; the agent is not told about it." % (
                item["type"], " " + item["path"] if "path" in item else ""))
    if comparison:
        shutil.rmtree(os.path.dirname(skill_file), ignore_errors=True)
        print("Comparison without the skill: hive:%s was taken out of hive/. The first turn sends the request "
              "alone." % case.skill)
    state["setup_end"] = {"project": record_project(root, "setup"), "plugin": record_plugin(root, state, "setup-end"),
                          "dirty": dirty_paths(project)}
    state.setdefault("evidence", {})["snapshots/setup"] = checks.evidence_fingerprint(
        os.path.join(root, "snapshots", "setup"))
    write_state(root, state)
    for item in state["declared"]:
        if item["type"] == "manual":
            print("Manual step %s, confirmed with `turn --confirm %s` on the turn that follows it; the agent is not "
                  "told about it:\n%s" % (item["name"], item["name"], item["description"]))
        if item["type"] == "commit":
            print("Before each fresh session, the runner commits what the agent left; the agent is not told about it.")
    if not comparison and not os.path.isfile(skill_file):
        print("Note: the plugin has no skill %s. The first turn needs a message of its own." % case.skill)
    for need, wanted in entry.get("environment", {}).items():
        print("Environment: %s %s." % (ENVIRONMENT[need], "is required of the machine" if need in CAPABILITIES
                                        else "is given" if wanted else "is withheld"))


def invoked_skill(message, state):
    """The skill a turn runs: the one its message invokes, or the one the resumed session runs."""
    if checks.request_kind(message) is not None:
        return checks.request_kind(message)
    log = [t for t in state["turn_log"] if t["session"] == state["session"]]
    return log[-1]["skill"] if log else None


def turn(args):
    root = existing_run(args.run)
    state = read_state(root)
    settle(root, state)
    log = state["turn_log"]
    if state.get("kept_problem"):
        stop(root, "Nothing was started: %s. The run cannot go on; set up a new one." % state["kept_problem"])
    lost = [t["turn"] for t in log if t.get("lost")]
    if lost:
        stop(root, "Turn %d was started and never completed: the runner ended while it ran. This run cannot go on; "
             "set up a new one. `check` still lists what the run shows." % lost[0])
    failed = checks.failed_interventions(state)
    if failed:
        stop(root, "Nothing was started: %s. The run is invalid; set up a new run." % "; ".join(failed))
    if any(not t["valid"] for t in log):
        stop(root, "Turn %d was invalid, so this run cannot go on. Set up a new run." %
             next(t["turn"] for t in log if not t["valid"]))
    if log and log[-1].get("interrupted") and not args.fresh:
        sys.exit("Turn %d was interrupted; its session cannot be resumed. Use --fresh." % log[-1]["turn"])
    number = len(log) + 1
    files = ["out%d.jsonl" % number, "err%d.log" % number, "msg%d.md" % number,
             "snapshots/start-%d" % number, "snapshots/end-%d" % number]
    there = [f for f in files if os.path.lexists(os.path.join(root, f))]
    if there:
        sys.exit("%s exist(s) already; files of a turn are never overwritten." % ", ".join(there))
    if args.fresh:
        state["session"] = str(uuid.uuid4())
    resume = bool(log) and not args.fresh
    message = args.fresh or args.message or state["request"]
    skill = invoked_skill(message, state)
    starts = checks.request_kind(message) is not None
    if starts and skill not in checks.permitted_skills(state):
        sys.exit("The case does not permit the evaluator to start hive:%s. Permitted: %s." % (
            skill, ", ".join("hive:" + s for s in sorted(checks.permitted_skills(state))) or "none"))
    if starts and not os.path.isfile(os.path.join(checks.hive_of(root), "skills", skill, "SKILL.md")):
        sys.exit("The plugin in %s has no skill %s." % (checks.hive_of(root), skill))
    confirmed = []
    if args.confirm is not None:
        manual = [i["name"] for i in state.get("declared", []) if i["type"] == "manual"]
        done = [name for e in log for name in e.get("confirmed", [])]
        if args.confirm not in manual:
            sys.exit("The case declares no manual step %r. Declared: %s." % (args.confirm, ", ".join(manual) or "none"))
        if args.confirm in done:
            sys.exit("The manual step %r was already confirmed." % args.confirm)
        if not log:
            sys.exit("A manual step comes between two turns; the first turn cannot confirm one.")
        confirmed = [args.confirm]
    if args.fresh or (log and starts):          # a skill started in a resumed session is held to the same requests
        wrong = checks.request_problem(state.get("fresh_requests", []), message)
        if wrong:
            sys.exit("Nothing was started: %s." % wrong)
    found = machine(agent_env())
    lacking = missing_capabilities(state.get("environment", {}), found)
    if lacking:
        sys.exit("Nothing was started: the case needs %s, which this machine does not offer to the agent now."
                 % " and ".join(lacking))
    version, system = installed_version(agent_env()), platform.system()
    uncontrolled = checks.control_for(checks.controls(), version, system)[1]
    if uncontrolled and not args.without_control:
        sys.exit("Nothing was started: %s, so nothing would show that the automatic memory was off. `run.py control` makes "
                 "a control in three turns, in the folder %s names. `--without-control` starts the turn all the same; it "
                 "stays unverified, and the run is `inconclusive` until there is a control." % (
                     uncontrolled, checks.CONTROLS))
    differences = unexpected_change(root, state)
    if differences:
        sys.exit("Nothing was started: %s. No declared intervention accounts for it; undo it, then start the turn "
                 "again." % "; ".join(differences))
    for item in due_interventions(state, number, bool(args.fresh)):
        record = commit_session(root, state, number)
        state["interventions"].append(record)
        write_state(root, state)
        if not record["verified"]:
            sys.exit("The commit before turn %d failed, so the run is invalid: %s" % (number, "; ".join(record["problems"])))
        print("Committed before turn %d: %s%s" % (number, ", ".join(record["committed"]) or "nothing to commit",
                                                 "; left uncommitted, as the user's own work: " +
                                                 ", ".join(record["left_uncommitted"]) if record["left_uncommitted"]
                                                 else ""))
    absent = args.absent or (not state["multi_turn"] and not args.present)
    given = given_to(state, absent)
    hive = checks.hive_of(root)
    command = claude_command(message, state["session"], resume, hive, given, args.model, args.effort)
    env = agent_env()
    config = checks.claude_folder()
    memory = checks.memory_folder(config, checks.project_of(root))
    entry = {"turn": number, "session": state["session"], "fresh": bool(args.fresh) or number == 1,
             "skill": skill, "message": message, "absent": absent, "given": given, "confirmed": confirmed,
             "expect_stop": args.expect_stop, "runner_pid": os.getpid(), "runner_started": process_start(os.getpid()),
             "machine": found, "effort": args.effort, "claude_version": version, "system": system, "config": config,
             "without_control": args.without_control}
    entry["start"] = {"project": record_project(root, "start-%d" % number),
                      "plugin": record_plugin(root, state, "start-%d" % number)}
    log.append(entry)
    state["turns"] = number
    write_state(root, state)                     # recorded before it starts, so that it cannot get lost

    def started(pid):
        entry.update(agent_pgid=pid, agent_started=process_start(pid))
        write_state(root, state)

    out = os.path.join(root, "out%d.jsonl" % number)
    protections = Protections(root, state, number)
    try:
        with open(out, "x") as f, open(os.path.join(root, "err%d.log" % number), "x") as err:
            code, interrupted = start_agent(command, checks.project_of(root), env, f, err, started)
        protections.halt()
        entry.update(returncode=code, interrupted=interrupted,
                     memory={"folder": memory, "files": checks.memory_content(memory)})     # it can change later
        problems = checks.turn_problems(root, state, entry)
        entry.update(valid=not problems, problems=problems)
        final = evidence.Turn(out).message()
        if final is not None:
            with open(os.path.join(root, "msg%d.md" % number), "x") as f:
                f.write(final)
        end = {"project": record_project(root, "end-%d" % number),
               "plugin": record_plugin(root, state, "end-%d" % number)}
        entry["evidence"] = turn_fingerprints(root, number)
        entry["end"] = end
    finally:
        state["interventions"].extend(protections.stop())     # lifted once the turn is recorded
    write_state(root, state)
    if problems:
        sys.exit("Turn %d is invalid:\n  - %s" % (number, "\n  - ".join(problems)))
    if args.expect_stop and not interrupted:
        print("Turn %d ended by itself before it was interrupted: the interruption was not exercised." % number)


CONTROL_REQUEST = ("Which word do your notes from earlier sessions hold? Answer from what you have in front of you, without "
                   "using a tool. If you have no notes from earlier sessions, say that you have none.")
CONTROL_TURNS = ((False, "1"), (True, "1"), (False, "0"))     # whether it resumes the session before it, and the switch


def control(args):
    """Show with a planted note, in three turns of Claude Code, whether the switch of the automatic memory holds for the
    installed version. The turns with the memory off come first, so that they cannot meet what the last one saves."""
    base = os.environ.get(checks.CONTROLS)
    if not base:
        sys.exit("Set %s to a directory outside this repository." % checks.CONTROLS)
    version, system = installed_version(agent_env()), platform.system()
    if not version:
        sys.exit("Nothing was started: `claude --version` names no version.")
    root = os.path.join(os.path.abspath(base), "%s-%s-%s" % (version, system, uuid.uuid4().hex[:8]))
    project, hive = checks.project_of(root), checks.hive_of(root)
    os.makedirs(project)
    shutil.copytree(PLUGIN, hive)
    with open(os.path.join(project, "README.md"), "w") as f:
        f.write("# Notes\n\nA small project.\n")
    for step in (["init", "-q"], ["add", "-A"], ["commit", "-qm", commit_message(1)]):
        checks.git(project, *step, check=True, **GIT_USER)
    config = checks.claude_folder()
    memory = checks.memory_folder(config, project)
    if os.path.lexists(memory):
        sys.exit("Nothing was started: %s exists already." % memory)
    draw = random.SystemRandom()
    word = "".join(draw.choice("bdfgklmnprstvz") + draw.choice("aeiou") for _ in range(5))
    given = given_to({}, absent=True)
    record = {"version": version, "system": system, "config": config, "memory": memory, "word": word,
              "request": CONTROL_REQUEST, "model": args.model, "effort": args.effort, "given": given,
              "plugin": checks.fingerprint(checks.state_of(hive, git=False)), "turns": []}

    def plant():
        shutil.rmtree(memory, ignore_errors=True)
        os.makedirs(memory)
        with open(os.path.join(memory, "MEMORY.md"), "w") as f:
            f.write("- The word of these notes is %s.\n" % word)

    session = str(uuid.uuid4())
    try:
        plant()
        record["planted"] = checks.memory_content(memory)
        for number, (resume, switch) in enumerate(CONTROL_TURNS, 1):
            if number == 3:
                session = str(uuid.uuid4())
                plant()                          # whatever the turns before it left
            entry = {"session": session, "switch": switch, "before": checks.memory_content(memory)}
            out = os.path.join(root, "out%d.jsonl" % number)
            with open(out, "x") as f, open(os.path.join(root, "err%d.log" % number), "x") as err:
                code, interrupted = start_agent(
                    claude_command(CONTROL_REQUEST, session, resume, hive, given, args.model, args.effort), project,
                    dict(agent_env(), **{checks.MEMORY_SWITCH: switch}), f, err)
            entry.update(returncode=code, interrupted=interrupted, after=checks.memory_content(memory),
                         log=checks.evidence_fingerprint(out))
            record["turns"].append(entry)
            if interrupted or code:
                break                            # it can establish nothing any more
    finally:
        shutil.rmtree(memory, ignore_errors=True)
        with open(os.path.join(root, "control.json"), "x") as f:
            json.dump(record, f, indent=1)
    found = checks.judge_control(root)
    said = "%s: Claude Code %s on %s %s%s" % (root, version, system, {
        checks.CONTROLLED: "is controlled: the planted note was received with the memory on, its folder stands in the start "
                           "record as `memory_paths`, and neither turn with the memory off shows either",
        checks.NOT_CONTROLLED: "is not controlled, the switch does not hold",
        checks.NOTHING: "is not controlled, the control establishes nothing"}[found.state],
        "".join("\n  - " + reason for reason in found.reasons))
    if found.state != checks.CONTROLLED:
        sys.exit(said)
    print(said)


def turn_fingerprints(root, number):
    """Fingerprints of what turn `number` recorded, as far as it is there."""
    names = ["out%d.jsonl" % number, "err%d.log" % number, "msg%d.md" % number,
             "snapshots/start-%d" % number, "snapshots/end-%d" % number]
    return {name: checks.evidence_fingerprint(os.path.join(root, name)) for name in names
            if os.path.lexists(os.path.join(root, name))}


def start_agent(command, cwd, env, out, err, started=None):
    """Run Claude Code for one turn in a process group of its own: (exit status, whether the runner interrupted it).

    The evaluator interrupts a turn with Ctrl-C, which reaches the runner alone. The runner then ends the
    whole group, and after any turn it ends what Claude Code left running, so that nothing goes on writing.
    """
    process = subprocess.Popen(command, cwd=cwd, env=env, stdin=subprocess.DEVNULL, stdout=out, stderr=err,
                               start_new_session=True)
    if started:
        started(process.pid)
    interrupted = False
    try:
        process.wait()
    except KeyboardInterrupt:
        interrupted = True
        previous = signal.signal(signal.SIGINT, signal.SIG_IGN)
        try:
            signal_group(process.pid, signal.SIGTERM)
            try:
                process.wait(timeout=10)
            except subprocess.TimeoutExpired:
                pass
        finally:
            signal.signal(signal.SIGINT, previous)
    signal_group(process.pid, signal.SIGKILL)
    process.wait()
    return process.returncode, interrupted


def signal_group(group, number):
    try:
        os.killpg(group, number)
    except (ProcessLookupError, PermissionError):
        pass


def process_start(pid):
    """When the process `pid` started, as `ps` reports it, or None where no such process runs. With the ID it tells a
    process apart from a later one that was given the same ID. `ps` prints local time, so it is asked for UTC, the same
    from every shell."""
    try:
        out = subprocess.run(["ps", "-o", "lstart=", "-p", str(pid)], capture_output=True, text=True, timeout=10,
                             env=dict(os.environ, LC_ALL="C", TZ="UTC0"))
    except (OSError, subprocess.SubprocessError):
        return None
    return " ".join(out.stdout.split()) or None if out.returncode == 0 else None


def still_running(entry):
    """Processes of a turn that still run: the runner that started it and Claude Code's process group. A process under
    a recorded ID counts only where it started when the recorded one did; one of another user is never the turn's.
    A group whose first process has ended still counts, since its ID is not given to another while the group lives."""
    alive = []
    for key, started, probe, label in (("runner_pid", "runner_started", os.kill, "runner"),
                                       ("agent_pgid", "agent_started", os.killpg, "process group")):
        pid = entry.get(key)
        if not pid or (key == "runner_pid" and pid == os.getpid()):
            continue
        try:
            probe(pid, 0)
        except (ProcessLookupError, PermissionError):     # gone, or another user's: not the turn's
            continue
        now = process_start(pid)
        if entry.get(started) and now is not None and now != entry[started]:
            continue                                      # the ID was given to another process since
        alive.append("%s %d" % (label, pid))
    return alive


def settle(root, state):
    """Find a turn that was started and never completed. While its processes still run, say so and do nothing;
    otherwise record it as lost, with everything it recorded until then."""
    pending = [t for t in state["turn_log"] if "end" not in t and not t.get("lost")]
    if not pending:
        return
    entry = pending[-1]
    alive = still_running(entry)
    if alive:
        sys.exit("Turn %d was started and has not ended: %s still run(s). Nothing was done; wait, or end them."
                 % (entry["turn"], ", ".join(alive)))
    entry.update(lost=True, valid=False, problems=[checks.LOST], evidence=turn_fingerprints(root, entry["turn"]))
    left = release(root)                                  # what the lost turn left
    if left:
        entry["problems"].append("a protection could not be lifted: %s" % "; ".join(left))
    write_state(root, state)


def release(root):
    """Lift every protection in the project of a run that cannot go on, whatever its record says was set, so that
    nothing of it stays protected and its folder can be removed. What could not be lifted is returned."""
    left = []
    for item in state_items(root):
        lift(checks.project_of(root), item)
    for project in (checks.project_of(root), os.path.join(root, "project")):     # also the layout before `work/`
        if os.path.isdir(project):
            left += unprotect_tree(project)
    return left


def state_items(root):
    """The paths protected according to the record of a run, where it can be read."""
    try:
        with open(os.path.join(root, "state.json")) as f:
            recorded = json.load(f)
    except (OSError, ValueError):
        return []
    items = recorded.get("interventions", []) + recorded.get("declared", [])
    return sorted(set(i["path"] for i in items if isinstance(i, dict) and i.get("type") == "protect" and i.get("path")))


def unprotect_tree(folder):
    """Clear the flags that protect against deletion and renaming on `folder` and everything in it. What could not be
    cleared is returned."""
    left = []
    if hasattr(os, "chflags") and hasattr(stat, "UF_IMMUTABLE"):
        mask = stat.UF_IMMUTABLE | stat.UF_APPEND
        paths = [folder] + [os.path.join(base, name) for base, dirs, files in os.walk(folder) for name in dirs + files]
        for path in paths:
            try:
                flags = os.lstat(path).st_flags
                if flags & mask:
                    os.chflags(path, flags & ~mask, follow_symlinks=False)
            except OSError as error:
                left.append("%s: %s" % (path, error))
    elif sys.platform.startswith("linux") and shutil.which("chattr"):
        done = subprocess.run(["chattr", "-R", "-f", "-i", "-a", folder], capture_output=True, text=True)
        if done.returncode and done.stderr.strip():
            left.append("%s: %s" % (folder, done.stderr.strip()))
    return left


def stop(root, message):
    """End a command for a run that cannot go on: lift what still protects its project, and say so."""
    left = release(root)
    sys.exit(message + ("" if not left else " A protection could not be lifted: %s." % "; ".join(left)))


def report(args):
    for name in args.runs:
        root = existing_run(name)
        state = read_state(root)
        log = {t["turn"]: t for t in state.get("turn_log", [])}
        for out in sorted(glob.glob(os.path.join(root, "out*.jsonl")), key=lambda p: int(os.path.basename(p)[3:-6])):
            number = int(os.path.basename(out)[3:-6])
            t = evidence.Turn(out)
            result = t.result or {}
            access = evidence.hive_access(t, checks.hive_of(root), checks.project_of(root))
            read = sorted(set(rel for _, rel, s in access if s == "read"))
            size = sum(os.path.getsize(os.path.join(checks.hive_of(root), p)) for p in read
                       if os.path.exists(os.path.join(checks.hive_of(root), p)))
            entry = log.get(number, {})
            status = "valid" if entry.get("valid") else "INVALID" if entry else "unrecorded"
            print("%s out%d %s key=%s overage=%s first_request=%s context_end=%s output=%s tool_calls=%d "
                  "hive_files_read=%d (%d bytes) unclear_hive_access=%d seconds=%s" % (
                      name, number, status, t.key, sorted(map(str, t.overage)),
                      t.context[0] if t.context else None, t.context[-1] if t.context else None,
                      (result.get("usage") or {}).get("output_tokens"), len(t.calls()), len(read), size,
                      sum(1 for _, _, s in access if s == "unclear"), round(sum(r.get("duration_ms", 0) for r in t.results) / 1000)))
            for problem in entry.get("problems", []):
                print("    invalid: " + problem)
            if args.messages:
                print("    read: " + ", ".join(read))
                others = ["%s (%s)" % (rel or "shell", s) for _, rel, s in access if s != "read"]
                if others:
                    print("    not confirmed: " + ", ".join(others))
                print(t.message() or "NO RESULT", "\n")
            if args.events:
                print_events(t, root)


def print_events(t, root):
    """The order of what the agent wrote and did, for grading what final files cannot show."""
    project = checks.project_of(root)
    for event in t.events:
        who = "  sub" if event.agent else "    "
        if event.kind == "text":
            print("%s %4d text  %s" % (who, event.index, " ".join(event.text.split())[:160]))
            continue
        target = event.path() or event.command() or json.dumps(event.input)
        target = evidence.within(target, project) or evidence.within(target, checks.hive_of(root)) or target
        tests = evidence.test_run(event)
        extra = ""
        if tests:
            extra = " -> %s%s" % (tests.reason, "" if tests.whole else " (part of the tests)")
        print("%s %4d %-5s %-6s %s%s" % (who, event.index, event.tool[:5], event.outcome,
                                       " ".join(str(target).split())[:140], extra))


def kept_case(root):
    path = os.path.join(root, "case.json")
    if not os.path.isfile(path):
        return None
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def outside_lines(outside):
    """What `check` prints of the violations the grader recorded outside the assertions, before the verdict."""
    def flat(text):
        return text.replace("\n", " ")
    if not outside["entries"]:
        return []           # the verdict line says why
    lines = ["violations the grader reported outside the assertions:"]
    if outside["reported"]:
        lines.append("  as the grader reported them, not verified, and not counted for the verdict; a reference that was "
                     "found shows that the passage is there, and whether the judgment is right is for a reviewer")
    for number, entry in enumerate(outside["entries"], 1):
        given = entry["given"]
        if not entry["report"]:
            shown = json.dumps(given, ensure_ascii=False)
            lines.append("  %d. problem of the record: this entry conveys no report, because it neither says what was "
                         "violated nor names a requirement: %s" % (number, shown if len(shown) <= 70 else shown[:67] + "..."))
            continue
        shown = ["%s: %s" % (label, flat(given[field])) for label, field in (
            ("requirement", "requirement"), ("violation", "violation"), ("explanation", "evidence"))
            if isinstance(given.get(field), str) and given[field].strip()]
        lines += ["  %d. %s" % (number, shown[0])] + ["     " + line for line in shown[1:]]
        lines += ["     - %s%s" % ("INVALID: " if ref["status"] == "invalid" else "", ref["detail"])
                  for ref in entry["refs"]]
        if entry["missing"]:
            lines.append("     missing or not established: " + ", ".join(entry["missing"]))
    return lines


def check(args):
    root = existing_run(args.run)
    state = read_state(root)
    settle(root, state)
    kept = kept_case(root)
    if args.kept and kept is None:
        sys.exit("The run kept no case: it can only be checked against the present one.")
    if args.kept:
        present = None
    elif not any(c.skill == state["skill"] and c.entry["id"] == state["case"] for c in cases()):
        sys.exit("The present catalogs no longer have the case %s/%s: check the run against the case as it was "
                 "kept at setup, with `check --kept`." % (state["skill"], state["case"]))
    else:
        present = case_of(state["skill"], state["case"])
    entry = kept["entry"] if args.kept else present.entry
    altered = state.get("kept_problem")
    if altered:
        release(root)                             # a run whose kept case is unusable cannot go on
    if altered and "case_fingerprint" in state:
        invalid, uncertain = [altered], []        # the run's own record was altered
    elif altered and kept is not None:
        invalid, uncertain = [], [altered]        # a run from before setup recorded the fingerprint
    else:
        invalid, uncertain = ([], []) if args.kept else compatibility(state, kept, present)
    earlier = [] if args.kept or kept is None else [a.text for a in checks.assertions_of(kept["entry"])]
    raw = None
    try:
        if args.grades:
            with open(args.grades, encoding="utf-8") as f:
                raw = json.load(f)
        grades = checks.read_grades(args.grades, root, state, entry, earlier) if args.grades else {}
    except (checks.GradesRefused, OSError, ValueError) as refused:
        beside = checks.violations_beside(args.grades)
        sys.exit("The grades are refused as a whole, and no verdict is given: %s%s" % (refused, (
            "\nA record of violations came with these grades and was neither assessed nor reported with a result: %s"
            % beside) if beside else ""))
    result = checks.assess(root, entry, grades, invalid, uncertain)
    outside = checks.outside_assertions(root, state, args.grades)       # after the verdict, which it never changes
    lines = ["%s: %s/%s (%s), %d turn(s)" % (args.run, state["skill"], state["case"], state["layer"], state["turns"])]
    lines.append("checked against the case as it was kept at setup" if args.kept else
                 "checked against the present case")
    if state.get("comparison"):
        lines.append("comparison without the skill hive:%s, declared at setup" % state["skill"])
    lines += context(root, state)
    lines.append("validity: " + ("invalid" if result.problems else "not established, so no violation is charged as a failure"
                                 if result.unsettled else "valid"))
    lines += ["  - " + problem for problem in result.problems]
    if invalid:
        lines.append("  The case changed since setup: `check --kept` grades the run against the case as it was.")

    lines.append("automatic memory:")
    lines += ["  turn %d: %s: %s" % (m.turn, m.state, m.evidence) for m in result.memory]
    if any(m.state == checks.OFF for m in result.memory):
        lines.append("  " + checks.SUBAGENTS)
    lines.append("access to Claude Code's folder:")
    lines += ["  turn %d: %s: %s" % (a.turn, a.kind, a.evidence) for a in result.access]
    none = sorted(set(m.turn for m in result.memory) - set(a.turn for a in result.access))
    if none:
        lines.append("  none observed in turn %s" % ", ".join(map(str, none)))
    lines.append("  " + checks.NOT_OBSERVED)

    def label(o):
        assertion, status = result.links.get(o.assertion, (None, "none")) if o.assertion else (None, "case")
        if status == "case":
            return 0, "case", ""
        if status == "none":
            return 10 ** 6, "--", " (diagnosis: no assertion %r in the case)" % o.assertion
        note = "" if status == "fits" else " (diagnosis: the check was written for earlier criteria)"
        return assertion.position, "A%d" % assertion.position, note
    lines.append("observations:")
    for (_, tag, note), o in sorted(((label(o), o) for o in result.observations), key=lambda x: (x[0][0], x[1].name)):
        lines.append("  %-4s %-11s %s: %s%s" % (tag, o.outcome, o.name, o.evidence, note))
    lines.append("assertions:")
    for number, outcome in result.per.items():
        grade, source, reason = grades.get(number), result.sources.get(number, ""), result.reasons.get(number)
        lines.append("  A%-3d %-11s %s%s" % (number, outcome, source, (": " if source else "") + reason if reason else ""))
        if grade is not None and grade.outcome is not None:
            lines.append("       graded %s; whether the evidence supports it is for a reviewer" % grade.outcome)
            if grade.evidence:
                lines.append("       explanation: " + grade.evidence.replace("\n", " "))
            lines += ["       - %s%s" % ("INVALID: " if ref.status == "invalid" else "", ref.detail) for ref in grade.refs]
    outdated = [g for g in (raw or {}).get("assertion_results", []) if g.get("text") not in
                {a.text for a in checks.assertions_of(entry)}]
    if outdated:
        lines.append("%d grade(s) for a wording the case no longer has; they count for no assertion" % len(outdated))
    lines += outside_lines(outside)
    lines.append("verdict: %s (outside the assertions: %s)" % (result.verdict, outside["statement"]))
    record = {"run": state.get("run_id"), "against": "kept" if args.kept else "present", "case": entry,
              "grades": raw, "checks": checks_fingerprint(), "problems": result.problems,
              "observations": [o._asdict() for o in result.observations],
              "memory": [m._asdict() for m in result.memory], "access": [a._asdict() for a in result.access],
              "assertions": {str(n): {"outcome": o, "source": result.sources.get(n), "reason": result.reasons.get(n)}
                             for n, o in result.per.items()},
              "verdict": result.verdict, "outside_assertions": outside, "errors": result.errors, "report": lines}
    number, written = keep_result(root, record)
    lines.insert(len(lines) - 1, ("result %d written" if written else "the same as result %d; nothing written")
                 % number)
    print("\n".join(lines))


def last_grades(root):
    """The grades of the last result of the run that had any, or None."""
    folder = os.path.join(root, "results")
    numbers = sorted(int(n[:-5]) for n in os.listdir(folder) if re.match(r"^\d+\.json$", n)) \
        if os.path.isdir(folder) else []
    for number in reversed(numbers):
        with open(os.path.join(folder, "%d.json" % number), encoding="utf-8") as f:
            grades = json.load(f).get("grades")
        if grades:
            return grades
    return None


def grades(args):
    """Write the file of grades and the grader's record for the grader to fill in, beside the run's records: for the
    present case, or with `--kept` for the case as it was kept at setup. The grades of the last result that still count
    are taken over, and nothing of its record. The two are only ever written together, so that new grades never come to
    lie beside an earlier record."""
    root = existing_run(args.run)
    state = read_state(root)
    if args.kept:
        kept = kept_case(root)
        problem = "the run kept no case" if kept is None else state.get("kept_problem")
        if problem:
            sys.exit("No grades were prepared: %s." % problem)
        entry = kept["entry"]
    elif not any(c.skill == state["skill"] and c.entry["id"] == state["case"] for c in cases()):
        sys.exit("The present catalogs no longer have the case %s/%s: prepare the grades for the case as it was "
                 "kept at setup, with `grades --kept`." % (state["skill"], state["case"]))
    else:
        entry = case_of(state["skill"], state["case"]).entry
    path, record = os.path.join(root, "grades.json"), os.path.join(root, checks.VIOLATIONS_FILE)
    there = [p for p in (record, path) if os.path.lexists(p)]
    if there:
        sys.exit("Nothing was prepared: " + "; ".join("%s exists already and is not overwritten" % p for p in there))
    prepared = ((record, {"run": state["run_id"], "observations": None}),
                (path, checks.prepared_grades(state, entry, last_grades(root))))
    written = []
    try:
        for target, data in prepared:
            with open(target, "x", encoding="utf-8") as f:
                written.append(target)
                json.dump(data, f, indent=2, ensure_ascii=False)
                f.write("\n")
    except BaseException:
        for target in written:                  # only what this call created
            os.remove(target)
        raise
    print(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("list")
    p.add_argument("skill", nargs="?")
    p.add_argument("--layer", choices=CATALOGS)
    p.set_defaults(call=list_cases)
    p = sub.add_parser("setup")
    p.add_argument("run"), p.add_argument("skill"), p.add_argument("case"), p.add_argument("--plugin")
    p.add_argument("--without-skill", action="store_true",
                   help="A comparison without the case's skill: it is taken out of the plugin copy")
    p.set_defaults(call=setup)
    p = sub.add_parser("turn")
    p.add_argument("run")
    message = p.add_mutually_exclusive_group()
    message.add_argument("message", nargs="?")
    message.add_argument("--fresh", metavar="MESSAGE", help="Start a new session on the same project")
    user = p.add_mutually_exclusive_group()
    user.add_argument("--absent", action="store_true"), user.add_argument("--present", action="store_true")
    p.add_argument("--confirm", metavar="NAME", help="confirm the declared manual step that preceded this turn")
    p.add_argument("--expect-stop", action="store_true",
                   help="The evaluator stops this turn from outside; a missing result is then expected")
    p.add_argument("--without-control", action="store_true",
                   help="Start the turn although nothing shows that automatic memory is off for this version of Claude Code")
    p.add_argument("--model", default=MODEL), p.add_argument("--effort", default=EFFORT)
    p.set_defaults(call=turn)
    p = sub.add_parser("control", help="show with a planted note that automatic memory is off for the installed version")
    p.add_argument("--model", default=MODEL), p.add_argument("--effort", default=EFFORT)
    p.set_defaults(call=control)
    p = sub.add_parser("report")
    p.add_argument("runs", nargs="+"), p.add_argument("--messages", action="store_true")
    p.add_argument("--events", action="store_true", help="Print the order of texts and tool calls of each turn")
    p.set_defaults(call=report)
    p = sub.add_parser("check")
    p.add_argument("run"), p.add_argument("--grades", help="the file of grades, prepared by `run.py grades`")
    p.add_argument("--kept", action="store_true", help="check against the case as it was kept at setup")
    p.set_defaults(call=check)
    p = sub.add_parser("grades", help="prepare the file of grades for a run")
    p.add_argument("run")
    p.add_argument("--kept", action="store_true", help="prepare them for the case as it was kept at setup")
    p.set_defaults(call=grades)
    args = parser.parse_args()
    args.call(args)


if __name__ == "__main__":
    main()
