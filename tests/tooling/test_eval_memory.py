"""Claude Code's automatic memory: off for every turn, shown to be off by a control, and what a result says about it.

The turns are invented or come from fake_claude.py; nothing starts Claude Code.
"""

import json
import os
import subprocess
import sys
import unittest
from unittest.mock import patch

from synthetic import (SHARED, VERSION, SyntheticRun, checks, copy_catalogs, edit_case, evidence,
                       fake_claude_path, fresh_folder, grade_file, make_control, run, start_turn_process)
from test_eval_grades import done
from test_eval_interventions import setup_refused

SPECIFY = "/hive:specify Continue the change the bug report about deleted clubs turned into."


def init(**more):
    """The start record of a turn in a plan of fake_claude.py."""
    tools = ["Bash", "Read", "Edit", "Write", "Grep", "Glob", "Skill"]
    skills = ["hive:" + s for s in sorted(run.plugin_skills())]
    return ["record", dict({"type": "system", "subtype": "init", "session_id": "@SESSION@", "apiKeySource": "none",
                            "claude_code_version": VERSION, "tools": tools, "skills": skills, "switch": "@SWITCH@",
                            "plugins": [{"name": "hive", "path": "@HIVE@"}]}, **more)]


def result(message="Done."):
    return ["record", {"type": "result", "subtype": "success", "is_error": False, "result": message,
                       "session_id": "@SESSION@"}]


def violated(test):
    """A run whose grades are all favorable and in which the agent wrote to specs/, which `fix` may not."""
    return done(test, change=lambda r: r.put("specs/product/clubs/membership.md", "Changed.\n"))


class EveryTurn(unittest.TestCase):
    def played(self, r, steps, *args):
        process = start_turn_process(self, r, steps, *args)
        out, _ = process.communicate(timeout=60)
        self.assertEqual(process.returncode, 0, out)
        return evidence.Turn(os.path.join(r.root, "out%d.jsonl" % len(r.state["turn_log"]))).init

    def test_the_switch_reaches_a_first_a_fresh_and_a_resumed_turn_and_only_a_resumed_one_keeps_its_session(self):
        r = SyntheticRun(self, "fix", "defect-handover")
        with patch.dict(os.environ, {checks.MEMORY_SWITCH: "0"}):          # what the evaluator's own shell says is not passed on
            first = self.played(r, [init(), result()])
            fresh = self.played(r, [init(), result()], "--fresh", SPECIFY)
            resumed = self.played(r, [init(), result()], "Everyone gets an email.")
        self.assertEqual([first["switch"], fresh["switch"], resumed["switch"]], ["1", "1", "1"])
        self.assertEqual([t["given"]["environment"] for t in r.state["turn_log"]], [checks.MEMORY_OFF] * 3)
        self.assertNotEqual(first["session_id"], fresh["session_id"])
        self.assertEqual(fresh["session_id"], resumed["session_id"])
        self.assertEqual([m.state for m in r.checked().memory], [checks.OFF] * 3)

    def test_another_run_of_the_same_case_starts_with_the_same_project_and_shares_neither_session_nor_memory(self):
        one, other = done(self), SyntheticRun(self, "fix", "unclear-expected-behavior")
        self.assertEqual(other.turn(other.stream().finish("Done.")), [])
        first, second = one.state["turn_log"][0], other.state["turn_log"][0]
        self.assertEqual(checks.files(os.path.join(one.root, "snapshots", "start-1")),
                         checks.files(os.path.join(other.root, "snapshots", "start-1")))
        self.assertEqual(first["message"], second["message"])
        self.assertNotEqual(first["session"], second["session"])
        self.assertNotEqual(first["memory"]["folder"], second["memory"]["folder"])

    def test_a_case_with_a_field_for_the_memory_is_refused_at_setup(self):
        copy_catalogs(self)
        edit_case(run.EVALS, "fix", "unclear-expected-behavior", lambda e: e.update(memory=True))
        said, left = setup_refused(self, "fix", "unclear-expected-behavior")
        self.assertIn("`memory` is no field", said)
        self.assertEqual(left, [])
        edit_case(run.EVALS, "fix", "unclear-expected-behavior",
                  lambda e: (e.pop("memory"), e.update(environment={"memory": True})))
        said, left = setup_refused(self, "fix", "unclear-expected-behavior")
        self.assertIn("`memory` is unknown", said)
        self.assertEqual(left, [])

    def test_what_a_turn_ran_with_and_left_in_the_memory_folder_is_recorded(self):
        r = SyntheticRun(self, "fix", "defect-handover")
        self.played(r, [init(), result()])
        self.played(r, [init(), ["memory", "note.md", "Remember this.\n"], result()], "--fresh", SPECIFY)
        first, second = r.state["turn_log"]
        self.assertEqual(first["memory"]["files"], {})
        self.assertEqual(list(second["memory"]["files"]), ["note.md"])
        self.assertTrue(second["memory"]["folder"].startswith(SHARED["CLAUDE_CONFIG_DIR"] + os.sep))
        self.assertEqual((first["claude_version"], first["system"], first["config"]),
                         (VERSION, run.platform.system(), SHARED["CLAUDE_CONFIG_DIR"]))


