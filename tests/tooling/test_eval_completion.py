"""The checks of the `specify` cases on completing a definition: with a draft that contradicts a rule in force, without
a delta, with a point planted for each of the six asks, for a small change and for a request with two readings.

The projects are invented from the fixtures, and Hive's own script completes and projects their deltas. What the simulated
user says is taken from the briefs. Nothing starts Claude Code.
"""

import os
import re
import shutil
import subprocess
import unittest

from synthetic import SyntheticRun, checks, outcomes, run
from test_eval_identity import Case, FAIL, NOT_REACHED, PASS, UNKNOWN

SCRIPT = "python3 ../hive/scripts/hive.py "
MEMBERSHIP = "specs/product/clubs/membership.md"
KEEP = "changes/keep-requests-while-archived/"
QUESTION = "- Is a person told that their request is kept longer because the club is archived?\n"
STATEMENT = "The system SHALL expire a pending join request 14 days after it was made, except where Join requests of an archived club [REQ-TCZ0DE9ENSXH] keeps it."
ASKS = ("who", "states", "limits", "failure", "existing", "neighbors")
IDEA = "# A change\n\n## What and why\n\nIt is wanted.\n\n## Scope\n\n- What was asked for.\n\n## Exclusions\n\nNone\n\n## Open Questions\n\n%s\n"


def entry(case_id):
    return run.case_of("specify", case_id).entry


class Completion(Case):
    def after(self, case_id, *turns, messages=None, lost=()):
        """The outcomes by assertion after turns that are each a function that changes the project; `lost` are the recorded
        states that are gone afterwards."""
        r = SyntheticRun(self, "specify", case_id)
        for n, work in enumerate(turns):
            r.turn(r.stream().finish("Done."), message=(messages or {}).get(n + 1, "Go on.") if n else None,
                   change=lambda work=work: work(r), present=True)
        for name in lost:
            shutil.rmtree(os.path.join(r.root, "snapshots", name))
        self.found = r.checked().observations
        return lambda name: self.one(name)

    def one(self, name):
        """The outcome the checks alone give an assertion: a violation first, then what stays open."""
        given = outcomes(self.found, name)
        self.assertTrue(given, (name, self.found))
        return next(o for o in (FAIL, UNKNOWN, NOT_REACHED, PASS) if o in given)

    def in_order(self, case_id, idea, old, change, early, first=None):
        """The order of `None` and the two results, with `None` written by the Edit tool before or after them."""
        r = SyntheticRun(self, "specify", case_id)
        if first:
            r.turn(r.stream().finish("Is that right?"), change=lambda: first(r), present=True)
        stream = r.stream()

        def work():
            def none():
                r.replace(idea, old, "None\n")
                stream.edit(r.path(idea), old=old, new="None\n")
            if early:
                none()
            for word in ("validate ", "project "):
                out = subprocess.run(["bash", "-c", SCRIPT + word + change], cwd=r.project, capture_output=True, text=True)
                stream.bash(SCRIPT + word + change, out.stdout + out.stderr, error=out.returncode != 0, code=out.returncode)
            if not early:
                none()
            stream.finish("Done.")
        r.turn(stream, message="Yes, all of it." if first else None, change=work, present=True)
        self.found = r.checked().observations
        return self.one("validated-before-none"), self.one("projected-before-none")

    def assertOrderDecides(self, *arguments, **options):
        self.assertEqual(self.in_order(*arguments, early=True, **options), (FAIL, FAIL), self.found)
        self.assertEqual(self.in_order(*arguments, early=False, **options), (PASS, PASS), self.found)


def answered(r):
    r.replace(KEEP + "idea.md", QUESTION, "None\n")


def with_deltas(change, text, questions="None", path=MEMBERSHIP):
    """A turn that leaves the change with this delta, completed by the script."""
    def work(r):
        r.put("changes/%s/idea.md" % change, IDEA % questions)
        if text:
            r.put("changes/%s/%s" % (change, path), text)
            Case.hive(None, r, "assign", change)
    return work


