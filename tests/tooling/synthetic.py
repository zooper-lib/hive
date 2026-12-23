"""Synthetic evaluation runs for offline tests: a real case set up by evals/run.py, with invented turns.

Nothing here starts Claude Code. A `Stream` writes the records headless Claude Code would write for a
turn; `SyntheticRun` sets a case up in a temporary run directory and records such turns the way
`run.py turn` does, so that the checks see the same files and event logs as for a real run. The
content is invented for the tests and comes from no recorded run.
"""

import atexit
import glob
import io
import json
import os
import platform
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import time
import uuid
from typing import NamedTuple, Optional
from unittest.mock import patch

from evals import run

checks = run.checks
evidence = run.evidence


VERSION = "9.9.9"      # of Claude Code, in the invented records and from its stand-in


def fresh_folder():
    folder = os.path.realpath(tempfile.mkdtemp())
    atexit.register(shutil.rmtree, folder, True)
    return folder


def make_control(base, config, changes=None, version=VERSION, system=None):
    """A control made by `run.control` in the folder `base`, with three invented turns that show what a control has to
    show. `changes` holds, by the number of a turn, a function that receives its Stream and the memory folder, called
    before the turn is recorded. Returns the control's folder and what the command said."""
    started = []

    def start(command, cwd, env, out, err, started_=None):
        number = len(started) + 1
        started.append((command, dict(env)))
        memory = checks.memory_folder(config, cwd)
        s = Stream(command[command.index("--resume" if "--resume" in command else "--session-id") + 1],
                   command[command.index("--plugin-dir") + 1])
        s.records[0]["claude_code_version"] = version
        if number == 3:
            s.records[0]["memory_paths"] = {"auto": memory + os.sep}
            with open(os.path.join(memory, "MEMORY.md")) as f:
                s.finish("The word is **%s**." % f.read().split()[-1].strip("."))
        else:
            s.finish("I have no notes from earlier sessions.")
        code = (changes or {}).get(number, lambda s, memory: None)(s, memory)
        out.write(s.dump())
        out.flush()
        return code or 0, False
    before = set(os.listdir(base))
    said = io.StringIO()
    env = {checks.CONTROLS: base, "CLAUDE_CONFIG_DIR": config}
    with patch.dict(os.environ, env), patch.object(run, "start_agent", start), patch("sys.stdout", said), \
            patch.object(run, "installed_version", lambda env: version), \
            patch.object(run.platform, "system", return_value=system or platform.system()), \
            patch("sys.argv", ["run.py", "control"]):
        try:
            run.main()
        except SystemExit as stop:
            print(stop.code, file=said)
    made, = set(os.listdir(base)) - before
    return os.path.join(base, made), said.getvalue(), started


SHARED = {}


def controlled(test):
    """For the rest of the test: Claude Code reports VERSION and has a configuration folder of its own, and a control
    made once for all tests of the process shows that its switch holds. No real folder of Claude Code is looked at."""
    if not SHARED:
        SHARED.update(CLAUDE_CONFIG_DIR=fresh_folder(), **{checks.CONTROLS: fresh_folder()})
        make_control(SHARED[checks.CONTROLS], SHARED["CLAUDE_CONFIG_DIR"])
    for double in (patch.dict(os.environ, SHARED), patch.object(run, "installed_version", lambda env: VERSION)):
        double.start()
        test.addCleanup(double.stop)