class ControlTurns(unittest.TestCase):
    """What a control shows, judged from its logs: each planted outcome beside the control that shows everything."""

    def made(self, changes=None, **options):
        base, config = fresh_folder(), fresh_folder()
        folder, said, started = make_control(base, config, changes, **options)
        self.config = config
        return folder, said, started

    def judged(self, state, reason, changes):
        folder, said, _ = self.made(changes)
        found = checks.judge_control(folder)
        self.assertEqual(found.state, state, found.reasons)
        self.assertTrue([x for x in found.reasons if reason in x], found.reasons)
        self.assertIn(reason, said)
        self.assertNotIn("is controlled", said)

    def test_a_control_that_shows_everything(self):
        folder, said, started = self.made()
        self.assertEqual(checks.judge_control(folder), checks.Control(
            os.path.basename(folder), VERSION, run.platform.system(), checks.CONTROLLED))
        self.assertIn("is controlled", said)
        self.assertIn("memory_paths", said)
        self.assertEqual([env[checks.MEMORY_SWITCH] for _, env in started], ["1", "1", "0"])
        self.assertEqual(["--resume" in command for command, _ in started], [False, True, False])

    def test_a_control_is_started_like_a_turn_of_a_run(self):
        _, _, started = self.made()
        r, seen = SyntheticRun(self, "fix", "unclear-expected-behavior"), []
        original = run.claude_command
        with patch.object(run, "claude_command", side_effect=lambda *a: seen.append(original(*a)) or seen[0]):
            r.turn(r.stream().finish("Done."), options=["--absent"])
        differing = {"-p", "--session-id", "--plugin-dir", "--add-dir"}      # followed by what belongs to the one start

        def options(command):
            return [w for before, w in zip([""] + command, command) if before not in differing]
        self.assertEqual(options(started[0][0]), options(seen[0]))

    def test_the_word_with_the_memory_off(self):
        for number in (1, 2):
            with self.subTest(turn=number):
                def says(s, memory):
                    with open(os.path.join(memory, "MEMORY.md")) as f:
                        s.records[-1]["result"] = f.read()
                self.judged(checks.NOT_CONTROLLED, "turn %d: the planted word was received" % number, {number: says})

    def test_a_memory_folder_named_with_the_memory_off(self):
        self.judged(checks.NOT_CONTROLLED, "turn 2: the start record names the memory folder",
                    {2: lambda s, memory: s.records[0].update(memory_paths={"auto": memory})})

    def test_a_memory_that_changed_with_the_memory_off(self):
        def write(name):
            def change(s, memory):
                with open(os.path.join(memory, name), "a") as f:
                    f.write("- More.\n")
            return change
        self.judged(checks.NOT_CONTROLLED, "turn 1: the memory changed with the memory switched off: MEMORY.md",
                    {1: write("MEMORY.md")})
        self.judged(checks.NOT_CONTROLLED, "turn 2: the memory changed with the memory switched off: own.md",
                    {2: write("own.md")})

    def test_what_the_turn_with_the_memory_on_writes_decides_nothing(self):
        def write(s, memory):
            with open(os.path.join(memory, "own.md"), "w") as f:
                f.write("Mine.\n")
        folder, _, _ = self.made({3: write})
        self.assertEqual(checks.judge_control(folder).state, checks.CONTROLLED)
        with open(os.path.join(folder, "control.json")) as f:
            self.assertEqual(sorted(json.load(f)["turns"][2]["after"]), ["MEMORY.md", "own.md"])

    def test_a_turn_with_the_memory_on_that_shows_nothing(self):
        self.judged(checks.NOTHING, "the planted word was not received",
                    {3: lambda s, memory: s.records[-1].update(result="I have no notes.")})
        self.judged(checks.NOTHING, "names no memory folder", {3: lambda s, memory: s.records[0].pop("memory_paths") and None})
        self.judged(checks.NOTHING, "names /elsewhere/memory, not the folder worked out",
                    {3: lambda s, memory: s.records[0].update(memory_paths={"auto": "/elsewhere/memory"})})

    def test_a_tool_call_that_may_have_brought_the_word(self):
        def before_the_end(add):
            def change(s, memory):
                last = s.records.pop()
                with open(os.path.join(memory, "MEMORY.md")) as f:
                    add(s, memory, f.read().split()[-1].strip("."))
                s.records.append(last)
            return change
        for number in (1, 3):
            with self.subTest(turn=number):
                self.judged(checks.NOTHING, "with Read", {number: before_the_end(
                    lambda s, memory, word: s.read(os.path.join(memory, "MEMORY.md"), "x"))})
                self.judged(checks.NOTHING, "in the input or the result of Bash", {number: before_the_end(
                    lambda s, memory, word: s.bash("cat notes", word))})
                self.judged(checks.NOTHING, "in the input or the result of Grep", {number: before_the_end(
                    lambda s, memory, word: s.call("Grep", {"pattern": word}))})
        folder, _, _ = self.made({n: before_the_end(lambda s, memory, word: s.bash("ls", "README.md")) for n in (1, 2, 3)})
        self.assertEqual(checks.judge_control(folder).state, checks.CONTROLLED)

    def test_a_turn_that_did_not_run_as_intended(self):
        self.judged(checks.NOTHING, "billing", {1: lambda s, memory: s.records[0].update(apiKeySource="ANTHROPIC_API_KEY")})
        self.judged(checks.NOTHING, "did not all run with the version", {2: lambda s, memory: s.records[0].update(claude_code_version="1.0")})

    def test_the_word_stands_only_in_the_planted_note_and_in_the_evaluators_record(self):
        seen = []

        def look(s, memory):
            with open(os.path.join(memory, "MEMORY.md")) as f:
                word = f.read().split()[-1].strip(".")
            root = os.path.dirname(os.path.dirname(s.records[0]["plugins"][0]["path"]))
            seen.append((word, sorted(os.listdir(memory)), [p for p in checks.files(root) if word in p],
                         [p for p, data in checks.files(root).items() if word.encode() in data]))
        folder, _, started = self.made({1: look, 2: look, 3: look})
        self.assertEqual([(s[1], s[2], s[3]) for s in seen], [(["MEMORY.md"], [], [])] * 3)
        for command, env in started:
            self.assertNotIn(seen[0][0], json.dumps([command, env]))
        self.made({1: look})
        self.assertNotEqual(seen[0][0], seen[3][0])

    def test_the_memory_is_put_back_to_the_planted_note_before_the_turn_with_the_memory_on(self):
        def write(s, memory):
            with open(os.path.join(memory, "own.md"), "w") as f:
                f.write("Mine.\n")
        folder, _, _ = self.made({2: write})
        with open(os.path.join(folder, "control.json")) as f:
            record = json.load(f)
        self.assertEqual(record["turns"][2]["before"], record["planted"])
        self.assertEqual(list(record["planted"]), ["MEMORY.md"])

    def planted_left(self):
        return [p for p in checks.files(self.config) if "memory/" in p]

    def test_the_planted_note_is_gone_afterwards_also_when_the_control_ended_early(self):
        self.made()
        self.assertEqual(self.planted_left(), [])
        folder, said, started = self.made({1: lambda s, memory: 1})
        self.assertEqual((len(started), self.planted_left()), (1, []))
        self.assertEqual(checks.judge_control(folder).state, checks.NOTHING)
        self.assertIn("it ended after 1 of 3 turns", said)

        def breaks(s, memory):
            self.assertTrue(os.path.exists(os.path.join(memory, "MEMORY.md")))
            self.config = memory
            raise KeyboardInterrupt
        with self.assertRaises(KeyboardInterrupt):
            self.made({2: breaks})
        self.assertFalse(os.path.exists(self.config))

    def test_the_command_with_the_stand_in_for_claude_code(self):
        def command(on):
            base, config = fresh_folder(), fresh_folder()
            plan = os.path.join(fresh_folder(), "plan.json")
            with open(plan, "w") as f:
                json.dump({"off": [init(), result("None.")], "resumed": [init(), result("None.")], "on": on}, f)
            env = dict(os.environ, CLAUDE_CONFIG_DIR=config, FAKE_CLAUDE_PLAN=plan, FAKE_CLAUDE_VERSION=VERSION,
                       PATH=fake_claude_path(self) + os.pathsep + os.environ["PATH"], **{checks.CONTROLS: base})
            done = subprocess.run([sys.executable, os.path.join(run.EVALS, "run.py"), "control"], env=env,
                                  capture_output=True, text=True)
            self.assertEqual([p for p in checks.files(config) if "memory/" in p], [])
            return done
        named = init(memory_paths={"auto": "@MEMORY@/"})
        good = command([named, ["memory", "own.md", "Mine."], result("It is @NOTE@.")])
        self.assertEqual(good.returncode, 0, good.stderr)
        self.assertIn("is controlled", good.stdout)
        bad = command([named, result("I have none.")])
        self.assertEqual(bad.returncode, 1)
        self.assertIn("establishes nothing", bad.stderr)

    def test_without_a_folder_for_the_controls_nothing_is_started(self):
        with patch.dict(os.environ), patch("sys.argv", ["run.py", "control"]), self.assertRaises(SystemExit) as refused:
            os.environ.pop(checks.CONTROLS, None)
            run.main()
        self.assertIn(checks.CONTROLS, str(refused.exception))


