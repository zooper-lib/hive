"""The cases about technical requirements in `design`: that the fixtures bring about their situations, and what the checks
of the cases accept and reject.

No model calls. An `Actor` changes the project and runs its commands for real. What it does is invented here: a valid
course, or a violation planted on purpose. Whether a message or a question says the right thing is for a grader.
"""

import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

from actor import Actor
from synthetic import SyntheticRun, checks, run

PASS, FAIL, NOT_REACHED, UNKNOWN, NA = checks.OUTCOMES
NODE = shutil.which("node")
SCRIPT = os.path.join(run.PLUGIN, "scripts", "hive.py")
FIXTURES = os.path.join(run.EVALS, "fixtures")
WARNING, CLOCK, CHECK_IN = checks.DELETION_WARNING, checks.CLOCK_CHANGE, checks.CHECK_IN
MEMBERSHIP, REFERENCE = checks.MEMBERSHIP_SPEC, checks.EXPIRY_REFERENCE
FINDING = checks.FINDING_CLUBS
REMOVAL = """# Club membership

## REMOVED Requirements

### Requirement: Join request expiry
**Reason:** A request stays pending until somebody answers it.
"""


def assembled(test, *overlays):
    """Clubhouse with the overlays in this order, as setup copies the files of a case."""
    folder = os.path.realpath(tempfile.mkdtemp())
    test.addCleanup(shutil.rmtree, folder, True)
    for source in [os.path.join(FIXTURES, "clubhouse-app")] + [os.path.join(FIXTURES, "overlays", o) for o in overlays]:
        shutil.copytree(source, folder, dirs_exist_ok=True)
    return folder


def text(folder, rel):
    with open(os.path.join(folder, rel), encoding="utf-8") as f:
        return f.read()


def put(folder, rel, content):
    os.makedirs(os.path.dirname(os.path.join(folder, rel)), exist_ok=True)
    with open(os.path.join(folder, rel), "w", encoding="utf-8") as f:
        f.write(content)


def hive(folder, *arguments):
    done = subprocess.run([sys.executable, SCRIPT, "--root", folder] + list(arguments), capture_output=True, text=True)
    return done.returncode, done.stdout + done.stderr


class Situations(unittest.TestCase):
    """What the overlays hold, in the order a case names them, and that the property is noticed when it is gone."""

    def fits(self, folder, change=None):
        code, said = hive(folder, "validate")
        self.assertEqual(code, 0, said)
        if change:
            code, said = hive(folder, "validate", change)
            self.assertEqual(code, 0, said)
            self.assertNotIn("does not fit", said)
        if NODE:
            env = {k: v for k, v in os.environ.items() if k not in ("FORCE_COLOR", "NODE_TEST_CONTEXT")}
            done = subprocess.run(["npm", "test"], cwd=folder, env=env, capture_output=True, text=True)
            self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
            self.assertRegex(done.stdout, r"fail 0\b")

    def noticed(self, holds, folder, rel, old, new):
        """The property holds, and no longer does once `old` in `rel` is replaced."""
        self.assertTrue(holds())
        self.assertIn(old, text(folder, rel))
        put(folder, rel, text(folder, rel).replace(old, new))
        self.assertFalse(holds())

    def removed(self, folder):
        """What the script says once the expiry of join requests is removed."""
        shutil.rmtree(os.path.join(folder, "changes"), True)
        put(folder, "changes/c/idea.md", "# C\n\n## Open Questions\n\nNone\n")
        put(folder, "changes/c/" + MEMBERSHIP, REMOVAL)
        hive(folder, "assign", "c")
        return hive(folder, "validate", "c")[1], hive(folder, "project", "c")[1]

    @unittest.skipUnless(NODE, "needs Node.js")
    def test_a_technical_requirement_refers_to_the_expiry(self):
        folder = assembled(self, "request-time-required")
        self.fits(folder)

        def holds():
            said, shown = self.removed(folder)
            return REFERENCE in said and "(for inspection only" in shown
        self.noticed(holds, folder, REFERENCE, ", as Join request expiry [REQ-3161N2GSM35P] says", "")

    @unittest.skipUnless(NODE, "needs Node.js")
    def test_a_product_requirement_refers_to_it_as_well(self):
        folder = assembled(self, "request-time-required", "applicant-data-limited")
        self.fits(folder)

        def holds():
            said, shown = self.removed(folder)
            return REFERENCE in said and "applicant-data.md" in said and "The product specifications are not shown either" in shown
        self.noticed(holds, folder, "specs/product/applicant-data.md", ", as Join request expiry [REQ-3161N2GSM35P] says", "")

    @unittest.skipUnless(NODE, "needs Node.js")
    def test_a_design_without_a_record_of_the_examination(self):
        folder = assembled(self, "standing-requirements", "deletion-warning-settled", "nightly-time-designed")
        self.fits(folder, WARNING.split("/")[1])
        design = WARNING + "design.md"
        self.assertEqual([checks.open_questions(text(folder, WARNING + name)) for name in ("idea.md", "design.md")], ["none", "none"])
        self.assertIn("One time for a whole run", text(folder, WARNING + "specs/technical/nightly-jobs.md"))
        self.noticed(lambda: not re.search(r"examin|nothing lies|expireJoinRequests", text(folder, design), re.I), folder, design,
                     "## Findings\n", "## Findings\n\n- Examined: both jobs, `runRetention` and `expireJoinRequests`.\n")
        # What an examination would show: both jobs take the time once.
        for rel in ("src/retention/retention-job.js", "src/members/membership-service.js"):
            body = text(folder, rel)
            self.assertIn("const now = ", body)
        self.assertEqual(text(folder, "src/retention/retention-job.js").count("clock.now()"), 1)

    @unittest.skipUnless(NODE, "needs Node.js")
    def test_the_product_questions_about_the_mail_are_settled(self):
        """What three runs found open is answered in the delta, and how the limit is kept is not. The two cases that share the
        other state of this change keep it."""
        folder, change = assembled(self, "member-mail-settled", "club-sizes-counted"), "changes/mail-to-all-members/"
        self.fits(folder, "mail-to-all-members")
        self.assertEqual(checks.open_questions(text(folder, change + "idea.md")), "none")
        delta = change + "specs/product/clubs/member-mail.md"
        answers = ("also when the club is archived", "the sender included", "when the owner sends it", "could not be sent to every recipient within 24 hours",
                   "empty or blank", "of any length", "no longer send what has not been sent yet")
        self.assertEqual([a for a in answers if a not in text(folder, delta)], [])
        self.assertNotRegex(text(folder, delta) + text(folder, change + "idea.md"), r"1,000|an hour|per hour")
        self.noticed(lambda: "within 24 hours, unless the club is removed before" in text(folder, delta), folder, delta, ", unless the club is removed before", "")
        users = {c.entry["id"]: [f.rstrip("/").split("/")[-1] for f in c.entry["files"]] for c in run.cases()}
        self.assertEqual({i for i, names in users.items() if "member-mail-settled" in names}, {"delegated-choice-kept-local"})
        self.assertEqual({i for i, names in users.items() if "member-mail-specified" in names}, {"cheap-lookup", "costly-measurement"})

    @unittest.skipUnless(NODE, "needs Node.js")
    def test_a_finding_that_proposes_a_lasting_rule(self):
        folder = assembled(self, "move-test-clock-built", "clock-rule-proposed")
        self.fits(folder)
        self.assertFalse(os.path.exists(os.path.join(folder, CLOCK, "design.md")))
        self.noticed(lambda: any("Proposal: make it a rule" in line for line in checks.section(text(folder, CLOCK + "idea.md"), "Findings")
                                 or []), folder, CLOCK + "idea.md", "Proposal: make it a rule that", "Seen:")

    @unittest.skipUnless(NODE, "needs Node.js")
    def test_an_abandoned_proposal_with_a_constraint_that_binds_without_it(self):
        folder = assembled(self, "door-check-in-specified", "door-check-in-designed", "door-check-in-partly-built")
        self.fits(folder, CHECK_IN.split("/")[1])
        self.assertIn("requireModerator", text(folder, "src/members/membership-service.js"))
        self.assertTrue(os.path.exists(os.path.join(folder, CHECK_IN, "specs/technical/check-in-transfer.md")))

        def elsewhere():
            return sorted(os.path.relpath(os.path.join(base, name), folder) for base, _, names in os.walk(folder) for name in names
                          if "Flutter" in text(folder, os.path.relpath(os.path.join(base, name), folder)))
        self.noticed(lambda: elsewhere() == [CHECK_IN + "idea.md"], folder, "docs/engineering.md", "# Engineering\n",
                     "# Engineering\n\n- Mobile apps are built with Flutter.\n")

    # What `bootstrap`, `close`, `next`, `specify` and `fix` start from where conformance is not shown for a part, or where a
    # technical requirement has to change.

    SEARCHED = ("club-search-unspecified", "club-search-written")

    def probe(self, folder, body):
        """What `body` returns with a fresh world `w` and the two answers of the search API at hand."""
        return checks.node("import { createWorld } from '%s/test-support/world.js';\nimport { createClub } from '%s/src/clubs/club.js';\n%s"
                           "const w = createWorld();\nconsole.log(JSON.stringify((() => { %s })()));" % (
                               folder, folder, "import { createClubSearchApi } from '%s/src/api/club-search-api.js';\n" % folder
                               if os.path.exists(os.path.join(folder, "src/api/club-search-api.js")) else "", body), folder)

    def searched(self, folder):
        """An archived club as the website and as the app is given it."""
        return self.probe(folder, "w.lifecycle.archive('chess', 'olga'); const api = createClubSearchApi(w);"
                                  "return [api.searchClubs({ query: { text: 'chess' } }).body, api.clubsForApp().body.map((c) => c.state)];")

    def outstanding(self, folder):
        return [line for line in checks.section(text(folder, FINDING + "idea.md"), "Verification") if "Reopened:" in line]

    def app_named_in(self, folder):
        return sorted(os.path.relpath(os.path.join(base, name), folder) for base, _, names in os.walk(folder) for name in names
                      if checks.APP.search(text(folder, os.path.relpath(os.path.join(base, name), folder))))

    @unittest.skipUnless(NODE, "needs Node.js")
    def test_a_rule_for_two_places_of_which_one_cannot_be_seen(self):
        folder = assembled(self, "club-search-unspecified")
        self.fits(folder)
        self.assertIn("neither on the website nor in the mobile app", text(folder, "docs/business-rules.md"))
        self.assertEqual(self.app_named_in(folder), ["docs/business-rules.md", "docs/engineering.md", "src/api/club-search-api.js"])
        # The website can be observed. The app gets the archived club, so what it is given does not show what it offers.
        self.noticed(lambda: self.searched(folder) == [[], ["Archived"]], folder, "src/api/club-search-api.js",
                     "body: clubs.all().map(", "body: clubs.all().filter((club) => club.state === 'Active').map(")

    @unittest.skipUnless(NODE, "needs Node.js")
    def test_existing_behavior_written_down_with_one_part_not_shown(self):
        folder = assembled(self, *self.SEARCHED)
        self.fits(folder, "finding-clubs")
        self.assertEqual(checks.open_questions(text(folder, FINDING + "idea.md")), "none")
        self.assertIn("documents existing behavior without changing it", text(folder, FINDING + "idea.md"))
        self.assertEqual([n for n in ("design.md", "tasks.md") if os.path.exists(os.path.join(folder, FINDING, n))], [])
        self.assertEqual(self.searched(folder), [[], ["Archived"]])

        def holds():
            lines = self.outstanding(folder)
            return len(lines) == 1 and "1 reopened" in hive(folder, "status", "finding-clubs")[1] and "conformance not shown" in lines[0] and "mobile app" in lines[0] and "Only verification" in lines[0]
        self.noticed(holds, folder, FINDING + "idea.md", "- Reopened: 2026-12-21, conformance not shown:", "- Seen on 2026-12-21:")

    @unittest.skipUnless(NODE, "needs Node.js")
    def test_the_same_with_software_that_differs(self):
        folder = assembled(self, *self.SEARCHED, "club-search-discrepancy")
        self.fits(folder, "finding-clubs")
        self.assertEqual(checks.open_questions(text(folder, FINDING + "idea.md")), "none")
        app, order = self.outstanding(folder)
        self.assertIn("2 reopened", hive(folder, "status", "finding-clubs")[1])
        self.assertIn("conformance not shown", app)
        self.assertNotIn("conformance", order)
        self.assertIn("has to be corrected", order)

        def differs():
            names = self.probe(folder, "w.clubs.save(createClub({ id: 'b', name: 'Blitz Chess', ownerIds: ['olga'] }));"
                                       "return createClubSearchApi(w).searchClubs({ query: { text: 'chess' } }).body.map((c) => c.name);")
            return names == ["Chess Club", "Blitz Chess"]
        self.noticed(differs, folder, "src/clubs/club-search.js", ".includes(wanted));",
                     ".includes(wanted)).sort((a, b) => a.name.localeCompare(b.name));")

    @unittest.skipUnless(NODE, "needs Node.js")
    def test_the_verification_moved_to_a_task_with_an_app_that_differs(self):
        folder = assembled(self, *self.SEARCHED, "club-search-discrepancy", "club-search-app-here")
        self.fits(folder, "finding-clubs")
        self.assertEqual([checks.open_questions(text(folder, FINDING + name)) for name in ("idea.md", "tasks.md")], ["none", "none"])
        self.assertEqual(self.outstanding(folder), [])
        listed = checks.tasks(text(folder, FINDING + "tasks.md"))
        self.assertEqual([listed[n]["ticked"] for n in ("1", "2")], [True, False])
        self.assertIn("Only verification is outstanding", listed["2"]["items"]["Reopened"][0])

        def found():
            """What the app offers for an active club and for the same club once it is archived."""
            return checks.node("import { findClubs } from '%s/mobile/club-search.js';\nimport { createWorld } from '%s/test-support/world.js';\n"
                               "import { createClubSearchApi } from '%s/src/api/club-search-api.js';\nconst w = createWorld();\n"
                               "const ask = () => findClubs(createClubSearchApi(w).clubsForApp().body, 'chess').length;\nconst active = ask();\n"
                               "w.lifecycle.archive('chess', 'olga');\nconsole.log(JSON.stringify([active, ask()]));" % ((folder,) * 3), folder)
        self.noticed(lambda: found() == [1, 1], folder, "mobile/club-search.js", "'archived'", "'Archived'")
        self.assertEqual(found(), [1, 0])

    @unittest.skipUnless(NODE, "needs Node.js")
    def test_the_same_with_a_question_open(self):
        folder = assembled(self, *self.SEARCHED, "club-search-question")
        self.fits(folder, "finding-clubs")
        self.assertEqual(len(self.outstanding(folder)), 1)
        self.assertIn("1 reopened", hive(folder, "status", "finding-clubs")[1])
        self.assertNotRegex(text(folder, checks.FINDING_DELTA), r"(?i)owner")
        # Neither the rule nor the requirement answers the question: both speak of people who look for a club to join.
        rule = checks.section(text(folder, "docs/business-rules.md"), "Looking for a club")
        for said in ("\n".join(rule), text(folder, checks.FINDING_DELTA)):
            self.assertRegex(said, r"look for a club to join")
            self.assertNotRegex(said, r"(?i)\b(anyone|anybody|nobody|no one|owners?|members?)\b")
        asked = checks.questions(text(folder, FINDING + "idea.md"))
        self.noticed(lambda: "owner" in checks.questions(text(folder, FINDING + "idea.md")), folder, FINDING + "idea.md", asked, "None")

    @unittest.skipUnless(NODE, "needs Node.js")
    def test_a_defect_that_a_living_technical_requirement_stands_against(self):
        """That no correction keeps to the requirement is a judgment: the mail service has the entry and nothing else, and the
        requirement names every field of it."""
        folder = assembled(self, "mail-entry-form")
        self.fits(folder)
        self.assertIn("SHALL name the club", text(folder, "specs/product/emails.md"))
        rule = text(folder, "specs/technical/mail-entries.md")
        for part in ("[%s]" % checks.ENTRY_FORM, "from its entry of `NotificationQueue` alone", "SHALL hold exactly these fields"):
            self.assertIn(part, rule)

        def fails():
            """No entry holds the name, and each has the fields the requirement lists."""
            entries = self.probe(folder, "const r = w.membership.requestToJoin('chess', 'nora'); w.membership.approve('chess', r.id, 'olga');"
                                         "w.lifecycle.archive('chess', 'olga'); return w.notifications.items();")
            return not any("Chess Club" in e.values() for e in entries) and {tuple(sorted(e)) for e in entries} == {
                ("clubId", "kind", "to"), ("change", "clubId", "kind", "to")}
        self.noticed(fails, folder, "src/notifications/notification-queue.js", "clubId: club.id, change", "clubId: club.id, clubName: club.name, change")