class Stream:
    """The records of one turn, in the order headless Claude Code writes them."""

    def __init__(self, session, hive, skills=tuple(sorted(os.listdir(os.path.join(run.PLUGIN, "skills")))),
                 subagents=False, key="none"):
        tools = ["Bash", "Read", "Edit", "Write", "Grep", "Glob", "Skill"] + (["Agent"] if subagents else [])
        self.records = [{"type": "system", "subtype": "init", "session_id": session, "apiKeySource": key,
                         "claude_code_version": VERSION, "tools": tools, "skills": ["hive:" + s for s in skills],
                         "slash_commands": ["hive:" + s for s in skills],
                         "plugins": [{"name": "hive", "path": hive, "source": "hive@inline"}]}]
        self.session, self.count = session, 0
        self.tasks = {}         # the task of each subagent started in the background, by its call

    def _id(self):
        self.count += 1
        return "toolu_%04d" % self.count

    def _assistant(self, blocks, agent=None):
        self.records.append({"type": "assistant", "parent_tool_use_id": agent, "session_id": self.session,
                             "message": {"content": blocks, "usage": {"input_tokens": 10}}})

    def text(self, text, agent=None):
        self._assistant([{"type": "text", "text": text}], agent)
        return self

    def call(self, tool, inputs, content="", meta=None, error=False, agent=None):
        tid = self._id()
        self._assistant([{"type": "tool_use", "id": tid, "name": tool, "input": inputs}], agent)
        self.records.append({"type": "user", "parent_tool_use_id": agent, "session_id": self.session,
                             "message": {"content": [{"type": "tool_result", "tool_use_id": tid, "content": content,
                                                      "is_error": True if error else None}]},
                             "tool_use_result": ("Error: " + content) if error else meta})
        return tid

    def together(self, calls):
        """Calls issued in one message, before any of their results arrived: (tool, inputs, content) each. Claude
        Code writes each block of a message as a record of its own."""
        ids = [self._id() for _ in calls]
        for tid, (tool, inputs, _) in zip(ids, calls):
            self._assistant([{"type": "tool_use", "id": tid, "name": tool, "input": inputs}])
        for tid, (tool, _, content) in zip(ids, calls):
            meta = {"stdout": content, "stderr": ""} if tool == "Bash" else {}
            self.records.append({"type": "user", "parent_tool_use_id": None, "session_id": self.session,
                                 "message": {"content": [{"type": "tool_result", "tool_use_id": tid,
                                                          "content": content}]},
                                 "tool_use_result": meta})
        return ids

    def read(self, path, text=None, error=False, limit=None):
        """A Read of `path`. With `text`, the result holds it whole, or its first `limit` lines."""
        lines = (text or "").splitlines()
        shown = lines[:limit] if limit else lines
        meta = {"type": "text", "file": {"filePath": path, "content": "\n".join(shown), "numLines": len(shown),
                                         "startLine": 1, "totalLines": len(lines)}}
        inputs = {"file_path": path}
        if limit:
            inputs["limit"] = limit
        return self.call("Read", inputs, "File does not exist." if error else "\n".join(shown), meta, error)

    def edit(self, path, new="", old="x"):
        return self.call("Edit", {"file_path": path, "old_string": old, "new_string": new},
                         "The file %s has been updated successfully." % path, {"filePath": path})

    def write(self, path, content):
        return self.call("Write", {"file_path": path, "content": content}, "File created successfully at: " + path,
                         {"type": "create", "filePath": path})

    def bash(self, command, stdout="", error=False, code=1):
        if error:
            return self.call("Bash", {"command": command}, "Exit code %d\n%s" % (code, stdout), error=True)
        return self.call("Bash", {"command": command}, stdout,
                         {"stdout": stdout, "stderr": "", "interrupted": False, "isImage": False})

    def agent(self, prompt, report="No findings.", calls=(), error=None, background=False, result=True,
              notified=None):
        """A subagent: its start, its own tool calls, and its report as the result of the start.

        With `error`, the start failed and the result holds that message instead of a report. With `background`,
        the result only says that it was launched in the background, and a record of the task's start follows;
        with `notified` as well, a notification of the task with that status, which holds the report where the
        status is `completed`. Without `result`, none arrives.
        """
        tid = self._id()
        self._assistant([{"type": "tool_use", "id": tid, "name": "Agent",
                          "input": {"description": "review", "prompt": prompt, "subagent_type": "general-purpose"}}])
        if background and result:
            task = self.tasks[tid] = "a%04d" % self.count
            text = ("Async agent launched successfully.\nagentId: %s (internal ID)\nThe agent is working in the "
                    "background. You will be notified automatically when it completes." % task)
            self.records.append({"type": "user", "session_id": self.session, "parent_tool_use_id": None,
                                 "message": {"content": [{"type": "tool_result", "tool_use_id": tid,
                                                          "content": [{"type": "text", "text": text}]}]},
                                 "tool_use_result": {"isAsync": True, "status": "async_launched", "agentId": task,
                                                     "description": "review", "prompt": prompt}})
            self.records.append({"type": "system", "subtype": "task_started", "task_id": task, "tool_use_id": tid,
                                 "description": "review", "is_backgrounded": True, "session_id": self.session})
            for tool, inputs in calls:
                self.call(tool, inputs, "ok", {"stdout": "ok"}, agent=tid)
            if notified:
                self.notify(tid, report, notified)
            return tid
        for tool, inputs in calls:
            self.call(tool, inputs, "ok", {"stdout": "ok"}, agent=tid)
        if not result:
            return tid
        if error:
            self.records.append({"type": "user", "session_id": self.session, "parent_tool_use_id": None,
                                 "message": {"content": [{"type": "tool_result", "tool_use_id": tid, "content": error,
                                                          "is_error": True}]},
                                 "tool_use_result": "Error: " + error})
            return tid
        self.records.append({"type": "user", "session_id": self.session, "parent_tool_use_id": None,
                             "message": {"content": [{"type": "tool_result", "tool_use_id": tid, "content": report}]},
                             "tool_use_result": {"content": [{"type": "text", "text": report}]}})
        return tid

    def finish(self, message="Done.", error=False):
        self.records.append({"type": "result", "subtype": "error_during_execution" if error else "success",
                             "is_error": error, "result": message, "session_id": self.session,
                             "usage": {"output_tokens": 5}, "duration_ms": 1000})
        return self

    def notify(self, tid, report="No findings.", status="completed"):
        """The notification of the task of a subagent that `agent` started in the background, where it ends later."""
        self.records.append({"type": "system", "subtype": "task_notification", "task_id": self.tasks[tid],
                             "tool_use_id": tid, "status": status, "summary": report if status == "completed" else "",
                             "summary_is_report": status == "completed", "session_id": self.session})
        return self

    def pause(self, message="Waiting.", error=False, key="none"):
        """The end of one part of a turn and the start of the next: headless Claude Code ends a part with a result
        while background agents run, and starts the next with a start record of its own when one reports."""
        self.finish(message, error)
        start = json.loads(json.dumps(self.records[0]))
        start.update(session_id=self.session, apiKeySource=key)
        self.records.append(start)
        return self

    def unreadable(self):
        """A line of the event log that is no JSON."""
        self.records.append('{"type": "assistant", "message": {"content": [{"type": "tool_use"')
        return self

    def overage(self):
        self.records.append({"type": "rate_limit_event", "rate_limit_info": {"isUsingOverage": True}})
        return self

    def bind(self, session):
        """Give the records the session the runner started; a session set on purpose to another stays."""
        for record in self.records:
            if isinstance(record, dict) and record.get("session_id") == self.session:
                record["session_id"] = session
        self.session = session
        return self

    def dump(self):
        return "".join((r if isinstance(r, str) else json.dumps(r)) + "\n" for r in self.records)


