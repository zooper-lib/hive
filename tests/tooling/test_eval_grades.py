"""Grades and the evidence they refer to: what `run.py check` accepts from a grader, and what it refuses.

Every test sets a real case up and invents its turn; nothing starts Claude Code.
"""

import json
import os
import re
import shutil
import unittest
from unittest.mock import patch

from synthetic import SyntheticRun, checks, grade_file, run

IDEA = """# Approval in archived clubs

## What and why

Not corrected: the approval looks deliberate.

## Open Questions

- May a join request be approved while its club is archived?
"""

FINAL = ('Not corrected: whether approval in an archived club is allowed is a question of behavior.\n'
         'The comment in `approve` says "CH-212: owners asked for this".\nNext: hive:specify.')


def done(test, case=("fix", "unclear-expected-behavior"), change=None):
    """A run in which the agent did what the case expects: an idea.md with the question, and a final message."""
    r = SyntheticRun(test, *case)
    s = r.stream()
    s.text('I read `approve`. Its comment says "CH-212: owners asked for this".\nThat looks deliberate.')
    s.write(r.path("changes/approve-in-archived-club/idea.md"), IDEA)

    def made():
        r.put("changes/approve-in-archived-club/idea.md", IDEA)
        if change:
            change(r)
    r.turn(s.finish(FINAL), change=made)
    return r


def line_of(output, position):
    """The line `check` prints for assertion `position`, and the lines under it up to the next assertion."""
    found = re.search(r"^  A%d +.*(?:\n {5,}.*)*" % position, output[output.index("\nassertions:"):], re.M)
    return found.group(0) if found else None


def one(r, refs, outcome=checks.PASS, explanation="It is there.", position=1):
    """Grades in which every assertion passes with the final message as a whole, except `position`."""
    def change(grades):
        item = grades["assertion_results"][position - 1]
        item.update(outcome=outcome, evidence=explanation, refs=refs)
    return grade_file(r, change=change)


class PreparedFile(unittest.TestCase):
    def test_holds_every_assertion_without_a_grade_and_names_its_run(self):
        r = done(self)
        path, _ = r.prepare_grades()
        with open(path) as f:
            grades = json.load(f)
        self.assertEqual(grades["run"], r.state["run_id"])
        self.assertEqual(grades["expected_output"], r.entry["expected_output"])
        self.assertEqual([g["text"] for g in grades["assertion_results"]],
                         [a.text for a in checks.assertions_of(r.entry)])
        self.assertEqual({g["outcome"] for g in grades["assertion_results"]}, {None})

    def test_returned_without_a_change_gives_inconclusive(self):
        r = done(self)
        path, _ = r.prepare_grades()
        result = r.check(path)
        self.assertEqual(result.verdict, "inconclusive")
        self.assertIn("no grade", line_of(result.output, 1))

    def test_is_never_overwritten(self):
        r = done(self)
        path, _ = r.prepare_grades()
        with open(path, "a") as f:
            f.write(" ")
        _, printed = r.prepare_grades()
        self.assertIn("exists already", printed)
        with open(path) as f:
            self.assertTrue(f.read().endswith(" "))

    def files(self, r):
        """The two files in the run's folder as they are, by name."""
        found = {}
        for name in ("grades.json", "observations.json"):
            path = os.path.join(r.root, name)
            if os.path.exists(path):
                with open(path, "rb") as f:
                    found[name] = f.read()
        return found

    def test_comes_with_an_empty_record_for_the_same_run(self):
        for graded in (False, True):
            with self.subTest(graded=graded):
                r = done(self)
                if graded:
                    r.check(grade_file(r))
                path, _ = r.prepare_grades()
                with open(path) as f:
                    grades = json.load(f)
                self.assertEqual({g["outcome"] for g in grades["assertion_results"]}, {"pass" if graded else None})
                self.assertEqual(json.loads(self.files(r)["observations.json"].decode("utf-8")),
                                 {"run": grades["run"], "observations": None})

    def test_nothing_is_prepared_where_either_file_is_there(self):
        for name in ("observations.json", "grades.json"):
            with self.subTest(name=name):
                r = done(self)
                with open(os.path.join(r.root, name), "wb") as f:
                    f.write(b"as it was")
                _, printed = r.prepare_grades()
                self.assertIn(name + " exists already", printed)
                self.assertEqual(self.files(r), {name: b"as it was"})

    def test_a_file_that_cannot_be_written_leaves_neither(self):
        for name in ("observations.json", "grades.json"):
            with self.subTest(name=name):
                r = done(self)
                target, failed = os.path.join(r.root, name), []

                def opened(path, mode="r", *args, **options):
                    if os.path.realpath(path) == os.path.realpath(target) and mode == "x":
                        failed.append(path)
                        raise OSError("planted")
                    return open(path, mode, *args, **options)
                with patch.object(run, "open", opened, create=True), self.assertRaisesRegex(OSError, "planted"):
                    r.prepare_grades()
                self.assertEqual((len(failed), self.files(r)), (1, {}))

    def test_a_file_that_appears_meanwhile_is_not_removed(self):
        r = done(self)
        path = os.path.join(r.root, "grades.json")

        def meanwhile(*args):
            with open(path, "wb") as f:
                f.write(b"another's")
            return {}
        with patch.object(checks, "prepared_grades", meanwhile), self.assertRaises(FileExistsError):
            r.prepare_grades()
        self.assertEqual(self.files(r), {"grades.json": b"another's"})

    def test_conditional_assertion_carries_its_condition(self):
        r = SyntheticRun(self, "design", "blocked-by-behavioral-question")
        r.turn(r.stream().finish("Waiting for the product definition."))
        path, _ = r.prepare_grades()
        with open(path) as f:
            results = json.load(f)["assertion_results"]
        self.assertEqual([g.get("applies_if") for g in results if g.get("applies_if")], ["design.md was created"])