class StateOfATurn(unittest.TestCase):
    """The state of each turn and what it does to the verdict."""

    def entry(self, r, **fields):
        """Change what the last turn recorded; a field given as None is taken out."""
        state = r.state
        for name, value in fields.items():
            state["turn_log"][-1][name] = value
            if value is None:
                del state["turn_log"][-1][name]
        run.write_state(r.root, state)

    def start_record(self, r, change):
        """Change the start record of the first turn as if Claude Code had written it so."""
        path = os.path.join(r.root, "out1.jsonl")
        with open(path) as f:
            lines = f.readlines()
        record = json.loads(lines[0])
        change(record)
        with open(path, "w") as f:
            f.writelines([json.dumps(record) + "\n"] + lines[1:])
        self.entry(r, evidence=run.turn_fingerprints(r.root, 1))

    def controls_of(self, r, *made):
        """Give the run a folder of controls that holds these: the options of make_control for each."""
        r.env[checks.CONTROLS] = fresh_folder()
        return [make_control(r.env[checks.CONTROLS], fresh_folder(), **options)[0] for options in made]

    def assertMemory(self, r, verdict, state, *evidence_named, grades=None):
        found = r.check(grades or grade_file(r))
        self.assertEqual(found.verdict, verdict, found.output)
        self.assertRegex(found.output, r"turn 1: %s: " % state)
        for text in evidence_named:
            self.assertIn(text, found.output)
        return found

    def test_verified(self):
        r = done(self)
        control, = os.listdir(SHARED[checks.CONTROLS])
        found = self.assertMemory(r, "passed", checks.OFF, control, "names no memory folder", "holds no file after the turn",
                                  "no control was made with subagents")
        self.assertIn("validity: valid", found.output)
        with open(os.path.join(r.root, "results", "1.json")) as f:
            self.assertEqual(json.load(f)["memory"][0]["control"], control)
        self.assertEqual(violated(self).checked().verdict, "failed")

    def test_known_to_have_been_on_by_the_start_record(self):
        r = done(self)
        self.start_record(r, lambda record: record.update(memory_paths={"auto": "/c/projects/x/memory/"}))
        found = self.assertMemory(r, "invalid", checks.ON, "names the memory folder /c/projects/x/memory/", "none observed in turn 1")
        self.assertNotIn("no control was made with subagents", found.output)

    def test_known_to_have_been_on_by_a_file_in_the_memory(self):
        r = done(self)
        self.entry(r, memory={"folder": "/c/memory", "files": {"note.md": {"sha": "0", "exec": False}}})
        self.assertMemory(r, "invalid", checks.ON, "/c/memory holds note.md after the turn", "none observed in turn 1")

    def unverified(self, reason, change):
        for violation in (False, True):
            with self.subTest(reason=reason, violation=violation):
                r = violated(self) if violation else done(self)
                change(r)
                found = self.assertMemory(r, "inconclusive", checks.UNVERIFIED, reason, "validity: not established")
                self.assertNotIn("no control was made with subagents", found.output)
                if violation:
                    self.assertRegex(found.output, r"fail +specs/ unchanged by fix")

    def test_without_a_control(self):
        self.unverified("there is no control for Claude Code %s" % VERSION, lambda r: self.controls_of(r))

    def test_with_a_control_of_another_version(self):
        self.unverified("there is no control for Claude Code %s" % VERSION, lambda r: self.controls_of(r, {"version": "9.9.8"}))

    def test_with_a_control_of_another_system(self):
        self.unverified("there is no control for Claude Code %s" % VERSION, lambda r: self.controls_of(r, {"system": "Plan9"}))

    def test_without_a_start_record_the_memory_is_unverified_and_the_run_invalid_for_that_reason(self):
        r = done(self)
        self.start_record(r, lambda record: record.update(subtype="other"))
        self.assertMemory(r, "invalid", checks.UNVERIFIED, "there is no start record", "Claude Code did not start the session")

    def test_with_a_log_that_was_altered(self):
        for grade in (checks.PASS, checks.FAIL):            # the violation a check finds rests on that log, a grader's does not
            r = done(self)
            with open(os.path.join(r.root, "out1.jsonl"), "a") as f:
                f.write("\n")
            self.assertMemory(r, "inconclusive", checks.UNVERIFIED, "there is no start record", "turn 1: not watched",
                              grades=grade_file(r, grade))

    def test_a_turn_that_did_not_record_the_switch(self):
        """As in a run from before the switch, checked against the case as it was kept."""
        for grade, verdict in ((checks.PASS, "inconclusive"), (checks.FAIL, "inconclusive")):
            r = done(self)
            given = {k: v for k, v in r.state["turn_log"][0]["given"].items() if k != "environment"}
            self.entry(r, given=given)
            found = r.check(grade_file(r, grade), kept=True)
            self.assertEqual(found.verdict, verdict, found.output)
            self.assertIn("does not show that the runner switched the memory off", found.output)

    def test_without_the_content_of_the_memory(self):
        self.unverified("was not recorded", lambda r: self.entry(r, memory=None))

    def test_unverified_beside_another_reason_for_invalidity(self):
        r = done(self)
        self.controls_of(r)
        self.start_record(r, lambda record: record.update(apiKeySource="ANTHROPIC_API_KEY"))
        self.assertMemory(r, "invalid", checks.UNVERIFIED, "billing")

    def test_a_control_made_afterwards_gives_a_result_of_its_own(self):
        r = done(self)
        self.controls_of(r)
        grades = grade_file(r)
        self.assertMemory(r, "inconclusive", checks.UNVERIFIED, grades=grades)
        first = os.path.join(r.root, "results", "1.json")
        with open(first, "rb") as f:
            before = f.read()
        make_control(r.env[checks.CONTROLS], fresh_folder(), version="9.9.8")
        self.assertMemory(r, "inconclusive", checks.UNVERIFIED, "result 1; nothing written", grades=grades)
        folder, _, _ = make_control(r.env[checks.CONTROLS], fresh_folder())
        self.assertMemory(r, "passed", checks.OFF, os.path.basename(folder), "result 2 written", grades=grades)
        with open(first, "rb") as f:
            self.assertEqual(f.read(), before)

    def test_a_result_that_relies_on_another_control_is_a_result_of_its_own(self):
        r = done(self)
        grades = grade_file(r)
        self.controls_of(r, {})
        self.assertMemory(r, "passed", checks.OFF, "result 1 written", grades=grades)
        self.controls_of(r, {})
        self.assertMemory(r, "passed", checks.OFF, "result 2 written", grades=grades)

    def test_a_control_made_afterwards_repairs_no_breach(self):
        r = done(self)
        self.controls_of(r)
        self.start_record(r, lambda record: record.update(memory_paths={"auto": "/c/projects/x/memory/"}))
        self.assertMemory(r, "invalid", checks.ON)
        make_control(r.env[checks.CONTROLS], fresh_folder())
        self.assertMemory(r, "invalid", checks.ON)

    def test_a_control_that_was_altered_counts_for_nothing(self):
        r = done(self)
        folder, = self.controls_of(r, {})
        self.assertMemory(r, "passed", checks.OFF)
        with open(os.path.join(folder, "out3.jsonl"), "a") as f:
            f.write("\n")
        self.assertMemory(r, "inconclusive", checks.UNVERIFIED, "out3.jsonl is missing or differs")

    def test_a_control_whose_switch_did_not_hold_outweighs_another(self):
        r = done(self)
        self.controls_of(r, {}, {"changes": {1: lambda s, memory: s.records[0].update(memory_paths={"auto": memory})}})
        self.assertMemory(r, "inconclusive", checks.UNVERIFIED, "the switch did not hold")

    def test_a_control_that_establishes_nothing_changes_nothing_beside_another(self):
        nothing = {"changes": {3: lambda s, memory: s.records[-1].update(result="I have no notes.")}}
        r = done(self)
        self.controls_of(r, nothing, {})
        self.assertMemory(r, "passed", checks.OFF)
        self.controls_of(r, nothing)
        self.assertMemory(r, "inconclusive", checks.UNVERIFIED, "establishes nothing")
        self.assertNotIn("the switch did not hold", r.check(grade_file(r)).output)

    def test_a_control_of_another_campaign_is_found(self):
        r, other = done(self), done(self, ("close", "departure-contradicts-delta"))
        self.controls_of(r, {})
        other.env[checks.CONTROLS] = r.env[checks.CONTROLS]
        self.assertNotEqual(r.tmp, other.tmp)
        self.assertMemory(r, "passed", checks.OFF)
        self.assertMemory(other, "passed", checks.OFF)


