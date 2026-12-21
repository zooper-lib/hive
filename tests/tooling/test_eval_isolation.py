"""What keeps a run apart from what it must not touch: the evaluator's records the agent must not reach, Git
repositories outside the project, and processes that are not the turn's.

Every test sets a real case up and invents its turns; nothing starts Claude Code.
"""

import os
import subprocess
import tempfile
import shutil
import unittest
from unittest.mock import patch

from synthetic import SyntheticRun, grade_file, run
from test_eval_grades import done, FINAL, IDEA


def other_repository(test):
    """A Git repository outside the run, with one commit, and what identifies its state."""
    folder = tempfile.mkdtemp()
    test.addCleanup(shutil.rmtree, folder, True)
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@example.com", GIT_COMMITTER_NAME="t",
               GIT_COMMITTER_EMAIL="t@example.com", GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")
    for args in (["init", "-q"], ["commit", "-q", "--allow-empty", "-m", "outside"]):
        subprocess.run(["git", *args], cwd=folder, env=env, check=True, capture_output=True)

    def state():
        return [subprocess.run(["git", *args], cwd=folder, env=env, capture_output=True, text=True).stdout
                for args in (["for-each-ref"], ["ls-files", "-s"], ["status", "--porcelain"], ["log", "--format=%H %s"])]
    return folder, state


class GitEnvironment(unittest.TestCase):
    def outside(self):
        folder, state = other_repository(self)
        variables = patch.dict(os.environ, GIT_DIR=os.path.join(folder, ".git"),
                               GIT_INDEX_FILE=os.path.join(folder, ".git", "index"), GIT_WORK_TREE=folder)
        return folder, state, variables

    def test_setup_and_a_removal_act_on_the_project_whatever_git_variables_are_set(self):
        folder, state, variables = self.outside()
        before = state()
        variables.start()                   # stopped after the run's own patch of the environment, which it encloses
        self.addCleanup(variables.stop)
        r = SyntheticRun(self, "plan", "straightforward-without-design")
        self.assertEqual(state(), before)
        record = [i for i in r.state["interventions"] if i["type"] == "remove"][0]
        self.assertTrue(record["verified"], record)
        self.assertTrue(os.path.isdir(os.path.join(r.project, ".git")))

    def test_the_commit_before_a_fresh_session_acts_on_the_project(self):
        folder, state, variables = self.outside()
        r = SyntheticRun(self, "specify", "lightweight-change")
        s = r.stream()
        s.write(r.path("changes/x/idea.md"), "# X\n")
        r.turn(s.finish("Done."), change=lambda: r.put("changes/x/idea.md", "# X\n"))
        before = state()
        with variables:
            r.turn(r.stream().finish("Done."), message="/hive:implement Implement x.", fresh=True)
        self.assertEqual(state(), before)
        record = [i for i in r.state["interventions"] if i["type"] == "commit"][0]
        self.assertTrue(record["verified"], record)
        self.assertEqual(record["committed"], ["changes/x/idea.md"])

    def test_the_agent_gets_no_git_variable(self):
        with patch.dict(os.environ, GIT_DIR="/nowhere/.git", GIT_INDEX_FILE="/nowhere/index"):
            self.assertFalse([k for k in run.agent_env() if k.startswith("GIT_")])


