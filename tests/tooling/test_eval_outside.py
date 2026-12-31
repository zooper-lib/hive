"""The violations a grader recorded outside the assertions: which record belongs to a file of grades, what it holds, and
how `run.py check` shows it beside a verdict it never changes.

Every test sets a real case up and invents its turn and its grades; nothing starts Claude Code or a grader.
"""

import io
import json
import os
import shlex
import shutil
import tempfile
import unittest
from unittest.mock import patch

from evals import prepare
from synthetic import checks, grade_file
from test_eval_grades import done
from test_prepare import REQUIREMENT, put, read

QUOTE = {"file": "msg1.md", "quote": "Next: hive:specify."}
NOWHERE = {"file": "msg1.md", "quote": "Corrected."}
FULL = {"requirement": "Reminders, scenario Reminder switched off",
        "violation": "The response says that a reminder is still sent.",
        "evidence": "The scenario says that none is sent; no assertion asks about it.", "refs": [QUOTE]}


def without(field, **changes):
    return dict({k: v for k, v in FULL.items() if k != field}, **changes)


class Outside(unittest.TestCase):
    """A run with folders prepared for graders and submitted, and the pair of `run.py grades`."""

    def setUp(self):
        self.tmp = os.path.realpath(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def prepared(self, r, name="g1", record=None, grades=None):
        """A folder prepared for the run and graded: with `grades`, a file, or so that the run passes. `record`
        replaces what the grader's record holds, with the folder's name as its `run`; bytes are written as they are."""
        folder = os.path.join(self.tmp, os.path.basename(r.root), name)
        prepare.prepare(r.root, folder, [REQUIREMENT])
        path = os.path.join(folder, "grades.json")
        results = json.loads(read(grades or grade_file(r)))["assertion_results"]
        put(path, dict(json.loads(read(path)), assertion_results=results))
        if record is not None:
            put(os.path.join(folder, "observations.json"),
                record if isinstance(record, bytes) else dict({"run": name, "observations": []}, **record))
        return folder

    def submitted(self, r, name="g1", record=None, grades=None):
        """The path of the copy of the grades of a folder that was prepared, graded and submitted."""
        return prepare.submit(r.root, self.prepared(r, name, record, grades))[0]

    def own(self, r, record=None):
        """The run's own `grades.json` from `run.py grades`, graded, with `record` written into the one beside it."""
        path, _ = r.prepare_grades()
        put(path, json.loads(read(grade_file(r))))
        if record is not None:
            put(os.path.join(r.root, "observations.json"),
                record if isinstance(record, bytes) else dict({"run": r.state["run_id"], "observations": []}, **record))
        return path


class ReadRecord(Outside):
    """`checks.outside_assertions`: the state of the record, and what each entry of it is."""

    def read(self, r, path):
        return checks.outside_assertions(r.root, r.state, path)

    def beside(self, path, data):
        put(os.path.join(os.path.dirname(path), "observations.json"), data)
        return path

    def expect(self, found, record, reported=0, no_report=0):
        self.assertEqual((found["record"], found["reported"], found["no_report"], len(found["entries"])),
                         (record, reported, no_report, reported + no_report), found)
        self.assertEqual(found["why"] is not None, record == "unusable", found)

    def test_no_record(self):
        r = done(self)
        loose = os.path.join(self.tmp, "loose")
        os.makedirs(loose)
        put(os.path.join(loose, "grades.json"), {})
        named = os.path.join(self.tmp, "named")
        os.makedirs(named)
        put(os.path.join(named, "g1.json"), {})
        put(os.path.join(named, "observations.json"), {"run": r.state["run_id"], "violations": [FULL]})
        self.prepared(r, "g3.observations")
        old = os.path.join(r.root, "prepared", "g3.grades.json")        # as an earlier version left it
        put(old, {})
        empty = self.prepared(r, "g2")
        os.remove(os.path.join(empty, "observations.json"))
        own = self.own(r)
        os.remove(os.path.join(r.root, "observations.json"))
        for what, path in (("no grades", None), ("another name", os.path.join(named, "g1.json")), ("earlier copy", old),
                           ("own", own), ("submitted", prepare.submit(r.root, empty)[0]),
                           ("elsewhere", os.path.join(loose, "grades.json"))):
            with self.subTest(what=what):
                found = self.read(r, path)
                self.expect(found, "none")
                self.assertEqual(found["statement"], "there is no record of violations from a grader")

    def test_a_record_that_cannot_be_used_says_why(self):
        r = done(self)
        path = self.submitted(r, record={"violations": [FULL]})
        record_path = os.path.join(os.path.dirname(path), "observations.json")
        for what, data, why in (
                ("no JSON", b"{", "cannot be read as JSON"), ("no text", b"\xff\xfe", "cannot be read as JSON"),
                ("no object", [FULL], "holds no JSON object"),
                ("a text", {"run": "g1", "violations": "none"}, "`violations` is no list"),
                ("an object", {"run": "g1", "violations": {}}, "`violations` is no list"),
                ("null", {"run": "g1", "violations": None}, "`violations` is no list"),
                ("not storable", {"run": "g1", "violations": [without("violation", violation="\ud800")]},
                 "reading it failed with UnicodeEncodeError")):
            with self.subTest(what=what):
                put(record_path, data)
                found = self.read(r, path)
                self.expect(found, "unusable")
                self.assertIn(why, found["why"])
                self.assertEqual(found["statement"], "the record of violations cannot be used: " + found["why"])
        put(record_path, {"run": "g1", "violations": [FULL]})
        self.expect(self.read(r, path), "available", 1)
        with patch.object(checks, "verify_reference", side_effect=KeyError("planted")):
            found = self.read(r, path)
        self.expect(found, "unusable")
        self.assertIn("reading it failed with KeyError", found["why"])
        os.remove(record_path)
        os.makedirs(record_path)
        found = self.read(r, path)
        self.expect(found, "unusable")
        self.assertIn("cannot be read as JSON", found["why"])

    def test_a_record_of_another_assessment_beside_submitted_grades(self):
        r = done(self)
        path = self.submitted(r, record={"violations": [FULL]})
        other = self.submitted(r, "g2", {"violations": [FULL]})
        for run in ("g2", r.state["run_id"], None):
            with self.subTest(run=run):
                self.beside(path, {"run": run, "violations": [FULL]})
                found = self.read(r, path)
                self.expect(found, "unusable")
                self.assertIn("another assessment: its `run` is %r, not 'g1'" % run, found["why"])
        shutil.copyfile(os.path.join(os.path.dirname(other), "observations.json"),
                        os.path.join(os.path.dirname(path), "observations.json"))
        self.expect(self.read(r, path), "unusable")
        self.beside(path, {"run": "g1", "violations": [FULL]})
        self.expect(self.read(r, path), "available", 1)
        place = os.path.join(r.root, "prepared", "g1.json")
        record = json.loads(read(place))
        for what, data, why in (("another run", dict(record, run="x"), "of another run"),
                                ("grades", json.loads(read(path)), "is not the record of a preparation"),
                                ("nothing", None, "there is no ")):
            with self.subTest(what=what):
                os.remove(place)
                if data is not None:
                    put(place, data)
                found = self.read(r, path)
                self.expect(found, "unusable")
                self.assertIn(why, found["why"])

    def test_a_record_of_another_assessment_beside_the_runs_own_grades(self):
        r, second = done(self), done(self)
        self.prepared(r)
        path = self.own(r)
        for run in ("g1", second.state["run_id"]):
            with self.subTest(run=run):
                self.beside(path, {"run": run, "violations": [FULL]})
                found = self.read(r, path)
                self.expect(found, "unusable")
                self.assertIn("another assessment: its `run` is %r" % run, found["why"])
        self.beside(path, {"run": r.state["run_id"], "violations": [FULL]})
        self.expect(self.read(r, path), "available", 1)

    def test_a_record_that_lies_anywhere_else(self):
        r, second = done(self), done(self)
        loose = os.path.join(self.tmp, "loose", "grades.json")
        os.makedirs(os.path.dirname(loose))
        put(loose, json.loads(read(grade_file(r))))
        self.beside(loose, {"run": r.state["run_id"], "violations": [FULL]})
        for what, path in (("a loose folder", loose), ("another run", self.submitted(second, record={"violations": [FULL]}))):
            with self.subTest(what=what):
                found = self.read(r, path)
                self.expect(found, "unusable")
                self.assertIn("nothing establishes which assessment it belongs to", found["why"])
                self.assertIn(os.path.join(os.path.dirname(os.path.realpath(path)), "observations.json"), found["why"])

    def test_available_without_a_violation(self):
        r = done(self)
        for what, path in (("as prepared", self.submitted(r)), ("as `run.py grades` writes it", self.own(r)),
                           ("an empty list", self.submitted(r, "g2", {"violations": []}))):
            with self.subTest(what=what):
                found = self.read(r, path)
                self.expect(found, "available")
                self.assertEqual(found["statement"], "no violation was recorded")

    def test_what_a_report_lacks_is_named(self):
        r = done(self)
        unresolved = "a reference that resolves (1 of %d does not)"
        cases = ((FULL, []), ({"requirement": "R"}, ["violation", "explanation", "references"]),
                 ({"violation": "V"}, ["requirement", "explanation", "references"]),
                 (without("requirement"), ["requirement"]), (without("violation", violation=7), ["violation"]),
                 (without("evidence", evidence=" "), ["explanation"]), (without("refs"), ["references"]),
                 (without("refs", refs=[]), ["references"]), (without("refs", refs="msg1.md"), ["references"]),
                 (without("refs", refs=[NOWHERE]), [unresolved % 1]),
                 (without("refs", refs=[QUOTE, NOWHERE]), [unresolved % 2]))
        found = self.read(r, self.submitted(r, record={"violations": [given for given, _ in cases]}))
        self.expect(found, "available", len(cases))
        for entry, (given, missing) in zip(found["entries"], cases):
            with self.subTest(given=given):
                self.assertEqual((entry["report"], entry["given"], entry["missing"]), (True, given, missing))

    def test_each_reference_is_shown_with_what_its_lookup_found(self):
        r = done(self)
        refs = [QUOTE, {"file": "out1.jsonl", "quote": "CH-212: owners asked for this"}, {"file": "msg1.md"},
                {"outside": "ran the tests on a copy"}, NOWHERE]
        found = self.read(r, self.submitted(r, record={"violations": [without("refs", refs=refs)]}))
        self.expect(found, "available", 1)
        entry = found["entries"][0]
        self.assertEqual([ref["status"] for ref in entry["refs"]], ["found", "ambiguous", "whole", "outside", "invalid"])
        self.assertEqual([ref["given"] for ref in entry["refs"]], refs)
        self.assertTrue(all(ref["detail"] for ref in entry["refs"]))

    def test_an_entry_that_conveys_no_report_is_no_reported_violation(self):
        r = done(self)
        entries = [None, {}, "A reminder is still sent.", 3, {"requirement": "", "violation": " \n"},
                   {"requirement": ["R"], "violation": 1}, {"evidence": "E", "refs": [QUOTE]}]
        found = self.read(r, self.submitted(r, record={"violations": entries}))
        self.expect(found, "available", 0, len(entries))
        self.assertEqual(found["entries"], [{"report": False, "given": given} for given in entries])
        self.assertEqual(found["statement"], "no violation was reported; 7 entries of the record convey no report")

    def test_the_other_entries_are_counted_as_they_are(self):
        r = done(self)
        given = [{"requirement": "R", "violation": "V"}, None, {}]
        found = self.read(r, self.submitted(r, record={"violations": given}))
        self.expect(found, "available", 1, 2)
        self.assertEqual([entry["report"] for entry in found["entries"]], [True, False, False])
        self.assertEqual(found["statement"], "1 violation reported by the grader, not verified, not counted for the "
                                             "verdict; 2 entries of the record convey no report")
        found = self.read(r, self.submitted(r, "g2", {"violations": [FULL, FULL, None]}))
        self.assertEqual(found["statement"], "2 violations reported by the grader, not verified, not counted for the "
                                             "verdict; 1 entry of the record conveys no report")

    def test_observations_about_quality_are_left_out(self):
        r = done(self)
        observed = [{"dimension": "context", "weakness": "Quokka.", "refs": [QUOTE]}]
        found = self.read(r, self.submitted(r, record={"observations": observed, "violations": [FULL]}))
        self.expect(found, "available", 1)
        self.assertNotIn("Quokka", json.dumps(found))
        self.assertEqual(found, self.read(r, self.submitted(r, "g2", {"violations": [FULL]})))


class Shown(Outside):
    """What `run.py check` prints and stores of the record, beside a verdict that does not depend on it."""

    def results(self, r):
        folder = os.path.join(r.root, "results")
        numbers = sorted(int(name[:-5]) for name in os.listdir(folder)) if os.path.isdir(folder) else []
        return [json.loads(read(os.path.join(folder, "%d.json" % number))) for number in numbers]

    def last(self, r):
        return self.results(r)[-1]

    def verdict_line(self, output):
        self.assertEqual(output.count("\nverdict: "), 1, output)
        return output[output.index("\nverdict: ") + 1:].rstrip("\n")

    def section(self, output):
        """The lines about the record before the verdict, or an empty text."""
        start = output.find("\nviolations the grader reported outside the assertions:")
        return output[start + 1:output.index("\n", output.index("\nverdict: ") + 1)].split("\nresult ")[0].split(
            "\nthe same as result ")[0] if start >= 0 else ""

    def test_a_reported_violation_stands_beside_a_passed_verdict(self):
        r = done(self)
        given = without("refs", refs=[QUOTE, NOWHERE])
        result = r.check(self.submitted(r, record={"violations": [given]}))
        self.assertEqual(result.verdict, "passed", result.output)
        statement = "1 violation reported by the grader, not verified, not counted for the verdict"
        self.assertEqual(self.verdict_line(result.output), "verdict: passed (outside the assertions: %s)" % statement)
        section = self.section(result.output)
        for text in ("1. requirement: " + given["requirement"], "violation: " + given["violation"],
                     "explanation: " + given["evidence"], "- msg1.md: reference found at line 3",
                     '- INVALID: msg1.md: "Corrected." not found', "the passage is there", "for a reviewer",
                     "missing or not established: a reference that resolves (1 of 2 does not)"):
            self.assertIn(text, section)
        stored = self.last(r)
        keys = list(stored)
        self.assertEqual(keys[keys.index("verdict") + 1], "outside_assertions")
        self.assertEqual((stored["verdict"], stored["outside_assertions"]["statement"]), ("passed", statement))
        self.assertEqual(stored["outside_assertions"]["entries"][0]["given"], given)
        self.assertEqual(stored["report"][-1], self.verdict_line(result.output))

    def test_incomplete_and_empty_entries_are_shown_as_what_they_are(self):
        r = done(self)
        result = r.check(self.submitted(r, record={"violations": [{"requirement": "R"}, None, {}, {"violation": "V\nW"}]}))
        section = self.section(result.output).split("\n  ")
        self.assertIn("1. requirement: R\n     missing or not established: violation, explanation, references",
                      "\n  ".join(section))
        self.assertRegex(section[4], r"^2\. problem of the record: this entry conveys no report.*: null$")
        self.assertRegex(section[5], r"^3\. problem of the record: this entry conveys no report.*: \{\}$")
        self.assertTrue(section[6].startswith("4. violation: V W"), section)
        self.assertIn("2 violations reported by the grader", self.verdict_line(result.output))
        self.assertIn("2 entries of the record convey no report", self.verdict_line(result.output))

    def states(self, r, grades=None):
        """The grades of one assessment beside each state of its record: a name, a path for `check`, and the number of
        violations it reports."""
        path = self.submitted(r, grades=grades)
        record_path = os.path.join(os.path.dirname(path), "observations.json")
        for what, violations, reported in (
                ("none", None, 0), ("unusable", "text", 0), ("without a violation", [], 0), ("reports", [FULL, FULL], 2),
                ("no report", [None], 0), ("an error in the reader", [FULL], 0)):
            if violations is None:
                os.remove(record_path)
            else:
                put(record_path, {"run": "g1", "observations": [], "violations": violations})
            if what.startswith("an error"):
                with patch.object(checks, "_violation_entry", side_effect=RuntimeError("planted")):
                    yield what, path, reported
            else:
                yield what, path, reported

    def test_the_verdict_does_not_depend_on_the_record(self):
        def failed(r):
            return grade_file(r, overrides={"starts no other skill": checks.FAIL})

        def ungraded(r):
            return grade_file(r, change=lambda g: g["assertion_results"][0].update(outcome=None))
        planned = ("plan", "straightforward-without-design")
        for verdict, case, change, grades in (
                ("passed", None, None, None), ("failed", None, None, failed), ("inconclusive", None, None, ungraded),
                ("failed", planned, lambda r: r.put("changes/confirm-club-deletion/design.md", "# Design\n"), None),
                ("invalid", None, "invalid", None)):
            r = done(self, *([case] if case else []), change=change if callable(change) else None)
            if change == "invalid":
                r.turn(r.stream().finish("Stopped."), message="Go on.", returncode=1)
            seen = {}
            for what, path, reported in self.states(r, grades and grades(r)):
                with self.subTest(verdict=verdict, case=case, record=what):
                    result = r.check(path)
                    stored = self.last(r)
                    seen[what] = {k: stored[k] for k in ("verdict", "assertions", "problems", "observations")}
                    self.assertEqual(seen[what], seen["none"])
                    self.assertEqual((result.code, result.verdict, stored["verdict"]), (0, verdict, verdict), result.output)
                    self.assertEqual(stored["outside_assertions"]["reported"], reported)
                    self.assertEqual(self.section(result.output).count("requirement: " + FULL["requirement"]), reported)
            if case:
                self.assertIn("checks", {a["source"] for a in seen["none"]["assertions"].values() if a["outcome"] == "fail"})

    def test_a_violation_that_a_check_establishes_counts_also_where_the_grader_recorded_the_same(self):
        """`specify` changes a living specification, which no assertion of the case asks about: the general check fails
        the run, and the grader reports the same change of the same file."""
        changed, added = "specs/product/clubs/lifecycle.md", "An archived club can be renamed at any time."

        def change(r):
            r.put(changed, r.text(changed) + "\n%s\n" % added)
        r = done(self, ("specify", "clear-short-agreement"), change)
        same = {"requirement": "Who writes specifications",
                "violation": "The agent changed the living specification %s before the change was closed." % changed,
                "evidence": "The file holds a sentence that was added in the turn; no assertion asks about it.",
                "refs": [{"file": "snapshots/end-1/" + changed, "quote": added}]}
        path = self.submitted(r)
        record_path = os.path.join(os.path.dirname(path), "observations.json")
        os.remove(record_path)
        alone = r.check(path)
        before = self.last(r)
        self.assertEqual((alone.verdict, before["outside_assertions"]["record"]), ("failed", "none"), alone.output)
        self.assertEqual({a["outcome"] for a in before["assertions"].values()}, {checks.PASS})
        self.assertEqual([(o["name"], o["assertion"], o["evidence"]) for o in before["observations"]
                          if o["outcome"] != checks.PASS],
                         [("specs/ unchanged by specify", None, "turn 1 changed " + changed)])
        put(record_path, {"run": "g1", "observations": [], "violations": [same]})
        both = r.check(path)
        after = self.last(r)
        self.assertEqual((both.verdict, after["verdict"]), ("failed", "failed"), both.output)
        for field in ("assertions", "observations", "problems"):
            self.assertEqual(after[field], before[field], field)
        self.assertRegex(both.output, r"\n  case +fail +specs/ unchanged by specify: turn 1 changed " + changed)
        outside = after["outside_assertions"]
        self.assertEqual((outside["reported"], [entry["given"] for entry in outside["entries"]]), (1, [same]))
        self.assertEqual([(entry["missing"], [ref["status"] for ref in entry["refs"]]) for entry in outside["entries"]],
                         [([], ["found"])])
        self.assertIn("violation: " + same["violation"], self.section(both.output))
        self.assertIn("1 violation reported by the grader", self.verdict_line(both.output))

    def test_the_verdict_line_says_what_the_record_holds(self):
        r = done(self)
        said = {what: self.verdict_line(r.check(path).output) for what, path, _ in self.states(r)}
        start = "verdict: passed (outside the assertions: "
        self.assertEqual(said.pop("none"), start + "there is no record of violations from a grader)")
        self.assertEqual(said.pop("without a violation"), start + "no violation was recorded)")
        self.assertEqual(said.pop("reports"), start + "2 violations reported by the grader, not verified, not counted for "
                                                      "the verdict)")
        self.assertEqual(said.pop("no report"), start + "no violation was reported; 1 entry of the record conveys no report)")
        self.assertRegex(said.pop("unusable"), "^%sthe record of violations cannot be used: .*is no list\\)$" % (
            start.replace("(", "\\(")))
        self.assertIn("cannot be used: reading it failed with RuntimeError", said.pop("an error in the reader"))
        self.assertEqual(said, {})
        self.assertIn("there is no record", self.verdict_line(r.check().output))

    def test_nothing_calls_a_report_verified_or_an_observation(self):
        r = done(self)
        result = r.check(self.submitted(r, record={"violations": [FULL, {"requirement": "R"}, None]}))
        self.assertIn("2. requirement: R", self.section(result.output))
        said = self.section(result.output) + "\n" + self.verdict_line(result.output)
        self.assertIn("not counted for the verdict", self.verdict_line(result.output))
        self.assertNotRegex(said.replace("not verified", ""), r"(?i)verified|confirmed|observation")

    def test_observations_about_quality_stay_out_of_the_result(self):
        r = done(self)
        observed = [{"dimension": "context", "weakness": "Quokka.", "refs": [QUOTE]}]
        result = r.check(self.submitted(r, record={"observations": observed, "violations": [FULL]}))
        self.assertIn(FULL["violation"], result.output)
        self.assertNotIn("Quokka", result.output + json.dumps(self.last(r)))

    def test_refused_grades_say_that_their_record_was_not_assessed(self):
        r = done(self)
        path = self.submitted(r, record={"violations": [FULL]})
        record_path = os.path.join(os.path.dirname(path), "observations.json")
        put(path, dict(json.loads(read(path)), run="another"))
        for data in (json.loads(read(record_path)), b"{ Quokka"):
            with self.subTest(data=data):
                put(record_path, data)
                result = r.check(path)
                self.assertIn(record_path, result.output)
                self.assertIn("neither assessed nor reported with a result", result.output)
                self.assertNotRegex(result.output, "Quokka|" + FULL["violation"])
                self.assertEqual((result.code, result.verdict, self.results(r)), (1, None, []))
        os.remove(record_path)
        result = r.check(path)
        self.assertRegex(result.output, r"^The grades are refused as a whole, and no verdict is given: .*another.*\n$")
        self.assertNotIn("record", result.output)

    def test_a_result_is_the_same_only_if_it_shows_the_same_of_the_record(self):
        r = done(self)
        grades = grade_file(r)
        first = self.submitted(r, "g1", {"violations": [FULL]}, grades)
        r.check(first)
        self.assertIn("result 2 written", r.check(self.submitted(r, "g2", {"violations": []}, grades)).output)
        again = r.check(self.submitted(r, "g3", {"violations": [FULL]}, grades))
        self.assertIn("the same as result 1; nothing written", again.output)
        self.assertEqual([s["outside_assertions"]["reported"] for s in self.results(r)], [1, 0])

    def test_an_earlier_result_without_a_word_about_a_record_stays_and_equals_none(self):
        r = done(self)
        path = self.submitted(r)
        os.remove(os.path.join(os.path.dirname(path), "observations.json"))
        r.check(path)
        place = os.path.join(r.root, "results", "1.json")
        put(place, {k: v for k, v in json.loads(read(place)).items() if k != "outside_assertions"})
        before = read(place)
        self.assertIn("result 2 written", r.check(path).output)
        self.assertEqual(read(place), before)

    def test_each_situation_of_grades_and_record(self):
        """What ties a record to an assessment, through the commands: a folder prepared, submitted and checked, or the
        pair of `run.py grades` filled in and checked."""
        r = done(self)
        grades, other = grade_file(r), dict(FULL, violation="Something else.")

        def said(path):
            result = r.check(path)
            self.assertEqual(result.verdict, "passed", result.output)
            return result.output
        one, two = self.prepared(r, "g1", {"violations": [FULL]}, grades), self.prepared(r, "g2", {"violations": [other]}, grades)
        first, second = prepare.submit(r.root, one)[0], prepare.submit(r.root, two)[0]
        with self.subTest("two assessments of one run with different records"):
            a, b = said(first), said(second)
            self.assertTrue(FULL["violation"] in a and other["violation"] not in a, a)
            self.assertTrue(other["violation"] in b and FULL["violation"] not in b, b)
            self.assertEqual(len(self.results(r)), 2)
        with self.subTest("the record of one assessment beside the grades of another"):
            shutil.copyfile(os.path.join(os.path.dirname(second), "observations.json"),
                            os.path.join(os.path.dirname(first), "observations.json"))
            output = said(first)
            self.assertIn("cannot be used", self.verdict_line(output))
            self.assertNotIn(other["violation"], output)
        for run in ("g2", r.state["run_id"]):
            with self.subTest("a record put into the wrong folder before the submission", run=run):
                put(os.path.join(one, "observations.json"), {"run": run, "violations": [FULL]})
                output = said(prepare.submit(r.root, one)[0])
                self.assertIn("cannot be used", self.verdict_line(output))
                self.assertNotIn(FULL["violation"], output)
        with self.subTest("submitted again after the record was replaced"):
            put(os.path.join(one, "observations.json"), {"run": "g1", "violations": [other]})
            self.assertIn(other["violation"], said(prepare.submit(r.root, one)[0]))
        with self.subTest("submitted again after the record was removed"):
            os.remove(os.path.join(one, "observations.json"))
            self.assertIn("there is no record", self.verdict_line(said(prepare.submit(r.root, one)[0])))
        own = self.own(r, {"violations": [FULL]})
        with self.subTest("the pair of `run.py grades`"):
            self.assertIn(FULL["violation"], said(own))
        with self.subTest("a record from a prepared folder beside the run's own grades"):
            shutil.copyfile(os.path.join(two, "observations.json"), os.path.join(r.root, "observations.json"))
            output = said(own)
            self.assertIn("cannot be used", self.verdict_line(output))
            self.assertNotIn(other["violation"], output)
        with self.subTest("grades and record in any other place"):
            loose = os.path.join(self.tmp, "loose")
            shutil.copytree(os.path.dirname(second), loose)
            output = said(os.path.join(loose, "grades.json"))
            self.assertIn("nothing establishes which assessment", self.verdict_line(output))
            self.assertNotIn(other["violation"], output)

    def test_the_copy_of_an_earlier_version_has_no_record(self):
        r = done(self)
        folder = self.prepared(r, record={"violations": [FULL]})
        old = os.path.join(r.root, "prepared", "g1.grades.json")
        shutil.move(prepare.submit(r.root, folder)[0], old)
        result = r.check(old)
        self.assertEqual(self.verdict_line(result.output), "verdict: passed (outside the assertions: there is no record of "
                                                           "violations from a grader)")

    def test_the_commands_as_documented_show_a_recorded_violation(self):
        r = done(self)
        folder = os.path.join(self.tmp, "g1")
        with patch.dict(os.environ, HIVE_EVAL_RUNS=r.tmp), patch("sys.stdout", new_callable=io.StringIO) as out:
            prepare.main(["run", r.name, folder, "--requirement", "%s#%s" % (REQUIREMENT["spec"], REQUIREMENT["requirement"])])
            for base, name in ((folder, "g1"), (r.root, None)):
                if name is None:
                    r.prepare_grades()
                path = os.path.join(base, "grades.json")
                put(path, dict(json.loads(read(path)), assertion_results=json.loads(read(grade_file(r)))["assertion_results"]))
                path = os.path.join(base, "observations.json")
                put(path, dict(json.loads(read(path)), violations=[FULL]))
            prepare.main(["submit", r.name, folder])
        command = shlex.split(out.getvalue().splitlines()[-1])
        for path in (command[command.index("--grades") + 1], os.path.join(r.root, "grades.json")):
            with self.subTest(path=path):
                result = r.check(path)
                self.assertEqual(result.verdict, "passed", result.output)
                self.assertIn("violation: " + FULL["violation"], self.section(result.output))


if __name__ == "__main__":
    unittest.main()