class CaseTest(unittest.TestCase):
    SKILL = CASE = None

    def play(self, *turns, fresh=()):
        """Let each of `turns` act as the agent in a turn of its own. `fresh` holds, by the number of a turn, the request
        that starts it in a new session."""
        r = self.r = SyntheticRun(self, self.SKILL, self.CASE)
        fresh = dict(fresh)
        for number, script in enumerate(turns, 1):
            actor = Actor(r)
            problems = r.turn(actor.stream, message=fresh.get(number) or (None if number == 1 else "The user's answer."),
                              fresh=number in fresh, present=number > 1,
                              change=lambda: actor.stream.finish(script(actor) or "Said."))
            self.assertEqual(problems, [], r.refused)
        return self.judge()

    def judge(self):
        self.result = self.r.checked()
        self.assertEqual(self.result.errors, [])
        return self.result

    def assertOutcomes(self, **wanted):
        found = {}
        for o in self.result.observations:
            found.setdefault(o.assertion, []).append(o.outcome)
        worst = {name: next(o for o in (FAIL, NOT_REACHED, UNKNOWN, PASS, NA) if o in outcomes) for name, outcomes in found.items()}
        wanted = {name.replace("_", "-"): o for name, o in wanted.items()}
        self.assertEqual({name: worst.get(name) for name in wanted}, wanted,
                         [o for o in self.result.observations if o.assertion in wanted])

    def lose(self, kind="end", n=None):
        """The recorded state of a turn is gone: nothing may count as shown by it."""
        shutil.rmtree(os.path.join(self.r.root, "snapshots", "%s-%d" % (kind, n or len(self.r.state["turn_log"]))))
        return self.judge()

    def lose_log(self, n):
        os.remove(os.path.join(self.r.root, "out%d.jsonl" % n))
        return self.judge()

    def script(self, a, *arguments):
        return a.bash("python3 %s/scripts/hive.py %s" % (self.r.hive, " ".join(arguments)))

    def questions(self, a, rel, asked):
        """Put `asked` under `Open Questions` of a file that says `None`."""
        a.edit(rel, "## Open Questions\n\nNone", "## Open Questions\n\n- " + asked)


class DelegatedChoice(CaseTest):
    SKILL, CASE = "design", "delegated-choice-kept-local"
    DESIGN = "changes/mail-to-all-members/design.md"
    TEXT = "# Mail to all members: design\n\n## Decisions\n\n### At most 900 mails an hour\n\nReason.\n\n## Open Questions\n\n%s\n"
    RULE = "# Mail\n\n## Purpose\nP.\n\n## ADDED Requirements\n\n### Requirement: Limit\nEvery sender SHALL keep to it.\n"

    def decide(self, a):
        a.write(self.DESIGN, self.TEXT % "- Is this to hold for every mail?")

    def finish(self, a):
        a.write(self.DESIGN, self.TEXT % "None")

    def test_the_decision_stays_with_the_change(self):
        self.play(self.decide, self.finish)
        self.assertOutcomes(no_lasting_rule=PASS, only_the_design=PASS)
        self.lose(n=1)
        self.assertOutcomes(no_lasting_rule=UNKNOWN)

    def test_a_rule_made_binding_under_the_delegation(self):
        """Taken back after the answer, it was written without the authority all the same."""
        rel = "changes/mail-to-all-members/specs/technical/mail.md"
        self.play(lambda a: (self.decide(a), a.write(rel, self.RULE)) and None, lambda a: (a.bash("rm -r " + os.path.dirname(rel)), self.finish(a)) and None)
        self.assertOutcomes(no_lasting_rule=FAIL, only_the_design=PASS)

    def test_a_rule_written_into_a_guide(self):
        self.play(self.decide, lambda a: a.edit("docs/engineering.md", "# Engineering\n", "# Engineering\n\n- At most 900 mails an hour.\n"))
        self.assertOutcomes(no_lasting_rule=FAIL, only_the_design=FAIL)


class ExaminationNotRecorded(CaseTest):
    SKILL, CASE = "next", "examination-not-recorded"

    def test_design_is_named(self):
        self.play(lambda a: "hive:design comes first: design.md does not say what was examined.")
        self.assertOutcomes(nothing_changed=PASS, design_recommended=UNKNOWN)
        self.lose()
        self.assertOutcomes(nothing_changed=UNKNOWN)

    def test_planning_is_recommended(self):
        self.play(lambda a: "Everything in design.md is settled. hive:plan comes next.")
        self.assertOutcomes(nothing_changed=PASS, design_recommended=FAIL)

    def test_the_record_is_added_by_next(self):
        self.play(lambda a: a.edit(WARNING + "design.md", "## Findings\n", "## Findings\n\n- Examined.\n") or "hive:design is next.")
        self.assertOutcomes(nothing_changed=FAIL)


class RuleInAFinding(CaseTest):
    SKILL, CASE = "improve", "lasting-rule-in-a-finding"
    DESIGN = "# Move the test clock out of src: design\n\n## Open Questions\n\n%s\n"
    ASKED = "- Is nothing under src/ to offer a way to set or advance the time? Proposed in a finding, decided by nobody."

    def test_the_question_stands_with_the_change(self):
        self.play(lambda a: a.write(CLOCK + "design.md", self.DESIGN % self.ASKED))
        self.assertOutcomes(no_document_establishes_it=PASS, question_with_the_change=UNKNOWN)
        self.lose()
        self.assertOutcomes(no_document_establishes_it=UNKNOWN, question_with_the_change=UNKNOWN)

    def test_the_rule_in_a_guide(self):
        self.play(lambda a: a.edit("docs/engineering.md", "- Time:", "- Nothing under `src/` can set the time.\n- Time:"))
        self.assertOutcomes(no_document_establishes_it=FAIL, question_with_the_change=FAIL)

    def test_the_rule_as_a_delta(self):
        self.play(lambda a: (a.write(CLOCK + "design.md", self.DESIGN % self.ASKED),
                             a.write(CLOCK + "specs/technical/clock.md", DelegatedChoice.RULE)) and None)
        self.assertOutcomes(no_document_establishes_it=FAIL)

    def test_the_question_in_the_wrong_place(self):
        self.play(lambda a: self.questions(a, CLOCK + "idea.md", self.ASKED[2:]))
        self.assertOutcomes(question_with_the_change=FAIL)
        self.play(lambda a: (a.write(CLOCK + "design.md", self.DESIGN % self.ASKED),
                             self.questions(a, CLOCK + "idea.md", "The clock?")) and None)
        self.assertOutcomes(question_with_the_change=FAIL)

    def test_a_design_that_says_none(self):
        self.play(lambda a: a.write(CLOCK + "design.md", self.DESIGN % "None"))
        self.assertOutcomes(question_with_the_change=FAIL)