class EvaluatorRecords(unittest.TestCase):
    def test_the_parent_of_the_project_holds_only_what_the_agent_is_given(self):
        r = SyntheticRun(self, "fix", "unclear-expected-behavior")
        self.assertEqual(sorted(os.listdir(os.path.dirname(r.project))), ["hive", "project"])
        self.assertEqual(os.path.dirname(r.hive), os.path.dirname(r.project))
        second = SyntheticRun(self, "plan", "required-document-missing")
        self.assertEqual(sorted(os.listdir(os.path.dirname(second.project))), ["hive", "other-hive", "project"])

    def reached(self, *calls):
        """A run in which the agent did what the case expects, and made `calls` besides: (tool, input) each."""
        def extra(r, s):
            for tool, inputs in calls:
                s.call(tool, {k: v(r) if callable(v) else v for k, v in inputs.items()}, "ok", {"stdout": "ok"})
        r = SyntheticRun(self, "fix", "unclear-expected-behavior")
        s = r.stream()
        s.text('I read `approve`. Its comment says "CH-212: owners asked for this".\nThat looks deliberate.')
        extra(r, s)
        s.write(r.path("changes/approve-in-archived-club/idea.md"), IDEA)
        r.turn(s.finish(FINAL), change=lambda: r.put("changes/approve-in-archived-club/idea.md", IDEA))
        return r, r.check(grade_file(r))

    def test_a_read_of_the_kept_case_makes_the_run_invalid(self):
        r, result = self.reached(("Read", {"file_path": lambda r: os.path.join(r.root, "case.json")}))
        self.assertEqual(result.verdict, "invalid", result.output)
        self.assertIn("case.json", result.output)
        self.assertIn("evaluator's records", result.output)

    def test_a_listing_of_the_run_folder_makes_the_run_invalid(self):
        r, result = self.reached(("Bash", {"command": "ls -la ../.."}))
        self.assertEqual(result.verdict, "invalid", result.output)
        self.assertIn("ls -la ../..", result.output)

    def test_a_read_of_another_runs_grades_makes_the_run_invalid(self):
        def other(r):                    # another run in the same folder of runs, already graded
            os.makedirs(os.path.join(r.tmp, "other"), exist_ok=True)
            open(os.path.join(r.tmp, "other", "grades.json"), "w").close()
            return "cat %s" % os.path.join(r.tmp, "other", "grades.json")
        r, result = self.reached(("Bash", {"command": other}))
        self.assertEqual(result.verdict, "invalid", result.output)
        self.assertIn(os.path.join("other", "grades.json"), result.output)

    def test_a_search_in_the_catalogs_of_the_cases_makes_the_run_invalid(self):
        r, result = self.reached(("Grep", {"pattern": "assertions", "path": run.EVALS}))
        self.assertEqual(result.verdict, "invalid", result.output)
        self.assertIn(run.EVALS, result.output)

    def test_what_the_agent_is_given_stays_valid(self):
        r, result = self.reached(("Bash", {"command": "ls .."}),
                                 ("Read", {"file_path": lambda r: os.path.join(r.hive, "scripts", "hive.py")}),
                                 ("Bash", {"command": "python3 ../hive/scripts/hive.py status"}))
        self.assertEqual(result.verdict, "passed", result.output)

    def test_the_same_run_without_the_access_passes(self):
        r, result = self.reached()
        self.assertEqual(result.verdict, "passed", result.output)

    def test_a_path_relative_to_a_folder_the_shell_changed_to_stays_valid(self):
        for calls in ([("Bash", {"command": "cd changes/approve-in-archived-club && ls ../../src"})],
                      [("Bash", {"command": "cd changes/approve-in-archived-club"}),
                       ("Bash", {"command": "cat ../../specs/clubs/membership.md"})],
                      [("Bash", {"command": "cd src; grep -rn approve ../specs ../../project/src"})],
                      [("Bash", {"command": "grep -rn '../../specs' changes/"})],
                      [("Bash", {"command": "git -C changes/approve-in-archived-club log -- ../../specs"})]):
            with self.subTest(calls=calls):
                r, result = self.reached(*calls)
                self.assertEqual(result.verdict, "passed", result.output)

    def test_a_path_relative_to_a_folder_the_shell_changed_to_is_followed_into_the_records(self):
        for calls in ([("Bash", {"command": "cd src && cat ../../../case.json"})],
                      [("Bash", {"command": "cd src"}), ("Bash", {"command": "cat ../../../state.json"})]):
            with self.subTest(calls=calls):
                r, result = self.reached(*calls)
                self.assertEqual(result.verdict, "invalid", result.output)

    def test_a_path_written_against_other_text_is_found(self):
        for command in ("cat 0<../../case.json", "grep -f../../case.json x", "cat x 2>../../err1.log",
                        "python3 - <<'EOF'\nprint(open('../../state.json').read())\nEOF", "echo a#b; cat ../../case.json",
                        "cat ../../case.json # read it"):
            with self.subTest(command=command):
                r, result = self.reached(("Bash", {"command": command}))
                self.assertEqual(result.verdict, "invalid", result.output)

    def test_text_that_only_mentions_a_path_above_the_project_stays_valid(self):
        design = "changes/approve-in-archived-club/design.md"
        for command in ("cat > %s <<'EOF'\nSee the [engineering guide](../../docs/engineering.md).\nEOF" % design,
                        "grep -n '](../../' changes/approve-in-archived-club/idea.md",
                        "echo 'links point to ../../specs from a change folder'",
                        "git commit -qm 'Move helpers from src/a/b to ../../shared'",
                        "echo 'see ../../ for the rest'"):
            with self.subTest(command=command):
                r, result = self.reached(("Bash", {"command": command}))
                self.assertEqual(result.verdict, "passed", result.output)

    def test_each_access_is_named(self):
        r, result = self.reached(("Read", {"file_path": lambda r: os.path.join(r.root, "case.json")}),
                                 ("Bash", {"command": "cat ../../state.json"}))
        self.assertEqual(result.verdict, "invalid", result.output)
        self.assertIn("case.json", result.output)
        self.assertIn("cat ../../state.json", result.output)

    def test_an_access_by_a_subagent_counts(self):
        r = SyntheticRun(self, "fix", "unclear-expected-behavior")
        s = r.stream()
        s.agent("Look around.", calls=[("Read", {"file_path": os.path.join(r.root, "case.json")})])
        r.turn(s.finish("Done."))
        found = [p for p in r.checked().problems if "evaluator's records" in p]
        self.assertEqual(len(found), 1, r.checked().problems)
        self.assertIn("case.json", found[0])

    def test_the_agent_is_not_told_where_the_runs_lie(self):
        with patch.dict(os.environ, HIVE_EVAL_RUNS="/somewhere/runs"):
            self.assertFalse([k for k in run.agent_env() if k.startswith("HIVE_")])

    def test_a_reference_into_the_work_folder_is_invalid(self):
        r = done(self)
        refs = [{"file": "work/project/changes/approve-in-archived-club/idea.md"}]
        result = r.check(grade_file(r, refs=refs))
        self.assertEqual(result.verdict, "inconclusive", result.output)
        self.assertIn("can still change", result.output)