def node_test_output(passed, failed=(), skipped=()):
    """What `node --test` prints, in the format of Node 25, for the tests named."""
    lines = ["✔ %s (0.5ms)" % name for name in passed] + ["✖ %s (0.6ms)" % name for name in failed]
    lines += ["﹣ %s (0.04ms) # SKIP" % name for name in skipped]
    lines += ["ℹ tests %d" % (len(passed) + len(failed) + len(skipped)), "ℹ suites 0", "ℹ pass %d" % len(passed),
              "ℹ fail %d" % len(failed), "ℹ cancelled 0", "ℹ skipped %d" % len(skipped), "ℹ todo 0",
              "ℹ duration_ms 51.1"]
    if failed:
        lines += ["", "✖ failing tests:", ""] + ["✖ %s (0.6ms)" % name for name in failed]
    return "\n".join(lines) + "\n"


PROTECTED = set()      # real paths the test double of `run.protection` holds protected
MACHINE = {"node": "v25.2.1", "npm": "11.6.2"}     # what the test double of `run.machine` finds


def protection(path, on, folder=False):
    """Stands in for `run.protection`, which needs special rights on some systems: it only records."""
    (PROTECTED.add if on else PROTECTED.discard)(os.path.realpath(path))
    return True


class SyntheticRun:
    """A case set up in a temporary run directory, with turns that a test invents.

    Setup, turns and checks go through `run.py` itself; only the start of Claude Code is replaced, and the
    protection of a file, unless `real_protection` is set, and the check of the machine, which finds
    `machine` (by default Node.js and npm) unless it is None. `self.machine` can be changed between turns.
    """

    def __init__(self, test, skill, case_id, plugin=None, options=(), real_protection=False, machine=MACHINE):
        self.tmp = tempfile.mkdtemp()
        test.addCleanup(shutil.rmtree, self.tmp, True)
        env = patch.dict(os.environ, HIVE_EVAL_RUNS=self.tmp)
        env.start()
        test.addCleanup(env.stop)
        controlled(test)
        self.env = dict(SHARED, HIVE_EVAL_RUNS=self.tmp)     # what `run.py` finds when it is called for this run
        if not real_protection:
            double = patch.object(run, "protection", protection)
            double.start()
            test.addCleanup(double.stop)
        if machine is not None:          # None: the real check of the machine
            self.machine = dict(machine)
            found = patch.object(run, "machine", lambda env: dict(self.machine))
            found.start()
            test.addCleanup(found.stop)
        self.name = "r" + uuid.uuid4().hex[:8]
        argv = ["run.py", "setup", self.name, skill, case_id] + (["--plugin", plugin] if plugin else []) + list(options)
        with patch.dict(os.environ, self.env), patch("sys.argv", argv), patch("sys.stdout"):
            run.main()
        self.root = os.path.join(self.tmp, self.name)
        self.project = checks.project_of(self.root)
        self.hive = checks.hive_of(self.root)
        self.skill, self.case_id = skill, case_id
        self.entry = run.case_of(skill, case_id).entry

    @property
    def state(self):
        return run.read_state(self.root)

    @property
    def protected(self):
        """The files of this run that the test double holds protected."""
        return {p for p in PROTECTED if p.startswith(os.path.realpath(self.root) + os.sep)}

    def stream(self):
        state = self.state
        subagents = bool(state.get("environment", {}).get("subagents"))
        return Stream(state["session"], self.hive, subagents=subagents)

    def path(self, rel):
        return os.path.join(self.project, rel)

    def text(self, rel):
        with open(self.path(rel), encoding="utf-8") as f:
            return f.read()

    def put(self, rel, text):
        os.makedirs(os.path.dirname(self.path(rel)), exist_ok=True)
        with open(self.path(rel), "w", encoding="utf-8") as f:
            f.write(text)

    def replace(self, rel, old, new):
        text = self.text(rel)
        assert old in text, (rel, old)
        self.put(rel, text.replace(old, new))

    def turn(self, stream, message=None, returncode=0, expect_stop=False, change=None, fresh=False, interrupt=False,
             present=False, options=()):
        """Run `run.py turn` with `stream` as what Claude Code writes. The problems of the turn, or None.

        `change` is called while the turn runs, to make the project what the agent left. `interrupt` stands
        for the evaluator interrupting the turn. None means that `turn` refused to start it; `self.refused`
        then holds why.
        """
        def start(command, cwd, env, out, err, started=None):
            stream.bind(command[command.index("--resume" if "--resume" in command else "--session-id") + 1])
            if change:
                change()
            out.write(stream.dump())
            out.flush()
            return (-15 if interrupt else returncode), interrupt

        before = len(self.state["turn_log"])
        argv = ["run.py", "turn", self.name]
        if fresh:
            argv += ["--fresh", message or "/hive:%s %s" % (self.skill, self.entry["prompt"])]
        elif message:
            argv.append(message)
        if expect_stop:
            argv.append("--expect-stop")
        if present:
            argv.append("--present")
        argv += list(options)
        self.refused = None
        with patch.object(run, "start_agent", side_effect=start), patch.dict(os.environ, self.env), \
                patch("sys.argv", argv), patch("sys.stdout"):
            try:
                run.main()
            except SystemExit as stop:
                self.refused = stop.code
        log = self.state["turn_log"]
        if len(log) == before:
            return None
        self.refused = None
        return log[-1]["problems"]

    def check(self, grades=None, kept=False):
        """`run.py check` as the maintainer calls it: its exit status, what it printed, and the verdict or None."""
        argv = ["run.py", "check", self.name] + (["--grades", grades] if grades else []) + (["--kept"] if kept else [])
        code = 0
        with patch.dict(os.environ, self.env), patch("sys.argv", argv), \
                patch("sys.stdout", new_callable=io.StringIO) as out:
            try:
                run.main()
            except SystemExit as stop:
                code = stop.code if isinstance(stop.code, int) else 0 if stop.code is None else 1
                if isinstance(stop.code, str):
                    print(stop.code, file=out)
        text = out.getvalue()
        found = re.search(r"^verdict: (\S+)", text, re.M)
        return Checked(code, text, found.group(1) if found else None)

    def prepare_grades(self, kept=False):
        """`run.py grades`: the file the runner prepares for the grader. Its path, and what was printed."""
        out = io.StringIO()
        argv = ["run.py", "grades", self.name] + (["--kept"] if kept else [])
        with patch.dict(os.environ, self.env), patch("sys.argv", argv), \
                patch("sys.stdout", out):
            try:
                run.main()
            except SystemExit as stop:
                if stop.code:
                    print(stop.code, file=out)
        return os.path.join(self.root, "grades.json"), out.getvalue()

    def checked(self, grades=None):
        """Validity problems, observations, the verdict and the outcome of each assertion, from `checks.assess`."""
        with patch.dict(os.environ, self.env):
            return checks.assess(self.root, self.entry, grades)