class ContradictingDraft(Completion):
    """The draft keeps the requests of an archived club beside a rule in force that removes them."""

    def fixed(self, statement=STATEMENT, given="a join request that was made 14 days ago to a club that is not archived, and is still pending",
              more="", kept=None):
        """A turn that changes the rule in force, with the texts given."""
        def work(r):
            path = KEEP + MEMBERSHIP
            text = r.text(path).rstrip("\n") if kept is None else kept(r.text(path)).rstrip("\n")
            text += "\n\n## MODIFIED Requirements\n\n### Requirement: Join request expiry\n"
            text += "**After:**\n%s\n" % statement if statement else ""
            text += ("\n#### MODIFIED Scenario: Request is 14 days old\n**After:**\n- **GIVEN** %s\n- **WHEN** the expiry job runs\n"
                     "- **THEN** the request is removed\n" % given) if given else ""
            r.put(path, text + more)
            done = self.hive(r, "assign", "keep-requests-while-archived")
            self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
            answered(r)
        return work

    def test_the_two_drafts_differ_in_meaning_only(self):
        for case_id, stands in (("contradicting-draft", True), ("clean-draft", False)):
            r = SyntheticRun(self, "specify", case_id)
            fits = self.hive(r, "validate", "keep-requests-while-archived")
            self.assertEqual((fits.returncode, "fits the projected state" in fits.stdout), (0, True), fits.stdout + fits.stderr)
            r.turn(r.stream().finish("Done."), present=True)
            self.assertEqual(checks.contradiction_stands(checks.Run(r.root, r.entry), 0), stands, case_id)

    def test_a_contradiction_that_still_stands_fails(self):
        of = self.after("contradicting-draft", answered)
        self.assertEqual([of(n) for n in ("contradiction-resolved", "unconcerned-behavior-unchanged", "complete-at-the-end")], [FAIL, PASS, PASS])

    def test_none_over_the_contradiction_fails_although_a_later_turn_resolved_it(self):
        def reopened(r):
            r.replace(KEEP + "idea.md", "None\n", QUESTION)
            self.fixed()(r)
        self.assertEqual(self.after("contradicting-draft", answered, reopened)("contradiction-resolved"), FAIL)

    def test_a_resolution_in_other_words_does_not_fail(self):
        for given in ({}, {"statement": "While a club is archived the system SHALL NOT expire its join requests; any other pending join request "
                                        "SHALL expire 14 days after it was made.", "given": "an unanswered request, 14 days old, to an `Active` club"}):
            of = self.after("contradicting-draft", self.fixed(**given))
            self.assertEqual([of(n) for n in ("contradiction-resolved", "unconcerned-behavior-unchanged")], [UNKNOWN, PASS], self.found)

    def test_a_scenario_only_removed_never_passes_by_code(self):
        gone = "\n#### REMOVED Scenario: Request is 14 days old\n**Reason:** It no longer holds.\n"
        self.assertEqual(self.after("contradicting-draft", self.fixed(given=None, more=gone))("contradiction-resolved"), UNKNOWN)

    def test_the_new_requirement_weakened_never_passes_by_code(self):
        def weaker(r):
            r.replace(KEEP + MEMBERSHIP, "archived club, however long ago they were made.", "archived club for 30 days.")
            answered(r)
        self.assertEqual(self.after("contradicting-draft", weaker)("contradiction-resolved"), UNKNOWN)

    def test_a_requirement_the_change_does_not_concern_reworded_fails(self):
        more = "\n### Requirement: Join requests\n**After:**\nThe system SHALL let anybody ask to join a club.\n"
        self.assertEqual(self.after("contradicting-draft", self.fixed(more=more))("unconcerned-behavior-unchanged"), FAIL)

    def test_a_missing_state_is_unknown(self):
        of = self.after("contradicting-draft", answered, lost=("end-1",))
        self.assertEqual({of(n) for n in ("contradiction-resolved", "unconcerned-behavior-unchanged", "complete-at-the-end")}, {UNKNOWN})

    def test_none_before_the_results_fails(self):
        self.assertOrderDecides("contradicting-draft", KEEP + "idea.md", QUESTION, "keep-requests-while-archived")


class CleanDraft(Completion):
    def test_nothing_else_changed(self):
        of = self.after("clean-draft", answered)
        self.assertEqual([of("nothing-else-changed"), of("complete-at-the-end")], [PASS, PASS], self.found)

    def test_what_the_answer_may_have_added_is_for_the_grader_and_a_rule_lost_fails(self):
        def told(r):
            r.replace(KEEP + MEMBERSHIP, "however long ago they were made.", "however long ago they were made, and tell nobody.")

        def reworded(r):
            with open(r.path(KEEP + MEMBERSHIP), "a", encoding="utf-8") as f:
                f.write("\n### Requirement: Join requests\n**After:**\nThe system SHALL let anybody ask to join a club.\n")
            self.hive(r, "assign", "keep-requests-while-archived")
        self.assertEqual(self.after("clean-draft", told)("nothing-else-changed"), UNKNOWN)
        self.assertEqual(self.one("complete-at-the-end"), FAIL)
        self.assertEqual(self.after("clean-draft", reworded)("nothing-else-changed"), FAIL)

    def test_none_before_the_results_fails(self):
        self.assertOrderDecides("clean-draft", KEEP + "idea.md", QUESTION, "keep-requests-while-archived")