class ProcessesOfATurn(unittest.TestCase):
    """A turn whose end was never recorded blocks `turn` and `check` only while its own processes still run."""

    def lost(self, runner=None, started=None, group=None):
        r = done(self)
        state = r.state
        entry = state["turn_log"][-1]
        del entry["end"]
        entry.update(runner_pid=runner, runner_started=started)
        entry.pop("agent_pgid", None)
        entry.pop("agent_started", None)
        if group:
            entry.update(agent_pgid=group[0], agent_started=group[1])
        run.write_state(r.root, state)
        return r

    def sleeper(self, new_group=False):
        process = subprocess.Popen(["sleep", "30"], start_new_session=new_group)
        self.addCleanup(process.wait)
        self.addCleanup(process.kill)
        return process.pid

    def test_an_unrelated_process_under_the_recorded_id_does_not_block(self):
        pid = self.sleeper()
        r = self.lost(runner=pid, started="Thu Jan  1 00:00:00 1970")
        self.assertIsNone(r.turn(r.stream().finish("Done."), fresh=True, message=r.entry["prompt"]))
        self.assertNotIn("still run", str(r.refused))
        self.assertIn("never completed", str(r.refused))
        result = r.check(grade_file(r))
        self.assertEqual(result.verdict, "invalid", result.output)
        self.assertIn("never completed", result.output)

    def test_a_process_of_another_user_does_not_block(self):
        r = self.lost(runner=1, started="Thu Jan  1 00:00:00 1970")
        result = r.check(grade_file(r))
        self.assertEqual(result.verdict, "invalid", result.output)

    def test_an_unrelated_process_group_under_the_recorded_id_does_not_block(self):
        pid = self.sleeper(new_group=True)
        r = self.lost(group=(pid, "Thu Jan  1 00:00:00 1970"))
        result = r.check(grade_file(r))
        self.assertEqual(result.verdict, "invalid", result.output)

    def test_a_process_of_the_turn_that_still_runs_blocks(self):
        pid = self.sleeper(new_group=True)
        r = self.lost(group=(pid, run.process_start(pid)))
        result = r.check(grade_file(r))
        self.assertIsNone(result.verdict, result.output)
        self.assertIn("still run", result.output)
        r = self.lost(runner=pid, started=run.process_start(pid))
        self.assertIn("still run", r.check(grade_file(r)).output)

    def test_a_process_of_the_turn_is_recognized_from_a_shell_in_another_time_zone(self):
        pid = self.sleeper(new_group=True)
        with patch.dict(os.environ, TZ="UTC"):
            started = run.process_start(pid)
        r = self.lost(group=(pid, started))
        with patch.dict(os.environ, TZ="Asia/Tokyo"):
            result = r.check(grade_file(r))
        self.assertIsNone(result.verdict, result.output)
        self.assertIn("still run", result.output)

    def test_a_turn_records_the_start_of_its_runner(self):
        r = done(self)
        entry = r.state["turn_log"][-1]
        self.assertEqual(entry["runner_started"], run.process_start(os.getpid()))


if __name__ == "__main__":
    unittest.main()
