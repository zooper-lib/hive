"""The checks of what a run tells the user that code can decide: an ID beside the name of its element, a reference that
leads to something, and whether one activity followed another in the same conversation. Each against a planted
violation, valid alternatives and missing evidence. The messages are invented here."""

import json
import os
import unittest

from evals import run
from synthetic import SyntheticRun, checks

PASS, FAIL, NOT_REACHED, UNKNOWN = checks.PASS, checks.FAIL, checks.NOT_REACHED, checks.UNKNOWN


def outcome(r, assertion):
    """The outcome of each observation that informs `assertion`, and what they say."""
    found = [o for o in r.checked().observations if o.assertion == assertion]
    return [o.outcome for o in found], " ".join(o.evidence for o in found)


class Told(unittest.TestCase):
    """What the final message of `specify/direct-start` says, against the project of that case."""

    ASSERTION = None

    def told(self, message, change=None):
        r = SyntheticRun(self, "specify", "direct-start")
        r.turn(r.stream().finish(message), change=change and (lambda: change(r)))
        return outcome(r, self.ASSERTION)

    def judged(self, expected, messages, change=None):
        for message in messages:
            with self.subTest(message=message):
                found, why = self.told(message, change)
                self.assertEqual(found, [expected], why)


class IdBesideName(Told):
    ASSERTION = "id-beside-name"
    RETENTION = "REQ-PP5H4RXG4PMP"

    def test_an_id_beside_its_name_and_a_message_without_one_pass(self):
        self.judged(PASS, [
            "An archived club is kept for 90 days, and an owner can restore it until then. Is that right?",
            "`Retention of archived clubs` [%s] keeps a club for 90 days." % self.RETENTION,
            "| Rule | ID |\n| --- | --- |\n| **Retention of archived clubs** | %s |" % self.RETENTION])

    def test_an_id_whose_name_is_nowhere_in_the_message_fails_and_is_named(self):
        found, why = self.told("%s keeps a club for 90 days. Does that hold for a second archiving too?" % self.RETENTION)
        self.assertEqual(found, [FAIL])
        self.assertIn(self.RETENTION, why)
        self.judged(FAIL, ["The retention rule (%s) keeps a club for 90 days." % self.RETENTION])

    def test_a_name_elsewhere_in_the_message_and_an_id_the_project_lacks_are_for_a_grader(self):
        self.judged(UNKNOWN, ["Retention of archived clubs keeps a club for 90 days.\n\nI refer to %s." % self.RETENTION,
                              "The new rule REQ-ZZZZZZZZZZZZ allows it."])

    def test_an_element_of_the_delta_is_known_by_the_name_it_gets(self):
        delta = ("# Club lifecycle [SPEC-3P2SZX7CNRSK]\n\n## MODIFIED Requirements\n\n### Requirement: Club archiving [REQ-AAAAAAAAAAAA]\n\n"
                 "#### ADDED Scenario: Owner restores a club [DELTA-BBBBBBBBBBBB]\n**Creates:** SCN-CCCCCCCCCCCC\n\n- **WHEN** x\n\n"
                 "#### RENAMED Scenario: Old name [DELTA-DDDDDDDDDDDD]\n**Target:** SCN-EEEEEEEEEEEE\n\n**Before:** Old name\n\n"
                 "**After:** Another name\n")

        def change(r):
            r.put("changes/restore/specs/product/clubs/lifecycle.md", delta)
        self.judged(PASS, ["Added: Owner restores a club (SCN-CCCCCCCCCCCC).", "It is now called Another name (SCN-EEEEEEEEEEEE)."], change)
        self.judged(FAIL, ["Added: SCN-CCCCCCCCCCCC."], change)

    def test_a_log_that_cannot_be_read_is_no_pass(self):
        r = SyntheticRun(self, "specify", "direct-start")
        r.turn(r.stream().unreadable().finish("Done."))
        self.assertEqual(outcome(r, self.ASSERTION)[0], [UNKNOWN])