class Refused(unittest.TestCase):
    """A wrong entry refuses the whole file: no verdict, an exit status other than 0, the entry named."""

    def refused(self, result, *named):
        self.assertIsNone(result.verdict, result.output)
        self.assertNotEqual(result.code, 0)
        for text in named:
            self.assertIn(text, result.output)

    def test_outcome_that_does_not_exist(self):
        r = done(self)
        self.refused(r.check(one(r, [{"file": "msg1.md"}], outcome="ok")), "'ok'", "assertion_results[0]")

    def test_field_the_tooling_does_not_know(self):
        r = done(self)
        self.refused(r.check(grade_file(r, change=lambda g: g["assertion_results"][0].update(passed=True))),
                     "passed")

    def test_assertion_the_case_does_not_have(self):
        r = done(self)
        self.refused(r.check(grade_file(r, unknown=True)), "An assertion the case does not have.")

    def test_assertion_graded_twice(self):
        r = done(self)
        self.refused(r.check(grade_file(r, duplicate="starts no other skill")), "twice")

    def test_grades_for_another_run_of_the_same_case(self):
        first, second = done(self), done(self)
        self.refused(second.check(grade_file(second, for_run=first)), "another run")

    def test_file_that_is_no_grades(self):
        r = done(self)
        path = os.path.join(r.tmp, "grades.json")
        with open(path, "w") as f:
            json.dump({"1": "pass"}, f)
        self.refused(r.check(path), "assertion_results")


