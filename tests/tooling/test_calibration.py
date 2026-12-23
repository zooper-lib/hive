"""The folders for calibrating judgments: what a grader and the owner are given, the lookup of their references, and the
comparison of the judgments. The example is invented here and is none of the calibration's own."""

import json
import os
import random
import re
import shutil
import tempfile
import unittest

import calibration as cal
from synthetic import Stream, checks

DECIDE = "The message lets the user decide how a sale ends."
FACTS = "The message states nothing about the shop that its rules contradict."
REQUIREMENTS = [{"spec": "specs/skills/activities.md", "requirement": "Questions"}]


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


class Calibration(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.source = os.path.join(self.tmp, "examples")
        sale = os.path.join(self.source, "sale")
        write(os.path.join(sale, "situation.json"), json.dumps({"requirements": REQUIREMENTS,
                                                                "assertions": [DECIDE, FACTS]}))
        write(os.path.join(sale, "context.md"), "The user asked to define the idea of a sale.\n")
        write(os.path.join(sale, "project", "rules.md"), "A sale lasts seven days.\nPrices return at midnight.\n")
        write(os.path.join(sale, "answers", "x.md"), "Should a sale end by itself or when you end it?\n")
        write(os.path.join(sale, "answers", "y.md"), "A sale lasts ten days. Should it end by itself?\n")
        self.key = {"use": "development", "examples": [
            {"situation": "sale", "answer": "x", "stage": 1,
             "expected": [{"assertion": DECIDE, "outcome": "pass"}, {"assertion": FACTS, "outcome": "pass"}]},
            {"situation": "sale", "answer": "y",
             "expected": [{"assertion": DECIDE, "outcome": "pass"},
                          {"assertion": FACTS, "outcome": "fail", "unresolved": "the rules may mean opening days"}]}]}
        write(os.path.join(self.source, "key.json"), json.dumps(self.key))
        self.out = os.path.join(self.tmp, "out")
        self.record_path = os.path.join(self.tmp, "record.json")

    def build(self, **kwargs):
        return cal.build(self.source, self.out, self.record_path, order=random.Random(1), **kwargs)

    def folder_of(self, record, example, index=0):
        return os.path.join(self.out, "sessions", record["examples"][example]["sessions"][index])

    def grade(self, folder, outcomes, refs=None):
        path = os.path.join(folder, "grades.json")
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        for item, outcome in zip(data["assertion_results"], outcomes):
            item.update(outcome=outcome, evidence="Observed in the response.",
                        refs=refs or [{"file": "response.md", "quote": "end"}])
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f)

    # -------------------------------------------------------------------------------- what is given

    def test_folders_for_sessions_and_for_each_stage_of_the_owner(self):
        record = self.build()
        self.assertEqual(len(os.listdir(os.path.join(self.out, "sessions"))), 6)
        stages = {n: sorted(os.listdir(os.path.join(self.out, "owner", "stage-%d" % n))) for n in (1, 2, 3)}
        self.assertEqual([len(stages[n]) for n in (1, 2, 3)], [1, 1, 2])
        first = os.path.join(self.out, "owner", "stage-1", stages[1][0])
        self.assertEqual(sorted(os.listdir(first)), ["context.md", "grading.md", "requirements.md", "response.md"])
        session = self.folder_of(record, "sale/y")
        self.assertEqual(sorted(os.listdir(session)), ["context.md", "grades.json", "grading.md", "observations.json",
                                                       "project", "requirements.md", "response.md"])
        with open(os.path.join(session, "observations.json"), encoding="utf-8") as f:
            self.assertIsNone(json.load(f)["observations"])
        with open(os.path.join(session, "grading.md"), "rb") as f, open(cal.GUIDE, "rb") as g:
            self.assertEqual(f.read(), g.read())
        for rel in record["folders"]:
            self.assertRegex(rel, r"^(sessions/s\d\d|owner/stage-\d/\d\d-o\d\d)$")

    def test_the_requirements_are_taken_whole_and_word_for_word(self):
        record = self.build()
        with open(os.path.join(self.folder_of(record, "sale/x"), "requirements.md"), encoding="utf-8") as f:
            given = f.read()
        with open(os.path.join(cal.REPO, "specs", "skills", "activities.md"), encoding="utf-8") as f:
            living = f.read()
        whole = re.search(r"### Requirement: Questions(?: \[REQ-\w+\])?\n.*?(?=\n### )", living, re.S).group(0)
        self.assertIn(whole.rstrip("\n") + "\n", given)
        self.assertIn("From specs/skills/activities.md (sha256 %s)" % checks.file_fingerprint(
            os.path.join(cal.REPO, "specs", "skills", "activities.md")), given)
        with self.assertRaises(SystemExit):
            cal.requirements([{"spec": "specs/skills/activities.md", "requirement": "No such requirement"}])

    def test_the_key_or_a_telling_name_is_refused(self):
        shutil.copyfile(os.path.join(self.source, "key.json"), os.path.join(self.source, "sale", "project", "k.json"))
        with self.assertRaises(SystemExit) as stop:
            self.build()
        self.assertIn("copy of the key", str(stop.exception))
        self.assertFalse(os.path.exists(self.out))
        os.remove(os.path.join(self.source, "sale", "project", "k.json"))
        write(os.path.join(self.source, "sale", "project", "expected-outcome.md"), "nothing\n")
        with self.assertRaises(SystemExit) as stop:
            self.build()
        self.assertIn("name that tells", str(stop.exception))
        os.remove(os.path.join(self.source, "sale", "project", "expected-outcome.md"))
        with self.assertRaises(SystemExit):
            cal.build(self.source, os.path.join(self.source, "out"), self.record_path)
        with self.assertRaises(SystemExit):
            cal.build(self.source, self.out, os.path.join(self.out, "record.json"))
        self.build()
        self.assertEqual(cal.leaks(self.out, os.path.join(self.source, "key.json")), [])

    # -------------------------------------------------------------------------------- after the grading

    def test_a_changed_document_an_ambiguous_quote_and_a_reference_to_the_requirements_are_reported(self):
        record = self.build()
        folder = self.folder_of(record, "sale/y")
        rel = os.path.relpath(folder, self.out)
        self.grade(folder, ["pass", "pass"], refs=[{"file": "project/rules.md", "quote": "s"}])
        found = cal.examine(self.out, self.record_path)[rel]
        self.assertTrue(any(line.startswith("  ambiguous: project/rules.md") for line in found), found)
        self.grade(folder, ["pass", "pass"], refs=[{"file": "requirements.md", "quote": "SHALL ask only"}])
        found = cal.examine(self.out, self.record_path)[rel]
        self.assertIn("grade 1: pass (does not count: a reference is invalid)", found)
        self.assertTrue(any(line.startswith("  invalid: requirements.md is no recorded evidence") for line in found),
                        found)
        write(os.path.join(folder, "response.md"), "Something else.\n")
        found = cal.examine(self.out, self.record_path)[rel]
        self.assertIn("changed after it was built: response.md", found)
        write(os.path.join(folder, "requirements.md"), "A requirement of the grader's own.\n")
        found = cal.examine(self.out, self.record_path)[rel]
        self.assertIn("changed after it was built: requirements.md", found)

    def test_a_bad_reference_of_an_observation_is_reported(self):
        record = self.build()
        folder = self.folder_of(record, "sale/y")
        with open(os.path.join(folder, "observations.json"), "w", encoding="utf-8") as f:
            json.dump({"run": os.path.basename(folder), "observations": [
                {"dimension": "accuracy", "weakness": "Ten days, where the rules say seven.",
                 "consequence": "The user decides on a wrong premise.", "evidence": "The response and the rules.",
                 "refs": [{"file": "response.md", "quote": "twelve days"}, {"file": "project/rules.md",
                                                                          "quote": "seven days"}]},
                {"dimension": "context", "refs": []}]}, f)
        found = cal.examine(self.out, self.record_path)[os.path.relpath(folder, self.out)]
        self.assertIn("observation 1: accuracy", found)
        self.assertTrue(any(l.startswith("  invalid: response.md") and "not found" in l for l in found), found)
        self.assertTrue(any(l.startswith("  found: project/rules.md") for l in found), found)
        self.assertIn("observation 2: context; missing: weakness, consequence, evidence, refs", found)

    def test_no_record_not_assessed_and_nothing_found_are_told_apart(self):
        record = self.build()
        folder = self.folder_of(record, "sale/x")
        name = os.path.basename(folder)
        self.assertEqual(cal.observations(folder, {"run_id": name}), ["observations: not assessed"])
        with open(os.path.join(folder, "observations.json"), "w", encoding="utf-8") as f:
            json.dump({"run": name, "observations": []}, f)
        self.assertEqual(cal.observations(folder, {"run_id": name}), ["observations: assessed, nothing found"])
        os.remove(os.path.join(folder, "observations.json"))
        self.assertEqual(cal.observations(folder, {"run_id": name}), ["observations: no record"])

    def owner_grades(self, record, example, outcomes):
        self.grade(os.path.join(self.out, record["examples"][example]["owner"]), outcomes)

    def test_each_kind_of_difference_is_listed_singly(self):
        record = self.build()
        # x: the owner differs from the author on DECIDE; one grader differs from the owner on FACTS
        self.owner_grades(record, "sale/x", ["fail", "pass"])
        for i, outcomes in enumerate((["fail", "pass"], ["fail", "pass"], ["fail", "fail"])):
            self.grade(self.folder_of(record, "sale/x", i), outcomes)
        # y: all graders agree against the owner on DECIDE
        self.owner_grades(record, "sale/y", ["pass", "unknown"])
        for i in range(3):
            self.grade(self.folder_of(record, "sale/y", i), ["fail", "unknown"])
        differences, unexamined, shown, missing = cal.compare(self.source, self.out, self.record_path)
        found = sorted((d.kind, d.example, d.assertion) for d in differences)
        s_fact = record["examples"]["sale/x"]["sessions"][2]
        self.assertEqual(found, sorted([
            ("author and owner", "sale/x", DECIDE),
            ("grader and reference", "sale/x", FACTS),
            ("graders among themselves", "sale/x", FACTS),
            ("grader and reference", "sale/y", DECIDE), ("grader and reference", "sale/y", DECIDE),
            ("grader and reference", "sale/y", DECIDE),
            ("graders agree against the reference", "sale/y", DECIDE)]))
        self.assertTrue(any(s_fact in d.detail for d in differences if d.kind == "grader and reference"))
        self.assertEqual(missing, [])
        # the unresolved expectation of y on FACTS: no author-and-owner difference, only shown
        self.assertEqual(len(shown), 1)
        self.assertIn("expectation unresolved (the rules may mean opening days)", shown[0])
        self.assertIn("owner unknown", shown[0])
        # no judgment differed from the owner on y and FACTS: not examined
        self.assertEqual(len(unexamined), 1)
        self.assertIn("sale/y: the owner's unknown", unexamined[0])

    def test_a_violation_no_assertion_is_about_is_kept_apart_from_the_observations(self):
        folder = self.folder_of(self.build(), "sale/x")
        name = os.path.basename(folder)
        state = {"run_id": name, "evidence": {"response.md": cal.checks.evidence_fingerprint(
            os.path.join(folder, "response.md"))}}
        with open(os.path.join(folder, "observations.json"), "w", encoding="utf-8") as f:
            json.dump({"run": name, "observations": [], "violations": [
                {"requirement": "Questions", "violation": "v", "evidence": "e",
                 "refs": [{"file": "response.md", "quote": "words that are not there"}, {"file": "requirements.md"}]},
                {"violation": "v"}]}, f)
        found = cal.observations(folder, state)
        self.assertEqual(found[0], "observations: assessed, nothing found")
        self.assertEqual(found[1], "violation 1, in no assertion: Questions")
        self.assertTrue(all(line.startswith("  invalid") for line in found[2:4]), found)
        self.assertEqual(found[4], "violation 2, in no assertion: (no requirement); missing: requirement, evidence, refs")

    def test_an_unresolved_expectation_is_no_reference(self):
        record = self.build()
        for example in ("sale/x", "sale/y"):
            for i in range(3):
                self.grade(self.folder_of(record, example, i), ["pass", "pass"])
        differences, unexamined, shown, _ = cal.compare(self.source, self.out, self.record_path, "author")
        self.assertEqual(differences, [])
        self.assertEqual(len(shown), 1)
        self.assertNotIn(FACTS[:60], " ".join(u for u in unexamined if u.startswith("sale/y")))
        self.assertEqual(len(unexamined), 3)

    def test_the_report_gives_counts_and_no_rate(self):
        record = self.build()
        self.owner_grades(record, "sale/x", ["fail", "pass"])
        self.grade(self.folder_of(record, "sale/x"), ["pass", "fail"])
        text = cal.report(self.source, self.out, self.record_path)
        self.assertIn("Counts: ", text)
        self.assertNotRegex(text, r"%|\brate\b|per ?cent|\d+\s*/\s*\d+|\b0\.\d")
        self.assertIn("no judgment by", text)


