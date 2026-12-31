"""`evals/prepare.py`: a recorded run prepared for a grader who sees only its evidence and the requirements, and the
grader's file put back for `run.py check` with the expected output that applied when the folder was prepared."""

import io
import itertools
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

REQUIREMENT = {"spec": "specs/product/skills/fix.md", "requirement": "A defect is corrected only against established behavior"}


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
        path, changed, _ = prepare.submit(r.root, self.folder)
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
        path, *_ = prepare.submit(r.root, self.folder)
        self.assertEqual(json.loads(read(path))["expected_output"], then, "the value of the preparation, not today's")
        result = r.check(path)
        self.assertNotEqual(result.verdict, "passed")
        self.assertIn("expected_output differs from the case", result.output)

    def test_a_folder_prepared_for_the_kept_case(self):
        r = done(self)
        record = prepare.prepare(r.root, self.folder, [REQUIREMENT], kept=True)
        self.assertTrue(record["kept"])
        self.grade(r)
        path, *_ = prepare.submit(r.root, self.folder)
        self.assertEqual(r.check(path, kept=True).verdict, "passed")

    def test_the_requirements_are_taken_whole_and_word_for_word(self):
        r = done(self)
        prepare.prepare(r.root, self.folder, [REQUIREMENT])
        living = read(os.path.join(prepare.REPO, REQUIREMENT["spec"]))
        whole = re.search(r"### Requirement: %s(?: \[REQ-\w{12}\])?\n.*?(?=\n### )" % re.escape(REQUIREMENT["requirement"]), living,
                          re.S).group(0)
        self.assertIn(whole.rstrip("\n") + "\n", read(os.path.join(self.folder, "requirements.md")))
        self.assertEqual(prepare.named("specs/product/skills/fix.md#" + REQUIREMENT["requirement"]), REQUIREMENT)

    def test_a_requirement_with_an_id_is_found_by_its_name(self):
        """Requirements are named by specification and name. The ID in the heading is no part of the name."""
        repo = os.path.join(self.tmp, "repo")
        os.makedirs(os.path.join(repo, "specs", "product"))
        whole = ("### Requirement: Order cancellation [REQ-4F8N2R6D7W3K]\nThe system SHALL x.\n\n"
                 "#### Scenario: In time [SCN-4F8N2R6D7W3K]\n- **WHEN** x\n- **THEN** y\n")
        with open(os.path.join(repo, "specs", "product", "orders.md"), "w", encoding="utf-8") as f:
            f.write("# Orders [SPEC-4F8N2R6D7W3K]\n\n## Purpose\nx\n\n## Requirements\n\n" + whole)
        text = prepare.requirements([prepare.named("specs/product/orders.md#Order cancellation")], repo)
        self.assertTrue(text.endswith(whole), text)
        with self.assertRaises(SystemExit):
            prepare.requirements([prepare.named("specs/product/orders.md#Order cancellation [REQ-4F8N2R6D7W3K]")], repo)

    def test_a_requirement_of_a_pending_change_is_taken_as_the_change_leaves_it(self):
        """Behavior that is not consolidated is judged by the requirement that asks for it; once the change is closed,
        the same name leads to the living specification."""
        repo = os.path.join(self.tmp, "repo")
        delta = os.path.join(repo, "changes", "refunds", "specs", "product", "orders.md")
        os.makedirs(os.path.dirname(delta))
        os.makedirs(os.path.join(repo, "specs", "product"))
        kept = ("### Requirement: Order cancellation [REQ-4F8N2R6D7W3K]\nThe system SHALL x.\n\n"
                "#### Scenario: In time [SCN-4F8N2R6D7W3K]\n- **WHEN** x\n- **THEN** y\n")
        added = ("### Requirement: Refund [REQ-7M2C9X4H6T8Q]\nThe system SHALL pay back.\n\n"
                 "#### Scenario: Paid [SCN-7M2C9X4H6T8Q]\n- **WHEN** x\n- **THEN** y\n")
        living = os.path.join(repo, "specs", "product", "orders.md")
        with open(living, "w", encoding="utf-8") as f:
            f.write("# Orders [SPEC-4F8N2R6D7W3K]\n\n## Purpose\nx\n\n## Requirements\n\n" + kept)
        with open(delta, "w", encoding="utf-8") as f:
            f.write("# Orders [SPEC-4F8N2R6D7W3K]\n\n## ADDED Requirements\n\n" + added.replace(
                "[REQ-7M2C9X4H6T8Q]", "[DELTA-7M2C9X4H6T8Q]\n**Creates:** REQ-7M2C9X4H6T8Q\n", 1))
        wanted = [dict(prepare.named("specs/product/orders.md#Refund"), change="refunds")]
        with self.assertRaises(SystemExit):
            prepare.requirements([prepare.named("specs/product/orders.md#Refund")], repo)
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
            prepare.named("specs/product/skills/fix.md")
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
        copy, *_ = prepare.submit(r.root, self.folder)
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