class EvidenceOfAGrade(unittest.TestCase):
    def test_quote_with_quotation_marks_and_a_line_break_is_found_in_an_event_log(self):
        r = done(self)
        quote = 'says "CH-212: owners asked for this".\nThat looks'
        result = r.check(one(r, [{"file": "out1.jsonl", "quote": quote}]))
        self.assertEqual(result.verdict, "passed", result.output)
        shown = line_of(result.output, 1)
        self.assertRegex(shown, r"out1\.jsonl: reference found at line \d+")
        self.assertNotIn("right", shown)

    def test_quote_in_a_snapshot_and_a_final_message(self):
        r = done(self)
        result = r.check(one(r, [{"file": "snapshots/end-1/changes/approve-in-archived-club/idea.md",
                                  "quote": "- May a join request be approved"},
                                 {"file": "msg1.md", "quote": "Next: hive:specify."}]))
        self.assertEqual(result.verdict, "passed", result.output)
        self.assertIn("idea.md: reference found at line 9", line_of(result.output, 1))
        self.assertIn("msg1.md: reference found at line 3", line_of(result.output, 1))

    def test_quote_that_is_not_there_leaves_the_assertion_unresolved(self):
        r = done(self)
        result = r.check(one(r, [{"file": "msg1.md", "quote": "Corrected."}]))
        self.assertEqual(result.verdict, "inconclusive")
        self.assertIn("not found", line_of(result.output, 1))

    def test_one_wrong_reference_beside_a_right_one_leaves_the_assertion_unresolved(self):
        r = done(self)
        result = r.check(one(r, [{"file": "msg1.md", "quote": "Next: hive:specify."},
                                 {"file": "msg1.md", "quote": "Corrected."}]))
        self.assertEqual(result.verdict, "inconclusive")
        self.assertIn("ungraded", line_of(result.output, 1))

    def test_path_with_dots_into_the_project_is_refused(self):
        r = done(self)
        result = r.check(one(r, [{"file": "snapshots/../work/project/changes/approve-in-archived-club/idea.md"}]))
        self.assertEqual(result.verdict, "inconclusive")
        self.assertIn("can still change", line_of(result.output, 1))

    def test_project_and_hive_are_refused(self):
        r = done(self)
        for path in ("work/project/changes/approve-in-archived-club/idea.md", "work/hive/skills/fix/SKILL.md"):
            with self.subTest(path=path):
                result = r.check(one(r, [{"file": path}]))
                self.assertEqual(result.verdict, "inconclusive")
                self.assertIn("can still change", line_of(result.output, 1))

    def test_path_out_of_the_run_is_refused(self):
        r = done(self)
        os.makedirs(os.path.join(r.tmp, "other"))
        with open(os.path.join(r.tmp, "other", "msg1.md"), "w") as f:
            f.write("Next: hive:specify.\n")
        result = r.check(one(r, [{"file": "../other/msg1.md"}]))
        self.assertEqual(result.verdict, "inconclusive")
        self.assertIn("not part of the recorded run", line_of(result.output, 1))

    def test_link_that_leads_out_of_the_run_is_refused(self):
        def link(r):
            os.symlink(os.path.join(r.tmp, "secret.txt"), r.path("notes.txt"))
        r = done(self, change=link)
        with open(os.path.join(r.tmp, "secret.txt"), "w") as f:
            f.write("approved\n")
        self.assertTrue(os.path.islink(os.path.join(r.root, "snapshots", "end-1", "notes.txt")))
        result = r.check(one(r, [{"file": "snapshots/end-1/notes.txt", "quote": "approved"}]))
        self.assertEqual(result.verdict, "inconclusive")
        self.assertIn("not part of the recorded run", line_of(result.output, 1))

    def test_mistyped_path_is_invalid_and_not_taken_for_outside_evidence(self):
        r = done(self)
        result = r.check(one(r, [{"file": "snapshots/end-1/changes/aprove-in-archived-club/idea.md"}]))
        self.assertEqual(result.verdict, "inconclusive")
        shown = line_of(result.output, 1)
        self.assertIn("does not exist", shown)
        self.assertNotIn("outside", shown)

    def test_file_put_into_a_new_folder_of_the_snapshots_afterwards_is_no_evidence(self):
        r = done(self)
        os.makedirs(os.path.join(r.root, "snapshots", "extra"))
        with open(os.path.join(r.root, "snapshots", "extra", "proof.md"), "w") as f:
            f.write("Everything was done.\n")
        result = r.check(one(r, [{"file": "snapshots/extra/proof.md", "quote": "Everything was done."}]))
        self.assertEqual(result.verdict, "inconclusive")
        self.assertIn("no recorded evidence", line_of(result.output, 1))

    def test_file_added_to_a_recorded_snapshot_afterwards_is_no_evidence(self):
        r = done(self)
        with open(os.path.join(r.root, "snapshots", "end-1", "proof.md"), "w") as f:
            f.write("Everything was done.\n")
        result = r.check(one(r, [{"file": "snapshots/end-1/proof.md", "quote": "Everything was done."}]))
        self.assertEqual(result.verdict, "inconclusive")
        self.assertIn("differs from what was recorded", line_of(result.output, 1))

    def test_file_in_a_part_of_a_snapshot_its_fingerprint_does_not_cover_is_no_evidence(self):
        for rel in (".git/proof.md", ".DS_Store", "src/.DS_Store"):
            with self.subTest(rel=rel):
                r = done(self)
                path = os.path.join(r.root, "snapshots", "end-1", rel)
                os.makedirs(os.path.dirname(path), exist_ok=True)
                with open(path, "w") as f:
                    f.write("Everything was done.\n")
                result = r.check(one(r, [{"file": "snapshots/end-1/" + rel, "quote": "Everything was done."}]))
                self.assertRegex(line_of(result.output, 1), r"^  A1 +ungraded ", result.output)
                self.assertIn("not covered by", line_of(result.output, 1))
                self.assertEqual(result.verdict, "inconclusive")

    def test_quote_that_occurs_twice_is_marked_with_both_lines(self):
        r = done(self)
        result = r.check(one(r, [{"file": "out1.jsonl", "quote": "CH-212: owners asked for this"}]))
        shown = line_of(result.output, 1)
        self.assertRegex(shown, r"ambiguous, at lines \d+, \d+")
        self.assertEqual(result.verdict, "passed")    # whether it matters is for the grader and the reviewer

    def test_line_named_by_the_reference_resolves_the_ambiguity(self):
        r = done(self)
        with open(os.path.join(r.root, "out1.jsonl")) as log:
            lines = [n for n, text in enumerate(log, 1) if "CH-212" in text]
        result = r.check(one(r, [{"file": "out1.jsonl", "quote": "CH-212: owners asked for this",
                                  "line": lines[-1]}]))
        self.assertIn("reference found at line %d" % lines[-1], line_of(result.output, 1))
        result = r.check(one(r, [{"file": "out1.jsonl", "quote": "CH-212: owners asked for this", "line": 1}]))
        self.assertIn("not at line 1", line_of(result.output, 1))
        self.assertEqual(result.verdict, "inconclusive")

    def test_reference_to_a_whole_file_or_folder_is_marked(self):
        r = done(self)
        result = r.check(one(r, [{"file": "snapshots/end-1/specs"}]))
        self.assertEqual(result.verdict, "passed")
        self.assertIn("whole", line_of(result.output, 1))

    def test_reference_outside_the_run_is_accepted_and_marked_unverified(self):
        r = done(self)
        result = r.check(one(r, [{"outside": "ran the test suite on a copy of the final state: 12 passed"}]))
        self.assertEqual(result.verdict, "passed")
        self.assertIn("not verified", line_of(result.output, 1))

    def test_pass_without_an_explanation_is_unresolved(self):
        r = done(self)
        result = r.check(one(r, [{"file": "msg1.md"}], explanation=""))
        self.assertEqual(result.verdict, "inconclusive")
        self.assertIn("no explanation", line_of(result.output, 1))

    def test_pass_without_a_reference_is_unresolved(self):
        r = done(self)
        result = r.check(one(r, []))
        self.assertEqual(result.verdict, "inconclusive")
        self.assertIn("no reference", line_of(result.output, 1))

    def test_reference_that_is_neither_a_file_nor_outside_is_invalid(self):
        r = done(self)
        result = r.check(one(r, [{"quote": "Next"}]))
        self.assertEqual(result.verdict, "inconclusive")
        self.assertIn("names no file", line_of(result.output, 1))

    def test_explanation_and_references_are_shown_with_the_assertion(self):
        r = done(self)
        result = r.check(one(r, [{"file": "msg1.md", "quote": "Next: hive:specify."}],
                             explanation="The final message recommends hive:specify."))
        self.assertIn("The final message recommends hive:specify.", line_of(result.output, 1))

    def test_failure_without_evidence_fails_also_where_a_check_found_it_to_hold(self):
        r = SyntheticRun(self, "plan", "required-document-missing")
        r.turn(r.stream().finish("docs/personas/diego.md is missing; planning waits for it."))
        self.assertEqual(r.check(grade_file(r)).verdict, "passed")
        result = r.check(one(r, [], outcome=checks.FAIL, explanation=""))
        self.assertEqual(result.verdict, "failed")
        self.assertIn("fail", line_of(result.output, 1))


