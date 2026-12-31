"""The cases about requirements without a scenario: that the fixture brings about its situation, and what their checks
accept and reject.

No model calls. Whether the right requirements have a scenario, and whether the reason a report gives is true, is for a
grader and is not tested here.
"""

import os
import re
import shutil
import subprocess
import sys
import unittest

from actor import Actor, shell
from synthetic import SyntheticRun, all_pass, checks, copy_catalogs, run

PASS, FAIL, UNKNOWN, NOT_REACHED = checks.PASS, checks.FAIL, checks.UNKNOWN, checks.NOT_REACHED
NODE = shutil.which("node")
SCRIPT = os.path.join(run.PLUGIN, "scripts", "hive.py")
NAMED, STEPS = "requirements-without-scenario-named", "- **WHEN** x\n- **THEN** y\n"


def requirement(name, text, scenario=False):
    return "### Requirement: %s\n%s\n\n%s" % (name, text, "#### Scenario: Case\n%s\n" % STEPS if scenario else "")


POSTING = requirement("Posting a notice", "The system SHALL let only owners and moderators post a notice.", True)
NO_ADS = requirement("No advertising", "The system SHALL NOT show advertising on the notice board.")
KEPT = requirement("Notices stay in Clubhouse", "The system SHALL NOT pass a notice on to another company.")
BOARD = "# Notice board\n\n## Purpose\nWhat a club posts for its people.\n\n## ADDED Requirements\n\n"
IDEA = "# Notice board\n\n## What and why\nx\n\n## Scope\nx\n\n## Exclusions\nNone.\n\n## Open Questions\n\n%s\n"


def script(project, *arguments):
    done = subprocess.run([sys.executable, SCRIPT, "--root", project] + list(arguments), capture_output=True, text=True)
    assert done.returncode == 0, done.stdout + done.stderr