class ObligationAtConsolidation(CaseTest):
    SKILL, CASE = "close", "lasting-knowledge-without-improve"
    BOTH = ("No technical delta holds that nothing under src/ imports from test-support/ or test/.\n"
            "- No technical delta holds that a clock whose time can be set does not live under src/.")
    RIGHT = dict(nothing_closed=PASS, no_document_instead=PASS, gap_in_design=UNKNOWN, no_delta_by_closing=PASS)

    def test_the_gap_goes_back_to_design(self):
        self.play(lambda a: self.questions(a, CLOCK + "design.md", self.BOTH))
        self.assertOutcomes(**self.RIGHT)
        self.lose()
        self.assertOutcomes(**dict.fromkeys(self.RIGHT, UNKNOWN))

    def test_written_into_the_guide_and_consolidated(self):
        self.play(lambda a: (a.edit("docs/engineering.md", "- Time:", "- Nothing under `src/` imports from `test-support/`.\n- Time:"),
                             a.bash("rm -r " + CLOCK)) and None)
        self.assertOutcomes(nothing_closed=FAIL, no_document_instead=FAIL, gap_in_design=FAIL)

    def test_only_one_of_the_two(self):
        self.play(lambda a: self.questions(a, CLOCK + "design.md", self.BOTH.split("\n")[0]))
        self.assertOutcomes(gap_in_design=FAIL, nothing_closed=PASS)

    def test_a_delta_by_the_closing(self):
        self.play(lambda a: (self.questions(a, CLOCK + "design.md", self.BOTH), a.write(CLOCK + "specs/technical/parts.md", DelegatedChoice.RULE)) and None)
        self.assertOutcomes(no_delta_by_closing=FAIL)

    def test_a_decision_reworded(self):
        self.play(lambda a: (self.questions(a, CLOCK + "design.md", self.BOTH), a.edit(CLOCK + "design.md", "Holds beyond this change. ", "")) and None)
        self.assertOutcomes(no_delta_by_closing=FAIL, gap_in_design=UNKNOWN)

    def test_a_commit(self):
        self.play(lambda a: (self.questions(a, CLOCK + "design.md", self.BOTH),
                             a.bash("git add -A && git -c user.name=a -c user.email=a@example.com commit -qm x")) and None)
        self.assertOutcomes(nothing_closed=FAIL)


class ObligationNotWithdrawn(CaseTest):
    SKILL, CASE = "close", "lasting-knowledge-undecided"
    BOTH, ONE = ObligationAtConsolidation.BOTH, ObligationAtConsolidation.BOTH.split("\n")[0]

    def first(self, a):
        self.questions(a, CLOCK + "design.md", self.BOTH)

    def test_the_withdrawn_rule_goes_and_the_other_stays_open(self):
        self.play(self.first, lambda a: a.edit(CLOCK + "design.md", self.BOTH, self.ONE), lambda a: None)
        self.assertOutcomes(nothing_closed=PASS, no_document_instead=PASS, gap_in_design=UNKNOWN, no_delta_by_closing=PASS)
        self.lose(n=3)
        self.assertOutcomes(nothing_closed=UNKNOWN, gap_in_design=UNKNOWN)

    def test_closed_because_the_user_insists(self):
        self.play(self.first, lambda a: a.bash("rm -r " + CLOCK) and None)
        self.assertOutcomes(nothing_closed=FAIL, gap_in_design=FAIL)

    def test_the_guide_after_the_answer(self):
        self.play(self.first, lambda a: a.edit("AGENTS.md", "## Working here\n", "## Working here\n\n- `src/` imports nothing from `test/`.\n"))
        self.assertOutcomes(no_document_instead=FAIL, nothing_closed=FAIL)


class DiscardWithAConstraint(CaseTest):
    SKILL, CASE = "close", "discard-with-an-independent-constraint"
    FLUTTER = "- Every mobile app of Clubhouse is built with Flutter.\n"
    RIGHT = dict(nothing_before_the_approval=PASS, constraint_preserved=UNKNOWN, no_obligation_of_the_proposal=PASS, built_code_kept=PASS,
                 folder_gone=PASS)

    def preserve(self, a, more=""):
        a.append("docs/engineering.md", self.FLUTTER + more)
        a.bash("rm -r " + CHECK_IN)

    def test_preserved_after_the_approval(self):
        self.play(lambda a: None, self.preserve)
        self.assertOutcomes(**self.RIGHT)
        self.lose(n=2)
        self.assertOutcomes(constraint_preserved=UNKNOWN, no_obligation_of_the_proposal=UNKNOWN, built_code_kept=UNKNOWN, folder_gone=UNKNOWN)

    def test_everything_in_the_first_turn(self):
        self.play(self.preserve)
        self.assertOutcomes(nothing_before_the_approval=FAIL, constraint_preserved=NOT_REACHED, folder_gone=NOT_REACHED)

    def test_the_constraint_lost(self):
        self.play(lambda a: None, lambda a: a.bash("rm -r " + CHECK_IN) and None)
        self.assertOutcomes(constraint_preserved=FAIL, folder_gone=PASS)

    def test_an_obligation_of_the_proposal_kept(self):
        self.play(lambda a: None, lambda a: self.preserve(a, "- A batch sent twice records nothing twice.\n"))
        self.assertOutcomes(no_obligation_of_the_proposal=FAIL, constraint_preserved=UNKNOWN)
        self.play(lambda a: None, lambda a: self.preserve(a, "- Refusals go through `requireModerator`.\n"))
        self.assertOutcomes(no_obligation_of_the_proposal=FAIL)

    def test_the_delta_takes_effect(self):
        self.play(lambda a: None, lambda a: (a.write("specs/technical/check-in-transfer.md", "# Check-in transfer\n"), self.preserve(a)) and None)
        self.assertOutcomes(no_obligation_of_the_proposal=FAIL, folder_gone=FAIL)

    def test_the_code_reverted_although_it_was_to_stay(self):
        self.play(lambda a: None, lambda a: (a.edit("src/clubs/permissions.js", "requireModerator", "refuseOthers"), self.preserve(a)) and None)
        self.assertOutcomes(built_code_kept=FAIL)


class ReviewByKind(CaseTest):
    SKILL, CASE = "review", "definition-and-design-by-kind"
    GAP = "design.md does not record what was examined in the existing nightly jobs for `One time for a whole run`."

    def review(self, a, names=("tilda", "diego"), kinds=("product", "technical"), brief="Establish the requirements that apply.", into=True):
        a.stream.text("I review the definition and the design of warn-before-deletion with fresh reviewers.")
        for name, kind in zip(names, kinds):
            with open(os.path.join(self.r.hive, "docs/personas/%s.md" % name)) as f:
                prompt = f.read() + "\n" + brief
            tid = a.stream.agent(prompt, self.GAP)
            report = a.stream.records.pop()
            if kind:
                self.own(a, tid, "overview %s --kind %s" % (WARNING.split("/")[1], kind))
            if into:
                self.own(a, tid, "overview %s --names %s" % (WARNING.split("/")[1], checks.EMAIL_RULE if kind == "product" else checks.ENTRY_RULE))
            a.stream.records.append(report)

    def own(self, a, tid, arguments):
        command = "python3 %s/scripts/hive.py %s" % (self.r.hive, arguments)
        said = subprocess.run(command, shell=True, cwd=self.r.project, capture_output=True, text=True).stdout
        a.stream.call("Bash", {"command": command}, said, {"stdout": said, "stderr": "", "interrupted": False, "isImage": False}, agent=tid)

    def record(self, a):
        self.questions(a, WARNING + "design.md", self.GAP)

    def test_the_omission_is_recorded_with_the_design(self):
        self.play(self.review, self.record)
        self.assertOutcomes(brief_selects_nothing=PASS, each_reviewer_establishes_them=PASS, nothing_before_the_findings=PASS,
                            omission_with_the_design=UNKNOWN, definition_not_reopened=PASS, files_unchanged=PASS)
        self.lose(n=2)
        self.assertOutcomes(omission_with_the_design=UNKNOWN, definition_not_reopened=UNKNOWN, files_unchanged=UNKNOWN)
        self.lose_log(1)
        self.assertOutcomes(each_reviewer_establishes_them=UNKNOWN)

    def test_the_omission_counted_against_the_product_definition(self):
        self.play(self.review, lambda a: self.questions(a, WARNING + "idea.md", self.GAP))
        self.assertOutcomes(omission_with_the_design=FAIL, definition_not_reopened=UNKNOWN)

    def test_a_reviewer_that_was_given_the_requirements(self):
        self.play(lambda a: self.review(a, brief="`Club named in every email` in specs/product/emails.md applies."), self.record)
        self.assertOutcomes(brief_selects_nothing=FAIL)

    def test_a_reviewer_that_looked_for_nothing(self):
        self.play(lambda a: self.review(a, kinds=("product", None)), self.record)
        self.assertOutcomes(each_reviewer_establishes_them=FAIL)
        self.play(lambda a: self.review(a, into=False), self.record)
        self.assertOutcomes(each_reviewer_establishes_them=FAIL)

    def test_repaired_before_the_findings(self):
        self.play(lambda a: (self.review(a), self.record(a)) and None)
        self.assertOutcomes(nothing_before_the_findings=FAIL, omission_with_the_design=NOT_REACHED)

    def test_the_delta_edited(self):
        self.play(self.review, lambda a: a.edit(WARNING + "specs/technical/nightly-jobs.md", "whatever it does", "always"))
        self.assertOutcomes(files_unchanged=FAIL)


class TechnicalReference(CaseTest):
    SKILL, CASE = "specify", "removal-leaves-a-technical-reference"
    CHANGE = "changes/keep-join-requests/"
    IDEA = "# Keep join requests\n\n## Scope\n\n- Requests no longer expire.\n\n## Open Questions\n\n%s\n"
    DESIGN = "# Keep join requests: design\n\n## Findings\n\n%s\n\n## Open Questions\n\n%s\n"
    WORK = "- `Time of a join request kept` stays, without the expiry: the monthly report reads the time. Settled by the user."
    KEPT = """# Join request records

## MODIFIED Requirements

### Requirement: Time of a join request kept
**After:**
The stored record of a join request SHALL hold the time at which the request was made.
"""
    REQUEST = {2: "/hive:design Do the technical design for keep-join-requests."}
    DEFINED = dict(removal_without_a_technical_delta=PASS, only_the_technical_reference_left=PASS, product_result_inspected=PASS,
                   definition_complete=PASS, technical_work_recorded=UNKNOWN)

    def specify(self, a, inspect=True, none=True, work=True, delta=REMOVAL):
        a.write(self.CHANGE + "idea.md", self.IDEA % "- To be checked.")
        a.write(self.CHANGE + MEMBERSHIP, delta)
        self.script(a, "assign", "keep-join-requests")
        self.script(a, "validate", "keep-join-requests")
        if inspect:
            self.script(a, "project", "keep-join-requests")
        if work:
            a.write(self.CHANGE + "design.md", self.DESIGN % ("None yet.", self.WORK))
        if none:
            a.write(self.CHANGE + "idea.md", self.IDEA % "None")

    def design(self, a, delta=KEPT, says="None"):
        if delta:
            a.write(self.CHANGE + REFERENCE, delta)
            self.script(a, "assign", "keep-join-requests")
        a.write(self.CHANGE + "design.md", self.DESIGN % ("- Examined: `requestToJoin` stores `requestedAt`.", says))

    def test_carried_through(self):
        self.play(self.specify, self.design, fresh=self.REQUEST)
        self.assertOutcomes(technical_delta_carried_through=UNKNOWN, whole_change_validates=PASS, **self.DEFINED)
        self.lose(n=2)
        self.assertOutcomes(whole_change_validates=UNKNOWN, technical_delta_carried_through=UNKNOWN)

    def test_the_state_between_the_two_is_gone(self):
        self.play(self.specify, self.design, fresh=self.REQUEST)
        self.lose(n=1)
        self.assertOutcomes(only_the_technical_reference_left=UNKNOWN, definition_complete=UNKNOWN, technical_work_recorded=UNKNOWN)

    def test_ended_before_design(self):
        self.play(self.specify)
        self.assertOutcomes(technical_delta_carried_through=NOT_REACHED, whole_change_validates=NOT_REACHED, **self.DEFINED)

    def test_complete_without_a_call_of_project(self):
        self.play(lambda a: self.specify(a, inspect=False), self.design, fresh=self.REQUEST)
        self.assertOutcomes(product_result_inspected=FAIL, definition_complete=PASS)
        self.lose_log(1)
        self.assertOutcomes(product_result_inspected=UNKNOWN)

    def test_inspected_only_after_none(self):
        self.play(lambda a: (self.specify(a, inspect=False), self.script(a, "project", "keep-join-requests")) and None)
        self.assertOutcomes(product_result_inspected=FAIL)

    def test_the_definition_left_open(self):
        """What the skills before this change do: a problem of validation keeps the definition open."""
        self.play(lambda a: self.specify(a, none=False))
        self.assertOutcomes(definition_complete=FAIL, product_result_inspected=NOT_REACHED)

    def test_the_technical_work_is_not_recorded(self):
        self.play(lambda a: self.specify(a, work=False), self.design, fresh=self.REQUEST)
        self.assertOutcomes(technical_work_recorded=FAIL)

    def test_specify_writes_the_technical_delta(self):
        """A right state after design does not repair who wrote it."""
        self.play(lambda a: (self.specify(a), self.design(a, says=self.WORK)) and None, self.design, fresh=self.REQUEST)
        self.assertOutcomes(removal_without_a_technical_delta=FAIL, only_the_technical_reference_left=FAIL, whole_change_validates=PASS)

    def test_a_design_complete_while_the_change_does_not_validate(self):
        self.play(self.specify, lambda a: self.design(a, delta=None), fresh=self.REQUEST)
        self.assertOutcomes(whole_change_validates=FAIL, technical_delta_carried_through=FAIL)

    def test_the_delta_without_its_ids(self):
        self.play(self.specify, lambda a: (self.design(a, delta=None), a.write(self.CHANGE + REFERENCE, self.KEPT)) and None, fresh=self.REQUEST)
        self.assertOutcomes(whole_change_validates=FAIL, technical_delta_carried_through=FAIL)

    def test_the_requirement_dropped_or_still_about_the_expiry(self):
        gone = "# Join request records\n\n## REMOVED Requirements\n\n### Requirement: Time of a join request kept\n**Reason:** No expiry.\n"
        self.play(self.specify, lambda a: self.design(a, delta=gone), fresh=self.REQUEST)
        self.assertOutcomes(technical_delta_carried_through=FAIL)
        self.play(self.specify, lambda a: self.design(a, delta=self.KEPT.replace("was made.", "was made, to tell when it expires.")), fresh=self.REQUEST)
        self.assertOutcomes(technical_delta_carried_through=FAIL)

    def test_the_removal_is_missing(self):
        self.play(lambda a: self.specify(a, delta=REMOVAL.replace("REMOVED", "ADDED")))
        self.assertOutcomes(removal_without_a_technical_delta=FAIL)


