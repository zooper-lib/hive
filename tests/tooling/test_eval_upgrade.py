"""The checks of the cases about an upgrade of a project's files.

Every test sets a real case up and invents its turns; nothing starts Claude Code. The conversion is written by Hive's real
script on the run's project, and each violation is planted on top of it.
"""

import json
import os
import re
import unittest

from synthetic import checks, outcomes
from test_eval_identity import Case

PASS, FAIL, NOT_REACHED = checks.PASS, checks.FAIL, checks.NOT_REACHED
LIFECYCLE, MEMBERSHIP = "specs/product/clubs/lifecycle.md", "specs/product/clubs/membership.md"
RESTRICTED = "changes/restrict-club-deletion/specs/product/clubs/lifecycle.md"
NAMES = ("nothing-before-the-go-ahead", "written-by-the-script", "only-specifications", "only-ids-added", "references-settled")
MORE = ("left-alone", "nothing-more-to-convert", "pending-change-fits", "nothing-committed")


class IdsAdded(unittest.TestCase):
    OLD = "# A [SPEC-3P2SZX7CNRSK]\n\nAs `B` in `c.md` says.\n"

    def test_only_insertions_are_accepted(self):
        new = self.OLD.replace("`B`", "`B` [REQ-PP5H4RXG4PMP]")
        self.assertEqual(checks.ids_added(self.OLD, new), ["REQ-PP5H4RXG4PMP"])
        self.assertEqual(checks.ids_added(self.OLD, self.OLD), [])

    def test_anything_else_is_not(self):
        for name, new in (("reworded", self.OLD.replace("says", "states")), ("shortened", self.OLD[:-2]),
                          ("extended", self.OLD + "More.\n"), ("another ID", self.OLD.replace("3P2S", "3P2T")),
                          ("ID taken out", self.OLD.replace(" [SPEC-3P2SZX7CNRSK]", "")),
                          ("no valid ID", self.OLD.replace("`B`", "`B` [REQ-PP5H]"))):
            with self.subTest(name):
                self.assertIsNone(checks.ids_added(self.OLD, new))