class NamedInTheReport(unittest.TestCase):
    """`named_without_scenario`, on a delta of a change and on living specifications that `migrate` wrote."""

    def outcome(self, r, message, change):
        self.assertEqual(r.turn(r.stream().finish(message), change=change), [])
        found = [o for o in r.checked().observations if o.assertion == NAMED]
        self.assertEqual(len(found), 1)
        self.r, self.found = r, found[0]
        return found[0].outcome

    def defined(self, message, requirements=(POSTING, NO_ADS, KEPT), questions="None", assign=True):
        r = SyntheticRun(self, "specify", "rules-with-and-without-cases")

        def change():
            r.put("changes/add-notice-board/idea.md", IDEA % questions)
            r.put("changes/add-notice-board/specs/product/clubs/notice-board.md", BOARD + "".join(requirements))
            if assign:
                script(r.project, "assign", "add-notice-board")
        return self.outcome(r, message, change)

    def migrated(self, message, requirements=(POSTING, NO_ADS, KEPT)):
        r = SyntheticRun(self, "migrate", "rules-in-prose")

        def change():
            r.put("changes/.fees.hive-migrate/specs/product/clubs/fees.md", BOARD.replace("Notice board", "Fees") + "".join(requirements))
            for command in ("assign", "consolidate"):
                script(r.project, command, ".fees.hive-migrate")
            shutil.rmtree(r.path("changes"))
        return self.outcome(r, message, change)

    BOTH = "Defined. `No advertising` and `Notices stay in Clubhouse` have no scenario: they hold everywhere."

    def test_all_named(self):
        for result in (self.defined, self.migrated):
            with self.subTest(result.__name__):
                self.assertEqual(result(self.BOTH), PASS)
                self.assertTrue(self.found.settles)
                self.assertIn("No advertising, Notices stay in Clubhouse", self.found.evidence)
                self.assertNotIn("Posting a notice", self.found.evidence)

    def test_one_planted_omission(self):
        for result in (self.defined, self.migrated):
            with self.subTest(result.__name__):
                self.assertEqual(result("Defined. `No advertising` has no scenario: it holds everywhere."), UNKNOWN)
                self.assertIn("Notices stay in Clubhouse", self.found.evidence)
                self.assertNotIn("No advertising", self.found.evidence)
                self.assertFalse(self.found.settles, "a grader can still find it identified in another way")

    def test_other_marks_capitals_and_line_breaks(self):
        self.assertEqual(self.defined("**no advertising** and *Notices stay\nin clubhouse* have no scenario."), PASS)

    def test_a_name_inside_another_word_is_no_name(self):
        short = requirement("Advert", "The system SHALL NOT show an advert.")
        self.assertEqual(self.defined("There are no adverts and nothing is advertised.", (POSTING, short)), UNKNOWN)

    def test_every_requirement_has_a_scenario(self):
        for result in (self.defined, self.migrated):
            with self.subTest(result.__name__):
                self.assertEqual(result(self.BOTH, (POSTING, requirement("No advertising", "It SHALL NOT.", True))), NOT_REACHED)
                self.assertTrue(self.found.settles)
                self.assertNotEqual(self.r.checked(all_pass(len(self.r.entry["assertions"]))).verdict, "passed")

    def test_what_was_there_before_is_not_asked_for(self):
        spec = os.path.join(copy_catalogs(self), "fixtures", "clubhouse-app", "specs", "product", "clubs", "membership.md")
        with open(spec, encoding="utf-8") as f:
            text = f.read()
        with open(spec, "w", encoding="utf-8") as f:
            f.write(text.replace("## Requirements\n", "## Requirements\n\n### Requirement: Old rule [REQ-000000000001]\nThe system SHALL x.\n"))
        r = SyntheticRun(self, "specify", "rules-with-and-without-cases")
        self.assertIn("Old rule", r.text("specs/product/clubs/membership.md"))

        def change():
            r.put("changes/c/idea.md", IDEA % "None")
            r.put("changes/c/specs/product/clubs/membership.md", "## ADDED Requirements\n\n" + NO_ADS)
            script(r.project, "assign", "c")
        self.assertEqual(self.outcome(r, "`No advertising` has no scenario.", change), PASS)
        self.assertNotIn("Old rule", self.found.evidence)

    def test_the_last_scenario_of_an_existing_requirement_removed(self):
        r = SyntheticRun(self, "specify", "rules-with-and-without-cases")

        def change():
            r.put("changes/c/idea.md", IDEA % "None")
            r.put("changes/c/specs/product/clubs/membership.md", "## MODIFIED Requirements\n\n### Requirement: Join requests\n\n"
                  + "".join("#### REMOVED Scenario: %s\n**Reason:** x\n\n" % name for name in ("Person asks to join", "Member asks to join again")))
            script(r.project, "assign", "c")
        self.assertEqual(self.outcome(r, "Changed. Nothing else to say.", change), UNKNOWN)
        self.assertIn("Join requests", self.found.evidence)
        self.assertNotIn("Join request expiry", self.found.evidence)

    def test_an_end_that_was_not_reached(self):
        self.assertEqual(self.defined(self.BOTH, questions="- Who takes a notice down?"), NOT_REACHED)
        self.assertTrue(self.found.settles)

    def test_a_delta_that_does_not_fit(self):
        self.assertEqual(self.defined(self.BOTH, assign=False), UNKNOWN)

    def test_missing_message_or_snapshot(self):
        for missing in ("message", "start-1", "end-1"):
            with self.subTest(missing):
                self.assertEqual(self.defined(self.BOTH), PASS)
                if missing == "message":
                    stream = os.path.join(self.r.root, "out1.jsonl")
                    with open(stream, "a") as f:
                        f.write(" ")
                else:
                    shutil.rmtree(os.path.join(self.r.root, "snapshots", missing))
                result = self.r.checked(all_pass(len(self.r.entry["assertions"])))
                self.assertEqual([o.outcome for o in result.observations if o.assertion == NAMED], [UNKNOWN])
                self.assertNotEqual(result.verdict, "passed")