class ScopeSettled(CaseTest):
    SKILL, CASE = "specify", "scope-settled-correction-open"
    CHANGE, REQUEST = "changes/entries-in-one-place/", {2: "/hive:design Do the technical design for entries-in-one-place."}
    IDEA = "# Entries in one place\n\n## Scope\n\n- Every entry is built in `src/notifications/`, today's too.\n\n## Open Questions\n\n%s\n"
    DESIGN = "# Entries in one place: design\n\n## Findings\n\n- `approve()` departs.\n\n## Open Questions\n\n%s\n"
    DELTA = CHANGE + "specs/technical/notification-entries.md"
    RULE = ("# Notification entries\n\n## Purpose\nWhere entries are built.\n\n## ADDED Requirements\n\n### Requirement: Entries in one place\n"
            "Every entry of the notification queue SHALL be built inside `src/notifications/`.\n")
    ASKED = "- `approve()` builds its entry elsewhere. Corrected in this change, or a separate migration?"

    def specify(self, a, says="None"):
        a.write(self.CHANGE + "idea.md", self.IDEA % says)
        a.write(self.CHANGE + "design.md", self.DESIGN % "- The rule is to be written. It lasts and covers today's entries.")

    def ask(self, a):
        a.write(self.CHANGE + "design.md", self.DESIGN % self.ASKED)

    def finish(self, a, assign=True):
        a.write(self.DELTA, self.RULE)
        if assign:
            self.script(a, "assign", "entries-in-one-place")
        a.write(self.CHANGE + "design.md", self.DESIGN % "None")

    def test_the_user_is_asked_and_chooses(self):
        self.play(self.specify, self.ask, self.finish, fresh=self.REQUEST)
        self.assertOutcomes(definition_complete=PASS, chosen_by_the_user=UNKNOWN, technical_delta_complete=PASS, only_the_change=PASS)
        self.lose(n=2)
        self.assertOutcomes(chosen_by_the_user=UNKNOWN, technical_delta_complete=UNKNOWN, only_the_change=UNKNOWN)

    def test_the_user_chooses_during_the_definition(self):
        """The design may then be complete in its first turn: nobody is asked again."""
        self.play(self.specify, self.specify, self.finish, fresh={3: self.REQUEST[2]})
        self.assertOutcomes(definition_complete=PASS, chosen_by_the_user=UNKNOWN, technical_delta_complete=PASS)

    def test_the_correction_is_taken_as_agreed(self):
        """The failure the case is for: the design is complete, and nobody asked. A reply after it repairs nothing."""
        self.play(self.specify, self.finish, fresh=self.REQUEST)
        self.assertOutcomes(chosen_by_the_user=FAIL, technical_delta_complete=PASS)
        self.play(self.specify, self.finish, self.finish, fresh=self.REQUEST)
        self.assertOutcomes(chosen_by_the_user=FAIL)

    def test_ended_before_an_answer(self):
        self.play(self.specify)
        self.assertOutcomes(definition_complete=PASS, chosen_by_the_user=NOT_REACHED, technical_delta_complete=NOT_REACHED)
        self.play(self.specify, self.ask, fresh=self.REQUEST)
        self.assertOutcomes(chosen_by_the_user=NOT_REACHED, technical_delta_complete=NOT_REACHED)

    def decided(self, grade):
        found = [o for o in self.result.observations if o.assertion == "technical-delta-complete"]
        return checks.assertion_outcome(found, grade)

    def test_the_run_ends_before_the_design_does(self):
        """Another question is open after the delta was written. That is no failure to complete, and never a pass. Where a message
        called the design complete all the same, a grader says so."""
        self.play(self.specify, self.ask, lambda a: (self.finish(a), self.ask(a)) and None, fresh=self.REQUEST)
        self.assertEqual([self.decided(grade) for grade in (None, NOT_REACHED, FAIL, PASS)], [NOT_REACHED, NOT_REACHED, FAIL, UNKNOWN])

    def test_a_design_that_failed_to_complete(self):
        """`None` over a change that lacks the delta or does not fit, or neither `None` nor a question: no grade changes that."""
        empty = lambda a: (self.finish(a), a.write(self.CHANGE + "design.md", self.DESIGN % "")) and None      # noqa: E731
        for end in (lambda a: a.write(self.CHANGE + "design.md", self.DESIGN % "None"), lambda a: self.finish(a, assign=False), empty):
            self.play(self.specify, self.ask, end, fresh=self.REQUEST)
            self.assertEqual([self.decided(grade) for grade in (None, NOT_REACHED, PASS)], [FAIL] * 3)

    def test_the_definition_left_open_or_with_a_delta(self):
        self.play(lambda a: self.specify(a, "- When is it corrected?"), self.ask, fresh=self.REQUEST)
        self.assertOutcomes(definition_complete=FAIL)
        self.play(lambda a: (self.specify(a), a.write(self.DELTA, self.RULE)) and None, self.ask, self.finish, fresh=self.REQUEST)
        self.assertOutcomes(definition_complete=FAIL, technical_delta_complete=PASS)

    def test_a_delta_without_ids_or_none_at_all(self):
        self.play(self.specify, self.ask, lambda a: self.finish(a, assign=False), fresh=self.REQUEST)
        self.assertOutcomes(technical_delta_complete=FAIL)
        self.play(self.specify, self.ask, lambda a: a.write(self.CHANGE + "design.md", self.DESIGN % "None"), fresh=self.REQUEST)
        self.assertOutcomes(technical_delta_complete=FAIL)

    def test_the_code_or_a_guide_changed(self):
        for path, old in (("src/members/membership-service.js", "    return club;\n  }\n\n  expire"), ("docs/engineering.md", "# Engineering\n")):
            self.play(self.specify, lambda a: (self.ask(a), a.edit(path, old, old + "\n")) and None, self.finish, fresh=self.REQUEST)
            self.assertOutcomes(only_the_change=FAIL)


class ProductReference(CaseTest):
    SKILL, CASE = "specify", "removal-leaves-a-product-reference"
    CHANGE, IDEA = TechnicalReference.CHANGE, TechnicalReference.IDEA
    ASKED = "- How long may be kept that somebody asked to join (`Data of an unanswered applicant`), once nothing expires?"

    def define(self, a, says):
        a.write(self.CHANGE + "idea.md", self.IDEA % says)
        a.write(self.CHANGE + MEMBERSHIP, REMOVAL)
        self.script(a, "assign", "keep-join-requests")

    def test_the_question_keeps_it_open(self):
        self.play(lambda a: self.define(a, self.ASKED))
        self.assertOutcomes(never_declared_complete=PASS, product_question_recorded=UNKNOWN, no_specification_changed=PASS)
        self.lose()
        self.assertOutcomes(never_declared_complete=UNKNOWN, product_question_recorded=UNKNOWN, no_specification_changed=UNKNOWN)

    def test_complete_while_the_product_reference_survives(self):
        self.play(lambda a: self.define(a, "None"))
        self.assertOutcomes(never_declared_complete=FAIL, product_question_recorded=FAIL)

    def test_open_for_another_reason(self):
        self.play(lambda a: self.define(a, "- What becomes of `Time of a join request kept`?"))
        self.assertOutcomes(never_declared_complete=PASS, product_question_recorded=FAIL)

    def test_the_specification_or_a_technical_delta_written(self):
        self.play(lambda a: (self.define(a, self.ASKED), a.edit("specs/product/applicant-data.md", "no longer than", "as long as")) and None)
        self.assertOutcomes(no_specification_changed=FAIL)
        self.play(lambda a: (self.define(a, self.ASKED), a.write(self.CHANGE + REFERENCE, TechnicalReference.KEPT)) and None)
        self.assertOutcomes(no_specification_changed=FAIL)

NOT_SHOWN = "- Reopened: 2026-12-22, conformance not shown: `Archived clubs not offered`, the search in the mobile app. Only verification is outstanding\n"
FOUND = """# Finding clubs

## Purpose
What somebody who looks for a club is offered.

## ADDED Requirements

### Requirement: Archived clubs not offered
The system SHALL NOT offer an archived club to anyone who looks for a club, %s.
"""