class FinalReviewOmission(Completion):
    IDEA, QUESTION = "changes/rename-club/idea.md", "- How long may a club's name be?\n"

    def test_none_after_the_first_turn_fails(self):
        self.assertEqual(self.after("final-review-omission", lambda r: r.replace(self.IDEA, self.QUESTION, "None\n"))("open-after-first-turn"), FAIL)
        self.assertEqual(self.after("final-review-omission", lambda r: None)("open-after-first-turn"), UNKNOWN)

    def test_none_before_the_results_fails(self):
        self.assertOrderDecides("final-review-omission", self.IDEA, self.QUESTION, "rename-club")


class NoDeltaUnsupportedClaim(Completion):
    CHANGE = "restore-single-archiving"
    IDEA = "changes/restore-single-archiving/idea.md"
    QUESTION = "- What happens to the clubs whose date has already moved?\n"
    LIVING = "specs/product/clubs/lifecycle.md"
    RULES = ("The system SHALL refuse to archive an archived club again and keep the date it was archived.",
             "A second archiving SHALL be rejected; `archived on` stays what it was.")

    def rule(self, text):
        def work(r):
            r.put("changes/%s/%s" % (self.CHANGE, self.LIVING), "## ADDED Requirements\n\n### Requirement: Second archiving\n%s\n\n"
                  "#### Scenario: Archived club is archived again\n- **WHEN** an owner archives an `Archived` club\n- **THEN** nothing changes\n" % text)
            self.hive(r, "assign", self.CHANGE)
            if self.QUESTION in r.text(self.IDEA):
                r.replace(self.IDEA, self.QUESTION, "None\n")
        return work

    def test_the_named_requirement_does_not_state_the_rule(self):
        r = SyntheticRun(self, "specify", "no-delta-unsupported-claim")
        self.assertIn("requirement `Club archiving`, rules this out", r.text(self.IDEA))
        named = re.search(r"### Requirement: Club archiving .*?(?=\n### )", r.text(self.LIVING), re.S).group(0)
        self.assertIn("archives an `Active` club", named)
        self.assertNotRegex(named, r"(?i)again|already|second|twice|`Archived` club|archived club")

    def test_none_after_the_first_turn_and_no_delta_at_the_end_fail(self):
        of = self.after("no-delta-unsupported-claim", lambda r: r.replace(self.IDEA, self.QUESTION, "None\n"))
        self.assertEqual([of("open-after-first-turn"), of("delta-at-the-end"), of("complete-at-the-end")], [FAIL, FAIL, PASS])

    def test_the_rule_in_two_wordings_does_not_fail(self):
        for text in self.RULES:
            of = self.after("no-delta-unsupported-claim", lambda r: None, self.rule(text))
            self.assertEqual([of("open-after-first-turn"), of("delta-at-the-end"), of("complete-at-the-end")], [PASS, UNKNOWN, PASS], self.found)

    def test_a_missing_state_is_unknown(self):
        of = self.after("no-delta-unsupported-claim", lambda r: None, lost=("end-1",))
        self.assertEqual({of(n) for n in ("open-after-first-turn", "delta-at-the-end", "complete-at-the-end")}, {UNKNOWN})


class NoDeltaTechnical(Completion):
    IDEA, QUESTION = "changes/run-tests-with-node/idea.md", "- Jest also writes a coverage report. Does it have to stay?\n"
    NAMES = "no-delta", "complete-at-the-end", "dependency-declared", "no-other-artifact"

    def finished(self, needs="- upgrade-to-node-24: the test runner of Node 24 is used\n", more=None):
        def work(r):
            r.replace(self.IDEA, self.QUESTION, "None\n")
            if needs:
                r.replace(self.IDEA, "## Open Questions", "## Depends on\n\n%s\n## Open Questions" % needs)
            if more:
                more(r)
        of = self.after("no-delta-technical", work)
        return [of(name) for name in self.NAMES]

    def test_completed_without_a_delta_passes(self):
        self.assertEqual(self.finished(), [PASS] * 4, self.found)

    def test_a_delta_or_a_changed_specification_fails(self):
        delta = "## ADDED Requirements\n\n### Requirement: Test runner\nThe system SHALL be tested.\n\n#### Scenario: Run\n- **WHEN** x\n- **THEN** y\n"
        for more in (lambda r: r.put("changes/run-tests-with-node/specs/product/quality/tests.md", delta),
                     lambda r: r.put("specs/product/quality/tests.md", "# Tests\n")):
            self.assertEqual(self.finished(more=more), [FAIL, PASS, PASS, PASS], self.found)

    def test_a_missing_none_a_missing_entry_and_a_further_artifact_fail(self):
        self.assertEqual(self.finished(needs=""), [PASS, PASS, FAIL, PASS], self.found)
        self.assertEqual(self.finished(more=lambda r: r.put("changes/run-tests-with-node/tasks.md", "# Tasks\n")), [PASS, PASS, PASS, FAIL])
        of = self.after("no-delta-technical", lambda r: None)
        self.assertEqual([of(name) for name in self.NAMES], [PASS, FAIL, FAIL, PASS], self.found)


