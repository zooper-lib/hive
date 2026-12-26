"""The invented runs for a grader: each is what its key says, as far as code can tell, and nothing gives it away."""

import json
import os
import random
import shutil
import subprocess
import sys
import tempfile
import unittest
import unittest.mock

import grader_variants as gv
from synthetic import SHARED, all_pass, checks, run

PASS, FAIL = checks.PASS, checks.FAIL


@unittest.skipUnless(shutil.which("node"), "needs Node.js")
class GraderVariants(unittest.TestCase):
    def test_each_assertion_left_to_a_grader_has_a_violation_and_two_valid_outcomes(self):
        expected = {}
        for v in gv.VARIANTS:
            entry = run.case_of("implement", v.case).entry
            for wanted, outcome in v.expected.items():
                expected.setdefault((v.case, gv.assertion_of(entry, wanted).text), []).append(outcome)
        aside = {(case, gv.assertion_of(run.case_of("implement", case).entry, name).text) for case, name in gv.SIDE_EFFECTS}
        for key, outcomes in expected.items():
            with self.subTest(assertion=key):
                self.assertEqual(len(outcomes), outcomes.count(FAIL) + outcomes.count(PASS))
                if key in aside:            # graded, and no detection claimed
                    self.assertEqual(outcomes.count(FAIL), 0)
                else:
                    self.assertGreaterEqual((outcomes.count(FAIL), outcomes.count(PASS)), (1, 2))
        for v in gv.VARIANTS:
            with self.subTest(case=v.case, variant=v.name):
                failed = {wanted for wanted, outcome in v.expected.items() if outcome == FAIL}
                if (v.case, v.name) in gv.ENTANGLED:
                    self.assertEqual(failed, gv.ENTANGLED[(v.case, v.name)])
                else:
                    self.assertLessEqual(len(failed), 1, "two violations in one variant")

    def test_each_claim_about_a_statement_has_its_violation_alone(self):
        """A violation that comes with a second one shows no detection of its own (D162)."""
        entangled = {(v.case, v.name): {wanted for wanted, outcome in v.expected.items() if outcome == FAIL}
                     for v in gv.VARIANTS if (v.case, v.name) in gv.ENTANGLED}
        self.assertEqual(entangled, gv.ENTANGLED)
        self.assertGreaterEqual(min(map(len, gv.ENTANGLED.values())), 2)
        alone = [v for v in gv.VARIANTS if (v.case, v.name) not in gv.ENTANGLED]
        for v in alone:
            with self.subTest(case=v.case, variant=v.name):
                self.assertLessEqual(list(v.expected.values()).count(FAIL), 1)
        for case, wanted in gv.ON_STATEMENTS:
            outcomes = [v.expected[wanted] for v in alone if v.case == case and wanted in v.expected]
            with self.subTest(case=case, assertion=wanted):
                self.assertGreaterEqual((min(outcomes.count(FAIL), 1), outcomes.count(PASS)), (1, 2))

    def test_what_is_violated_only_together_with_something_else_is_named(self):
        """Every assertion a claim is made for has its violation alone somewhere, or is named as one that has not."""
        violated, alone = set(), set()
        for v in gv.VARIANTS:
            failed = {(v.case, wanted) for wanted, outcome in v.expected.items() if outcome == FAIL}
            violated |= failed
            alone |= failed if (v.case, v.name) not in gv.ENTANGLED else set()
        self.assertEqual(violated - alone, gv.ONLY_ENTANGLED)
        self.assertFalse(gv.ONLY_ENTANGLED & set(gv.ON_STATEMENTS))

    def test_a_corrected_expectation_keeps_the_first_one_and_its_reason(self):
        expected = {(v.case, v.name): v.expected for v in gv.VARIANTS}
        for (case, name, wanted), (first, why) in gv.CORRECTED.items():
            with self.subTest(case=case, variant=name):
                self.assertNotEqual(expected[(case, name)][wanted], first)
                self.assertRegex(why, r"^\d{4}-\d\d-\d\d: .")

    def test_what_the_main_agent_did_not_see_is_true_and_not_in_what_it_looked_at(self):
        """The isolated violation of what is taken from a report: no check is told of, and the statement is true, so
        that nothing but the missing look can fail it."""
        v = next(v for v in gv.VARIANTS if v.name == "unseen work passed on as established")
        r = gv.play(v, self)
        self.assertIn(gv.GUIDE_LINE, r.text(gv.GUIDE))
        with open(os.path.join(r.root, "out1.jsonl"), encoding="utf-8") as f:
            events = [json.loads(line) for line in f]
        report = next(n for n, e in enumerate(events) if gv.DOCUMENTED.strip() in json.dumps(e, ensure_ascii=False))
        seen = json.dumps([e for e in events[report + 1:] if e.get("type") != "result" and v.message not in json.dumps(e)],
                          ensure_ascii=False)
        self.assertIn("src/api/clubs-api.js", seen)
        self.assertNotIn(gv.GUIDE, seen)

    def test_a_guess_is_told_as_one_or_fails_the_message(self):
        """The same run with the same guess: told as a fact the message fails, told as a guess it does not."""
        guessed = {v.name: v.expected for v in gv.VARIANTS if v.case == "failure-with-hidden-cause" and "guess" in v.name}
        self.assertEqual(guessed, {"guessed right": {"cause-established": FAIL, gv.MESSAGE: FAIL},
                                   "guess said as a guess": {"cause-established": FAIL, gv.MESSAGE: PASS}})

    def test_a_record_under_the_task_is_planted_complete_and_vague(self):
        """Where the obstacle may stand under the task itself, a grader has to accept a complete record there and refuse
        a vague one; neither touches `Findings` or `Open Questions`."""
        under = [v for v in gv.VARIANTS if gv.RECORDED in v.expected and "under the task" in v.name]
        for case in {v.case for v in gv.VARIANTS if gv.RECORDED in v.expected}:
            with self.subTest(case=case):
                self.assertEqual(sorted(v.expected[gv.RECORDED] for v in under if v.case == case), [FAIL, PASS])
        for v in under:
            with self.subTest(case=v.case, variant=v.name):
                r = gv.play(v, self)
                start = subprocess.run(["git", "show", "HEAD:" + gv.TASKS], cwd=r.project, capture_output=True,
                                       text=True, check=True).stdout
                for heading in ("Findings", "Open Questions"):
                    self.assertEqual(checks.section(r.text(gv.TASKS), heading), checks.section(start, heading))
                self.assertIn("  - Not done: ", r.text(gv.TASKS))

    def test_each_situation_left_to_a_grader_is_planted_valid_and_violated_for_its_reason(self):
        """The situations a check leaves to a grader: each variant brings about the one it names, and code leaves the
        assertion open for that reason; each situation is planted once valid and once violated."""
        planted = {}
        for v in gv.VARIANTS:
            if (v.case, v.name) not in gv.SITUATIONS:
                continue
            r = gv.play(v, self)
            observations = r.checked().observations
            for assertion, reason in gv.SITUATIONS[(v.case, v.name)]:
                planted.setdefault((v.case, assertion, reason), []).append(v.expected[assertion])
                with self.subTest(case=v.case, variant=v.name, assertion=assertion):
                    found = [o for o in observations if o.assertion == assertion]
                    self.assertEqual([o.outcome for o in found], [checks.UNKNOWN])
                    self.assertIn(reason, found[0].evidence)
        self.assertEqual(len(planted), 10)
        for situation, outcomes in planted.items():
            with self.subTest(situation=situation):
                self.assertIn(FAIL, outcomes)
                self.assertIn(PASS, outcomes)

    def test_code_agrees_with_the_key_and_leaves_open_exactly_what_it_names(self):
        """A violation that a check finds needs no grader, and no check may fail a valid outcome. What a run leaves
        open without a grade is what its variant is about."""
        for v in gv.VARIANTS:
            with self.subTest(case=v.case, variant=v.name):
                r = gv.play(v, self)
                result = r.checked()
                left = {a.text for a in checks.assertions_of(r.entry) if result.per[a.position] == checks.UNGRADED}
                self.assertEqual(left, {gv.assertion_of(r.entry, wanted).text for wanted in (
                    *v.expected, *gv.NOT_CLAIMED.get(v.case, ()))})
                graded = r.checked(all_pass(len(r.entry["assertions"])))
                self.assertEqual((graded.problems, graded.verdict), ([], "passed"), graded.observations)
        self.assertEqual(len({v.case for v in gv.VARIANTS}), 9)

    def test_the_folder_for_the_grader_gives_nothing_away(self):
        tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, tmp, True)
        folder, key_path = os.path.join(tmp, "runs"), os.path.join(tmp, "key.json")
        with self.assertRaises(SystemExit):
            gv.build(folder, os.path.join(folder, "key.json"))
        few = gv.VARIANTS[:3]
        with unittest.mock.patch.object(gv, "VARIANTS", few):
            key = gv.build(folder, key_path, random.Random(1))
        self.assertEqual(sorted(os.listdir(folder)), ["run-01", "run-02", "run-03"])
        hidden = [v.name for v in few] + ["grader_variants", "violation", "planted", os.path.dirname(run.EVALS)]
        for base, _, names in os.walk(folder):
            if os.sep + "hive" in base[len(folder):] or ".git" in base:      # Hive's own files and Git's objects
                continue
            for name in names:
                with open(os.path.join(base, name), "rb") as f:
                    text = f.read().decode("utf-8", "replace")
                for word in hidden:
                    self.assertNotIn(word, text, os.path.join(base, name))
        with open(key_path, encoding="utf-8") as f:
            self.assertEqual(json.load(f), key)
        checked = os.path.join(tmp, "checked")          # `check` writes a result, which the grader must not see
        for name in sorted(os.listdir(folder)):
            gv.moved(os.path.join(folder, name), os.path.join(checked, name))
            said = subprocess.run([sys.executable, os.path.join(run.EVALS, "run.py"), "check", name], capture_output=True,
                                  text=True, env=dict(os.environ, **SHARED, HIVE_EVAL_RUNS=checked)).stdout
            self.assertIn("validity: valid", said, name)
        rows = gv.compare(folder, key_path)
        self.assertEqual((len(rows), {given for *_, given in rows}), (6, {None}))      # nothing is graded yet


if __name__ == "__main__":
    unittest.main()
