"""`evals/prepare.py`: a recorded run prepared for a grader who sees only its evidence and the requirements, and the
grader's file put back for `run.py check` with the expected output that applied when the folder was prepared."""

import io
import json
import os
import re
import shlex
import shutil
import tempfile
import unittest
from unittest.mock import patch

import calibration as cal
from evals import prepare
from synthetic import Stream, SyntheticRun, copy_catalogs, edit_case, grade_file
from test_eval_grades import done

REQUIREMENT = {"spec": "specs/skills/fix.md", "requirement": "A defect is corrected only against established behavior"}


def read(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        return f.read()


class PreparedRun(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.folder = os.path.join(self.tmp, "g1")

    def grade(self, r):
        """What a grader writes into the folder: outcomes, explanations and references that make the run pass."""
        with open(grade_file(r), encoding="utf-8") as f:
            given = json.load(f)["assertion_results"]
        path = os.path.join(self.folder, "grades.json")
        data = json.loads(read(path))
        data["assertion_results"] = given
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f)
        return read(path)

    def test_the_grades_of_the_folder_count_for_the_run(self):
        r = done(self)
        prepare.prepare(r.root, self.folder, [REQUIREMENT])
        written = self.grade(r)
        path, changed = prepare.submit(r.root, self.folder)
        self.assertEqual(changed, [])
        self.assertEqual(read(os.path.join(self.folder, "grades.json")), written, "the grader's file is unchanged")
        copy = json.loads(read(path))
        self.assertEqual((copy["run"], copy["expected_output"]), (r.state["run_id"], r.entry["expected_output"]))
        result = r.check(path)
        self.assertEqual(result.verdict, "passed", result.output)
        self.assertNotRegex(result.output, r"invalid|does not count")

    def test_the_commands_as_documented(self):
        r = done(self)
        given = "%s#%s" % (REQUIREMENT["spec"], REQUIREMENT["requirement"])
        with patch.dict(os.environ, HIVE_EVAL_RUNS=r.tmp), patch("sys.stdout", new_callable=io.StringIO) as out:
            self.assertEqual(prepare.main(["run", r.name, self.folder, "--requirement", given]), 0)
            self.grade(r)
            self.assertEqual(prepare.main(["submit", r.name, self.folder]), 0)
        command = shlex.split(out.getvalue().splitlines()[-1])
        self.assertEqual(command[:4], ["python3", "evals/run.py", "check", r.name])
        self.assertEqual(r.check(command[5]).verdict, "passed")

    def test_no_earlier_judgment_and_nothing_of_the_case_reaches_the_folder(self):
        r = done(self)
        r.check(grade_file(r))                  # an earlier result
        prepared, _ = r.prepare_grades()        # and its grades taken over by the runner
        self.assertTrue(any(g["outcome"] for g in json.loads(read(prepared))["assertion_results"]))
        self.assertTrue(os.path.isdir(os.path.join(r.root, "results")))
        prepare.prepare(r.root, self.folder, [REQUIREMENT])
        self.assertEqual(sorted(os.listdir(self.folder)), ["grades.json", "grading.md", "msg1.md", "observations.json",
                                                           "out1.jsonl", "prompt1.md", "requirements.md", "snapshots"])
        grades = json.loads(read(os.path.join(self.folder, "grades.json")))
        self.assertEqual(set(grades), {"run", "assertion_results"})
        self.assertEqual(grades["run"], "g1")
        self.assertEqual({g["outcome"] for g in grades["assertion_results"]}, {None})
        hidden = [r.entry["expected_output"], r.state["run_id"]] + ([r.entry["user"]] if r.entry.get("user") else [])
        for base, _, names in os.walk(self.folder):
            for name in names:
                text = read(os.path.join(base, name))
                for value in hidden:
                    self.assertNotIn(value, text, os.path.join(base, name))

    def test_an_expected_output_changed_after_the_preparation_still_voids_the_grades(self):
        copy = copy_catalogs(self)
        r = done(self)
        then = r.entry["expected_output"]
        prepare.prepare(r.root, self.folder, [REQUIREMENT])
        self.grade(r)
        edit_case(copy, "fix", "unclear-expected-behavior",
                  lambda e: e.__setitem__("expected_output", e["expected_output"] + " The user is asked once."))
        path, _ = prepare.submit(r.root, self.folder)
        self.assertEqual(json.loads(read(path))["expected_output"], then, "the value of the preparation, not today's")
        result = r.check(path)
        self.assertNotEqual(result.verdict, "passed")
        self.assertIn("expected_output differs from the case", result.output)

    def test_a_folder_prepared_for_the_kept_case(self):
        r = done(self)
        record = prepare.prepare(r.root, self.folder, [REQUIREMENT], kept=True)
        self.assertTrue(record["kept"])
        self.grade(r)
        path, _ = prepare.submit(r.root, self.folder)
        self.assertEqual(r.check(path, kept=True).verdict, "passed")

    def test_the_requirements_are_taken_whole_and_word_for_word(self):
        r = done(self)
        prepare.prepare(r.root, self.folder, [REQUIREMENT])
        living = read(os.path.join(prepare.REPO, REQUIREMENT["spec"]))
        whole = re.search(r"### Requirement: %s(?: \[REQ-\w{12}\])?\n.*?(?=\n### )" % re.escape(REQUIREMENT["requirement"]), living,
                          re.S).group(0)
        self.assertIn(whole.rstrip("\n") + "\n", read(os.path.join(self.folder, "requirements.md")))
        self.assertEqual(prepare.named("specs/skills/fix.md#" + REQUIREMENT["requirement"]), REQUIREMENT)

    def test_a_requirement_with_an_id_is_found_by_its_name(self):
        """Requirements are named by specification and name. The ID in the heading is no part of the name."""
        repo = os.path.join(self.tmp, "repo")
        os.makedirs(os.path.join(repo, "specs"))
        whole = ("### Requirement: Order cancellation [REQ-4F8N2R6D7W3K]\nThe system SHALL x.\n\n"
                 "#### Scenario: In time [SCN-4F8N2R6D7W3K]\n- **WHEN** x\n- **THEN** y\n")
        with open(os.path.join(repo, "specs", "orders.md"), "w", encoding="utf-8") as f:
            f.write("# Orders [SPEC-4F8N2R6D7W3K]\n\n## Purpose\nx\n\n## Requirements\n\n" + whole)
        text = prepare.requirements([prepare.named("specs/orders.md#Order cancellation")], repo)
        self.assertTrue(text.endswith(whole), text)
        with self.assertRaises(SystemExit):
            prepare.requirements([prepare.named("specs/orders.md#Order cancellation [REQ-4F8N2R6D7W3K]")], repo)

    def test_a_requirement_of_a_pending_change_is_taken_as_the_change_leaves_it(self):
        """Behavior that is not consolidated is judged by the requirement that asks for it; once the change is closed,
        the same name leads to the living specification."""
        repo = os.path.join(self.tmp, "repo")
        delta = os.path.join(repo, "changes", "refunds", "specs", "orders.md")
        os.makedirs(os.path.dirname(delta))
        os.makedirs(os.path.join(repo, "specs"))
        kept = ("### Requirement: Order cancellation [REQ-4F8N2R6D7W3K]\nThe system SHALL x.\n\n"
                "#### Scenario: In time [SCN-4F8N2R6D7W3K]\n- **WHEN** x\n- **THEN** y\n")
        added = ("### Requirement: Refund [REQ-7M2C9X4H6T8Q]\nThe system SHALL pay back.\n\n"
                 "#### Scenario: Paid [SCN-7M2C9X4H6T8Q]\n- **WHEN** x\n- **THEN** y\n")
        living = os.path.join(repo, "specs", "orders.md")
        with open(living, "w", encoding="utf-8") as f:
            f.write("# Orders [SPEC-4F8N2R6D7W3K]\n\n## Purpose\nx\n\n## Requirements\n\n" + kept)
        with open(delta, "w", encoding="utf-8") as f:
            f.write("# Orders [SPEC-4F8N2R6D7W3K]\n\n## ADDED Requirements\n\n" + added.replace(
                "[REQ-7M2C9X4H6T8Q]", "[DELTA-7M2C9X4H6T8Q]\n**Creates:** REQ-7M2C9X4H6T8Q\n", 1))
        wanted = [dict(prepare.named("specs/orders.md#Refund"), change="refunds")]
        with self.assertRaises(SystemExit):
            prepare.requirements([prepare.named("specs/orders.md#Refund")], repo)
        text = prepare.requirements(wanted, repo)
        self.assertTrue(text.rstrip("\n").endswith(added.rstrip("\n")), text)
        self.assertNotIn("Order cancellation", text)
        shutil.rmtree(os.path.join(repo, "changes"))
        with self.assertRaises(SystemExit):
            prepare.requirements(wanted, repo)
        with open(living, "a", encoding="utf-8") as f:
            f.write("\n" + added)
        self.assertTrue(prepare.requirements(wanted, repo).rstrip("\n").endswith(added.rstrip("\n")))

    def test_what_is_refused(self):
        r = done(self)
        for folder, wanted in ((os.path.join(r.root, "inside"), [REQUIREMENT]), (self.folder, []),
                               (self.folder, [dict(REQUIREMENT, requirement="No such requirement")])):
            with self.subTest(folder=folder, wanted=wanted), self.assertRaises(SystemExit):
                prepare.prepare(r.root, folder, wanted)
        with self.assertRaises(SystemExit):
            prepare.named("specs/skills/fix.md")
        prepare.prepare(r.root, self.folder, [REQUIREMENT])
        other = os.path.join(self.tmp, "elsewhere", "g1")
        with self.assertRaises(SystemExit):
            prepare.prepare(r.root, other, [REQUIREMENT])          # a second folder of the same name
        path = os.path.join(self.folder, "grades.json")
        original = read(path)
        for change in (lambda g: g.update(expected_output="Something."), lambda g: g.update(run="g2")):
            data = json.loads(original)
            change(data)
            with open(path, "w", encoding="utf-8") as f:
                json.dump(data, f)
            with self.subTest(change=data), self.assertRaises(SystemExit):
                prepare.submit(r.root, self.folder)

    def test_a_changed_requirement_or_guide_is_reported_on_submission(self):
        r = done(self)
        prepare.prepare(r.root, self.folder, [REQUIREMENT])
        with open(os.path.join(self.folder, "requirements.md"), "a", encoding="utf-8") as f:
            f.write("A requirement of the grader's own.\n")
        self.assertEqual(prepare.submit(r.root, self.folder)[1], ["requirements.md"])

    def test_the_user_message_of_each_turn_is_given_word_for_word(self):
        """A conversation of two turns, in a case with a brief for the simulated user that the grader never gets."""
        r = SyntheticRun(self, "specify", "unconfirmed-assumption")
        r.turn(r.stream().finish("Which of the two do you mean?"))
        r.turn(r.stream().finish("Recorded."), message="The second one, and keep it small.")
        self.assertEqual(len(r.state["turn_log"]), 2)
        record = prepare.prepare(r.root, self.folder, [REQUIREMENT])
        sent = [t["message"] for t in r.state["turn_log"]]
        self.assertEqual(sent[1], "The second one, and keep it small.")
        self.assertIn(r.entry["prompt"], sent[0])
        for number, message in enumerate(sent, 1):
            self.assertEqual(read(os.path.join(self.folder, "prompt%d.md" % number)), message)
        self.assertEqual(sorted(record["prompts"]), ["prompt1.md", "prompt2.md"])
        self.assertTrue(r.entry.get("user"), "the case has a brief for the simulated user")
        for base, _, names in os.walk(self.folder):
            for name in names:
                text = read(os.path.join(base, name))
                for hidden in (r.entry["user"], r.entry["expected_output"]):
                    self.assertNotIn(hidden, text, os.path.join(base, name))

    def test_a_changed_user_message_is_reported_on_submission(self):
        r = done(self)
        prepare.prepare(r.root, self.folder, [REQUIREMENT])
        with open(os.path.join(self.folder, "prompt1.md"), "a", encoding="utf-8") as f:
            f.write(" And explain it to me.")
        self.assertEqual(prepare.submit(r.root, self.folder)[1], ["prompt1.md"])

    def test_a_user_message_is_no_evidence_a_reference_may_lead_to(self):
        r = done(self)
        prepare.prepare(r.root, self.folder, [REQUIREMENT])
        path = os.path.join(self.folder, "grades.json")
        self.grade(r)
        data = json.loads(read(path))
        first = data["assertion_results"][0]
        first["refs"] = first["refs"] + [{"file": "prompt1.md", "quote": read(os.path.join(self.folder,
                                                                                            "prompt1.md"))[:20]}]
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f)
        copy, _ = prepare.submit(r.root, self.folder)
        result = r.check(copy)
        self.assertNotEqual(result.verdict, "passed", result.output)
        self.assertIn("prompt1.md", result.output)

    def test_the_session_examination_works_on_the_folder(self):
        r = done(self)
        prepare.prepare(r.root, self.folder, [REQUIREMENT])
        folder = os.path.realpath(self.folder)
        record = os.path.join(r.root, "prepared", "g1.json")
        log = os.path.join(self.tmp, "session.jsonl")
        for outside, invalid in ((None, 0), (os.path.join(r.root, "case.json"), 1)):
            s = Stream("session-1", "none")
            s.records[0].update(cwd=folder, model="a-model")
            s.read(os.path.join(folder, "msg1.md"), "text")
            if outside:
                s.read(outside, "{}")
            s.write(os.path.join(folder, "grades.json"), "{}")
            with open(log, "w", encoding="utf-8") as f:
                f.write(s.finish("Graded.").dump())
            found = cal.session(log, folder, record)
            with self.subTest(outside=outside):
                self.assertEqual(len(found.invalid), invalid, found.invalid)


if __name__ == "__main__":
    unittest.main()
