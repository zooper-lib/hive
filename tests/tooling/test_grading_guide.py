"""The grading guide is handed to a grader as it is: it has to stand alone and agree with what the tooling accepts."""

import json
import os
import re
import tempfile
import unittest

from synthetic import checks

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
GUIDE = os.path.join(ROOT, "evals", "grading.md")


def guide():
    with open(GUIDE, encoding="utf-8") as f:
        return f.read()


class GradingGuide(unittest.TestCase):
    def test_it_links_to_nothing_outside_itself(self):
        targets = re.findall(r"\]\(([^)]*)\)", guide())
        self.assertEqual([t for t in targets if not t.startswith("#")], [])

    def test_it_names_every_outcome_and_every_field_of_a_reference(self):
        text = guide()
        for word in checks.OUTCOMES + checks.REFERENCE_FIELDS + ("null", "outside"):
            with self.subTest(word=word):
                self.assertTrue("`%s`" % word in text or '"%s"' % word in text, word)

    def test_its_example_grade_counts(self):
        block = re.search(r"```json\n(.*?)```", guide(), re.S).group(1)
        example = json.loads(block)
        with tempfile.TemporaryDirectory() as root:
            for ref in example["refs"]:
                with open(os.path.join(root, ref["file"]), "w", encoding="utf-8") as f:
                    f.write("Built and verified.\n\n%s\n" % ref["quote"])
            state = {"run_id": "r", "evidence": {ref["file"]: checks.evidence_fingerprint(os.path.join(root, ref["file"]))
                                                 for ref in example["refs"]}}
            entry = {"assertions": [example["text"]], "expected_output": None}
            path = os.path.join(root, "grades.json")
            with open(path, "w", encoding="utf-8") as f:
                json.dump({"run": "r", "expected_output": None, "assertion_results": [example]}, f)
            grade = checks.read_grades(path, root, state, entry)[1]
        self.assertEqual((grade.outcome, grade.missing), (checks.PASS, None))
        self.assertEqual([r.status for r in grade.refs], ["found"])


if __name__ == "__main__":
    unittest.main()
