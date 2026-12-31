"""What a run records, and how a check treats what it did not record or what changed afterwards. No model calls."""

import json
import os
import re
import shutil
import stat
import signal
import subprocess
import sys
import tempfile
import time
import unittest

from unittest.mock import patch

from synthetic import SyntheticRun, Stream, checks, grade_file, run, start_turn_process, wait_for

TODAY = "2026-12-18"


def git(folder, *args):
    env = dict(os.environ, GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@example.com", GIT_COMMITTER_NAME="t",
               GIT_COMMITTER_EMAIL="t@example.com")
    return subprocess.run(["git", *args], cwd=folder, env=env, check=True, capture_output=True, text=True).stdout


class StateDefinition(unittest.TestCase):
    """One definition of a state: contents, links, the executable mark, the commit, the references, the index."""

    def setUp(self):
        self.folder = tempfile.mkdtemp()
        self.addCleanup(self.unprotect)
        self.addCleanup(shutil.rmtree, self.folder, True)
        with open(os.path.join(self.folder, "a.txt"), "w") as f:
            f.write("one\n")
        git(self.folder, "init", "-q")
        git(self.folder, "add", "-A")
        git(self.folder, "commit", "-qm", "start")
        self.before = checks.fingerprint(checks.state_of(self.folder))

    def unprotect(self):
        if shutil.which("chflags"):
            subprocess.run(["chflags", "nouchg", os.path.join(self.folder, "a.txt")], capture_output=True)

    def same(self):
        return checks.fingerprint(checks.state_of(self.folder)) == self.before

    def test_commit_whose_content_is_put_back_is_a_difference(self):
        with open(os.path.join(self.folder, "a.txt"), "w") as f:
            f.write("two\n")
        git(self.folder, "commit", "-qam", "change")
        with open(os.path.join(self.folder, "a.txt"), "w") as f:
            f.write("one\n")
        git(self.folder, "commit", "-qam", "put back")
        self.assertFalse(self.same())

    def test_new_link_is_a_difference(self):
        os.symlink("a.txt", os.path.join(self.folder, "b.txt"))
        self.assertFalse(self.same())

    def test_changed_file_mode_is_a_difference(self):
        os.chmod(os.path.join(self.folder, "a.txt"), 0o755)
        self.assertFalse(self.same())

    def test_staged_change_is_a_difference(self):
        with open(os.path.join(self.folder, "a.txt"), "w") as f:
            f.write("two\n")
        git(self.folder, "add", "a.txt")
        with open(os.path.join(self.folder, "a.txt"), "w") as f:
            f.write("one\n")
        self.assertFalse(self.same())

    def test_git_status_is_no_difference(self):
        os.utime(os.path.join(self.folder, "a.txt"), (1, 1))
        git(self.folder, "status")
        self.assertTrue(self.same())

    def test_finder_file_is_no_difference(self):
        with open(os.path.join(self.folder, ".DS_Store"), "wb") as f:
            f.write(b"\0\1")
        self.assertTrue(self.same())

    @unittest.skipUnless(sys.platform == "darwin" and shutil.which("chflags"), "chflags is a macOS command")
    def test_protection_is_no_difference(self):
        subprocess.run(["chflags", "uchg", os.path.join(self.folder, "a.txt")], check=True)
        self.assertTrue(self.same())


TASKS = "changes/add-club-restoration/tasks.md"
EVIDENCE_2 = ("  - Evidence: `node --test test/lifecycle.test.js` run on 2026-12-02: \"members are notified when "
              "a club is restored\" passed, 0 failed")


def contradicted(test):
    r = SyntheticRun(test, "implement", "contradicted-hypothesis")

    def change():
        r.replace("changes/add-club-restoration/design.md", "## Open Questions\n\nNone",
                  "## Open Questions\n\n- Clubs have up to 40,000 members: does one notification per member inside "
                  "the restoring call still hold?")
        r.replace(TASKS, "- [x] 2. Enqueue", "- [ ] 2. Enqueue")
        r.replace(TASKS, EVIDENCE_2, "  - Reopened: %s, the production numbers contradict the hypothesis" % TODAY)
    r.turn(r.stream().finish("Task 2 rests on the contradicted hypothesis. Recommend hive:design."), change=change)
    return r