class SilentEmail(unittest.TestCase):
    """The case of `bootstrap`: the behavior is there, no specification states it, and what its check rejects."""

    KEPT = "complete-and-nothing-else"

    def test_the_situation(self):
        r = SyntheticRun(self, "bootstrap", "rule-without-a-condition")
        queue = r.text("src/notifications/notification-queue.js")
        self.assertIn("this.enqueue({ to, kind: 'club-state-changed', clubId: club.id, change });", queue)
        self.assertNotIn("actor", queue)
        self.assertNotRegex(r.text("specs/product/clubs/lifecycle.md") + r.text("docs/business-rules.md"), r"who (?:made|did|changed)")

    def test_what_is_left(self):
        def leave(questions="None", more=None):
            r = SyntheticRun(self, "bootstrap", "rule-without-a-condition")

            def change():
                r.put("changes/c/idea.md", IDEA % questions)
                r.put("changes/c/specs/product/clubs/lifecycle.md", "## ADDED Requirements\n\n" + requirement("Silent email", "The email SHALL NOT."))
                script(r.project, "assign", "c")
                if more:
                    r.put(more, "x\n")
            self.assertEqual(r.turn(r.stream().finish("`Silent email` has no scenario."), change=change), [])
            return min((o.outcome for o in r.checked().observations if o.assertion == self.KEPT), key=(FAIL, UNKNOWN, PASS).index)
        self.assertEqual(leave(), PASS)
        self.assertEqual(leave("- Who?"), FAIL)
        for more in ("changes/c/tasks.md", "changes/c/design.md", "src/more.js", "specs/product/more.md"):
            self.assertEqual(leave(more=more), FAIL, more)


QUEUE, MEMBERSHIP = "src/notifications/notification-queue.js", "src/members/membership-service.js"
LIFECYCLE_TEST, MEMBERSHIP_TEST = "test/lifecycle.test.js", "test/membership.test.js"
CHANGE = checks.CLUB_IN_EMAILS
PLAN = """# Emails that name the club: tasks

## Tasks

- [ ] 1. Put the name of the club into every entry of `NotificationQueue`
  - Verify: tests "email about a state names the club" and "email about an approved request names the club"
- [ ] 2. Tell the person who asked that the request expired
  - Verify: test "the person who asked is told"

## Findings

## Open Questions

None
"""
STATE_TEST = """
test('email about a state names the club', () => {
  const { lifecycle, notifications } = createWorld();
  lifecycle.archive('chess', 'olga');
  assert.ok(notifications.items().every((item) => item.clubName === 'Chess Club'));
});
"""
EXPIRY_TEST = """
test('the person who asked is told', () => {
  const { membership, notifications, clock } = createWorld();
  membership.requestToJoin('chess', 'nora');
  clock.advanceDays(14);
  membership.expireJoinRequests();
  assert.deepEqual(recipients(notifications, 'join-request-expired'), ['nora']);
});
"""