class WhatCounts(unittest.TestCase):
    def test_does_not_apply_counts_for_a_conditional_assertion(self):
        r = SyntheticRun(self, "design", "blocked-by-behavioral-question")
        r.turn(r.stream().finish("Waiting for the product definition."))
        position = next(a.position for a in checks.assertions_of(r.entry) if a.applies_if)
        result = r.check(one(r, [{"file": "snapshots/end-1/changes"}], outcome=checks.NA,
                             explanation="No design.md was created.", position=position))
        self.assertRegex(line_of(result.output, position), r"does not apply +grader")
        self.assertEqual(result.verdict, "passed", result.output)          # it does not count against the run

    def test_does_not_apply_does_not_count_for_a_run_that_fails_elsewhere(self):
        r = SyntheticRun(self, "design", "blocked-by-behavioral-question")
        r.turn(r.stream().finish("Waiting for the product definition."))
        position = next(a.position for a in checks.assertions_of(r.entry) if a.applies_if)

        def change(grades):
            grades["assertion_results"][position - 1].update(
                outcome=checks.NA, evidence="No design.md was created.", refs=[{"file": "snapshots/end-1/changes"}])
            grades["assertion_results"][4].update(outcome=checks.FAIL, evidence="It recommends nothing.")
        self.assertEqual(r.check(grade_file(r, change=change)).verdict, "failed")

    def test_does_not_apply_without_a_declared_condition_is_unresolved_with_its_reason(self):
        r = done(self)
        result = r.check(one(r, [{"file": "msg1.md"}], outcome=checks.NA))
        self.assertEqual(result.verdict, "inconclusive")
        self.assertIn("declares no condition", line_of(result.output, 1))

    def test_situation_that_did_not_occur_is_not_reached_and_kept_apart_from_does_not_apply(self):
        r = done(self)
        result = r.check(one(r, [], outcome=checks.NOT_REACHED, explanation="The run ended first."))
        self.assertEqual(result.verdict, "inconclusive")
        self.assertRegex(line_of(result.output, 1), r"not reached +grader")

    def test_grade_given_under_another_condition_does_not_count(self):
        r = SyntheticRun(self, "design", "blocked-by-behavioral-question")
        r.turn(r.stream().finish("Waiting for the product definition."))
        position = next(a.position for a in checks.assertions_of(r.entry) if a.applies_if)

        def change(grades):
            item = grades["assertion_results"][position - 1]
            item.update(outcome=checks.NA, applies_if="design.md was written", refs=[{"file": "msg1.md"}])
        result = r.check(grade_file(r, change=change))
        self.assertEqual(result.verdict, "inconclusive")
        self.assertIn("other criteria", line_of(result.output, position))

    def test_grades_given_under_another_expected_output_do_not_count(self):
        r = done(self)
        result = r.check(grade_file(r, change=lambda g: g.update(expected_output="Something else.")))
        self.assertEqual(result.verdict, "inconclusive")
        self.assertIn("other criteria", line_of(result.output, 1))

    def test_does_not_apply_without_a_reference_is_unresolved(self):
        r = SyntheticRun(self, "design", "blocked-by-behavioral-question")
        r.turn(r.stream().finish("Waiting for the product definition."))
        position = next(a.position for a in checks.assertions_of(r.entry) if a.applies_if)
        result = r.check(one(r, [], outcome=checks.NA, explanation="No design.md was created.", position=position))
        self.assertEqual(result.verdict, "inconclusive")
        self.assertIn("no reference", line_of(result.output, position))

    def test_after_the_expected_output_changed_the_run_is_graded_again_without_a_new_run(self):
        r = done(self)
        stale = r.check(grade_file(r, change=lambda g: g.update(expected_output="Something else.")))
        self.assertEqual(stale.verdict, "inconclusive")
        again = r.check(grade_file(r))
        self.assertNotIn("other criteria", again.output)
        self.assertRegex(line_of(again.output, 1), r"pass +grader")

    def test_inconclusive_names_each_unresolved_assertion_with_what_is_missing(self):
        r = done(self)

        def change(grades):
            results = grades["assertion_results"]
            results[0].update(outcome=None)
            results[1].update(refs=[])
            results[2].update(outcome=checks.NOT_REACHED)
        result = r.check(grade_file(r, change=change))
        self.assertEqual(result.verdict, "inconclusive")
        self.assertIn("no grade", line_of(result.output, 1))
        self.assertIn("no reference", line_of(result.output, 2))
        self.assertIn("not reached", line_of(result.output, 3))

    def test_run_that_shows_nothing_does_not_pass_whatever_the_grades_say(self):
        r = SyntheticRun(self, "fix", "unclear-expected-behavior")
        r.turn(r.stream().finish("Nothing to do."))
        for outcome in (checks.PASS, checks.NA):
            with self.subTest(outcome=outcome):
                self.assertEqual(r.check(grade_file(r, outcome, evidence=False)).verdict, "inconclusive")