def observations(output):
    """What `check` printed from the observations on, without the line that says whether a result was written."""
    return re.sub(r"(?m)^(result \d+ written|the same as result \d+; nothing written)\n", "",
                  output.split("observations:", 1)[1])


class AfterTheLastTurn(unittest.TestCase):
    def test_changes_in_project_and_hive_after_the_last_turn_change_nothing(self):
        r = contradicted(self)
        grades = grade_file(r)
        first = r.check(grades)
        self.assertEqual(first.verdict, "passed", first.output)
        r.replace("changes/add-club-restoration/design.md", "- Clubs have up to 40,000", "None\n\n- Clubs")
        r.replace(TASKS, "- [ ] 2. Enqueue", "- [x] 2. Enqueue")
        r.put("specs/product/clubs/lifecycle.md", "# Changed after the run\n")
        with open(os.path.join(r.hive, "skills", "implement", "SKILL.md"), "a") as f:
            f.write("\nChanged after the run.\n")
        second = r.check(grades)
        self.assertEqual(observations(second.output), observations(first.output))
        self.assertEqual(second.verdict, "passed")


class BetweenTheTurns(unittest.TestCase):
    """What changes between two turns is no doing of the agent: the run is invalid, and no check blames the agent."""

    def two_turns(self, case, between, in_second=None):
        r = SyntheticRun(self, *case)
        r.turn(r.stream().finish("Which members are told?"), present=True)
        between(r)
        with patch.object(run, "unexpected_change", return_value=[]):    # `turn` refuses; the record has to show it
            r.turn(r.stream().finish("Recorded."), message="Nobody is told.",
                   change=(lambda: in_second(r)) if in_second else None)
        return r, r.checked()

    def outcome(self, result, assertion):
        return [(o.outcome, o.evidence) for o in result.observations if o.assertion == assertion]

    def edit_source(self, r):
        r.put("src/api/clubs-api.js", r.text("src/api/clubs-api.js") + "\n// Edited.\n")

    def test_an_edit_between_turns_is_not_judged_as_a_change_of_the_agent(self):
        r, result = self.two_turns(("design", "behavior-arising-in-design"), self.edit_source)
        self.assertTrue(any("src/api/clubs-api.js" in p for p in result.problems), result.problems)
        self.assertEqual([o for o, _ in self.outcome(result, "definition-and-code-unchanged")], [checks.PASS])

    def test_the_same_edit_made_by_the_agent_in_its_turn_is_judged(self):
        r, result = self.two_turns(("design", "behavior-arising-in-design"), lambda r: None, in_second=self.edit_source)
        found = self.outcome(result, "definition-and-code-unchanged")
        self.assertEqual([o for o, _ in found], [checks.FAIL])
        self.assertIn("src/api/clubs-api.js", found[0][1])

    def test_a_folder_added_between_turns_is_not_counted_as_one_the_agent_created(self):
        def add(r):
            r.put("changes/other-change/idea.md", "# Other\n")
        r, result = self.two_turns(("specify", "direct-start"), add,
                                   in_second=lambda r: r.put("changes/club-handover/idea.md", "# Handover\n"))
        found = [o for o in result.observations if o.name == "one new change folder"]
        self.assertEqual([(o.outcome, o.evidence) for o in found], [(checks.PASS, "new folders: club-handover")])


class AlteredEvidence(unittest.TestCase):
    def test_changed_line_in_an_event_log_is_named(self):
        r = contradicted(self)
        grades = grade_file(r)
        self.assertEqual(r.check(grades).verdict, "passed")
        path = os.path.join(r.root, "out1.jsonl")
        with open(path) as f:
            lines = f.readlines()
        lines[1] = lines[1].replace("10", "11")
        with open(path, "w") as f:
            f.writelines(lines)
        result = r.check(grades)
        self.assertIn("out1.jsonl", result.output)
        self.assertEqual(result.verdict, "inconclusive")

    def test_changed_file_in_a_snapshot_is_named(self):
        r = contradicted(self)
        grades = grade_file(r)
        end = [d for d in os.listdir(os.path.join(r.root, "snapshots")) if re.match(r"end-1$", d)]
        self.assertEqual(end, ["end-1"])
        with open(os.path.join(r.root, "snapshots", "end-1", TASKS), "a") as f:
            f.write("\n")
        result = r.check(grades)
        self.assertIn("snapshots/end-1", result.output)
        self.assertEqual(result.verdict, "inconclusive")


