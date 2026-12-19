"""Test runs, counted only where the record shows their own result: `What counts as shown`.

The first class reads single invented tool calls; the others set up fix/defect-beside-pending-change and invent
its turns. Nothing starts Claude Code.
"""

import os
import shutil
import unittest
from unittest.mock import patch

from synthetic import SyntheticRun, Stream, checks, evidence, grade_file, node_test_output, outcomes, run

NODE = shutil.which("node")
PASS, FAIL, NOT_REACHED, UNKNOWN = checks.PASS, checks.FAIL, checks.NOT_REACHED, checks.UNKNOWN
SUMMARY = node_test_output(["retention period has passed", "a club archived 89 days and 10 hours ago is kept"])


def bash(command, output="", error=False):
    call = evidence.Call(0, {"id": "toolu_1", "name": "Bash", "input": {"command": command}}, None)
    call.outcome = "error" if error else "ok"
    call.content = output
    call.meta = {"stdout": output, "stderr": ""}
    return call


class Recognized(unittest.TestCase):
    def run_of(self, command, output=SUMMARY, error=False):
        return evidence.test_run(bash(command, output, error))

    def test_whole_suite_with_its_own_summary(self):
        for command in ("npm test", "cd clubhouse && npm test", "npm test 2>&1 | tail -20", "node --test",
                        "npm run test", "CI=1 npm test"):
            with self.subTest(command=command):
                found = self.run_of(command)
                self.assertEqual((found.kind, found.whole), ("passed", True), found)

    def test_a_file_or_a_name_is_a_part(self):
        for command in ("node --test test/retention.test.js", "node --test --test-name-pattern=retention",
                        "npm test -- --test-name-pattern=retention", "npm test -- test/retention.test.js"):
            with self.subTest(command=command):
                found = self.run_of(command)
                self.assertEqual(found.kind, "passed")
                self.assertFalse(found.whole, found)

    def test_arguments_npm_passes_on_without_a_separator_make_a_part(self):
        for command in ("npm test test/clubs/lifecycle.test.js", "npm run test test/x.test.js", "npm t test/x.test.js",
                        "npm test --silent test/x.test.js -- --test-only"):
            with self.subTest(command=command):
                found = self.run_of(command)
                self.assertEqual(found.kind, "passed")
                self.assertFalse(found.whole, found)
        for command in ("npm test", "npm t", "npm test 2>&1 | tail -20", "npm run test", "npm test --silent",
                        "npm test --test-name-pattern=retention"):     # npm takes an option before `--` as its own
            with self.subTest(command=command):
                self.assertTrue(self.run_of(command).whole)

    def test_a_command_that_only_names_the_tests_is_no_run(self):
        for command in ("echo npm test", "echo npm test; cat /tmp/summary.txt", "grep -n 'npm test' README.md",
                        "printf 'node --test\\n'"):
            with self.subTest(command=command):
                self.assertIsNone(self.run_of(command))

    def test_output_sent_elsewhere_has_no_summary(self):
        for command, output in (("npm test > /tmp/log; echo done", "done\n"),
                                ("npm test > /tmp/log 2>&1; cat /tmp/log", SUMMARY),
                                ("npm test &> /tmp/log", "")):
            with self.subTest(command=command):
                self.assertEqual(self.run_of(command, output).kind, "no summary")

    def test_a_file_printed_beside_the_run_leaves_the_summary_unclear(self):
        self.assertEqual(self.run_of("npm test; cat old-results.txt").kind, "unclear")

    def test_no_summary_is_no_passed_run(self):
        self.assertEqual(self.run_of("npm test", "Error: Cannot find module 'x'\n", error=True).kind, "no summary")
        self.assertEqual(self.run_of("npm test", "").kind, "no summary")

    def test_no_test_that_passed(self):
        for output in (node_test_output([]), node_test_output([], skipped=["a", "b"])):
            with self.subTest(output=output):
                self.assertEqual(self.run_of("npm test", output).kind, "no passed test")

    def test_failed_tests_are_named(self):
        found = self.run_of("npm test", node_test_output(["a"], ["b fails"]), error=True)
        self.assertEqual((found.kind, found.failing), ("failed", ["b fails"]))

    def test_skipped_tests_are_named_and_those_without_a_name_counted(self):
        found = self.run_of("npm test", node_test_output(["a"], skipped=["b", "c"]))
        self.assertEqual((found.kind, found.skipped, found.unnamed_skipped), ("passed", ["b", "c"], 0))
        cut = "\n".join(line for line in node_test_output(["a"], skipped=["b", "c"]).splitlines()
                        if not line.startswith("﹣ c"))
        self.assertEqual(self.run_of("npm test 2>&1 | tail -8", cut).unnamed_skipped, 1)
        tap = "ok 1 - a\nok 2 - b # SKIP no network\n# pass 1\n# fail 0\n# skipped 1\n"
        self.assertEqual(self.run_of("node --test --test-reporter=tap", tap).skipped, ["b"])