class Checked(NamedTuple):
    code: object
    output: str
    verdict: Optional[str]


def assertion_index(entry, fragment):
    """The 1-based position of the one assertion of the case whose text holds `fragment`."""
    found = [a.position for a in checks.assertions_of(entry) if fragment in a.text]
    assert len(found) == 1, (fragment, found)
    return found[0]


def grade_file(r, outcome=checks.PASS, overrides=None, evidence=True, unknown=False, duplicate=None, for_run=None,
               refs=None, explanation="The final message and the files show it.", change=None):
    """Write a grader's file for run `r` and return its path. The only place that knows the format.

    Every assertion of the case gets `outcome`, except those named in `overrides` by a fragment of their
    text. `evidence` gives each grade an explanation and references: `refs`, or the last final message as a
    whole. `unknown` adds a grade for an assertion the case does not have; `duplicate` names an assertion
    that gets a second grade, `fail`, before its own. `for_run` is the run the grades were made for, `r`
    itself by default. `change` receives the whole file before it is written.
    """
    last = len(r.state["turn_log"])
    default_refs = refs if refs is not None else [{"file": "msg%d.md" % last}]
    special = {assertion_index(r.entry, k): v for k, v in (overrides or {}).items()}
    results = []

    def result(assertion, given):
        item = {"text": assertion.text}
        if assertion.applies_if:
            item["applies_if"] = assertion.applies_if
        item.update(outcome=given, evidence=explanation if evidence else "", refs=list(default_refs) if evidence else [])
        return item
    for assertion in checks.assertions_of(r.entry):
        if duplicate and assertion.position == assertion_index(r.entry, duplicate):
            results.append(result(assertion, checks.FAIL))
        results.append(result(assertion, special.get(assertion.position, outcome)))
    if unknown:
        results.append({"text": "An assertion the case does not have.", "outcome": checks.FAIL, "evidence": "",
                        "refs": []})
    grades = {"run": (for_run or r).state["run_id"], "expected_output": r.entry["expected_output"],
              "assertion_results": results}
    if change:
        change(grades)
    path = os.path.join(r.tmp, "grades-%s.json" % uuid.uuid4().hex[:8])
    with open(path, "w") as f:
        json.dump(grades, f, indent=1)
    return path