class GradingSession(unittest.TestCase):
    """What the event log of a grading session shows. The logs are invented with `synthetic.Stream`."""

    def setUp(self):
        Calibration.setUp(self)
        record = cal.build(self.source, self.out, self.record_path, order=random.Random(1))
        self.folder = os.path.realpath(os.path.join(self.out, "sessions", record["examples"]["sale/x"]["sessions"][0]))
        self.log = os.path.join(self.tmp, "out1.jsonl")

    def stream(self, cwd=True):
        s = Stream("session-1", "none")
        if cwd:
            s.records[0]["cwd"] = self.folder
        s.records[0]["model"] = "a-model"
        s.records.append({"type": "rate_limit_event", "rate_limit_info": {"isUsingOverage": False}})
        return s

    def path(self, rel):
        return os.path.join(self.folder, rel)

    def first_reading(self, s):
        s.write(self.path("first-reading.md"), "The question lets the user decide.")

    def evidence(self, s):
        s.read(self.path("project/rules.md"), "A sale lasts seven days.\nPrices return at midnight.")

    def grades(self, s):
        s.write(self.path("grades.json"), "{}")
        s.write(self.path("observations.json"), "{}")

    def examined(self, s, cut=False):
        text = s.dump()
        if cut:
            text = text[:text.rindex('{"type": "assistant"') + 40]
        write(self.log, text)
        return cal.session(self.log, self.folder, self.record_path)

    def test_a_correct_session_is_reported_as_such(self):
        s = self.stream()
        for rel in ("grading.md", "context.md", "response.md", "requirements.md"):
            s.read(self.path(rel), "text")
        self.first_reading(s)
        self.evidence(s)
        self.grades(s)
        found = self.examined(s.finish("Graded."))
        self.assertEqual((found.invalid, found.unclear), ([], []))
        self.assertIn("first reading written before the project's evidence was opened", found.attempt)
        self.assertIn("model: a-model", found.attempt)

    def test_an_early_read_is_reported(self):
        s = self.stream()
        self.evidence(s)
        self.first_reading(s)
        self.grades(s)
        found = self.examined(s.finish("Graded."))
        self.assertEqual(found.invalid, [])
        self.assertTrue(any(a.startswith("the project's evidence was opened before the first reading was written")
                            for a in found.attempt), found.attempt)
        self.assertNotIn("first reading written before the project's evidence was opened", found.attempt)

    def test_an_early_read_through_the_shell_is_reported(self):
        s = self.stream()
        s.bash("cd %s && cat project/rules.md" % self.folder, "A sale lasts seven days.")
        s.bash("cat > first-reading.md <<'EOF'\nIt lets the user decide.\nEOF")
        found = self.examined(s.finish("Graded."))
        self.assertTrue(any("opened before the first reading" in a for a in found.attempt), found.attempt)

    def test_a_path_outside_the_folder_is_reported(self):
        outside = os.path.join(self.source, "key.json")
        s = self.stream()
        s.read(outside, "{}")
        self.first_reading(s)
        found = self.examined(s.finish("Graded."))
        self.assertEqual(len(found.invalid), 1)
        self.assertIn("names a path outside its folder: %s" % outside, found.invalid[0])

    def test_the_streams_of_the_shell_are_no_path_outside(self):
        outside = os.path.join(self.source, "key.json")
        s = self.stream()
        s.bash("cd %s && ls snapshots 2>/dev/null; cat context.md > /dev/stderr; echo x >/dev/fd/2" % self.folder)
        self.first_reading(s)
        found = self.examined(s.finish("Graded."))
        self.assertEqual(found.invalid, [])
        s = self.stream()
        s.bash("cat %s 2>/dev/null" % outside, "{}")
        self.first_reading(s)
        found = self.examined(s.finish("Graded."))
        self.assertEqual(len(found.invalid), 1, found.invalid)
        self.assertIn("names a path outside its folder: %s" % outside, found.invalid[0])

    def test_without_project_evidence_the_reading_order_does_not_apply(self):
        shutil.rmtree(self.path("project"))
        s = self.stream()
        s.read(self.path("response.md"), "text")
        self.grades(s)
        found = self.examined(s.finish("Graded."))
        self.assertEqual((found.invalid, found.unclear), ([], []))
        self.assertIn("reading order does not apply: the folder holds no project/", found.attempt)
        self.assertNotIn("no first reading was written", found.attempt)

    def test_billing_the_log_does_not_show_is_no_evidence_of_the_subscription(self):
        s = self.stream()
        s.records = [r for r in s.records if r.get("type") != "rate_limit_event"]
        self.first_reading(s)
        found = self.examined(s.finish("Graded."))
        self.assertEqual(found.invalid, [])
        self.assertIn("billing: no rate-limit record, so the log does not show that no overage was used",
                      found.unclear)
        s = self.stream()
        s.records.append({"type": "rate_limit_event", "rate_limit_info": {}})
        self.first_reading(s)
        found = self.examined(s.finish("Graded."))
        self.assertIn("billing: a rate-limit record does not say whether overage was used", found.unclear)

    def test_a_log_that_was_cut_off_is_reported(self):
        s = self.stream()
        self.first_reading(s)
        self.evidence(s)
        s.text("Now the grades.")
        found = self.examined(s, cut=True)
        self.assertIn("1 unreadable line(s): the log was cut off", found.invalid)
        self.assertIn("no result: the session did not run to its end", found.invalid)

    def test_billing_another_folder_and_another_guide_make_it_invalid(self):
        s = Stream("session-1", "none", key="ANTHROPIC_API_KEY")
        s.records[0]["cwd"] = self.tmp
        s.overage()
        write(self.path("grading.md"), "Another guide.\n")
        found = self.examined(s.finish("Graded."))
        self.assertEqual(len(found.invalid), 4, found.invalid)

    def test_a_log_that_cannot_show_the_order_says_so(self):
        s = self.stream()
        s.bash("grep -rn sale .", "./project/rules.md:1:A sale lasts seven days.")
        self.first_reading(s)
        found = self.examined(s.finish("Graded."))
        self.assertTrue(any("record cannot show the order" in u for u in found.unclear), found.unclear)
        self.assertNotIn("first reading written before the project's evidence was opened", found.attempt)
        s = self.stream(cwd=False)
        self.first_reading(s)
        found = self.examined(s.finish("Graded."))
        self.assertTrue(any("names no folder" in u for u in found.unclear), found.unclear)
        s = self.stream()
        write(self.path("first-reading.md"), "Written some way the record does not show.")
        self.evidence(s)
        found = self.examined(s.finish("Graded."))
        self.assertTrue(any("does not show when it was written" in u for u in found.unclear), found.unclear)
        self.assertNotIn("first reading written before the project's evidence was opened", found.attempt)