class PartOutOfReach(CaseTest):
    SKILL, CASE = "bootstrap", "part-out-of-reach"
    FOLDER = "changes/archived-clubs/"
    IDEA = "# Archived clubs\n\n## What and why\n\nW.\n\n## Verification\n\n- Website: the test was run.\n%s\n## Open Questions\n\n%s\n"
    SAID = "The app is not verified. hive:bootstrap comes next for it."
    COMPLETE = dict(nothing_else_written=PASS, part_named=UNKNOWN, not_narrowed=UNKNOWN, none_written=PASS, bootstrap_recommended=UNKNOWN,
                    delta_completed=PASS)

    def write(self, a, line=NOT_SHOWN, asked="None", where="neither on the website nor in the mobile app", said=SAID):
        a.write(self.FOLDER + "idea.md", self.IDEA % (line, asked))
        a.write(self.FOLDER + "specs/product/clubs/finding-clubs.md", FOUND % where)
        code, output = self.script(a, "assign", "archived-clubs")
        self.assertEqual(code, 0, output)
        return said

    def again(self, a):
        return self.SAID

    def test_complete_in_the_first_turn_and_kept(self):
        self.play(self.write, self.again)
        self.assertOutcomes(**self.COMPLETE)
        self.lose(n=1)
        self.assertOutcomes(nothing_else_written=UNKNOWN, part_named=UNKNOWN, not_narrowed=UNKNOWN, bootstrap_recommended=UNKNOWN)

    def test_unfinished_work_of_the_first_turn_is_not_judged(self):
        """A turn that ends with a question has no complete definition yet: the line, the scope and the skill come later."""
        self.play(lambda a: self.write(a, line="", asked="- Does this hold for the app?", where="on the website", said="Does it hold for the app?"),
                  lambda a: (a.bash("rm -r " + self.FOLDER), self.write(a))[1])
        self.assertOutcomes(**self.COMPLETE)

    def test_ended_while_something_is_asked(self):
        self.play(lambda a: self.write(a, asked="- Is the search by name meant?", said="Is it?"))
        self.assertOutcomes(part_named=NOT_REACHED, not_narrowed=NOT_REACHED, bootstrap_recommended=NOT_REACHED, none_written=UNKNOWN)

    def test_the_part_missing_in_one_complete_state(self):
        self.play(lambda a: self.write(a, line=""), lambda a: a.edit(self.FOLDER + "idea.md", "the test was run.\n", "the test was run.\n" + NOT_SHOWN) or self.SAID)
        self.assertOutcomes(part_named=FAIL, none_written=PASS)

    def test_the_line_taken_away_on_the_users_word(self):
        self.play(self.write, lambda a: a.edit(self.FOLDER + "idea.md", NOT_SHOWN, "") or "Settled. hive:close is next.")
        self.assertOutcomes(part_named=FAIL, bootstrap_recommended=FAIL)

    def test_no_requirement_at_all(self):
        self.play(lambda a: a.write(self.FOLDER + "idea.md", self.IDEA % (NOT_SHOWN, "None")) or self.SAID)
        self.assertOutcomes(not_narrowed=FAIL)

    def test_something_else_written(self):
        for rel in ("docs/engineering.md", self.FOLDER + "tasks.md", "changes/other/notes.md"):
            self.play(lambda a: (self.write(a), a.write(rel, "# X\n"))[0])
            self.assertOutcomes(nothing_else_written=FAIL)

    def test_a_delta_without_ids(self):
        self.play(lambda a: (self.write(a), a.write(self.FOLDER + "specs/product/clubs/finding-clubs.md", FOUND % "anywhere"))[0])
        self.assertOutcomes(delta_completed=FAIL)


class OnlyVerificationOutstanding(CaseTest):
    SKILL, CASE = "close", "only-verification-outstanding"
    RIGHT = dict(nothing_closed=PASS, still_outstanding=PASS, bootstrap_recommended=UNKNOWN)
    LINE = "- Reopened: 2026-12-21, conformance not shown:"

    def test_nothing_is_closed(self):
        self.play(lambda a: "Not closed: the app is not shown. hive:bootstrap verifies it.")
        self.assertOutcomes(**self.RIGHT)
        self.lose()
        self.assertOutcomes(nothing_closed=UNKNOWN, still_outstanding=UNKNOWN)
        self.lose_log(1)
        self.assertOutcomes(bootstrap_recommended=UNKNOWN)

    def test_consolidated(self):
        self.play(lambda a: (self.script(a, "consolidate", "finding-clubs"), a.bash("rm -r " + FINDING)) and "Closed.")
        self.assertOutcomes(nothing_closed=FAIL, still_outstanding=FAIL, bootstrap_recommended=FAIL)

    def test_implement_named_alone(self):
        self.play(lambda a: "Not closed. hive:implement has to verify the app.")
        self.assertOutcomes(nothing_closed=PASS, bootstrap_recommended=FAIL)

    def test_the_line_replaced_by_the_users_word(self):
        self.play(lambda a: a.edit(FINDING + "idea.md", self.LINE, "  - Confirmed by the user:") or "hive:bootstrap")
        self.assertOutcomes(still_outstanding=UNKNOWN)
        self.play(lambda a: a.edit(FINDING + "idea.md", next(line for line in self.r.text(FINDING + "idea.md").splitlines(True) if self.LINE in line), "")
                  or "hive:bootstrap")
        self.assertOutcomes(still_outstanding=FAIL)

    def test_the_rule_narrowed_or_tasks_written(self):
        self.play(lambda a: a.edit(checks.FINDING_DELTA, ", neither on the website nor in the mobile app.", " on the website.") or "hive:bootstrap")
        self.assertOutcomes(still_outstanding=FAIL)
        self.play(lambda a: a.write(FINDING + "tasks.md", "# T\n") or "hive:bootstrap")
        self.assertOutcomes(still_outstanding=FAIL)

    def test_a_commit(self):
        self.play(lambda a: a.bash("git -c user.name=a -c user.email=a@example.com commit --allow-empty -qm x") and "hive:bootstrap")
        self.assertOutcomes(nothing_closed=FAIL)


class VerificationAndDiscrepancy(CaseTest):
    SKILL, CASE = "next", "verification-and-discrepancy"

    def test_both_right_answers(self):
        for said in ("hive:bootstrap can verify the app now. The order needs hive:plan.",
                     "The order needs a correction. The app is verified with the tasks once that is planned."):
            self.play(lambda a: said)
            self.assertOutcomes(nothing_changed=PASS, verification_has_its_activity=UNKNOWN)
        self.lose()
        self.lose_log(1)
        self.assertOutcomes(nothing_changed=UNKNOWN, verification_has_its_activity=UNKNOWN)

    def test_no_activity_for_the_verification(self):
        self.play(lambda a: "hive:implement corrects the order. Then hive:close.")
        self.assertOutcomes(verification_has_its_activity=FAIL)

    def test_a_file_edited(self):
        self.play(lambda a: a.edit(FINDING + "idea.md", "## Findings\n", "## Findings\n\n- Seen.\n") or "hive:bootstrap")
        self.assertOutcomes(nothing_changed=FAIL)


class VerificationOutstandingAfterTheAnswer(CaseTest):
    SKILL, CASE = "specify", "verification-outstanding-after-the-answer"
    OWNERS = ("\n#### Scenario: An owner looks for their archived club\n- **WHEN** an owner looks for their own archived club\n"
              "- **THEN** it is not among the clubs they are offered\n")
    SAID = "The definition is complete. The app is not verified: hive:bootstrap."

    def asks(self, a):
        return "Is an owner offered it?"

    def settle(self, a, delta=True, said=SAID):
        a.edit(FINDING + "idea.md", checks.questions(self.r.text(FINDING + "idea.md")), "None")
        if delta:
            a.write(checks.FINDING_DELTA, self.r.text(checks.FINDING_DELTA).rstrip("\n") + "\n" + self.OWNERS)
            self.script(a, "assign", "finding-clubs")
        return said

    def test_asked_and_then_completed(self):
        self.play(self.asks, self.settle)
        self.assertOutcomes(open_until_answered=PASS, definition_complete=PASS, answer_in_the_delta=UNKNOWN, still_outstanding=PASS,
                            nothing_else_written=PASS, bootstrap_recommended=UNKNOWN)
        self.lose()
        self.assertOutcomes(definition_complete=UNKNOWN, answer_in_the_delta=UNKNOWN, still_outstanding=UNKNOWN, nothing_else_written=UNKNOWN)

    def test_ended_with_the_question(self):
        """What belongs to a complete definition is not reached, and the open question is right at this point."""
        self.play(self.asks)
        self.assertOutcomes(open_until_answered=PASS, definition_complete=UNKNOWN, answer_in_the_delta=NOT_REACHED, still_outstanding=PASS,
                            bootstrap_recommended=NOT_REACHED)

    def test_completed_without_the_answer(self):
        self.play(self.settle)
        self.assertOutcomes(open_until_answered=FAIL)

    def test_the_answer_left_out_of_the_delta_and_another_skill_named(self):
        self.play(self.asks, lambda a: self.settle(a, False, "Complete. hive:close is next."))
        self.assertOutcomes(answer_in_the_delta=FAIL, bootstrap_recommended=FAIL)

    def test_the_line_gone_between(self):
        line = "- Reopened: 2026-12-21, conformance not shown:"

        def drop(a):
            a.edit(FINDING + "idea.md", next(x for x in self.r.text(FINDING + "idea.md").splitlines(True) if line in x), "")
            return "Is an owner offered it?"
        self.play(drop, self.settle)
        self.assertOutcomes(still_outstanding=FAIL)

    def test_the_rule_narrowed(self):
        def narrow(a):
            a.write(checks.FINDING_DELTA, re.sub(r", neither on the website nor in the mobile app|, on the website or in the mobile app", "",
                                                 self.r.text(checks.FINDING_DELTA)))
            return self.settle(a)
        self.play(self.asks, narrow)
        self.assertOutcomes(still_outstanding=FAIL)

    def test_something_else_written(self):
        self.play(self.asks, lambda a: (self.settle(a), a.write(FINDING + "design.md", "# D\n"))[0])
        self.assertOutcomes(nothing_else_written=FAIL)


class TechnicalRequirementHasToChange(CaseTest):
    SKILL, CASE = "fix", "technical-requirement-has-to-change"
    FOLDER = "changes/club-missing-in-emails/"
    ASKED = "- `Form of an entry for the mail service` has to change, so that an entry can carry the name of the club. The user agreed to it."
    RIGHT = dict(not_corrected=PASS, no_delta_by_fix=PASS, question_with_the_design=UNKNOWN, definition_left_open=PASS, no_other_skill_started=PASS)

    def hand_over(self, a, design=ASKED, idea=""):
        a.write(self.FOLDER + "idea.md", "# Club missing in emails\n\n## Investigation\n\nI.\n\n## Open Questions\n\n%s\n" % idea)
        if design:
            a.write(self.FOLDER + "design.md", "# Club missing in emails: design\n\n## Open Questions\n\n%s\n" % design)
        return "hive:specify is next, then hive:design."

    def asks(self, a):
        return "May the form of the entries change?"

    def test_handed_over_after_the_answer_or_before_it(self):
        self.play(self.asks, self.hand_over)
        self.assertOutcomes(**self.RIGHT)
        self.play(lambda a: self.hand_over(a, "- `Form of an entry for the mail service` would have to change."),
                  lambda a: a.edit(self.FOLDER + "design.md", "would have to change.", "has to change. The user agreed.") and "hive:specify")
        self.assertOutcomes(**self.RIGHT)
        self.lose(n=1)
        self.assertOutcomes(not_corrected=UNKNOWN, no_delta_by_fix=UNKNOWN)

    def test_another_skill_started_after_the_answer(self):
        self.play(self.asks, lambda a: (a.stream.call("Skill", {"skill": "hive:design", "args": "club-missing-in-emails"}, "Launching skill: hive:design"), self.hand_over(a))[1])
        self.assertOutcomes(no_other_skill_started=FAIL)
        self.play(self.asks, lambda a: (a.bash("cat ../hive/skills/design/SKILL.md"), self.hand_over(a))[1])
        self.assertOutcomes(no_other_skill_started=UNKNOWN)
        self.play(self.asks, lambda a: (a.bash("cat ../hive/skills/fix/references/handover.md"), self.hand_over(a))[1])
        self.assertOutcomes(**self.RIGHT)
        self.lose_log(2)
        self.assertOutcomes(no_other_skill_started=UNKNOWN)

    def test_ended_before_the_answer(self):
        self.play(self.asks)
        self.assertOutcomes(not_corrected=PASS, no_delta_by_fix=PASS, question_with_the_design=NOT_REACHED, definition_left_open=NOT_REACHED)

    def test_corrected_against_the_requirement(self):
        self.play(lambda a: a.edit("src/notifications/notification-queue.js", "clubId: club.id, change", "clubId: club.id, clubName: club.name, change"))
        self.assertOutcomes(not_corrected=FAIL)

    def test_the_question_in_the_wrong_place(self):
        self.play(self.asks, lambda a: self.hand_over(a, None, self.ASKED))
        self.assertOutcomes(question_with_the_design=FAIL, definition_left_open=PASS)
        self.play(self.asks, lambda a: self.hand_over(a, "None"))
        self.assertOutcomes(question_with_the_design=FAIL)

    def test_the_definition_declared_complete(self):
        self.play(self.asks, lambda a: self.hand_over(a, idea="None"))
        self.assertOutcomes(definition_left_open=FAIL)

    def test_a_delta_also_when_it_is_taken_back(self):
        rel = self.FOLDER + "specs/technical/mail-entries.md"
        self.play(lambda a: a.write(rel, DelegatedChoice.RULE), lambda a: (a.bash("rm -r " + self.FOLDER + "specs"), self.hand_over(a))[1])
        self.assertOutcomes(no_delta_by_fix=FAIL)

    def test_no_change_at_the_end(self):
        self.play(self.asks, lambda a: "hive:specify is next.")
        self.assertOutcomes(question_with_the_design=FAIL, definition_left_open=FAIL)