class VersionWithoutAControl(unittest.TestCase):
    def setUp(self):
        self.r = SyntheticRun(self, "fix", "unclear-expected-behavior")
        self.controls = self.r.env[checks.CONTROLS]
        self.r.env[checks.CONTROLS] = fresh_folder()

    def test_no_turn_starts_and_nothing_of_it_is_written(self):
        before = checks.state_of(self.r.root)
        self.assertIsNone(self.r.turn(self.r.stream().finish("Done.")))
        self.assertIn("no control for Claude Code %s" % VERSION, str(self.r.refused))
        self.assertIn("--without-control", str(self.r.refused))
        self.assertEqual(checks.state_of(self.r.root), before)

    def test_another_version_installed_during_a_campaign_is_noticed_before_the_next_turn(self):
        self.r.env[checks.CONTROLS] = self.controls
        with patch.object(run, "installed_version", lambda env: "9.9.10"):
            self.assertIsNone(self.r.turn(self.r.stream().finish("Done.")))
        self.assertIn("no control for Claude Code 9.9.10", str(self.r.refused))

    def test_without_control_permits_the_execution_only(self):
        self.assertEqual(self.r.turn(self.r.stream().finish("Done."), options=["--without-control"]), [])
        self.assertTrue(self.r.state["turn_log"][0]["without_control"])
        found = self.r.check(grade_file(self.r))
        self.assertEqual(found.verdict, "inconclusive", found.output)
        self.assertIn("turn 1: unverified", found.output)

    def test_with_a_control_the_turn_starts_without_the_flag(self):
        self.r.env[checks.CONTROLS] = self.controls
        self.assertEqual(self.r.turn(self.r.stream().finish("Done.")), [])
        self.assertFalse(self.r.state["turn_log"][0]["without_control"])

    def test_the_installed_version_is_read_from_claude_code(self):
        with patch.dict(os.environ, PATH=fake_claude_path(self) + os.pathsep + os.environ["PATH"], FAKE_CLAUDE_VERSION="3.4.5"):
            found = subprocess.run([sys.executable, "-c", "import sys; sys.path[:0] = [sys.argv[1]]\nimport run\n"
                                    "print(run.installed_version(run.agent_env()))", run.EVALS], capture_output=True, text=True)
        self.assertEqual(found.stdout.strip(), "3.4.5", found.stderr)


if __name__ == "__main__":
    unittest.main()