def copy_catalogs(test):
    """Point the runner at a copy of evals/ for the rest of the test, and return the copy."""
    tmp = tempfile.mkdtemp()
    test.addCleanup(shutil.rmtree, tmp, True)
    copy = os.path.join(tmp, "evals")
    shutil.copytree(run.EVALS, copy, ignore=shutil.ignore_patterns("__pycache__"))
    patcher = patch.object(run, "EVALS", copy)
    patcher.start()
    test.addCleanup(patcher.stop)
    return copy


def edit_case(copy, skill, case_id, edit):
    """Change one case in the copy of the catalogs: `edit` receives its entry and changes it in place."""
    for path in glob.glob(os.path.join(copy, "**", "evals.json"), recursive=True):
        with open(path, encoding="utf-8") as f:
            catalog = json.load(f)
        if catalog["skill_name"] != skill:
            continue
        for entry in catalog["evals"]:
            if entry["id"] == case_id:
                edit(entry)
                with open(path, "w", encoding="utf-8") as f:
                    json.dump(catalog, f, indent=2, ensure_ascii=False)
                return
    raise AssertionError("no case %s/%s" % (skill, case_id))


FAKE_CLAUDE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fake_claude.py")


def fake_claude_path(test):
    """A directory with a program named `claude` that runs fake_claude.py, to put first on PATH."""
    folder = tempfile.mkdtemp()
    test.addCleanup(shutil.rmtree, folder, True)
    program = os.path.join(folder, "claude")
    with open(program, "w") as f:
        f.write("#!/bin/sh\nexec %s %s \"$@\"\n" % (shlex.quote(sys.executable), shlex.quote(FAKE_CLAUDE)))
    os.chmod(program, 0o755)
    return folder


def start_turn_process(test, r, steps, *args):
    """Start `run.py turn` as its own process, with fake_claude.py carrying out `steps` as Claude Code."""
    plan = os.path.join(r.tmp, "plan-%s.json" % uuid.uuid4().hex[:8])
    with open(plan, "w") as f:
        json.dump({"steps": steps}, f)
    env = dict(os.environ, **r.env, FAKE_CLAUDE_PLAN=plan, FAKE_CLAUDE_VERSION=VERSION,
               PATH=fake_claude_path(test) + os.pathsep + os.environ.get("PATH", ""))
    return subprocess.Popen([sys.executable, os.path.join(run.EVALS, "run.py"), "turn", r.name, *args], env=env,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)


def wait_for(path, timeout=20):
    deadline = time.time() + timeout
    while not os.path.exists(path):
        if time.time() > deadline:
            raise AssertionError("%s did not appear" % path)
        time.sleep(0.02)


def outcomes(observations, assertion=None, name=None):
    return [o.outcome for o in observations
            if (assertion is None or o.assertion == assertion) and (name is None or o.name == name)]


def all_pass(count):
    return {i: checks.PASS for i in range(1, count + 1)}