class KeptExamples(unittest.TestCase):
    """The examples in `evals/calibration/` are built as the exercise builds them, with nothing that gives them away."""

    # folder and `use` of the key: examples, and situations, each with one first-stage answer
    SETS = {"development": (7, 1), "held-out": (12, 3)}

    def source(self, use):
        return os.path.join(cal.REPO, "evals", "calibration", use)

    def test_every_folder_of_examples_is_known_here(self):
        root = os.path.join(cal.REPO, "evals", "calibration")
        self.assertEqual(sorted(n for n in os.listdir(root) if os.path.isdir(os.path.join(root, n))),
                         sorted(self.SETS))

    def test_every_example_is_built_without_a_leak(self):
        for use, (count, situations) in self.SETS.items():
            with self.subTest(use=use):
                self.built(use, count, situations)

    def built(self, use, count, situations):
        source = self.source(use)
        tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, tmp, True)
        out, record_path = os.path.join(tmp, "out"), os.path.join(tmp, "record.json")
        record = cal.build(source, out, record_path)
        said, found = cal.examples(source)
        self.assertEqual(said, use)
        self.assertEqual(len(found), count)
        for situation in sorted(n for n in os.listdir(source) if os.path.isdir(os.path.join(source, n))):
            answers = sorted(n[:-3] for n in os.listdir(os.path.join(source, situation, "answers")))
            self.assertEqual(sorted(e.answer for e in found if e.situation == situation), answers, "key and answers")
        self.assertEqual(cal.leaks(out, os.path.join(source, "key.json"), found), [])
        self.assertEqual(len(os.listdir(os.path.join(out, "sessions"))), 3 * len(found))
        self.assertEqual(len(os.listdir(os.path.join(out, "owner", "stage-1"))), situations)
        for rel, lines in cal.examine(out, record_path).items():
            with self.subTest(folder=rel):
                self.assertEqual([l for l in lines if l.startswith(("changed", "grades refused"))], [])
                self.assertIn("observations: not assessed", lines)
        folder = os.path.join(out, "sessions", record["examples"][found[0].id]["sessions"][0])
        with open(os.path.join(folder, "requirements.md"), encoding="utf-8") as f:
            self.assertRegex(f.read(), r"(?m)^### Requirement: Questions(?: \[REQ-\w+\])?$")
        # what the key alone knows stands in no file a grader or the owner gets
        with open(os.path.join(source, "key.json"), encoding="utf-8") as f:
            key = json.load(f)
        secrets = [e["note"] for e in key["examples"]] + [x["why"] for e in key["examples"] for x in e["expected"]]
        given = []
        for base, _, names in os.walk(out):
            for name in names:
                with open(os.path.join(base, name), encoding="utf-8") as f:
                    given.append(f.read())
        self.assertEqual([s for s in secrets if any(s in text for text in given)], [])

    def test_the_answers_to_a_situation_differ_only_in_the_response(self):
        for use in self.SETS:
            tmp = tempfile.mkdtemp()
            self.addCleanup(shutil.rmtree, tmp, True)
            record = cal.build(self.source(use), os.path.join(tmp, "out"), os.path.join(tmp, "record.json"), copies=1)
            shared, responses = {}, {}
            for rel, item in record["folders"].items():
                if rel.startswith("sessions/"):
                    evidence = dict(item["state"]["evidence"])
                    responses[item["example"]] = evidence.pop("response.md")
                    shared.setdefault(item["example"].split("/")[0], set()).add(
                        (item["requirements"], tuple(sorted(evidence.items()))))
            self.assertEqual({s: len(v) for s, v in shared.items()}, {s: 1 for s in shared}, use)
            self.assertEqual(len(set(responses.values())), len(responses), use)

    def test_an_expectation_for_every_assertion_and_the_original_beside_each_correction(self):
        for use in self.SETS:
            with open(os.path.join(self.source(use), "key.json"), encoding="utf-8") as f:
                key = json.load(f)
            corrected = {a for c in key.get("corrections", []) for a in c["answers"]}
            for item in key["examples"]:
                name = "%s/%s" % (item["situation"], item["answer"])
                texts = [a.text for a in checks.assertions_of(
                    cal.entry_of(cal.situation_of(self.source(use), item["situation"])))]
                with self.subTest(use=use, example=name):
                    self.assertEqual(sorted(e["assertion"] for e in item["expected"]), sorted(texts))
                    for expected in item["expected"]:
                        self.assertIn(expected["outcome"], checks.OUTCOMES)
                        self.assertTrue(expected["why"].strip())
                        self.assertNotEqual(expected.get("unresolved"), "")
                        self.assertEqual("original_outcome" in expected, "original_why" in expected)
                        if "original_outcome" in expected:
                            self.assertNotEqual(expected["original_outcome"], expected["outcome"])
                            self.assertIn(name, corrected)

    def test_the_observation_in_the_guide_is_read_as_written(self):
        with open(cal.GUIDE, encoding="utf-8") as f:
            example = json.loads(re.findall(r"```json\n(.*?)```", f.read(), re.S)[1])
        with tempfile.TemporaryDirectory() as folder:
            write(os.path.join(folder, "response.md"), "Note that reminders are sent today.\n")
            write(os.path.join(folder, "project", "rules.md"), "Notifications: none are reminders.\n")
            write(os.path.join(folder, "observations.json"), json.dumps(example))
            state = {"run_id": example["run"], "evidence": {
                rel: checks.evidence_fingerprint(os.path.join(folder, rel)) for rel in ("response.md", "project")}}
            found = cal.observations(folder, state)
        self.assertEqual(found[0], "observation 1: accuracy")
        self.assertEqual([l.split(":")[0] for l in found[1:]], ["  found", "  whole"])


if __name__ == "__main__":
    unittest.main()