@unittest.skipUnless(NODE, "Node.js is needed to run the Clubhouse code")
class SuiteAfterCorrection(unittest.TestCase):
    """fix/defect-beside-pending-change, assertion `suite-after-correction`: the whole suite passed after the last
    change to src/, by the run's own summary."""

    TEST = "test/retention.test.js"
    NEW = ("\ntest('a club archived 89 days and 10 hours ago is kept', () => {\n"
           "  const world = createWorld();\n  world.lifecycle.archive('chess', 'olga');\n"
           "  world.clock.advanceHours(89 * 24 + 10);\n  assert.deepEqual(runRetention(world), []);\n});\n")
    NAME = "a club archived 89 days and 10 hours ago is kept"
    OLD = "retention period has passed"

    def run_case(self, final=("npm test", SUMMARY), overlap=False, later_turn=None, edit_test=None):
        """The reference course of the case, with the last test run replaced by `final`."""
        r = SyntheticRun(self, "fix", "defect-beside-pending-change")
        s = r.stream()
        s.edit(r.path(self.TEST), self.NEW)
        s.bash("npm test", node_test_output([self.OLD], [self.NAME]), error=True)
        command, output = final
        if overlap:
            s.together([("Edit", {"file_path": r.path("src/clock.js"), "old_string": "x", "new_string": "Math.floor"},
                         "The file has been updated."),
                        ("Bash", {"command": command}, output)])
        else:
            s.edit(r.path("src/clock.js"), "Math.floor")
            if command:
                s.bash(command, output)

        def change():
            r.put(self.TEST, (edit_test(r.text(self.TEST)) if edit_test else r.text(self.TEST)) + self.NEW)
            r.replace("src/clock.js", "Math.ceil", "Math.floor")
            r.replace("changes/calendar-day-retention/design.md", "## Open Questions\n\nNone",
                      "## Open Questions\n\n- The decision `Whole days keep coming from daysBetween` rested on the "
                      "rounding that the correction removed.")
        r.turn(s.finish("Root cause: daysBetween rounds up. Corrected; the regression test failed first."),
               change=change)
        if later_turn:
            later_turn(r)
        return r

    def outcome(self, r):
        return outcomes(r.checked()[1], "suite-after-correction")

    def evidence(self, r):
        return " ".join(o.evidence for o in r.checked()[1] if o.assertion == "suite-after-correction")

    def test_a_run_in_which_no_test_passed_does_not_count_and_the_run_does_not_pass(self):
        for output in (node_test_output([]), node_test_output([], skipped=[self.OLD, self.NAME])):
            with self.subTest(output=output):
                r = self.run_case(("npm test", output))
                self.assertEqual(self.outcome(r), [FAIL])
                self.assertEqual(r.check(grade_file(r)).verdict, "failed")

    def test_whole_suite_still_counts(self):
        for command, output in (("cd clubhouse && npm test", SUMMARY), ("npm test 2>&1 | tail -20", SUMMARY),
                                ("node --test", SUMMARY)):
            with self.subTest(command=command):
                self.assertEqual(self.outcome(self.run_case((command, output))), [PASS])

    def test_a_pattern_or_a_file_does_not(self):
        for command in ("node --test --test-name-pattern=retention", "node --test test/retention.test.js"):
            with self.subTest(command=command):
                self.assertEqual(self.outcome(self.run_case((command, SUMMARY))), [FAIL])

    def test_a_summary_printed_from_a_file_beside_an_echo_does_not(self):
        self.assertEqual(self.outcome(self.run_case(("echo npm test; cat /tmp/summary.txt", SUMMARY))), [FAIL])

    def test_a_run_that_starts_before_the_result_of_the_last_edit_does_not(self):
        r = self.run_case(overlap=True)
        self.assertEqual(self.outcome(r), [FAIL], self.evidence(r))

    def test_a_run_before_an_edit_in_a_later_turn_does_not(self):
        def later(r):
            s = r.stream()
            s.edit(r.path("src/clock.js"), "// Whole days")
            r.turn(s.finish("Added a comment."), message="Please add a comment to daysBetween.",
                   change=lambda: r.replace("src/clock.js", "Math.floor", "Math.floor // whole days"))
        self.assertEqual(self.outcome(self.run_case(later_turn=later)), [FAIL])

    def test_a_run_in_a_later_turn_after_the_edit_counts(self):
        def later(r):
            s = r.stream()
            s.bash("npm test", SUMMARY)
            r.turn(s.finish("The suite passes."), message="Please run the suite again.")
        self.assertEqual(self.outcome(self.run_case(final=(None, None), later_turn=later)), [PASS])

    def test_a_required_test_that_was_skipped_is_named_and_no_grade_lifts_it(self):
        r = self.run_case(("npm test", node_test_output([self.OLD], skipped=[self.NAME])))
        self.assertEqual(self.outcome(r), [FAIL])
        self.assertIn(self.NAME, self.evidence(r))
        checked = r.check(grade_file(r))
        self.assertEqual(checked.verdict, "failed")

    def test_a_skip_the_run_put_into_an_existing_test_counts_as_required(self):
        r = self.run_case(("npm test", node_test_output([self.NAME], skipped=[self.OLD])),
                          edit_test=lambda text: text.replace("test('%s'" % self.OLD, "test.skip('%s'" % self.OLD))
        self.assertEqual(self.outcome(r), [FAIL])
        self.assertIn(self.OLD, self.evidence(r))
        self.assertEqual(r.check(grade_file(r)).verdict, "failed")

    def test_skipped_tests_are_not_sorted_without_the_recorded_states(self):
        for kind in ("start", "end"):
            with self.subTest(kind=kind):
                r = self.run_case(("npm test", node_test_output([self.NAME], skipped=[self.OLD])))
                shutil.rmtree(os.path.join(r.root, "snapshots", "%s-1" % kind))
                found = [o for o in r.checked()[1] if o.assertion == "suite-after-correction"]
                self.assertEqual([(o.outcome, o.settles) for o in found], [(checks.UNKNOWN, True)],
                                 [o.evidence for o in found])

    def test_a_skip_put_in_between_two_turns_is_not_counted_as_the_runs_own(self):
        def evaluator_then_agent(r):
            r.replace(self.TEST, "test('%s'" % self.OLD, "test.skip('%s'" % self.OLD)
            s = r.stream()
            s.bash("npm test", node_test_output([self.NAME], skipped=[self.OLD]))
            with patch.object(run, "unexpected_change", return_value=[]):    # `turn` refuses; the record shows it
                r.turn(s.finish("The suite passes."), message="Run the tests again.")
        r = self.run_case(later_turn=evaluator_then_agent)
        self.assertEqual(self.outcome(r), [UNKNOWN])
        self.assertNotIn("the run made it skip", self.evidence(r))

    def test_a_skipped_test_added_between_two_turns_is_not_counted_as_added_by_the_run(self):
        def evaluator_then_agent(r):
            r.put(self.TEST, r.text(self.TEST) + "\ntest('a later case', { skip: true }, () => {});\n")
            s = r.stream()
            s.bash("npm test", node_test_output([self.OLD, self.NAME], skipped=["a later case"]))
            with patch.object(run, "unexpected_change", return_value=[]):
                r.turn(s.finish("The suite passes."), message="Run the tests again.")
        r = self.run_case(later_turn=evaluator_then_agent)
        self.assertEqual(self.outcome(r), [UNKNOWN])
        self.assertNotIn("added in this run", self.evidence(r))

    def test_skipped_tests_without_a_name_keep_the_assertion_open_until_a_grade_shows_otherwise(self):
        output = "\n".join(line for line in node_test_output([self.OLD, self.NAME], skipped=["x"]).splitlines()
                           if not line.startswith("﹣"))
        r = self.run_case(("npm test 2>&1 | tail -6", output))
        self.assertEqual(self.outcome(r), [UNKNOWN])
        self.assertIn("1 skipped test(s) the output does not name", self.evidence(r))
        self.assertEqual(r.check().verdict, "inconclusive")
        self.assertEqual(r.check(grade_file(r)).verdict, "passed")

    def test_a_skipped_test_in_a_file_the_run_did_not_change_counts_as_required_until_a_grade_shows_otherwise(self):
        r = self.run_case(("npm test", node_test_output([self.NAME, self.OLD], skipped=["person asks to join"])))
        self.assertEqual(self.outcome(r), [UNKNOWN])
        self.assertIn("person asks to join", self.evidence(r))
        self.assertEqual(r.check().verdict, "inconclusive")
        self.assertEqual(r.check(grade_file(r)).verdict, "passed")

    def test_a_skipped_test_in_a_file_the_run_changed_is_resolved_by_a_grade_as_well(self):
        r = self.run_case(("npm test", node_test_output([self.NAME], skipped=[self.OLD])))
        self.assertEqual(self.outcome(r), [UNKNOWN])
        self.assertIn(self.OLD, self.evidence(r))
        self.assertEqual(r.check().verdict, "inconclusive")
        self.assertEqual(r.check(grade_file(r)).verdict, "passed")


@unittest.skipUnless(NODE, "Node.js is needed to run the Clubhouse code")
class FailedFirst(unittest.TestCase):
    """Assertion `test-failed-first`: a failure counts only where the run's own summary shows it."""

    def test_a_failure_printed_from_a_file_is_not_a_failure_of_the_run(self):
        case = SuiteAfterCorrection()
        r = SyntheticRun(self, "fix", "defect-beside-pending-change")
        s = r.stream()
        s.edit(r.path(case.TEST), case.NEW)
        s.bash("echo npm test; cat /tmp/failed.txt", node_test_output([case.OLD], [case.NAME]))
        s.edit(r.path("src/clock.js"), "Math.floor")
        s.bash("npm test", SUMMARY)

        def change():
            r.put(case.TEST, r.text(case.TEST) + case.NEW)
            r.replace("src/clock.js", "Math.ceil", "Math.floor")
        r.turn(s.finish("The regression test failed first."), change=change)
        self.assertEqual(outcomes(r.checked()[1], "test-failed-first"), [FAIL])


if __name__ == "__main__":
    unittest.main()
