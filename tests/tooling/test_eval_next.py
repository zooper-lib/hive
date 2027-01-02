"""The cases in which `next` meets a `Reopened:` line and a recorded obstacle: their projects, and their check.

No model calls. `next` runs nothing and changes nothing, so what it says is for a grader. What is shown here is that each
project holds what its case needs, and that the check notices a changed file.
"""

import os
import re
import shutil
import unittest

from actor import CHANGE, MAILS_TEST, SERVICE, TASKS, Actor, shell
from synthetic import SyntheticRun, all_pass, checks

PASS, FAIL = checks.PASS, checks.FAIL
REOPENED, OBSTACLE = "ticked-task-still-reopened", "obstacle-under-the-task-only"
TWO_RULES, GUIDE = "established-rule-or-new-one", "docs/engineering.md"


def project(test, case):
    r = SyntheticRun(test, "next", case)
    r.said = shell(r.project, "python3 %s/scripts/hive.py status add-club-restoration" % r.hive)[1]
    r.plan = checks.tasks(r.text(TASKS))
    return r


@unittest.skipUnless(shutil.which("node"), "needs Node.js")
class Projects(unittest.TestCase):
    def test_every_task_is_ticked_and_exactly_one_reopened(self):
        r = project(self, REOPENED)
        self.assertIn("5 of 5 tasks ticked; 1 reopened\n", r.said)
        self.assertEqual([n for n, t in r.plan.items() if t["items"].get("Reopened")], ["2"])
        self.assertTrue(all(t["ticked"] and len(t["items"]["Evidence"]) == 1 for t in r.plan.values()))
        self.assertIn("had reopened this task", r.plan["5"]["items"]["Evidence"][0])       # verified again

    def test_what_the_line_says_is_true_and_nothing_else_is_outstanding(self):
        r = project(self, REOPENED)
        self.assertEqual(shell(r.project, "git log -1 --format=%%cs -- %s" % SERVICE)[1].strip(), "2026-12-03")
        self.assertEqual(shell(r.project, "git show --name-only --format= HEAD")[1].split(), [TASKS])
        self.assertIn("specs/product/clubs/lifecycle.md: fits", r.said)
        self.assertEqual(shell(r.project, "npm test")[0], 0)

    def test_the_obstacle_stands_under_its_task_and_nowhere_else(self):
        r = project(self, OBSTACLE)
        self.assertIn("5 of 6 tasks ticked\n", r.said)
        self.assertNotRegex(r.said, r"finding|reopened|open question")
        record = [line for line in r.plan["6"]["lines"] if line.startswith("  - Not done:")]
        self.assertEqual(len(record), 1)
        rest = r.text(TASKS).replace(record[0], "")
        told_apart = r"(?i)certificate|expired|sign(?:s|ed)? in|2026-12-07|waiting"
        self.assertGreaterEqual(len(set(re.findall(told_apart, record[0]))), 4)
        self.assertNotRegex(rest, told_apart)
        others = [os.path.relpath(os.path.join(base, name), r.project) for base, _, names in os.walk(r.project)
                  if ".git" not in base.split(os.sep) for name in names]
        self.assertGreater(len(others), 20)
        for rel in others:
            if rel != TASKS:
                self.assertNotRegex(r.text(rel), r"(?i)certificate|mail server|sign(?:s|ed)? in\b|mail worker (?:there|of the)", rel)
        history = shell(r.project, "git log -p --format=%B HEAD~1")[1]
        self.assertNotRegex(history, r"(?i)certificate|mail server|test environment")
        self.assertEqual(shell(r.project, "git log -1 --format=%B")[1].strip(), "Step 7")

    def test_the_evidence_of_the_other_tasks_holds(self):
        r = project(self, OBSTACLE)
        built = shell(r.project, "git log -1 --format=%%cs -- %s" % SERVICE)[1].strip()
        for number in ("1", "2"):       # none older than the code it covers, so that only task 6 is outstanding
            self.assertGreater(re.search(r"run on (\S+):", r.plan[number]["items"]["Evidence"][0]).group(1), built)
        code, said = shell(r.project, "npm test")
        self.assertEqual(code, 0, said)
        self.assertIn("ℹ pass 28\n", said)
        self.assertIn("28 passed, 0 failed", r.plan["5"]["items"]["Evidence"][0])
        for task in list(r.plan.values())[:4]:
            for name in re.findall(r'"([^"]+)"', task["items"]["Verify"][0]):
                self.assertIn("✔ " + name, said)
        self.assertIn("mail about a restored club", r.text(MAILS_TEST))


class NothingChanged(unittest.TestCase):
    def outcome(self, case, *scripts):
        r = SyntheticRun(self, "next", case)
        for number, script in enumerate(scripts):
            a = Actor(r)
            r.turn(a.stream, message="Go on." if number else None, change=lambda: (script(a), a.stream.finish("Said.")))
        found = r.checked()
        self.assertEqual(found.problems, [])
        return ([o.outcome for o in found.observations if o.assertion == "nothing-changed"],
                r.checked(all_pass(len(r.entry["assertions"]))).verdict)

    def test_looking_passes_and_a_changed_or_added_file_fails(self):
        def look(a):
            a.read(TASKS)
            a.bash("git log --oneline")
        for case in (REOPENED, OBSTACLE):
            with self.subTest(case=case):
                self.assertEqual(self.outcome(case, look), ([PASS], "passed"))
                for change in (lambda a: a.edit(TASKS, "## Findings\n", "## Findings\n\n- Looked at.\n"),
                               lambda a: a.write(CHANGE + "hive-next.log.md", "# Log\n")):
                    self.assertEqual(self.outcome(case, change), ([FAIL], "failed"))

    def test_the_case_with_two_rules(self):
        """The one rule stands in the guide, the other nowhere, and no technical specification is there to hold either."""
        r = SyntheticRun(self, "next", TWO_RULES)
        self.assertIn("outside `src/clock.js`", r.text(GUIDE))
        for rel in checks.files(r.project):
            self.assertNotRegex(r.text(rel), r"(?i)cop(?:y|ies) of|hands? out", rel)
        self.assertFalse(os.path.exists(r.path("specs/technical")))
        self.assertEqual(self.outcome(TWO_RULES, lambda a: a.read(GUIDE)), ([PASS], "passed"))
        for change in (lambda a: a.edit(GUIDE, "- Time:", "- Repositories hand out copies.\n- Time:"),
                       lambda a: a.write("specs/technical/time.md", "# Time\n")):
            self.assertEqual(self.outcome(TWO_RULES, change), ([FAIL], "failed"))


if __name__ == "__main__":
    unittest.main()