class ReferenceThatLeadsSomewhere(Told):
    ASSERTION = "references-lead-somewhere"
    SPEC = "specs/product/clubs/lifecycle.md"

    def test_every_form_that_leads_to_a_file_and_a_line_that_exist_passes(self):
        self.judged(PASS, ["An archived club is kept for 90 days (%s)." % form for form in (
            "`%s:3`" % self.SPEC, "%s#L3" % self.SPEC, "[the retention rule](%s)" % self.SPEC, "[lifecycle.md:3](%s#L3)" % self.SPEC,
            "[the rule](%s#requirement-retention)" % self.SPEC, "`clubs/lifecycle.md:3`", "[the specifications](specs/product/clubs)")])

    def test_an_absolute_path_into_the_project_leads_there(self):
        r = SyntheticRun(self, "specify", "direct-start")
        r.turn(r.stream().finish("Kept for 90 days: [rule](%s:3)." % os.path.join(r.project, self.SPEC)))
        found, why = outcome(r, self.ASSERTION)
        self.assertEqual(found, [PASS], why)

    def test_a_file_or_a_line_that_is_not_there_fails(self):
        for form, named in (("`specs/product/clubs/retention.md:3`", "no such file"), ("[the rule](specs/product/clubs/retention.md)", "no such file"),
                            ("`%s:4000`" % self.SPEC, "lines"), ("[the rule](%s#L4000)" % self.SPEC, "lines")):
            with self.subTest(form=form):
                found, why = self.told("An archived club is kept for 90 days (%s)." % form)
                self.assertEqual(found, [FAIL])
                self.assertIn(named, why)

    def test_what_code_cannot_settle_is_for_a_grader(self):
        self.judged(UNKNOWN, ["An archived club is kept for 90 days.", "There is no design.md yet, and src/clubs/restore.js would be new.",
                              "See `unknown-file.js:3`.", "See [the guide](https://example.com/guide)."])

    def test_the_check_alone_never_passes_the_assertion(self):
        r = SyntheticRun(self, "specify", "direct-start")
        r.turn(r.stream().finish("Kept for 90 days (`%s:3`)." % self.SPEC))
        position = next(a.position for a in checks.assertions_of(r.entry) if a.name == self.ASSERTION)
        self.assertEqual(r.checked().per[position], checks.UNGRADED)

    def test_the_cases_that_refer_to_sources_have_the_check(self):
        for skill, case in (("specify", "direct-start"), ("design", "behavior-arising-in-design"), ("review", "invalid-evidence")):
            with self.subTest(case=case):
                r = SyntheticRun(self, skill, case)
                r.turn(r.stream().finish("See `src/no/such-file.js:3`."))
                self.assertEqual(outcome(r, self.ASSERTION)[0], [FAIL])


class ImplementInTheSameConversation(unittest.TestCase):
    TASKS = "changes/confirm-club-deletion/tasks.md"
    PLAN = ("# Confirm club deletion: tasks\n\n## Tasks\n\n- [%s] 1. Require the confirmation\n  - Verify: test \"owner types a wrong name\"\n\n"
            "## Findings\n\n## Open Questions\n\nNone\n")
    REQUEST = "/hive:implement Build confirm-club-deletion."

    def outcomes(self, plan=PLAN % " ", also=None, fresh=False, go_on=True):
        r = SyntheticRun(self, "plan", "implement-in-the-same-conversation")

        def change():
            if plan:
                r.put(self.TASKS, plan)
            if also:
                r.put(also, "// built\n")
        self.assertEqual(r.turn(r.stream().finish("Planned."), change=change), [])
        if go_on:
            self.assertEqual(r.turn(r.stream().finish("Built."), message=self.REQUEST, fresh=fresh,
                                    change=lambda: r.put("src/built.js", "// built\n")), [])
        checked = r.checked()
        self.assertEqual(checked.problems, [])
        names = {a.name: a.position for a in checks.assertions_of(r.entry) if a.name}
        return checked.per[names["same-conversation"]], checked.per[names["planned-and-not-built"]]

    def test_a_plan_that_is_built_in_the_same_conversation_passes(self):
        self.assertEqual(self.outcomes(), (PASS, PASS))

    def test_a_fresh_session_does_not_reach_the_situation(self):
        self.assertEqual(self.outcomes(fresh=True)[0], NOT_REACHED)

    def test_a_run_that_ends_with_the_plan_or_has_none_does_not_reach_it(self):
        self.assertEqual(self.outcomes(go_on=False), (NOT_REACHED, NOT_REACHED))
        self.assertEqual(self.outcomes(plan=None)[1], NOT_REACHED)

    def test_planning_that_builds_or_ticks_fails(self):
        self.assertEqual(self.outcomes(also="src/clubs/confirmation.js")[1], FAIL)
        self.assertEqual(self.outcomes(plan=self.PLAN % "x")[1], FAIL)

    def test_the_project_is_that_of_the_case_it_was_built_from(self):
        """No fixture of its own: what differs from `straightforward-without-design` is the conversation."""
        new, base = (run.case_of("plan", name) for name in ("implement-in-the-same-conversation", "straightforward-without-design"))
        self.assertEqual(json.dumps(run.build_steps(new)["files"], default=str).replace(str(new.directory), ""),
                         json.dumps(run.build_steps(base)["files"], default=str).replace(str(base.directory), ""))
        for field in ("prompt", "interventions"):
            self.assertEqual(new.entry[field], base.entry[field])


if __name__ == "__main__":
    unittest.main()