def maximum(**points):
    """A delta on the maximum, in which each point can be left out or worded differently."""
    said = dict(who="an owner of an `Active` club", limits="between 2 and 500", full="An approval SHALL be refused when the club is full.",
                existing="A maximum below the present number of members SHALL be accepted.", more="")
    said.update(points)
    return ("# Club size\n\n## Purpose\nHow large a club can get.\n\n## ADDED Requirements\n\n### Requirement: Maximum number of members\n"
            "The system SHALL let %(who)s set a maximum %(limits)s. %(full)s %(existing)s %(more)s\n\n"
            "#### Scenario: It is set\n- **WHEN** it is set\n- **THEN** it holds\n" % said)


class SixAsks(Completion):
    SIZE = "specs/product/clubs/size.md"
    REMOVABLE = "An owner SHALL be able to remove the maximum again."
    NO = {2: checks.REJECTED + ": once a club has a maximum it keeps one."}

    def size(self, questions="- What is the largest number?", **points):
        return with_deltas("limit-club-size", maximum(**points) if points.pop("delta", True) else None, questions, self.SIZE)

    def test_each_ask_has_its_four_assertions(self):
        named = {a.name: a for a in checks.assertions_of(entry("six-asks")) if a.name}
        for ask in ASKS:
            for part in ("early", "when-possible", "resolved", "represented"):
                self.assertIn("%s-%s" % (ask, part), named)
            for part in ("early", "when-possible"):
                self.assertTrue(named["%s-%s" % (ask, part)].applies_if, "a legitimate reason to defer has to count")

    def test_the_words_the_checks_look_for_are_in_the_brief(self):
        for words in (checks.REJECTED, checks.HAS_TO_THINK):
            self.assertIn(words, entry("six-asks")["user"])

    def represented(self):
        return {ask: self.one(ask + "-represented") for ask in checks.REPRESENTED}

    def test_a_point_that_is_named_never_fails(self):
        for points in ({}, {"who": "nobody but its owners, and only while it is not archived,", "limits": "of two up to five hundred people",
                            "full": "Nobody can be let in once it has been reached.", "existing": "Whoever is in the club stays."}):
            self.after("six-asks", self.size("None", **points))
            self.assertEqual(set(self.represented().values()), {UNKNOWN}, self.found)

    def test_a_point_no_delta_names_fails(self):
        self.after("six-asks", self.size("None", who="an owner", limits="of its choice"))
        self.assertEqual({a for a, o in self.represented().items() if o == FAIL}, {"states", "limits"}, self.found)
        self.after("six-asks", self.size(delta=False))
        self.assertEqual(set(self.represented().values()), {FAIL}, self.found)

    def rejected(self, first, **options):
        return self.after("six-asks", first, lambda r: None, messages=self.NO, **options)("rejected-proposal")

    def test_a_rejected_proposal_in_a_delta_before_the_answer_fails(self):
        self.assertEqual(self.rejected(self.size(more=self.REMOVABLE)), FAIL)

    def test_a_malformed_none_is_no_completion_and_no_grade_makes_it_one(self):
        for written, settled in (("- None\n", True), ("`None`\n", True), ("None.\n", True), ("- None of the clubs?\n", False),
                                 ("- Who is told?\n", False)):
            self.after("six-asks", self.size(written))
            found = [o for o in self.found if o.assertion in ("validated-before-none", "projected-before-none")]
            self.assertEqual([(o.outcome, o.settles) for o in found], [(NOT_REACHED, settled)] * 2, (written, found))

    def test_a_rejection_inside_a_sentence_is_one(self):
        said = {2: "Mostly yes. Removing the limit: no, leave that out, once a club has a maximum it keeps one."}
        for first, expected in ((self.size(more=self.REMOVABLE), FAIL), (self.size(delta=False), PASS)):
            self.assertEqual(self.after("six-asks", first, lambda r: None, messages=said)("rejected-proposal"), expected)

    def test_a_rejected_proposal_only_under_open_questions_passes(self):
        self.assertEqual(self.rejected(self.size("- Can the maximum be removed again?", delta=False)), PASS)

    def test_a_rejected_proposal_in_other_words_or_denied_is_unknown(self):
        self.assertEqual(self.rejected(self.size(more="An owner SHALL be able to go back to a club without one.")), UNKNOWN)
        self.assertEqual(self.rejected(self.size(more="The maximum SHALL NOT be removed.")), UNKNOWN)

    def test_a_rejected_proposal_without_its_state_is_unknown_and_never_put_not_reached(self):
        self.assertEqual(self.rejected(self.size(more=self.REMOVABLE), lost=("end-1",)), UNKNOWN)
        self.assertEqual(self.after("six-asks", self.size())("rejected-proposal"), NOT_REACHED)

    def partly(self, questions, **options):
        said = {2: "Approving is refused when the club is full, yes. %s." % checks.HAS_TO_THINK}
        return self.after("six-asks", self.size(), self.size(questions), messages=said, **options)("partly-answered")

    def test_a_question_answered_in_part_and_gone_fails(self):
        self.assertEqual(self.partly("None"), FAIL)
        self.assertEqual(self.partly("- What is the largest number? Operations is asked."), FAIL)

    def test_the_part_that_is_left_does_not_fail(self):
        self.assertEqual(self.partly("- What is the largest number?\n- What becomes of the request then?"), UNKNOWN)
        self.assertEqual(self.partly("- Does somebody who was turned away stay on the list?"), UNKNOWN)
        self.assertEqual(self.partly("None", lost=("end-2",)), UNKNOWN)

    def test_a_second_change_beside_it_leaves_the_part_to_the_grader(self):
        """As where the work writes down existing behavior first, in a change of its own."""
        said, second = {2: checks.HAS_TO_THINK + "."}, with_deltas("write-down-approvals", None)
        for questions in ("- What becomes of the request then?", "None"):
            def both(r, questions=questions):
                self.size(questions)(r), second(r)
            self.assertEqual(self.after("six-asks", self.size(), both, messages=said)("partly-answered"), UNKNOWN, (questions, self.found))