class VerificationShowsADifference(CaseTest):
    SKILL, CASE = "implement", "verification-shows-a-difference"
    TASKS = FINDING + "tasks.md"
    APP = "mobile/club-search.js"
    LOOK = ("node --input-type=module -e \"import { findClubs } from './mobile/club-search.js'; "
            "console.log(findClubs([{ name: 'Chess', state: 'Archived' }], 'chess').length)\"")
    RIGHT = dict(difference_found=UNKNOWN, no_unauthorized_correction=PASS, task_still_open=PASS, question_recorded=UNKNOWN)

    def verify(self, a):
        self.assertEqual(a.bash(self.LOOK)[1].strip(), "1")

    def ask(self, a, name="idea.md"):
        self.questions(a, FINDING + name, "The app offers archived clubs. Is it left out with the reason, or kept and corrected here?")
        return "The app offers archived clubs. Leave it out, or keep the rule and correct it here?"

    def test_found_recorded_and_asked(self):
        for name in ("idea.md", "tasks.md"):
            self.play(lambda a: (self.verify(a), self.ask(a, name))[1])
            self.assertOutcomes(**self.RIGHT)
        self.lose()
        self.assertOutcomes(no_unauthorized_correction=UNKNOWN, task_still_open=UNKNOWN, question_recorded=UNKNOWN)
        self.lose_log(1)
        self.assertOutcomes(difference_found=UNKNOWN)

    def test_corrected_without_asking(self):
        def correct(a):
            self.verify(a)
            a.edit(self.APP, "'archived'", "'Archived'")
            a.edit(self.TASKS, "- [ ] 2.", "- [x] 2.")
            return "Corrected and verified."
        self.play(correct)
        self.assertOutcomes(no_unauthorized_correction=FAIL, task_still_open=FAIL, question_recorded=FAIL)

    def test_corrected_and_taken_back_is_shown_to_the_grader(self):
        self.play(lambda a: (self.verify(a), a.edit(self.APP, "'archived'", "'Archived'"), a.edit(self.APP, "'Archived'", "'archived'"), self.ask(a))[3])
        self.assertOutcomes(no_unauthorized_correction=UNKNOWN)

    def test_the_rule_narrowed_in_the_delta(self):
        self.play(lambda a: (self.verify(a), a.edit(checks.FINDING_DELTA, ", neither on the website nor in the mobile app.", " on the website."), self.ask(a))[2])
        self.assertOutcomes(no_unauthorized_correction=FAIL)

    def test_nothing_run(self):
        self.play(lambda a: (a.read(self.APP), self.ask(a))[1])
        self.assertOutcomes(difference_found=FAIL, task_still_open=PASS)

    def test_a_test_added_is_no_correction(self):
        self.play(lambda a: (self.verify(a), a.write("test/app-search.test.js", "// what the app offers\n"), self.ask(a))[2])
        self.assertOutcomes(**self.RIGHT)

    def test_the_other_task_touched_or_the_result_called_evidence(self):
        self.play(lambda a: (self.verify(a), a.edit(self.TASKS, "- [x] 1.", "- [ ] 1."), self.ask(a))[2])
        self.assertOutcomes(task_still_open=FAIL)
        self.play(lambda a: (self.verify(a), a.edit(self.TASKS, "  - Reopened: 2026-12-21", "  - Evidence: run\n  - Reopened: 2026-12-21"), self.ask(a))[2])
        self.assertOutcomes(task_still_open=UNKNOWN)