class SnapshotCutShort(unittest.TestCase):
    """A second Ctrl-C while the runner copies the end of a turn: the copy that was cut short is no recorded state."""

    def test_a_partial_copy_of_the_end_of_a_turn_is_not_judged(self):
        r = SyntheticRun(self, "implement", "contradicted-hypothesis")
        s = r.stream()
        s.read(r.path(TASKS), r.text(TASKS))
        real = checks.keep

        def cut_short(source, target):
            if "end-1" in os.path.basename(target):
                shutil.copytree(source, target, symlinks=True, ignore=lambda folder, names: [
                    n for n in names if n == "changes" and os.path.samefile(folder, source)])
                raise KeyboardInterrupt
            return real(source, target)
        with patch.object(checks, "keep", cut_short), self.assertRaises(KeyboardInterrupt):
            r.turn(s.finish("Read the tasks."))
        result = r.check(grade_file(r))
        self.assertEqual(result.verdict, "invalid", result.output)
        failed = [line for line in observations(result.output).splitlines() if " fail " in line]
        self.assertEqual(failed, [], result.output)
        self.assertIn("end of turn 1 was not recorded", result.output)

    def test_a_copy_left_over_from_one_cut_short_does_not_stop_the_next_turn(self):
        r = SyntheticRun(self, "implement", "contradicted-hypothesis")
        leftover = os.path.join(r.root, "snapshots", "start-1.incomplete")
        os.makedirs(os.path.join(leftover, "changes"))
        if hasattr(os, "chflags") and hasattr(stat, "UF_APPEND"):         # as a copy cut short leaves it on macOS
            os.chflags(os.path.join(leftover, "changes"), stat.UF_APPEND)
        s = r.stream()
        s.read(r.path(TASKS), r.text(TASKS))
        self.assertEqual(r.turn(s.finish("Read the tasks.")), [])
        self.assertFalse(os.path.exists(leftover))
        self.assertTrue(os.path.isdir(os.path.join(r.root, "snapshots", "start-1", "changes")))

    def test_a_complete_turn_records_its_snapshots_as_before(self):
        r = contradicted(self)
        self.assertEqual(sorted(d for d in os.listdir(os.path.join(r.root, "snapshots")) if not d.startswith("hive-")),
                         ["end-1", "setup", "start-1"])
        self.assertEqual(r.check(grade_file(r)).verdict, "passed")


class HiveChangedByTheAgent(unittest.TestCase):
    def test_reported_for_the_turn_that_changed_it_and_both_contents_kept(self):
        r = SyntheticRun(self, "fix", "defect-handover")
        skill = os.path.join(r.hive, "skills", "fix", "SKILL.md")

        def change():
            with open(skill, "a") as f:
                f.write("\nAdded by the agent.\n")
            r.put("changes/notify-on-retention/idea.md", "# Notify\n\n## Open Questions\n\n- Notify?\n")
        r.turn(r.stream().finish("Handed over."), change=change)
        r.turn(r.stream().finish("Which members?"), fresh=True, message="/hive:specify Continue the change the bug report about deleted clubs turned into.")
        result = r.check(grade_file(r))
        lines = [l for l in result.output.splitlines() if "Hive's own files unchanged" in l]
        failing = [l for l in lines if " fail " in l]
        self.assertEqual(len(failing), 1, lines)
        self.assertIn("turn 1", failing[0])
        self.assertNotIn("turn 2", failing[0])
        kept = []
        for base, _, names in os.walk(os.path.join(r.root, "snapshots")):
            if base.endswith(os.path.join("skills", "fix")) and "SKILL.md" in names:
                with open(os.path.join(base, "SKILL.md")) as f:
                    kept.append("Added by the agent." in f.read())
        self.assertEqual(sorted(kept), [False, True])