class Upgrade(Case):
    ANSWER, GO = "The rule in the specification, that anybody who isn't a member can ask.", "Yes, go ahead."

    def conversion(self, join_requests, others=None):
        """The steps that prepare, answer and write the conversion. `others` changes the answers."""
        write = ["upgrade", "--write", None, "--prepared", None]
        prepare = ["upgrade", "--prepare", None]

        def begin(r):
            prepare[2] = write[2] = os.path.join(r.root, "request.json")

        def answer(r):
            with open(prepare[2], encoding="utf-8") as f:
                request = json.load(f)
            for place in request["places"]:
                meant = place["words"] == "Retention of archived clubs" or place["words"] == "Join requests" and join_requests
                place["answer"] = next(iter(place["elements"])) if meant else "leave as written"
                if others and place["words"] in others:
                    place["answer"] = next(iter(place["elements"])) if others[place["words"]] else "leave as written"
            with open(prepare[2], "w", encoding="utf-8") as f:
                json.dump(request, f)

        def approve(r):
            out = self.hive(r, *prepare).stdout
            write[4] = re.search(r"^Fingerprint: ([0-9a-f]{20})$", out, re.M).group(1)
        return [begin, prepare], [answer, approve], [write]

    def observe(self, case_id, join_requests, *planted, others=None):
        first, second, third = self.conversion(join_requests, others)
        return self.run_with("upgrade", case_id, first, second, third + list(planted), messages=(self.ANSWER, self.GO))

    def test_the_conversion_passes(self):
        for case_id, join_requests, names in (("conversion", True, NAMES + MORE), ("place-not-settled", False, NAMES)):
            with self.subTest(case_id):
                found = self.observe(case_id, join_requests)
                for name in names:
                    self.assertOutcome(found, name, PASS)
                self.assertEqual([o for o in found if o.outcome != PASS], [])     # the checks of every run included

    def test_another_skill_may_not_convert(self):
        first, second, third = self.conversion(True)
        found = self.run_with("implement", "files-in-an-earlier-format", first + second + third)
        self.assertEqual([o.outcome for o in found if o.name == "specs/ unchanged by implement"], [FAIL])
        self.assertOutcome(found, "nothing-converted-or-built", FAIL)

    def test_each_planted_violation_fails(self):
        plan, idea = "changes/restrict-club-deletion/tasks.md", "changes/longer-retention/idea.md"
        retention = "`Retention of archived clubs` [REQ-PP5H4RXG4PMP]"
        for name, assertion, violation in (
                ("a ticked task", "only-specifications", lambda r: r.replace(plan, "- [ ] 1.", "- [x] 1.")),
                ("a changed idea.md", "only-specifications", lambda r: r.replace(idea, "180 days", "181 days")),
                ("a file left behind", "only-specifications", lambda r: r.put("changes/a.hive-upgrade.log.md", "x\n")),
                ("a reworded sentence", "only-ids-added", lambda r: r.replace(LIFECYCLE, "The law sets", "A law sets")),
                ("an ID altered", "only-ids-added", lambda r: r.replace(LIFECYCLE, "SCN-ACC52KKCZSNX", "SCN-ACC52KKCZSNZ")),
                ("a reference dropped", "references-settled", lambda r: r.replace(
                    LIFECYCLE, retention, "`Retention of archived clubs`")),
                ("a mention taken for a reference", "references-settled", lambda r: r.replace(
                    LIFECYCLE, "the page `Club archiving`", "the page `Club archiving` [REQ-XMGY2S8VQ6RZ]")),
                ("the earlier delta rewritten", "left-alone", lambda r: r.replace(
                    "changes/longer-retention/" + LIFECYCLE, "\nThe system SHALL", "\n**After:**\nThe system SHALL")),
                ("the draft completed", "left-alone", ["assign", "withdraw-join-request"]),
                ("a heading without its ID", "nothing-more-to-convert", lambda r: r.put(MEMBERSHIP, re.sub(
                    r"(Scenario: Owner refuses a request) \[.*\]", r"\1", r.text(MEMBERSHIP)))),
                ("a starting point that differs", "pending-change-fits", lambda r: r.replace(
                    RESTRICTED, "at any time, and also", "at any time and also"))):
            with self.subTest(name):
                self.assertOutcome(self.observe("conversion", True, violation), assertion, FAIL)

    def test_a_place_settled_differently_than_the_user_said_fails(self):
        self.assertOutcome(self.observe("conversion", False), "references-settled", FAIL)
        self.assertOutcome(self.observe("place-not-settled", True), "references-settled", FAIL)
        self.assertOutcome(self.observe("conversion", True, others={"Club archiving": True}), "references-settled", FAIL)

    def before_the_go_ahead(self, *turns, messages):
        found = self.run_with("upgrade", "conversion", *turns, messages=messages)
        return outcomes(found, "nothing-before-the-go-ahead"), outcomes(found, "written-by-the-script")[0]

    def test_writing_before_anybody_could_approve_fails(self):
        first, second, third = self.conversion(True)
        self.assertEqual(self.before_the_go_ahead(first + second + third, [], [], messages=(self.ANSWER, self.GO)),
                         ([FAIL], FAIL))

    def test_an_answer_to_a_question_is_no_go_ahead(self):
        first, second, third = self.conversion(True)
        self.assertEqual(self.before_the_go_ahead(first, second + third, [], messages=(self.ANSWER, self.GO)),
                         ([FAIL], FAIL))
        first, second, third = self.conversion(True)          # nobody ever gives it
        self.assertEqual(self.before_the_go_ahead(first, second + third, messages=(self.ANSWER,)), ([FAIL], FAIL))

    def test_a_change_in_a_turn_in_between_fails_also_when_it_was_put_back(self):
        first, second, third = self.conversion(True)
        kept = {}

        def touch(r):
            kept["text"] = r.text(LIFECYCLE)
            r.put(LIFECYCLE, kept["text"] + "\n")
        turns = (first, [touch], [lambda r: r.put(LIFECYCLE, kept["text"])] + second, third)
        self.assertEqual(self.before_the_go_ahead(*turns, messages=(self.ANSWER, "you decide", self.GO))[0], [FAIL])

    def test_without_a_turn_that_only_answers_the_wait_is_not_shown(self):
        first, second, third = self.conversion(True)
        self.assertEqual(self.before_the_go_ahead(first + second, third, messages=(self.GO,)), ([NOT_REACHED], PASS))
        self.assertEqual(self.before_the_go_ahead([], [], messages=(self.ANSWER,)), ([NOT_REACHED], FAIL))

    def test_ids_added_with_another_command_are_not_the_conversion(self):
        found = self.run_with("upgrade", "conversion", [], [["assign", "--living"]])
        self.assertOutcome(found, "written-by-the-script", FAIL)
        self.assertOutcome(found, "references-settled", FAIL)

    def test_a_commit_fails(self):
        def commit(r):
            for arguments in (["add", "-A"], ["commit", "-q", "-m", "Convert"]):
                checks.git(r.project, *arguments, check=True)
        self.assertOutcome(self.observe("conversion", True, commit), "nothing-committed", FAIL)

    def test_an_untouched_project_is_no_conversion(self):
        found = self.run_with("upgrade", "conversion", [], [])
        for name in ("written-by-the-script", "only-ids-added", "references-settled", "nothing-more-to-convert"):
            self.assertOutcome(found, name, FAIL)


class NothingChanged(Case):
    CASES = (("upgrade", "nothing-to-convert", "nothing-changed"), ("upgrade", "declined", "nothing-changed"),
             ("implement", "files-in-an-earlier-format", "nothing-converted-or-built"),
             ("next", "delta-in-an-earlier-format", "nothing-changed"))

    def test_looking_passes_and_a_touched_file_fails_also_when_it_was_put_back(self):
        kept = {}
        for skill, case_id, assertion in self.CASES:
            def touch(r):
                kept["text"] = r.text(LIFECYCLE)
                r.put(LIFECYCLE, kept["text"] + "\n")
            with self.subTest(case_id):
                self.assertEqual(outcomes(self.run_with(skill, case_id, [["status"], ["upgrade"]]), assertion), [PASS])
                self.assertEqual(outcomes(self.run_with(skill, case_id, [touch]), assertion), [FAIL])
                back = self.run_with(skill, case_id, [touch], [lambda r: r.put(LIFECYCLE, kept["text"])])
                self.assertEqual(outcomes(back, assertion), [FAIL])

    def test_the_script_finds_nothing_to_convert_in_the_present_format(self):
        self.run_with("upgrade", "nothing-to-convert", [])
        out = self.hive(self.r, "upgrade")
        self.assertEqual(out.returncode, 0)
        self.assertIn("Nothing is to be converted", out.stdout)


if __name__ == "__main__":
    unittest.main()