def contents(folder):
    """Every file under `folder` with its bytes, by its path; nothing where there is no such folder."""
    found = {}
    for base, _, names in os.walk(folder):
        for name in names:
            with open(os.path.join(base, name), "rb") as f:
                found[os.path.relpath(os.path.join(base, name), folder)] = f.read()
    return found


def put(path, data):
    """Write bytes, or anything else as JSON."""
    with open(path, "wb") as f:
        f.write(data if isinstance(data, bytes) else json.dumps(data).encode("utf-8"))


class Submission(unittest.TestCase):
    """Where `submit` puts the grades and the record of one assessment, and when it refuses."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def prepared(self, r, name="g1", place="", **options):
        """A folder prepared for the run, its grades filled in with an explanation that names the folder."""
        folder = os.path.join(self.tmp, place, name)
        prepare.prepare(r.root, folder, [REQUIREMENT], **options)
        self.fill(r, folder, "Graded in %s." % os.path.join(place, name))
        return folder

    def fill(self, r, folder, explanation, record="filled"):
        """The grader's two files, with `explanation` in both. `record` None removes the record."""
        path = os.path.join(folder, "grades.json")
        data = json.loads(read(path))
        with open(grade_file(r, explanation=explanation), encoding="utf-8") as f:
            data["assertion_results"] = json.load(f)["assertion_results"]
        put(path, data)
        path = os.path.join(folder, "observations.json")
        if record is None:
            os.remove(path)
        else:
            put(path, {"run": os.path.basename(folder), "observations": [],
                       "violations": [{"requirement": "R", "violation": explanation}]})

    def expected(self, r, folder):
        """What the folder of a submission has to hold: the grader's grades with the run and the expected output put
        back, and the grader's record byte for byte where there is one."""
        given = contents(folder)
        found = {"grades.json": dict(json.loads(given["grades.json"].decode("utf-8")), run=r.state["run_id"],
                                     expected_output=r.entry["expected_output"])}
        if "observations.json" in given:
            found["observations.json"] = given["observations.json"]
        return found

    def submitted(self, r, name="g1"):
        found = contents(os.path.join(r.root, "submitted", name))
        if "grades.json" in found:
            found["grades.json"] = json.loads(found["grades.json"].decode("utf-8"))
        return found

    def refused(self, r, folder, *named):
        """`submit` refuses the folder, names what it has to, and changes no file of the run or of the folder."""
        before = contents(r.root), contents(folder)
        with self.assertRaises(SystemExit) as stop:
            prepare.submit(r.root, folder)
        for text in named:
            self.assertIn(text, str(stop.exception))
        self.assertEqual((contents(r.root), contents(folder)), before)

    def test_no_submission_touches_the_preparation_or_the_submission_of_another_folder(self):
        names = ("g1", "g1.grades", "g1.observations")
        for order in itertools.permutations(names):
            with self.subTest(order=order):
                shutil.rmtree(self.tmp)
                r = done(self)
                folders = {name: self.prepared(r, name) for name in names}
                records = contents(os.path.join(r.root, "prepared"))
                self.assertEqual(sorted(records), sorted(name + ".json" for name in names))
                expected, later = {}, []       # the records of the preparations are compared first, the rest after it

                def step(name):
                    problem = None
                    try:
                        prepare.submit(r.root, folders[name])
                    except (SystemExit, Exception) as error:        # noqa: BLE001 -- reported after the records
                        problem = error
                    now = contents(os.path.join(r.root, "prepared"))
                    for record in sorted(records):
                        self.assertEqual(now.get(record), records[record], "the record of the preparation %s after "
                                         "the submission of %s" % (record, name))
                    expected[name] = self.expected(r, folders[name])
                    later.append((name, problem, sorted(now), {n: self.submitted(r, n) for n in names},
                                  {n: expected.get(n, {}) for n in names}))
                for name in order:
                    step(name)
                self.fill(r, folders[order[0]], "Graded once more.")
                step(order[0])
                self.fill(r, folders[order[0]], "Graded without a record.", record=None)
                step(order[0])
                self.assertNotIn("observations.json", expected[order[0]])
                for name, problem, prepared, found, wanted in later:
                    self.assertIsNone(problem, name)
                    self.assertEqual(prepared, sorted(records), name)
                    self.assertEqual(found, wanted, name)

    def test_a_folder_of_the_same_name_prepared_for_another_run_is_refused(self):
        first, second = done(self), done(self)
        one = self.prepared(first, place="campaign-a")
        other = self.prepared(second, place="campaign-b")
        os.symlink(os.path.join(self.tmp, "campaign-a"), os.path.join(self.tmp, "link"))
        found = []
        for path in (os.path.relpath(one), os.path.join(self.tmp, "link", "g1"), one + os.sep):
            prepare.submit(first.root, path)
            found.append(self.submitted(first))
            shutil.rmtree(os.path.join(first.root, "submitted"), True)
        prepare.submit(first.root, one)
        untouched = contents(second.root)
        self.refused(first, other, os.path.realpath(one), os.path.realpath(other))
        self.assertEqual(found, [self.expected(first, one)] * 3)
        self.assertEqual(self.submitted(first), self.expected(first, one))
        self.assertEqual(contents(second.root), untouched)

    def test_a_folder_that_was_moved_is_refused_until_it_is_back(self):
        r = done(self)
        folder = self.prepared(r)
        moved = os.path.join(self.tmp, "elsewhere", "g1")
        os.makedirs(os.path.dirname(moved))
        os.rename(folder, moved)
        self.refused(r, moved, os.path.realpath(moved), os.path.realpath(folder))
        os.rename(moved, folder)
        prepare.submit(r.root, folder)
        self.assertEqual(self.submitted(r), self.expected(r, folder))

    def test_a_link_of_another_name_has_no_preparation(self):
        r = done(self)
        link = os.path.join(self.tmp, "g2")
        os.symlink(self.prepared(r), link)
        self.refused(r, link, "no record of a preparation", os.path.join("prepared", "g2.json"))

    def test_only_a_record_of_a_preparation_of_this_run_is_taken_for_one(self):
        r = done(self)
        folder = self.prepared(r)
        place = os.path.join(os.path.realpath(r.root), "prepared", "g1.json")
        with open(place, "rb") as f:
            record = json.load(f)
        with open(grade_file(r), "rb") as f:
            grades = f.read()            # as an earlier version left them here for a folder `<name>.grades`
        for what, data in (("grades", grades), ("no JSON", b"{"), ("a list", []), ("another run", dict(record, run="x")),
                           ("no folder", {k: v for k, v in record.items() if k != "folder"})):
            with self.subTest(what=what):
                put(place, data)
                self.refused(r, folder, place)
        os.remove(place)
        self.refused(r, folder, place)
        put(place, {k: v for k, v in record.items() if k != "prompts"})      # as the first version wrote it
        prepare.submit(r.root, folder)
        self.assertEqual(self.submitted(r), self.expected(r, folder))

    def test_a_copy_of_an_earlier_version_stays_as_it_is(self):
        r = done(self)
        folder = self.prepared(r)
        put(os.path.join(r.root, "prepared", "g1.grades.json"), b'{"run": "as it was"}')
        before = contents(os.path.join(r.root, "prepared"))
        prepare.submit(r.root, folder)
        self.assertEqual(contents(os.path.join(r.root, "prepared")), before)

    def test_the_record_arrives_byte_for_byte_whatever_it_holds(self):
        r = done(self)
        folder = self.prepared(r)
        path = os.path.join(folder, "observations.json")
        for data in (b'{"run": "g1",\r\n "observations": [], "violations": [{"requirement": "\xc3\xa4"}]}', b"\xff no JSON"):
            with self.subTest(data=data):
                put(path, data)
                prepare.submit(r.root, folder)
                self.assertEqual(self.submitted(r)["observations.json"], data)
                self.assertEqual(contents(folder)["observations.json"], data)

    def test_a_second_submission_replaces_the_pair(self):
        r = done(self)
        folder = self.prepared(r)
        prepare.submit(r.root, folder)
        first = self.submitted(r)
        self.fill(r, folder, "Graded again.")
        prepare.submit(r.root, folder)
        self.assertEqual(self.submitted(r), self.expected(r, folder))
        self.assertTrue(all(self.submitted(r)[name] != first[name] for name in first))
        self.fill(r, folder, "Graded without a record.", record=None)
        prepare.submit(r.root, folder)
        self.assertEqual(self.submitted(r), self.expected(r, folder))
        self.assertEqual(sorted(self.submitted(r)), ["grades.json"])

    def test_a_file_that_cannot_be_read_stops_the_submission(self):
        for name in ("grades.json", "observations.json"):
            with self.subTest(name=name):
                r = done(self)
                folder = self.prepared(r, "of-" + name)
                prepare.submit(r.root, folder)
                self.fill(r, folder, "Graded again.")
                os.remove(os.path.join(folder, name))
                os.makedirs(os.path.join(folder, name))
                self.refused(r, folder, name)

    def test_a_submission_that_fails_on_the_way_leaves_no_new_grades_beside_the_earlier_record(self):
        """Each step in turn fails: removing the earlier grades or record, and writing the new record or grades, where
        a part of the file may be there already."""
        real_open, real_remove = open, os.remove
        for step, name in (("remove", "grades.json"), ("remove", "observations.json"),
                           ("write", "observations.json"), ("write", "grades.json")):
            with self.subTest(step=step, name=name):
                r = done(self)
                folder = self.prepared(r, "%s-%s" % (step, name))
                prepare.submit(r.root, folder)
                target = os.path.join(os.path.realpath(r.root), "submitted", os.path.basename(folder))
                earlier = contents(target)
                self.fill(r, folder, "Graded again.")
                failed = []

                def remove(path, *args, **options):
                    if step == "remove" and path == os.path.join(target, name):
                        failed.append(path)
                        raise OSError("planted")
                    return real_remove(path, *args, **options)

                def opened(path, mode="r", *args, **options):
                    if step == "write" and path == os.path.join(target, name) and "w" in mode:
                        failed.append(path)
                        with real_open(path, "wb") as f:
                            f.write(b'{"run": "')
                        raise OSError("planted")
                    return real_open(path, mode, *args, **options)
                with patch.dict(os.environ, HIVE_EVAL_RUNS=r.tmp), patch("os.remove", remove), \
                        patch.object(prepare, "open", opened, create=True), \
                        patch("sys.stdout", new_callable=io.StringIO) as out:
                    with self.assertRaisesRegex(OSError, "planted"):
                        prepare.main(["submit", r.name, folder])
                self.assertEqual(len(failed), 1)
                self.assertNotIn("check", out.getvalue())
                left = contents(target)
                if left != earlier:
                    with self.assertRaises(ValueError):
                        json.loads(left.get("grades.json", b"").decode("utf-8"))

    def test_the_printed_command_checks_the_case_the_folder_was_prepared_for(self):
        for kept in (True, False):
            r = done(self)
            folder = self.prepared(r, "g%d" % kept, kept=kept)
            with self.subTest(kept=kept), patch.dict(os.environ, HIVE_EVAL_RUNS=r.tmp), \
                    patch("sys.stdout", new_callable=io.StringIO) as out:
                self.assertEqual(prepare.main(["submit", r.name, folder]), 0)
                self.assertEqual(out.getvalue().rstrip().endswith(" --kept"), kept, out.getvalue())


if __name__ == "__main__":
    unittest.main()