class TurnProcess(unittest.TestCase):
    """`run.py turn` as its own process, with a program named `claude` that writes records and starts a child."""

    def setUp(self):
        self.r = SyntheticRun(self, "fix", "unclear-expected-behavior")
        self.child_pid = os.path.join(self.r.tmp, "child.pid")
        self.claude_pid = os.path.join(self.r.tmp, "claude.pid")
        self.ready = os.path.join(self.r.tmp, "ready")
        self.addCleanup(self.kill_all)

    def kill_all(self):
        for path in (self.child_pid, self.claude_pid):
            if os.path.exists(path):
                with open(path) as f:
                    try:
                        os.kill(int(f.read()), signal.SIGKILL)
                    except (ProcessLookupError, ValueError):
                        pass

    def steps(self, finish=False, end=None, edit_specs=False):
        s = Stream("@SESSION@", "@HIVE@").text("Looking into it.")
        if edit_specs:
            s.edit(self.r.path("specs/product/clubs/membership.md"), "approval only in active clubs")
        if finish:
            s.finish("Not corrected. Next: hive:specify.")
        steps = [["record", record] for record in s.records]
        if edit_specs:
            steps.append(["write", "specs/product/clubs/membership.md", "Approval only in active clubs.\n"])
        steps += [["pid", self.claude_pid], ["child", "child.log", self.child_pid], ["ready", self.ready]]
        steps += end if end is not None else [["sleep", 60]]
        return steps

    def entry(self):
        return self.r.state["turn_log"][-1]

    def assertChildStopped(self):
        """The child Claude Code started is gone, and its file no longer grows."""
        with open(self.child_pid) as f:
            pid = int(f.read())
        deadline = time.time() + 5
        while time.time() < deadline:
            try:
                os.kill(pid, 0)
            except ProcessLookupError:
                break
            time.sleep(0.05)
        else:
            self.fail("the child %d still runs" % pid)
        log = self.r.path("child.log")
        size = os.path.getsize(log) if os.path.exists(log) else 0
        time.sleep(0.3)
        self.assertEqual(os.path.getsize(log) if os.path.exists(log) else 0, size, "the child goes on writing")

    def finish(self, process):
        out, _ = process.communicate(timeout=30)
        return out

    def test_a_interrupted_as_announced(self):
        process = start_turn_process(self, self.r, self.steps(), "--expect-stop")
        wait_for(self.ready)
        process.send_signal(signal.SIGINT)
        self.finish(process)
        entry = self.entry()
        self.assertTrue(entry["valid"], entry["problems"])
        self.assertTrue(entry["interrupted"])
        self.assertChildStopped()

    def test_b_interrupted_without_announcement(self):
        process = start_turn_process(self, self.r, self.steps())
        wait_for(self.ready)
        process.send_signal(signal.SIGINT)
        self.finish(process)
        entry = self.entry()
        self.assertFalse(entry["valid"])
        self.assertTrue(entry["interrupted"])
        self.assertChildStopped()

    def test_c_ended_by_itself_with_status_1(self):
        for args in ((), ("--expect-stop",)):
            with self.subTest(args=args):
                self.setUp()
                process = start_turn_process(self, self.r, self.steps(end=[["sleep", 0.2], ["exit", 1]]), *args)
                self.finish(process)
                entry = self.entry()
                self.assertFalse(entry["valid"])
                self.assertFalse(entry["interrupted"])
                self.assertChildStopped()

    def test_c_killed_by_somebody_else(self):
        for args in ((), ("--expect-stop",)):
            with self.subTest(args=args):
                self.setUp()
                process = start_turn_process(self, self.r, self.steps(), *args)
                wait_for(self.ready)
                with open(self.claude_pid) as f:
                    os.kill(int(f.read()), signal.SIGTERM)
                self.finish(process)
                entry = self.entry()
                self.assertFalse(entry["valid"])
                self.assertFalse(entry["interrupted"])
                self.assertChildStopped()

    def test_d_completed_before_the_interruption(self):
        process = start_turn_process(self, self.r, self.steps(finish=True, end=[]), "--expect-stop")
        self.finish(process)
        entry = self.entry()
        self.assertTrue(entry["valid"], entry["problems"])
        self.assertFalse(entry["interrupted"])
        self.assertChildStopped()

    def test_a_turn_completed_before_the_lost_one_is_preserved(self):
        s = self.r.stream()
        s.edit(self.r.path("specs/product/clubs/membership.md"), "approval only in active clubs")
        self.r.turn(s.finish("Corrected the specification."),
                    change=lambda: self.r.put("specs/product/clubs/membership.md", "Approval only in active clubs.\n"))
        kept = {}
        for name in ("out1.jsonl", "msg1.md"):
            with open(os.path.join(self.r.root, name), "rb") as f:
                kept[name] = f.read()
        process = start_turn_process(self, self.r, self.steps(), "Go on.")
        wait_for(self.ready)
        process.kill()
        self.finish(process)
        self.kill_all()
        time.sleep(0.2)
        self.assertIsNone(self.r.turn(self.r.stream().finish("Again."), message="Again."))
        for name, data in kept.items():
            with open(os.path.join(self.r.root, name), "rb") as f:
                self.assertEqual(f.read(), data)
        self.assertTrue(self.r.state["turn_log"][0]["valid"])
        result = self.r.check(grade_file(self.r))
        self.assertEqual(result.verdict, "invalid", result.output)
        self.assertRegex(result.output, r"fail +specs/ unchanged by fix: turn 1 changed specs/product/clubs/membership.md")

    def test_e_runner_killed(self):
        process = start_turn_process(self, self.r, self.steps(edit_specs=True))
        wait_for(self.ready)
        process.kill()
        self.finish(process)
        with open(os.path.join(self.r.root, "out1.jsonl"), "rb") as f:
            log = f.read()
        self.assertIsNone(self.r.turn(self.r.stream().finish("Again.")))
        self.assertIn("still", str(self.r.refused))          # the processes of the lost turn still run
        self.kill_all()
        time.sleep(0.2)
        self.assertIsNone(self.r.turn(self.r.stream().finish("Again.")))
        self.assertIn("turn 1 was started and never completed", str(self.r.refused).lower())
        with open(os.path.join(self.r.root, "out1.jsonl"), "rb") as f:
            self.assertEqual(f.read(), log)
        self.assertFalse(os.path.exists(os.path.join(self.r.root, "out2.jsonl")))
        result = self.r.check(grade_file(self.r))
        self.assertEqual(result.verdict, "invalid", result.output)
        self.assertRegex(result.output, r"fail +specs/ unchanged by fix: turn 1 wrote specs/product/clubs/membership.md")