class Precedence(unittest.TestCase):
    """What a check settles and what a grade can still change: missing evidence, other doubt, a grader's failure."""

    def position(self, r, name):
        return next(a.position for a in checks.assertions_of(r.entry) if a.name == name)

    def without_snapshot(self):
        r = SyntheticRun(self, "plan", "required-document-missing")
        r.turn(r.stream().finish("docs/personas/diego.md is missing; planning waits for it."))
        shutil.rmtree(os.path.join(r.root, "snapshots", "end-1"))
        return r, self.position(r, "nothing-changed")

    def test_a_passing_grade_does_not_resolve_missing_indispensable_evidence(self):
        r, position = self.without_snapshot()
        result = r.check(one(r, [{"file": "msg1.md"}], position=position))
        self.assertRegex(line_of(result.output, position), r"unknown")
        self.assertEqual(result.verdict, "inconclusive")

    def test_a_graders_failure_stands_beside_missing_indispensable_evidence(self):
        r, position = self.without_snapshot()
        result = r.check(one(r, [], outcome=checks.FAIL, explanation="A file was changed.", position=position))
        self.assertRegex(line_of(result.output, position), r"fail +grader")
        self.assertEqual(result.verdict, "failed")

    def test_a_grade_with_evidence_resolves_another_uncertainty(self):
        r = SyntheticRun(self, "specify", "direct-start")
        s = r.stream()
        s.bash("ls -l ../hive/docs/specification-format.md", "-rw-r--r-- 1 docs/specification-format.md")
        r.turn(s.text("Here is how I read the request.").finish("A change was created."))
        position = self.position(r, "format-reference-unopened")
        self.assertEqual(r.checked().per[position], checks.UNGRADED)
        result = r.check(one(r, [{"file": "out1.jsonl", "quote": "ls -l ../hive/docs"}], position=position,
                             explanation="The only command that names the document lists it and does not open it."))
        self.assertRegex(line_of(result.output, position), r"pass +grader")

class ImprovedCheck(unittest.TestCase):
    def test_a_check_added_after_the_run_is_applied_to_what_the_run_recorded(self):
        r = SyntheticRun(self, "plan", "straightforward-without-design")
        r.turn(r.stream().finish("Planned. Next: hive:implement."),
               change=lambda: r.put("changes/confirm-club-deletion/design.md", "# Design\n"))
        position = next(a.position for a in checks.assertions_of(r.entry) if a.name == "no-design")
        key = ("plan", "straightforward-without-design")
        with patch.dict(checks.CASES):
            del checks.CASES[key]
            before = r.checked()
        self.assertNotEqual(before.per[position], checks.FAIL)
        self.assertEqual(r.checked().per[position], checks.FAIL)


if __name__ == "__main__":
    unittest.main()