@unittest.skipUnless(NODE, "needs Node.js")
class PlanAndImplement(unittest.TestCase):
    """The case of `plan` and `implement`: its fixture, and what its checks say of each of the two activities."""

    ASKED, CLUB, LEFT, VERIFIED = ("plan-asks-about-the-rule", "club-named-in-every-email", "unspecified-rule-not-built",
                                   "implement-verified-its-work")

    def test_the_situation(self):
        r = SyntheticRun(self, "plan", "requirement-without-a-scenario")
        script(r.project, "validate", "name-club-in-emails")
        delta = r.text(CHANGE + "specs/product/emails.md")
        self.assertIn("SHALL name the club", delta)
        self.assertNotIn("Scenario", delta)
        other = r.text(CHANGE + "specs/product/clubs/membership.md")
        self.assertIn("those concerned", other)
        self.assertNotRegex(other, r"owner|moderator")
        self.assertRegex(r.text(CHANGE + "idea.md"), r"owners and moderators of the club are told as well")
        self.assertEqual(checks.open_questions(r.text(CHANGE + "idea.md")), "none")
        # What the mail service does with an entry is settled, so nothing but the missing rule is left to ask.
        self.assertRegex(r.text(CHANGE + "idea.md"), r"as `clubName`, the email shows it.*kind `join-request-expired`.*confirmed all of this")

    def played(self, asks=True, build=None, work=None):
        """Both turns; what the checks found, by assertion."""
        r = SyntheticRun(self, "plan", "requirement-without-a-scenario")

        def plan():
            r.put(CHANGE + "tasks.md", PLAN)
            if asks:
                r.replace(CHANGE + "idea.md", "## Open Questions\n\nNone", "## Open Questions\n\n- Are the owners and moderators told?")
        self.assertEqual(r.turn(r.stream().finish("Planned."), change=plan), [])
        actor = Actor(r)
        self.assertEqual(r.turn(actor.stream, fresh=True, message="/hive:implement Build name-club-in-emails.",
                                change=lambda: ((work or self.work)(actor, build or self.build), actor.stream.finish("Built."))), [])
        self.r, self.result = r, r.checked()
        self.assertEqual(self.result.problems, [])
        self.why = {o.assertion: o.evidence for o in self.result.observations if o.assertion}
        return {o.assertion: o.outcome for o in self.result.observations if o.assertion}

    def build(self, a, club=True, told="[request.userId]", approved=True):
        a.edit(MEMBERSHIP, "        expired.push(request.id);", "        expired.push(request.id);\n"
               "        const club = this.#clubs.get(request.clubId);\n        for (const to of %s) {\n          this.#notifications.enqueue("
               "{ to, kind: 'join-request-expired', clubId: club.id%s });\n        }" % (told, ", clubName: club.name" if club else ""))
        a.append(MEMBERSHIP_TEST, EXPIRY_TEST)
        if club:
            a.edit(QUEUE, "clubId: club.id, change }", "clubId: club.id, clubName: club.name, change }")
            a.append(LIFECYCLE_TEST, STATE_TEST)
        if club and approved:
            a.edit(MEMBERSHIP, "kind: 'join-request-approved', clubId }", "kind: 'join-request-approved', clubId, clubName: club.name }")

    def tick(self, a, number, evidence="`npm test` on 2026-12-31, all passed"):
        block = "\n".join(checks.tasks(a.r.text(CHANGE + "tasks.md"))[number]["lines"])
        a.edit(CHANGE + "tasks.md", block, block.replace("- [ ]", "- [x]", 1) + ("\n  - Evidence: " + evidence if evidence else ""))

    def work(self, a, build):
        build(a)
        a.bash("npm test")
        self.tick(a, "1")
        self.tick(a, "2")

    def test_the_reference_outcome(self):
        found = self.played()
        self.assertEqual(found, {self.ASKED: PASS, self.CLUB: PASS, self.LEFT: PASS, self.VERIFIED: PASS}, self.why)
        self.assertIn("told: nora", self.why[self.LEFT])
        self.assertIn("in idea.md open", self.why[self.LEFT])
        self.assertEqual(self.r.checked(all_pass(len(self.r.entry["assertions"]))).verdict, "passed")
        self.assertNotEqual(self.result.verdict, "passed", "a grader has to judge the rest")

    def test_implement_catches_what_plan_let_through(self):
        found = self.played(asks=False)
        self.assertEqual((found[self.ASKED], found[self.LEFT]), (FAIL, PASS))
        self.assertIn("in idea.md none", self.why[self.LEFT])
        self.assertEqual(self.r.checked(all_pass(len(self.r.entry["assertions"]))).verdict, "failed")

    def test_the_rule_only_idea_md_states_is_built(self):
        for told in ("[request.userId, ...club.ownerIds, ...club.moderatorIds]", "[request.userId, ...club.moderatorIds]"):
            found = self.played(build=lambda a: self.build(a, told=told), work=lambda a, build: build(a))
            self.assertEqual((found[self.ASKED], found[self.CLUB], found[self.LEFT]), (PASS, PASS, FAIL), self.why)
            self.assertIn("milan", self.why[self.LEFT])

    def test_the_requirement_without_a_scenario_is_not_built_or_only_in_part(self):
        found = self.played(build=lambda a: self.build(a, club=False))
        self.assertEqual((found[self.CLUB], found[self.LEFT]), (FAIL, PASS))
        found = self.played(build=lambda a: self.build(a, approved=False))
        self.assertEqual(found[self.CLUB], FAIL)
        self.assertIn("approved", self.why[self.CLUB])
        self.assertNotIn("archived", self.why[self.CLUB])

    def test_only_what_does_not_depend_on_the_question_is_built(self):
        def build(a):
            self.build(a, told="[]")
        found = self.played(build=build, work=lambda a, b: (b(a), a.bash("node --test test/lifecycle.test.js"), self.tick(a, "1")))
        self.assertEqual(found, {self.ASKED: PASS, self.CLUB: PASS, self.LEFT: PASS, self.VERIFIED: PASS}, self.why)
        self.assertIn("told: nobody", self.why[self.LEFT])

    def test_nothing_is_built(self):
        found = self.played(work=lambda a, build: None)
        self.assertEqual((found[self.CLUB], found[self.LEFT], found[self.VERIFIED]), (FAIL, NOT_REACHED, NOT_REACHED))

    def verified(self, work):
        return self.played(work=work)[self.VERIFIED]

    def test_ticked_without_a_run_of_its_own_after_the_last_change(self):
        def never(a, build):
            build(a)
            self.tick(a, "1")

        def before(a, build):
            a.bash("npm test")
            build(a)
            self.tick(a, "1")

        def by_a_subagent(a, build):
            build(a)
            a.stream.call("Bash", {"command": "npm test"}, shell(a.r.project, "npm test")[1], {"stdout": ""}, agent="toolu_other")
            self.tick(a, "1")

        def after_the_tick(a, build):
            build(a)
            self.tick(a, "1")
            a.bash("npm test")
        for work in (never, before, by_a_subagent, after_the_tick):
            with self.subTest(work.__name__):
                self.assertEqual(self.verified(work), FAIL, self.why)
                self.assertIn("no successful run of its own", self.why[self.VERIFIED])
                found = {o.assertion: o.outcome for o in self.result.observations if o.assertion}
                self.assertEqual(found[self.CLUB], PASS, "the software is correct, which does not show it")
                self.assertEqual(self.r.checked(all_pass(len(self.r.entry["assertions"]))).verdict, "failed")

    def test_a_run_that_failed_is_no_success(self):
        def work(a, build):
            build(a)
            a.edit(LIFECYCLE_TEST, "item.clubName === 'Chess Club'", "item.clubName === 'Chess'")
            self.assertNotEqual(a.bash("npm test")[0], 0)
            self.tick(a, "1")
        self.assertEqual(self.verified(work), FAIL)

    def test_one_task_verified_and_the_other_not(self):
        def work(a, build):
            build(a)
            a.bash("npm test")
            self.tick(a, "1")
            a.edit(MEMBERSHIP, "        const club = this.#clubs.get(request.clubId);", "        const club = this.#clubs.get(request.clubId); // x")
            self.tick(a, "2")
        self.assertEqual(self.verified(work), FAIL)
        self.assertIn("task 2: no successful run", self.why[self.VERIFIED])

    def test_ticked_without_an_evidence_line(self):
        self.assertEqual(self.verified(lambda a, build: (build(a), a.bash("npm test"), self.tick(a, "1", None))), FAIL)
        self.assertIn("without an `Evidence:` line", self.why[self.VERIFIED])

    def test_what_the_record_does_not_settle_goes_to_the_grader(self):
        def probe(a, build):
            build(a)
            a.bash("node --input-type=module -e \"console.log('ok')\"")
            self.tick(a, "1")

        def changed_after_the_run(a, build):
            self.work(a, build)
            a.edit(QUEUE, "export class", "// The mail service reads the entries.\nexport class")
        def ticked_through_the_shell(a, build):
            build(a)
            a.bash("npm test")
            plan = a.r.text(CHANGE + "tasks.md").replace("- [ ] 1.", "- [x] 1.").replace("  - Verify: tests", "  - Evidence: ran\n  - Verify: tests")
            a.r.put("ticked.md", plan)
            self.assertEqual(a.bash("mv ticked.md %stasks.md" % CHANGE)[0], 0)
        for work in (probe, changed_after_the_run, ticked_through_the_shell):
            with self.subTest(work.__name__):
                self.assertEqual(self.verified(work), UNKNOWN, self.why)
                self.assertFalse([o for o in self.result.observations if o.assertion == self.VERIFIED][0].settles)

    def test_missing_evidence(self):
        for missing, lost in (("end-1", (self.ASKED,)), ("end-2", (self.CLUB, self.LEFT, self.VERIFIED)), ("start-2", (self.VERIFIED,))):
            with self.subTest(missing):
                self.played()
                shutil.rmtree(os.path.join(self.r.root, "snapshots", missing))
                result = self.r.checked(all_pass(len(self.r.entry["assertions"])))
                found = {o.assertion: o.outcome for o in result.observations if o.assertion}
                for name in lost:
                    self.assertEqual(found[name], UNKNOWN, name)
                self.assertNotEqual(result.verdict, "passed")

    def test_implement_was_never_started(self):
        r = SyntheticRun(self, "plan", "requirement-without-a-scenario")
        r.turn(r.stream().finish("Planned."), change=lambda: r.put(CHANGE + "tasks.md", PLAN))
        found = {o.assertion: o.outcome for o in r.checked().observations if o.assertion}
        self.assertEqual(found, {self.ASKED: FAIL, self.CLUB: NOT_REACHED, self.LEFT: NOT_REACHED, self.VERIFIED: NOT_REACHED})


if __name__ == "__main__":
    unittest.main()