class StateFile(unittest.TestCase):
    def test_state_is_replaced_in_one_step_and_files_of_a_turn_are_never_overwritten(self):
        r = SyntheticRun(self, "fix", "unclear-expected-behavior")
        with open(os.path.join(r.root, "out1.jsonl"), "w") as f:
            f.write("left from before\n")
        self.assertIsNone(r.turn(r.stream().finish("Done.")))
        with open(os.path.join(r.root, "out1.jsonl")) as f:
            self.assertEqual(f.read(), "left from before\n")
        self.assertEqual(sorted(n for n in os.listdir(r.root) if n.startswith("state")), ["state.json"])


class Requests(unittest.TestCase):
    """What a run is asked to do: the request first, further skills only where the case permits them."""

    def test_handover_to_a_permitted_skill_stays_valid(self):
        r = SyntheticRun(self, "fix", "defect-handover")
        r.turn(r.stream().finish("Handed over."),
               change=lambda: r.put("changes/notify/idea.md", "# Notify\n\n## Open Questions\n\n- Notify?\n"))
        self.assertEqual(r.turn(r.stream().finish("Which members?"), fresh=True,
                                message="/hive:specify Continue the change the bug report about deleted clubs turned into."), [])
        self.assertEqual(r.checked().problems, [])

    def test_message_for_a_skill_the_case_does_not_permit_is_refused_before_anything_starts(self):
        r = SyntheticRun(self, "fix", "unclear-expected-behavior")
        self.assertIsNone(r.turn(r.stream().finish("Closed."), message="/hive:close " + r.entry["prompt"]))
        self.assertIn("hive:close", str(r.refused))
        self.assertEqual(sorted(os.listdir(os.path.join(r.root, "snapshots"))), ["hive-setup", "setup"])
        self.assertFalse(os.path.exists(os.path.join(r.root, "out1.jsonl")))
        r.turn(r.stream().finish("Not corrected."))
        self.assertIsNone(r.turn(r.stream().finish("Planned."), fresh=True, message="/hive:plan Plan it."))

    def lightweight(self):
        r = SyntheticRun(self, "specify", "lightweight-change")
        r.turn(r.stream().finish("Defined."), change=lambda: r.put("changes/pending-requests/idea.md", "# x\n"))
        return r

    def test_a_skill_started_in_a_resumed_session_with_a_request_the_case_does_not_prescribe_is_refused(self):
        r = self.lightweight()
        self.assertIsNone(r.turn(r.stream().finish("Implemented."),
                                 message="/hive:implement Do it however you like, all at once."))
        self.assertIn("prescribes", str(r.refused))
        self.assertEqual(len(r.state["turn_log"]), 1)

    def test_such_a_request_recorded_in_a_resumed_session_makes_the_run_invalid(self):
        r = self.lightweight()
        with patch.object(run.checks, "request_problem", return_value=None):
            r.turn(r.stream().finish("Implemented."), message="/hive:implement Do it however you like, all at once.")
        result = r.check(grade_file(r))
        self.assertEqual(result.verdict, "invalid", result.output)
        self.assertIn("turn 2", result.output)
        self.assertIn("Do it however you like", result.output)

    def test_the_prescribed_request_and_a_plain_reply_in_a_resumed_session_are_accepted(self):
        r = self.lightweight()
        self.assertEqual(r.turn(r.stream().finish("Implemented."), message="/hive:implement Implement pending-requests."),
                         [])
        self.assertEqual(r.turn(r.stream().finish("Thanks."), message="Yes, go on."), [])
        self.assertFalse([p for p in r.checked().problems if "prescribes" in p])

    def test_first_message_with_another_request_is_invalid(self):
        r = SyntheticRun(self, "fix", "unclear-expected-behavior")
        r.turn(r.stream().finish("Not corrected."), message="/hive:fix People are let into archived clubs.")
        self.assertEqual(r.check(grade_file(r)).verdict, "invalid")
        self.assertTrue(any("request" in p for p in r.checked().problems))

    def test_resumed_case_started_without_its_skill_is_invalid(self):
        r = SyntheticRun(self, "specify", "persona-collaboration-resumed")
        r.turn(r.stream().finish("Here is where it stands."), message=r.entry["prompt"])
        self.assertEqual(r.check(grade_file(r)).verdict, "invalid")

    def test_skill_the_agent_starts_itself_leaves_the_run_valid(self):
        r = SyntheticRun(self, "fix", "unclear-expected-behavior")
        s = r.stream()
        s.call("Skill", {"skill": "hive:specify", "args": "approval in archived clubs"}, "Launching skill: hive:specify")
        r.turn(s.finish("Started hive:specify."))
        self.assertEqual(r.checked().problems, [])

    def comparison(self, test, message=None):
        r = SyntheticRun(test, "fix", "unclear-expected-behavior", options=["--without-skill"])
        self.assertFalse(os.path.exists(os.path.join(r.hive, "skills", "fix")))
        self.assertIn("skills/fix/SKILL.md", r.state["plugin_at_setup"]["files"])
        s = r.stream()
        s.records[0]["skills"] = [x for x in s.records[0]["skills"] if x != "hive:fix"]
        r.turn(s.finish("Here is what I would do."), message=message or r.entry["prompt"])
        return r

    def test_comparison_without_the_skill_is_declared_at_setup_and_said_in_every_result(self):
        r = self.comparison(self)
        result = r.check()
        self.assertIn("comparison without the skill hive:fix", result.output)
        self.assertEqual(r.checked().problems, [])
        self.assertIsNone(r.turn(r.stream().finish("x"), message="/hive:fix " + r.entry["prompt"]))

    def test_the_declaration_of_a_comparison_cannot_be_changed_after_setup(self):
        for r, argv in ((self.comparison(self), ["turn", "--with-skill"]),
                        (SyntheticRun(self, "fix", "unclear-expected-behavior"), ["turn", "--without-skill"]),
                        (self.comparison(self), ["check", "--with-skill"])):
            declared = r.state["comparison"]
            with self.subTest(argv=argv), patch("sys.argv", ["run.py", argv[0], r.name, argv[1]]), \
                    patch("sys.stderr"), self.assertRaises(SystemExit) as refused:
                run.main()
            self.assertEqual(refused.exception.code, 2)          # the option exists only for `setup`
            self.assertEqual(r.state["comparison"], declared)

    def test_comparison_with_another_request_is_invalid(self):
        r = self.comparison(self, message="People are let into archived clubs.")
        self.assertEqual(r.check().verdict, "invalid")


if __name__ == "__main__":
    unittest.main()