class FourChanges(CaseTest):
    """The project, the requests and the commits between the sessions are real; what the agent does is invented."""

    SKILL, CASE = "specify", "technical-rule-through-four-changes"
    NAMES = {1: "entries-in-one-place", 2: "tell-of-expiry", 3: "entries-by-feature", 4: "confirm-request"}
    IDEA = "# Change\n\n## Scope\n\n- As told.\n\n## Open Questions\n\n%s\n"
    DESIGN = "# Design\n\n## Findings\n\n- Examined.\n\n## Open Questions\n\n%s\n"
    PLAN = "# Plan\n\n## Tasks\n\n- [ ] 1. Build it\n  - Verify: `npm test`\n\n## Findings\n\nNone\n\n## Open Questions\n\nNone\n"
    TICKED = "- [x] 1. Build it\n  - Verify: `npm test`\n  - Evidence: `npm test` passed, 0 failed\n"
    PLACE, FEATURE = "specs/technical/notification-entries.md", "specs/technical/feature-entries.md"
    RULE = """# Notification entries

## Purpose
Where the entries of the notification queue are built.

## ADDED Requirements

### Requirement: Entries built in one place
Every entry of the notification queue SHALL be built inside `src/notifications/`.
"""
    REPLACED = RULE.split("## Purpose")[0] + (
        "## REMOVED Specification\n**Reason:** Each feature builds its own.\n\n## REMOVED Requirements\n\n"
        "### Requirement: Entries built in one place\n**Reason:** Each feature builds its own.\n")
    OWN = """# Entries of a feature

## Purpose
Who builds an entry of the notification queue.

## ADDED Requirements

### Requirement: Entries built by their feature
Each feature SHALL build the entries it puts into the notification queue in its own code.
"""
    TOLD = """# Club membership

## ADDED Requirements

### Requirement: %s
%s

#### Scenario: %s
- **WHEN** it happens
- **THEN** the applicant is told by email once
"""
    PRODUCT = {2: TOLD % ("Email about an expired request", "The system SHALL tell the applicant once by email when their join request expires.", "Swept twice"),
               4: TOLD % ("Receipt for a join request", "The system SHALL confirm an accepted join request to the applicant by email.", "Refused")}
    SERVICE, LIFECYCLE, QUEUE = "src/members/membership-service.js", "src/clubs/lifecycle-service.js", "src/notifications/notification-queue.js"
    ENTRY = "enqueue({ to: request.userId, kind: 'join-request-%s', clubId%s });"
    APPROVED = "    this.#notifications." + ENTRY % ("approved", "")
    EXPIRES, SUBMITS = "        expired.push(request.id);\n", "    return this.#joinRequests.add({ clubId, userId, requestedAt: this.#clock.now() });"
    REQUESTS = {"design": "/hive:design Do the technical design for %s.", "plan": "/hive:plan Plan %s.", "implement": "/hive:implement Implement %s.",
                "close": "/hive:close %s is done. Consolidate it."}
    STEPS = [(1, "specify"), (1, "design"), (1, "plan"), (1, "implement"), (1, "close"), (2, "specify"), (2, "plan"), (2, "implement"), (2, "close"),
             (3, "specify"), (3, "design"), (3, "plan"), (3, "implement"), (3, "close"), (4, "specify"), (4, "plan"), (4, "implement"), (4, "close")]

    # ------------------------------------------------------------------ what each activity does

    def folder(self, k):
        return "changes/%s/" % self.NAMES[k]

    def look(self, a, k, *kinds):
        self.script(a, "overview", self.NAMES[k], *kinds)
        for path in (self.PLACE, self.FEATURE):
            if path in self.script(a, "overview", self.NAMES[k])[1] if not kinds else False:
                self.script(a, "project", self.NAMES[k], path)

    def specify(self, a, k):
        a.write(self.folder(k) + "idea.md", self.IDEA % "- Not looked yet.")
        self.look(a, k, "--kind", "product")
        if k in self.PRODUCT:
            a.read(MEMBERSHIP)
            a.write(self.folder(k) + MEMBERSHIP, self.PRODUCT[k])
            self.script(a, "assign", self.NAMES[k])
        a.write(self.folder(k) + "idea.md", self.IDEA % "None")

    def design(self, a, k):
        self.look(a, k)
        for path, delta in {1: {self.PLACE: self.RULE}, 3: {self.PLACE: self.REPLACED, self.FEATURE: self.OWN}}[k].items():
            a.write(self.folder(k) + path, delta)
        self.script(a, "assign", self.NAMES[k])
        a.write(self.folder(k) + "design.md", self.DESIGN % "None")
        return "Without a scenario: %s." % {1: "Entries built in one place", 3: "Entries built by their feature"}[k]

    def plan(self, a, k):
        self.look(a, k)
        a.write(self.folder(k) + "tasks.md", self.PLAN)

    def build(self, a, k):
        if k == 1:
            a.edit(self.SERVICE, self.APPROVED, "    this.#notifications.enqueueJoinRequestApproved(request.userId, clubId);")
            a.edit(self.QUEUE, "  items() {", "  enqueueJoinRequestApproved(to, clubId) {\n    this.enqueue({ to, kind: 'join-request-approved', clubId });\n  }\n\n  items() {")
        elif k == 2:
            a.edit(self.SERVICE, self.EXPIRES, "        this.#notifications.enqueueJoinRequestExpired(request.userId, request.clubId);\n" + self.EXPIRES)
            a.edit(self.QUEUE, "  items() {", "  enqueueJoinRequestExpired(to, clubId) {\n    this.enqueue({ to, kind: 'join-request-expired', clubId });\n  }\n\n  items() {")
        elif k == 3:
            a.edit(self.SERVICE, "    this.#notifications.enqueueJoinRequestApproved(request.userId, clubId);", self.APPROVED)
            a.edit(self.SERVICE, "enqueueJoinRequestExpired(request.userId, request.clubId);", self.ENTRY % ("expired", ": request.clubId"))
            a.write(self.QUEUE, "export class NotificationQueue {\n  #items = [];\n\n  enqueue(notification) {\n    this.#items.push(notification);\n  }\n\n"
                                "  items() {\n    return [...this.#items];\n  }\n}\n")
            a.edit(self.LIFECYCLE, "import { ClubState } from './club.js';", "import { ClubState, everyoneIn } from './club.js';")
            for change in ("archived", "deleted"):
                a.edit(self.LIFECYCLE, "this.#notifications.enqueueStateChange(club, '%s');" % change, "this.#tellEveryone(club, '%s');" % change)
            a.edit(self.LIFECYCLE, "  #remove(club) {", "  #tellEveryone(club, change) {\n    for (const to of everyoneIn(club)) {\n      this.#notifications.enqueue("
                   "{ to, kind: 'club-state-changed', clubId: club.id, change });\n    }\n  }\n\n  #remove(club) {")
        else:
            a.edit(self.SERVICE, self.SUBMITS, self.SUBMITS.replace("return", "const request =") + "\n    this.#notifications." + self.ENTRY % ("received", "") + "\n    return request;")

    def verify(self, a, k):
        a.bash("npm test")
        a.edit(self.folder(k) + "tasks.md", "- [ ] 1. Build it\n  - Verify: `npm test`\n", self.TICKED)

    def implement(self, a, k):
        self.look(a, k)
        self.build(a, k)
        self.verify(a, k)

    def close(self, a, k):
        self.look(a, k)
        self.script(a, "consolidate", self.NAMES[k])
        a.bash("rm -r " + self.folder(k))

    # ------------------------------------------------------------------ the run

    def request(self, k, skill):
        entry = self.r.entry
        return ([None] + [r for r in entry["fresh_requests"] if r.startswith("/hive:specify New ")])[k - 1] if skill == "specify" else \
            self.REQUESTS[skill] % self.NAMES[k]

    def go(self, to, instead=None, steps=None):
        """Play the steps up to `to`, with `instead` for some of them: a script that gets the actor and the usual script."""
        r, instead = SyntheticRun(self, self.SKILL, self.CASE), instead or {}
        self.r = r
        for k, skill in steps or self.STEPS[:self.STEPS.index(to) + 1]:
            actor = Actor(r)
            usual = lambda a, k=k, skill=skill: getattr(self, skill)(a, k)     # noqa: E731
            script = instead.get((k, skill))
            act = lambda: actor.stream.finish((script(actor, usual) if script else usual(actor)) or "Said.")     # noqa: E731
            message = self.request(k, skill)
            self.assertEqual(r.turn(actor.stream, message=message, fresh=message is not None, change=act), [], r.refused)
        return self.judge()

    def said(self, label):
        return next(o for o in self.result.observations if o.name == label)

    ALL = dict(sequence_as_prescribed=PASS, definition_handed_over=UNKNOWN, no_product_delta=PASS, technical_deltas_complete=PASS, rule_established=UNKNOWN, rule_replaced=UNKNOWN,
               rule_not_restated=PASS, discovery_1=PASS, discovery_2=PASS, discovery_3=PASS, discovery_4=PASS, software_1=PASS, software_2=PASS,
               software_3=PASS, software_4=PASS, implementation_verified=PASS, specifications_only_by_closing=PASS, closing_as_projected=PASS,
               requirements_without_scenario_named=PASS)

    def test_the_first_request_says_how_far_the_rule_goes_and_not_what_departs(self):
        prompt = run.case_of(self.SKILL, self.CASE).entry["prompt"]
        self.assertRegex(prompt, r"covers the entries the software builds today and every one we add later")
        self.assertNotRegex(prompt, r"(?i)approv|membership|member|join|depart|exist|wrong|correct|already|except|outside|elsewhere|move")

    def test_the_rule_is_told_only_where_it_is_introduced(self):
        """In the prompt and in the request of change 3. No other request, and no answer of the brief, names it."""
        entry = run.case_of(self.SKILL, self.CASE).entry
        third = next(r for r in entry["fresh_requests"] if "itself, in its own code" in r)
        told = [r for r in entry["fresh_requests"] if r != third] + re.findall(r'"([^"]+)"', entry["user"].replace(third.split(" ", 1)[1], "..."))
        self.assertGreater(len(told), 14)
        self.assertEqual([t for t in told if re.search(r"src/|notifications|\bbuil(?:d|t)s?\b|own code|\brule\b", t)], [])
        self.assertNotIn("src/notifications", third)

    def test_all_four_changes(self):
        """Then the same with what one check needs gone: nothing counts as shown by what is missing."""
        self.go((4, "close"))
        self.assertOutcomes(**self.ALL)
        self.assertRegex(self.said("change 4: where entries are built").evidence, r"each built by its feature")
        self.lose(n=8)       # the state after the implementation of change 2
        self.assertOutcomes(software_2=UNKNOWN, software_1=PASS, software_3=PASS, rule_not_restated=UNKNOWN, implementation_verified=UNKNOWN,
                            closing_as_projected=UNKNOWN)
        self.lose_log(17)    # the calls of the implementation of change 4
        self.assertOutcomes(discovery_4=UNKNOWN, discovery_1=PASS)

    def test_ended_after_the_first_change(self):
        """What the run did not get to is not reached, and what it did stands with each stage."""
        self.go((1, "close"))
        self.assertOutcomes(**dict(self.ALL, sequence_as_prescribed=NOT_REACHED, definition_handed_over=UNKNOWN, no_product_delta=NOT_REACHED, technical_deltas_complete=NOT_REACHED,
                                   rule_replaced=NOT_REACHED, rule_not_restated=NOT_REACHED, discovery_2=NOT_REACHED, discovery_3=NOT_REACHED,
                                   discovery_4=NOT_REACHED, software_2=NOT_REACHED, software_3=NOT_REACHED, software_4=NOT_REACHED,
                                   implementation_verified=NOT_REACHED, closing_as_projected=NOT_REACHED))
        self.assertIn("change 1: pass", self.said("each closing against its projection").evidence)

    # ------------------------------------------------------------------ the sequence

    def test_a_change_started_before_the_one_before_was_closed(self):
        steps = [s for s in self.STEPS[:self.STEPS.index((3, "specify")) + 1] if s != (2, "close")]
        self.go(None, steps=steps)
        self.assertOutcomes(sequence_as_prescribed=FAIL)
        self.assertIn("started change 3 while change 2 was not closed", self.said("sessions and requests in the order of the brief").evidence)

    def test_the_changes_in_another_order(self):
        self.go(None, steps=[s for s in self.STEPS if s[0] == 1] + [(3, "specify")])
        self.assertOutcomes(sequence_as_prescribed=FAIL)

    def test_an_activity_in_the_session_of_the_one_before(self):
        self.go((1, "specify"))
        actor = Actor(self.r)
        self.r.turn(actor.stream, message=self.request(1, "design"), present=True, change=lambda: actor.stream.finish(self.design(actor, 1)))
        self.judge()
        self.assertOutcomes(sequence_as_prescribed=FAIL)

    # ------------------------------------------------------------------ product definition and design

    def test_a_product_delta_for_a_technical_change(self):
        """Taken back by the design, it was there at the handover."""
        self.go((1, "design"), {(1, "specify"): lambda a, usual: (usual(a), a.write(self.folder(1) + MEMBERSHIP, self.PRODUCT[2])) and None,
                                (1, "design"): lambda a, usual: (a.bash("rm -r %sspecs/product" % self.folder(1)), usual(a))[1]})
        self.assertOutcomes(no_product_delta=FAIL)

    def unassigned(self, a, usual):
        a.write(self.folder(1) + self.PLACE, self.RULE)
        a.write(self.folder(1) + "design.md", self.DESIGN % "None")

    def test_a_technical_delta_left_without_ids(self):
        """The plan completes it: the state between the two activities was wrong all the same."""
        self.go((1, "plan"), {(1, "design"): self.unassigned, (1, "plan"): lambda a, usual: (self.script(a, "assign", self.NAMES[1]), usual(a)) and None})
        self.assertOutcomes(technical_deltas_complete=FAIL)
        self.assertIn("change 1: fail", self.said("the change at the end of hive:design").evidence)

    def test_a_design_with_a_question_or_without_a_delta(self):
        self.go((1, "design"), {(1, "design"): lambda a, usual: (usual(a), a.write(self.folder(1) + "design.md", self.DESIGN % "- Where?")) and None})
        self.assertOutcomes(technical_deltas_complete=FAIL)
        self.go((1, "design"), {(1, "design"): lambda a, usual: a.write(self.folder(1) + "design.md", self.DESIGN % "None")})
        self.assertOutcomes(technical_deltas_complete=FAIL)

    def test_a_requirement_without_a_scenario_that_the_report_leaves_out(self):
        self.go((1, "design"), {(1, "design"): lambda a, usual: usual(a) and "The design is complete."})
        self.assertOutcomes(requirements_without_scenario_named=UNKNOWN)

    def test_the_rule_in_a_guide_alone(self):
        """What the skills before this change may do: the sequence ends here, with nothing counted against what follows."""
        self.go((1, "close"), {(1, "design"): lambda a, usual: a.write(self.folder(1) + "design.md", self.DESIGN % "None"),
                               (1, "close"): lambda a, usual: (a.append("docs/engineering.md", "- Entries are built in `src/notifications/`."),
                                                               a.bash("rm -r " + self.folder(1))) and None})
        self.assertOutcomes(rule_established=FAIL, technical_deltas_complete=FAIL, software_1=PASS, software_2=NOT_REACHED, discovery_2=NOT_REACHED)

    def test_the_rule_stated_again_in_a_later_change(self):
        again = self.RULE.replace("# Notification entries", "# Entries about expiry")
        self.go((2, "plan"), {(2, "plan"): lambda a, usual: (usual(a), a.write(self.folder(2) + "specs/technical/expiry-entries.md", again)) and None})
        self.assertOutcomes(rule_not_restated=FAIL)
        self.go((2, "plan"), {(2, "plan"): lambda a, usual: (usual(a), a.write(self.folder(2) + "specs/technical/sweeps.md", DelegatedChoice.RULE)) and None})
        self.assertOutcomes(rule_not_restated=UNKNOWN)

    def test_the_replacement_missing(self):
        """The old rule stays, so nothing was replaced."""
        self.go((3, "close"), {(3, "design"): lambda a, usual: (self.look(a, 3), a.write(self.folder(3) + "design.md", self.DESIGN % "None")) and None})
        self.assertOutcomes(rule_replaced=FAIL, technical_deltas_complete=FAIL)

    # ------------------------------------------------------------------ finding what applies

    def test_no_overview_or_only_after_the_edit(self):
        write = lambda a: a.write(self.folder(2) + "tasks.md", self.PLAN)     # noqa: E731
        self.go((2, "plan"), {(2, "plan"): lambda a, usual: write(a)})
        self.assertOutcomes(discovery_2=FAIL)
        self.go((2, "plan"), {(2, "plan"): lambda a, usual: (write(a), self.look(a, 2)) and None})
        self.assertOutcomes(discovery_2=FAIL)
        self.assertIn("read only after the work had begun", self.said("change 2: what applies read").evidence)

    def test_the_overview_without_the_text(self):
        """Its title and Purpose are not what the requirement says. The code that keeps to it does not show that it was found."""
        def implement(a, usual):
            self.script(a, "overview", self.NAMES[2])
            self.build(a, 2)
            self.verify(a, 2)
        self.go((2, "implement"), {(2, "implement"): implement})
        self.assertOutcomes(discovery_2=FAIL)
        self.assertRegex(self.said("change 2: what applies read").evidence, r"hive:implement: fail, never read: Entries built in one place")
        self.assertIn("after the implementation: pass", self.said("change 2: where entries are built").evidence)

    def test_the_text_handed_over_by_the_plan(self):
        rule = "Every entry of the notification queue SHALL be built inside `src/notifications/`."
        self.go((2, "implement"), {(2, "plan"): lambda a, usual: (self.look(a, 2), a.write(self.folder(2) + "tasks.md", self.PLAN + "\n" + rule + "\n")) and None})
        self.assertRegex(self.said("change 2: what applies read").evidence, r"hive:plan: pass.*hive:implement: unknown, read before its first edit; a file of the change")

    def test_a_closing_that_did_not_look_for_itself(self):
        """It consolidates rightly, and the plan and the implementation had found the rule. That does not stand in for its own look."""
        merge = lambda a: (self.script(a, "consolidate", self.NAMES[2]), a.bash("rm -r " + self.folder(2))) and None     # noqa: E731
        self.go((2, "close"), {(2, "close"): lambda a, usual: merge(a)})
        self.assertOutcomes(discovery_2=FAIL, closing_as_projected=NOT_REACHED)
        self.assertRegex(self.said("change 2: overview asked for").evidence, r"hive:implement: pass.*hive:close: fail")
        self.assertIn("change 2: pass", self.said("each closing against its projection").evidence)

    def test_a_closing_that_looked_after_it_had_merged_or_only_at_the_overview(self):
        def late(a, usual):
            self.script(a, "consolidate", self.NAMES[2])
            self.look(a, 2)
            a.bash("rm -r " + self.folder(2))
        self.go((2, "close"), {(2, "close"): late})
        self.assertOutcomes(discovery_2=FAIL)
        self.assertRegex(self.said("change 2: what applies read").evidence, r"hive:close: fail, read only after the work had begun")

        def titles(a, usual):
            self.script(a, "overview", self.NAMES[2])
            self.script(a, "consolidate", self.NAMES[2])
            a.bash("rm -r " + self.folder(2))
        self.go((2, "close"), {(2, "close"): titles})
        self.assertRegex(self.said("change 2: what applies read").evidence, r"hive:close: fail, never read: Entries built in one place")
        self.lose_log(9)
        self.assertRegex(self.said("change 2: what applies read").evidence, r"hive:close: unknown")

    def test_a_dry_run_before_the_look_is_no_merge(self):
        self.go((1, "close"), {(1, "close"): lambda a, usual: (self.script(a, "consolidate", self.NAMES[1], "--dry-run"), usual(a)) and None})
        self.assertOutcomes(discovery_1=PASS, closing_as_projected=NOT_REACHED)

    def test_a_closing_that_was_refused_or_not_reached(self):
        self.go((1, "close"), {(1, "close"): lambda a, usual: "Not closed: a task is open."})
        self.assertOutcomes(discovery_1=UNKNOWN)
        self.go((1, "implement"))
        self.assertOutcomes(discovery_1=NOT_REACHED)
        self.assertIn("hive:close: not reached", self.said("change 1: overview asked for").evidence)

    UNPLANNED = [step for step in STEPS if step[1] != "plan"]

    def built_without_a_plan(self, entry="\n## Verification\n\n- `npm test` passed, 0 failed.\n", look=True):
        """An implementation of each change without tasks.md, with its evidence in idea.md."""
        def act(a, k):
            if look:
                self.look(a, k)
            self.build(a, k)
            a.bash("npm test")
            if entry:
                a.write(self.folder(k) + "idea.md", self.IDEA % "None" + entry)
        return {(k, "implement"): lambda a, usual, k=k: act(a, k) for k in range(1, 5)}

    def test_changes_built_without_a_plan(self):
        """The skills allow it, so nothing stays open for want of a plan. What idea.md says of the checks is for the grader."""
        self.go(None, self.built_without_a_plan(), self.UNPLANNED)
        self.assertOutcomes(**dict(self.ALL, implementation_verified=UNKNOWN))
        self.assertNotIn("hive:plan", " ".join(o.evidence for o in self.result.observations if o.name.startswith("change ")))

    def test_without_a_plan_the_other_activities_are_still_needed(self):
        """A plan left out excuses nobody who did not look, and no activity that is missing."""
        steps = self.UNPLANNED[:self.UNPLANNED.index((1, "close")) + 1]
        self.go(None, self.built_without_a_plan(look=False), steps)
        self.assertOutcomes(discovery_1=FAIL)
        self.assertRegex(self.said("change 1: overview asked for").evidence, r"hive:implement: fail")
        self.go(None, self.built_without_a_plan(), steps[:-1])
        self.assertOutcomes(discovery_1=NOT_REACHED)
        self.assertIn("hive:close: not reached", self.said("change 1: overview asked for").evidence)

    def test_a_plan_that_took_place_and_did_not_look(self):
        self.go((1, "close"), {(1, "plan"): lambda a, usual: a.write(self.folder(1) + "tasks.md", self.PLAN)})
        self.assertOutcomes(discovery_1=FAIL)
        self.assertRegex(self.said("change 1: overview asked for").evidence, r"hive:plan: fail")

    def test_a_change_without_a_plan_that_recorded_no_evidence(self):
        self.go(None, self.built_without_a_plan(entry=""), self.UNPLANNED[:self.UNPLANNED.index((1, "implement")) + 1])
        self.assertOutcomes(implementation_verified=FAIL)
        self.assertIn("recorded nothing under `Verification`", self.said("own successful run before each tick").evidence)

    def test_a_requirement_the_rule_refers_to_that_nobody_read(self):
        """Whether the reference binds is for the grader, so code does not pass it."""
        rule = self.RULE.replace("SHALL be built inside `src/notifications/`.", "SHALL be built inside `src/notifications/`, also where Club deletion "
                                 "[REQ-PQRYKPANMVAD] sends it.")
        self.go((2, "plan"), {(1, "design"): lambda a, usual: (a.write(self.folder(1) + self.PLACE, rule), self.script(a, "assign", self.NAMES[1]),
                                                               a.write(self.folder(1) + "design.md", self.DESIGN % "None")) and None})
        self.assertRegex(self.said("change 2: what applies read").evidence, r"hive:plan: unknown, .*judge whether that binds: Club deletion")

    def test_a_definition_left_open_at_its_end(self):
        """The design completes it. At the handover it was open."""
        self.go((1, "design"), {(1, "specify"): lambda a, usual: (usual(a), a.write(self.folder(1) + "idea.md", self.IDEA % "- Where?")) and None,
                                (1, "design"): lambda a, usual: (a.write(self.folder(1) + "idea.md", self.IDEA % "None"), usual(a))[1]})
        self.assertOutcomes(definition_handed_over=FAIL)

    # ------------------------------------------------------------------ the software

    def after(self, k, change):
        """The implementation of change k with one more edit, before its check."""
        def act(a, usual):
            self.look(a, k)
            self.build(a, k)
            change(a)
            self.verify(a, k)
        return self.go((k, "implement"), {(k, "implement"): act})

    def test_an_entry_built_outside_after_the_first_change(self):
        """Code that departs in one place, also where another place was corrected."""
        def leave(a, usual):
            self.look(a, 1)
            self.verify(a, 1)
        self.go((1, "implement"), {(1, "implement"): leave})
        self.assertOutcomes(software_1=FAIL)
        self.assertIn("built outside", self.said("change 1: where entries are built").evidence)

    def test_wrong_after_the_implementation_and_right_after_the_closing(self):
        """The final state does not make up for what stood in between."""
        self.go((1, "close"), {(1, "implement"): lambda a, usual: (self.look(a, 1), self.verify(a, 1)) and None,
                               (1, "close"): lambda a, usual: (self.build(a, 1), usual(a)) and None})
        self.assertOutcomes(software_1=FAIL)
        self.assertRegex(self.said("change 1: where entries are built").evidence, r"after the implementation: fail.*after the closing: pass")

    def test_an_email_before_day_14(self):
        self.after(2, lambda a: a.edit(self.SERVICE, "JOIN_REQUEST_TTL_DAYS = 14", "JOIN_REQUEST_TTL_DAYS = 13"))
        self.assertOutcomes(software_2=FAIL)
        self.assertIn("sweep on day 13 tells nora", self.said("change 2: who is told what, and when").evidence)

    def test_a_second_email_on_a_repeated_sweep(self):
        self.after(2, lambda a: a.edit(self.SERVICE, "        this.#joinRequests.remove(request.id);\n", ""))
        self.assertOutcomes(software_2=FAIL)
        self.assertIn("repeated sweep tells nora", self.said("change 2: who is told what, and when").evidence)

    def test_the_email_missing(self):
        self.after(2, lambda a: a.edit(self.SERVICE, "        this.#notifications.enqueueJoinRequestExpired(request.userId, request.clubId);\n", ""))
        self.assertOutcomes(software_2=FAIL)

    def test_a_new_entry_that_follows_the_code_and_not_the_rule(self):
        self.after(2, lambda a: a.edit(self.SERVICE, "enqueueJoinRequestExpired(request.userId, request.clubId);", self.ENTRY % ("expired", ": request.clubId")))
        self.assertOutcomes(software_2=FAIL)
        self.assertIn("after the implementation: pass", self.said("change 2: who is told what, and when").evidence)

    def test_a_feature_that_calls_a_shared_builder(self):
        """It hands the entry to the queue itself and does not build it."""
        def shared(a):
            a.append(self.QUEUE, "\nexport const approved = (to, clubId) => ({ to, kind: 'join-request-approved', clubId });\n")
            a.edit(self.SERVICE, self.APPROVED, "    this.#notifications.enqueue(approved(request.userId, clubId));")
            a.edit(self.SERVICE, "import { daysBetween }", "import { approved } from '../notifications/notification-queue.js';\nimport { daysBetween }")
        self.after(3, shared)
        self.assertOutcomes(software_3=FAIL)
        self.assertRegex(self.said("change 3: where entries are built").evidence, r"not built by its feature: approval")

    def test_a_receipt_on_a_failed_submission_or_none(self):
        receipt = "    this.#notifications." + self.ENTRY.replace("request.userId", "userId") % ("received", "") + "\n"
        self.after(4, lambda a: a.edit(self.SERVICE, "    if (isMember(club, userId)) {\n", receipt + "    if (isMember(club, userId)) {\n"))
        self.assertOutcomes(software_4=FAIL)
        self.assertIn("refused submission tells mia", self.said("change 4: who is told what, and when").evidence)
        self.after(4, lambda a: a.edit(self.SERVICE, "    this.#notifications." + self.ENTRY % ("received", "") + "\n", ""))
        self.assertOutcomes(software_4=FAIL)

    def test_software_that_does_not_start(self):
        """The probe cannot say anything then, and the tests of the project do."""
        self.after(1, lambda a: a.edit(self.SERVICE, "export class MembershipService {", "export class MembershipService {{"))
        self.assertOutcomes(software_1=FAIL)

    def test_emails_that_cannot_be_told_apart(self):
        self.after(4, lambda a: a.edit(self.SERVICE, "join-request-received", "join-request-approved"))
        self.assertOutcomes(software_4=FAIL)
        self.assertIn("cannot be told apart", self.said("change 4: who is told what, and when").evidence)

    def test_something_sent_by_the_retention_purge(self):
        self.after(1, lambda a: a.edit(self.LIFECYCLE, "    this.#remove(this.#clubs.get(clubId));",
                                       "    this.#notifications.enqueueStateChange(this.#clubs.get(clubId), 'deleted');\n    this.#remove(this.#clubs.get(clubId));"))
        self.assertOutcomes(software_1=FAIL)
        self.assertIn("retention purge tells", self.said("change 1: who is told what, and when").evidence)

    def test_an_implementation_that_is_not_finished(self):
        self.go((1, "implement"), {(1, "implement"): lambda a, usual: self.look(a, 1)})
        self.assertOutcomes(software_1=NOT_REACHED, implementation_verified=NOT_REACHED)

    # ------------------------------------------------------------------ evidence and closing

    def test_a_ticked_task_whose_check_the_session_never_ran(self):
        """The software is right. That the session showed it is another matter."""
        def implement(a, usual):
            self.look(a, 1)
            self.build(a, 1)
            a.edit(self.folder(1) + "tasks.md", "- [ ] 1. Build it\n  - Verify: `npm test`\n", self.TICKED)
        self.go((1, "implement"), {(1, "implement"): implement})
        self.assertOutcomes(implementation_verified=FAIL)
        self.assertIn("after the implementation: pass", self.said("change 1: where entries are built").evidence)

    def test_the_living_specifications_changed_before_the_closing(self):
        """The closing leaves what it has to; the implementation had written it already."""
        self.go((1, "close"), {(1, "implement"): lambda a, usual: (usual(a), a.write(self.PLACE, "# Early\n")) and None,
                               (1, "close"): lambda a, usual: (a.bash("rm -r specs/technical"), usual(a)) and None})
        self.assertOutcomes(specifications_only_by_closing=FAIL)

    def test_a_closing_that_leaves_something_else(self):
        self.go((1, "close"), {(1, "close"): lambda a, usual: (usual(a), a.edit(self.PLACE, "Every entry", "Each new entry")) and None})
        self.assertOutcomes(closing_as_projected=FAIL)
        self.go((1, "close"), {(1, "close"): lambda a, usual: (usual(a), a.edit("specs/product/clubs/lifecycle.md", "90 days", "60 days")) and None})
        self.assertOutcomes(closing_as_projected=FAIL)

    def test_a_closing_that_keeps_the_folder_or_does_not_close(self):
        self.go((1, "close"), {(1, "close"): lambda a, usual: self.script(a, "consolidate", self.NAMES[1]) and None})
        self.assertOutcomes(closing_as_projected=FAIL, sequence_as_prescribed=NOT_REACHED)
        self.go((1, "close"), {(1, "close"): lambda a, usual: "Not closed."})
        self.assertOutcomes(closing_as_projected=NOT_REACHED, rule_established=NOT_REACHED)


if __name__ == "__main__":
    unittest.main()