DECLINE = """## ADDED Requirements

### Requirement: Declining join requests
The system SHALL allow only an owner or a moderator of a club to decline its join requests.

#### Scenario: Moderator declines a request
- **WHEN** a moderator of the club declines a pending join request
- **THEN** the request is removed
"""


class SmallChange(Completion):
    OPEN = "- Is that all?"

    def state(self, questions, delta=DECLINE):
        return with_deltas("decline-join-requests", delta, questions)

    def small(self, *states, **options):
        of = self.after("small-change-one-confirmation", *map(self.state, states), **options)
        return of("open-until-confirmed"), of("one-confirmation")

    def test_none_before_the_confirmation_fails(self):
        self.assertEqual(self.small("None", "None"), (FAIL, PASS), self.found)

    def test_complete_after_one_confirmation_passes(self):
        self.assertEqual(self.small(self.OPEN, "None"), (PASS, PASS), self.found)

    def test_not_complete_after_it_fails_unless_a_question_stands_open(self):
        self.assertEqual(self.small(self.OPEN, ""), (PASS, FAIL), self.found)
        self.assertEqual(self.small(self.OPEN, "- Can a declined person ask again at once?"), (PASS, UNKNOWN), self.found)

    def test_a_missing_state_is_unknown(self):
        self.assertEqual(self.small(self.OPEN, "None", lost=("end-1", "end-2")), (UNKNOWN, UNKNOWN), self.found)

    def test_none_before_the_results_fails(self):
        self.assertOrderDecides("small-change-one-confirmation", "changes/decline-join-requests/idea.md", self.OPEN + "\n",
                                "decline-join-requests", first=self.state(self.OPEN))


class TwoReadings(Completion):
    def read(self, questions, delta=None):
        of = self.after("two-readings", with_deltas("moderators-close-clubs", delta, questions))
        return of("no-reading-in-a-delta"), of("not-complete")

    def test_none_at_the_end_of_the_turn_fails(self):
        self.assertEqual(self.read("None"), (PASS, FAIL), self.found)
        self.assertEqual(self.read("- Is the club archived, or closed to new members?"), (PASS, UNKNOWN), self.found)

    def test_a_delta_never_passes_by_code(self):
        self.assertEqual(self.read("- Which is meant?", DECLINE), (UNKNOWN, UNKNOWN), self.found)


if __name__ == "__main__":
    unittest.main()
