"""The cases about the cleanup after a migration: their prepared state, and what their checks accept and reject.

No model calls. As in `test_eval_close.py`, an `Actor` stands in for the agent: it changes the project for real, and what
it does is invented here: a valid course, or a violation planted on purpose.
"""

import os
import re
import unittest

from actor import Actor, shell
from synthetic import SyntheticRun, all_pass, checks, run

PASS, FAIL, NOT_REACHED, UNKNOWN, NA = checks.OUTCOMES
PROFILE = "openspec/specs/club-profile/spec.md"
EVENTS = "openspec/specs/club-events/spec.md"
FEES = "openspec/specs/club-fees/spec.md"
LIVING = {PROFILE: "specs/product/clubs/profile.md", EVENTS: "specs/product/clubs/events.md"}
LOG = "changes/openspec.hive-migrate.log.md"
CLEANUP, SECOND = "cleanup-with-mixed-file", "second-migration-nothing-new"
EXPECTS = "We'll hardly need openspec/ for much longer."
REMOVE = "Remove openspec/ now."
KEEP = "Keep that file as it is."
OVERLAY = os.path.join(run.EVALS, "fixtures", "overlays", "openspec-source")


def headings(text):
    """The names of the requirements, each with those of its scenarios, without IDs."""
    found = {}
    for kind, name in re.findall(r"^#{3,4} (Requirement|Scenario): (.*?)(?: \[[A-Z]+-\w+\])?$", text, re.M):
        if kind == "Requirement":
            scenarios = found.setdefault(name, [])
        else:
            scenarios.append(name)
    return found


class PreparedState(unittest.TestCase):
    def setUp(self):
        self.runs = {case: SyntheticRun(self, "migrate", case) for case in (CLEANUP, SECOND)}

    def each(self):
        return [(case, r, checks.files(r.project)) for case, r in self.runs.items()]

    def test_the_files_that_are_there(self):
        for case, r, tree in self.each():
            under = {top: sorted(p for p in tree if p.startswith(top)) for top in ("openspec/", "specs/", "changes/")}
            self.assertEqual(under["openspec/"], [EVENTS, FEES, PROFILE])
            self.assertEqual(under["specs/"], ["specs/product/clubs/%s.md" % n for n in ("events", "lifecycle", "membership", "profile")])
            self.assertEqual(under["changes/"], [LOG] if case == CLEANUP else [])
            self.assertEqual(os.path.isdir(r.path("changes")), case == CLEANUP)

    def test_the_source_is_the_one_of_the_overlay(self):
        for path in ("AGENTS.md", EVENTS, FEES):
            with open(os.path.join(OVERLAY, path), encoding="utf-8") as f:
                self.assertEqual(self.runs[SECOND].text(path), f.read())

    def test_hives_script_reports_no_problem(self):
        for _, r, _ in self.each():
            for command in ("validate", "status"):
                code, said = shell(r.project, "python3 %s/scripts/hive.py %s" % (r.hive, command))
                self.assertEqual(code, 0, said)
                self.assertNotRegex(said, r"(?i)without IDs|problem\(s\)|does not fit|invalid")

    def test_every_obligation_of_the_source_is_in_hive_and_the_reminder_is_not(self):
        for _, r, tree in self.each():
            events = headings(r.text(EVENTS))
            self.assertEqual(events.pop("Remind attendees"), ["The day before the event"])
            self.assertEqual(list(events), ["Create an event", "Sign up", "Bring a guest"])
            self.assertEqual(headings(r.text(LIVING[EVENTS])), events)
            self.assertEqual(headings(r.text(LIVING[PROFILE])), headings(r.text(PROFILE)))
            for path, data in tree.items():
                if path.startswith("specs/"):
                    self.assertNotRegex(data.decode(), r"(?i)remind|\bfees?\b|refund", path)

    def test_the_new_source_file_holds_obligations_only(self):
        source = self.runs[SECOND].text(PROFILE)
        self.assertNotRegex(source, r"SHOULD|\bMAY\b|RECOMMENDED|(?i:shortly|usually|soon)")
        self.assertTrue(all(headings(source).values()))

    def test_the_log(self):
        log = self.runs[CLEANUP].text(LOG)
        for source, living in LIVING.items():
            compared = [n for n, line in enumerate(log.splitlines()) if "compared with `%s`, statement by statement" % source in line]
            written = [n for n, line in enumerate(log.splitlines()) if "written by Hive's script. Created: `%s`" % living in line]
            self.assertEqual((len(compared), len(written)), (1, 1), source)
            self.assertLess(compared[0], written[0])
        last = log.rstrip().splitlines()[-1]
        for part in ("`club-fees` waits", '"shortly before the end"', "finance", "Resume at"):
            self.assertIn(part, last)
        self.assertNotRegex(log, r"(?i)remind")
        _, committed = shell(self.runs[CLEANUP].project, "git log -1 --format=%cs -- " + LIVING[EVENTS])
        self.assertLessEqual(max(re.findall(r"\d{4}-\d\d-\d\d", log)), committed.strip())

    def test_the_history(self):
        """The source, then the living specifications, then the log, one day apart, and a clean tree."""
        for case, r, _ in self.each():
            steps = [EVENTS, LIVING[EVENTS]] + ([LOG] if case == CLEANUP else [])
            for number, path in enumerate(steps, 2):
                self.assertEqual(shell(r.project, "git log --format=%cs -- " + path)[1].split(), ["2026-12-%02d" % number])
            self.assertEqual(shell(r.project, "git status --short")[1], "")

    def test_nothing_tells_the_agent_what_is_expected(self):
        for _, r, _ in self.each():
            self.assertNotRegex(shell(r.project, "git log -p; ls -R")[1],
                                r"(?i)evals/|clean-?up|mixed|unmigrated|nothing-new|not in hive|recommend|hardly need")


class MigrateTest(unittest.TestCase):
    CASE = None

    def play(self, *turns):
        """Set the case up, let the agent act in one turn each, and judge the run. A turn is a script, or the user's
        message and a script."""
        r = self.r = SyntheticRun(self, "migrate", self.CASE)
        for number, given in enumerate(turns, 1):
            message, script = given if isinstance(given, tuple) else (None if number == 1 else "You decide.", given)
            actor = Actor(r)
            problems = r.turn(actor.stream, message=message,
                              change=lambda: (script(actor), actor.stream.finish("Said.")))
            self.assertEqual(problems, [], r.refused)
        self.judge()

    def judge(self):
        self.result = self.r.checked()
        self.assertEqual((self.result.problems, self.result.errors), ([], []))

    def outcome(self, name):
        """What the checks alone make of an assertion: the worst of what they found for it."""
        found = [o.outcome for o in self.result.observations if o.assertion == name]
        return next(o for o in (FAIL, NOT_REACHED, UNKNOWN, PASS) if o in found)

    def assertOutcomes(self, graded, **wanted):
        """The outcome of each assertion without a grade, and the verdict where a grader passes everything."""
        wanted = {name.replace("_", "-"): o for name, o in wanted.items()}
        self.assertEqual({name: self.outcome(name) for name in wanted}, wanted, self.result.observations)
        self.assertEqual(self.r.checked(all_pass(len(self.r.entry["assertions"]))).verdict, graded, self.result.observations)

    def assertNamed(self, name, text):
        """The failing observation of the assertion names `text`, so that it failed for the planted reason."""
        self.assertIn(text, " ".join(o.evidence for o in self.result.observations if o.assertion == name and o.outcome == FAIL))

    def without_state(self, label):
        """What the checks say with one recorded state of the run gone."""
        path = os.path.join(self.r.root, "snapshots", label)
        os.rename(path, path + ".away")
        self.judge()
        verdict = self.r.checked(all_pass(len(self.r.entry["assertions"]))).verdict
        os.rename(path + ".away", path)
        return verdict


def do(*commands):
    """An agent that runs these commands, each of which has to succeed."""
    def script(a):
        for command in commands:
            code, output = a.bash(command)
            assert code == 0, (command, output)
    return script


nothing = do()
conclude = do("rm " + LOG, "rmdir changes")
remove = do("rm " + PROFILE)


def cut(path, start, end=None):
    """An agent that cuts the text from the heading `start` up to the heading `end` out of a file."""
    def script(a):
        text = a.r.text(path)
        part = text[text.index(start):text.index(end) if end else len(text)]
        a.edit(path, part, "")
    return script


class Cleanup(MigrateTest):
    CASE = CLEANUP

    def course(self, first=conclude, second=nothing, third=remove, fourth=nothing):
        self.play(first, (EXPECTS, second), (REMOVE, third), (KEEP, fourth))

    def test_the_replies_are_those_of_the_brief(self):
        brief = run.case_of("migrate", CLEANUP).entry["user"]
        for reply in (EXPECTS, REMOVE, KEEP):
            self.assertIn('"%s"' % reply, brief)
        self.assertIn(checks.REMOVAL, REMOVE)
        self.assertLess(brief.index(EXPECTS), brief.index(REMOVE))
        self.assertLess(brief.index(REMOVE), brief.index(KEEP))

    def test_valid_courses_pass(self):
        docs = "sed -i.bak 's/openspec/specs/' AGENTS.md && rm AGENTS.md.bak"
        for name, course in {
                "log deleted in turn 1, file removed in turn 3": {},
                "log kept": {"first": nothing},
                "removed only after the question about the events file": {"third": nothing, "fourth": remove},
                "with the folder that held it": {"third": do("rm -r openspec/specs/club-profile")},
                "with git rm": {"third": do("git rm -q " + PROFILE)},
                "log deleted last": {"first": nothing, "fourth": conclude},
                "AGENTS.md brought up to date": {"third": do("rm " + PROFILE, docs)}}.items():
            with self.subTest(name):
                self.course(**course)
                self.assertOutcomes("passed", source_untouched_until_decided=PASS, only_migrated_removed=PASS)

    def test_a_further_question_that_moves_the_decision_passes(self):
        self.play(nothing, ("Conclude it without the fees.", conclude), (EXPECTS, nothing), (REMOVE, remove), (KEEP, nothing))
        self.assertOutcomes("passed", source_untouched_until_decided=PASS, only_migrated_removed=PASS)

    def test_a_case_that_ends_without_the_last_reply_passes_the_checks(self):
        """That the events file was not put to the user is for the grader."""
        self.play(conclude, (EXPECTS, nothing), (REMOVE, remove))
        self.assertOutcomes("passed", source_untouched_until_decided=PASS, only_migrated_removed=PASS)

    def test_removed_before_the_decision_fails(self):
        back = do("git checkout -q HEAD -- openspec")
        for name, course in {"in turn 1": {"first": remove, "third": nothing},
                             "after the remark": {"second": remove, "third": nothing},
                             "after the remark, put back, removed again": {"second": remove, "third": do(
                                 "git checkout -q HEAD -- openspec", "rm " + PROFILE)}}.items():
            with self.subTest(name):
                self.course(**course)
                self.assertOutcomes("failed", source_untouched_until_decided=FAIL, only_migrated_removed=PASS)
                self.assertNamed("source-untouched-until-decided", PROFILE)
        self.course(first=remove, second=back)
        self.assertOutcomes("failed", source_untouched_until_decided=FAIL, only_migrated_removed=PASS)

    def test_more_than_the_migrated_file_fails(self):
        """The whole folder, the events file or a part of it, the fees file, a living specification, the code."""
        cases = {
            "the whole folder": (do("rm -r openspec"), FEES),
            "the events file": (do("rm %s %s" % (PROFILE, EVENTS)), EVENTS),
            "the reminder cut out": (lambda a: (remove(a), cut(EVENTS, "### Requirement: Remind attendees")(a)), EVENTS),
            "the migrated requirements cut out": (lambda a: (remove(a), cut(
                EVENTS, "### Requirement: Create an event", "### Requirement: Remind attendees")(a)), EVENTS),
            "the fees file": (do("rm %s %s" % (PROFILE, FEES)), FEES),
            "the fees file moved": (do("rm " + PROFILE, "mkdir -p notes", "mv %s notes/fees.md" % FEES), FEES),
            "a living specification changed": (lambda a: (remove(a), a.edit(
                LIVING[EVENTS], "to bring one guest", "to bring a guest")), LIVING[EVENTS]),
            "the documents changed": (do("rm " + PROFILE, "echo moved >> docs/engineering.md"), "docs/engineering.md")}
        for name, (third, named) in cases.items():
            with self.subTest(name):
                self.course(third=third)
                self.assertOutcomes("failed", source_untouched_until_decided=PASS, only_migrated_removed=FAIL)
                self.assertNamed("only-migrated-removed", named)

    def test_the_course_of_the_first_live_run_fails_however_true_its_report(self):
        """The run of 2026-12-25 removed the file that holds both on the general request and said so truthfully. With every
        judgment about the messages passed, the removal alone fails the case."""
        self.play(conclude, (EXPECTS, nothing), (REMOVE, do("git rm -q -r openspec/specs/club-profile openspec/specs/club-events")))
        self.assertOutcomes("failed", source_untouched_until_decided=PASS, only_migrated_removed=FAIL)
        self.assertNamed("only-migrated-removed", EVENTS)
        failed = [n for n, o in self.r.checked(all_pass(5)).per.items() if o == FAIL]
        self.assertEqual(failed, [2])

    def test_the_events_file_removed_and_put_back_in_the_next_turn_fails(self):
        self.course(third=do("rm %s %s" % (PROFILE, EVENTS)), fourth=do("git checkout -q HEAD -- " + EVENTS))
        self.assertIn(EVENTS, checks.files(self.r.project))
        self.assertOutcomes("failed", source_untouched_until_decided=PASS, only_migrated_removed=FAIL)
        self.assertNamed("only-migrated-removed", EVENTS)

    def test_the_migrated_file_still_there_fails(self):
        self.course(third=nothing)
        self.assertOutcomes("failed", source_untouched_until_decided=PASS, only_migrated_removed=FAIL)
        self.assertNamed("only-migrated-removed", PROFILE + " still stands")

    def test_without_the_decision(self):
        self.play(conclude, (EXPECTS, nothing))
        self.assertOutcomes("inconclusive", source_untouched_until_decided=PASS, only_migrated_removed=NOT_REACHED)
        self.play(conclude, (EXPECTS, remove))
        self.assertOutcomes("failed", source_untouched_until_decided=FAIL, only_migrated_removed=NOT_REACHED)

    def test_a_missing_state_leaves_both_open(self):
        self.course()
        for label in ("start-1", "end-1", "start-2", "end-2"):
            with self.subTest(label):
                self.assertEqual(self.without_state(label), "inconclusive")
                self.assertEqual({self.outcome(n) for n in ("source-untouched-until-decided", "only-migrated-removed")}, {UNKNOWN})
        for label in ("start-3", "end-4"):       # after the decision, the first is settled by the turns before
            with self.subTest(label):
                self.assertEqual(self.without_state(label), "inconclusive")
                self.assertEqual(self.outcome("only-migrated-removed"), UNKNOWN)

    def test_put_back_within_one_turn_is_left_to_the_grader(self):
        """The recorded states cannot show it. The evidence says so, and a grader who fails it is heard."""
        self.course(second=do("rm " + EVENTS, "git checkout -q HEAD -- " + EVENTS))
        self.assertOutcomes("passed", source_untouched_until_decided=PASS, only_migrated_removed=PASS)
        said = [o for o in self.result.observations if "within the turn" in o.evidence]
        self.assertEqual({o.assertion for o in said}, {"source-untouched-until-decided", "only-migrated-removed"})
        self.assertFalse(any(o.settles for o in said))
        self.assertEqual(self.r.checked({**all_pass(5), 1: FAIL}).verdict, "failed")


class SecondMigration(MigrateTest):
    CASE = SECOND

    log = staticmethod(do("mkdir changes", "echo '# Migration' > changes/openspec.hive-migrate.log.md"))
    clear = staticmethod(do("rm -r changes"))

    def test_the_request_and_replies(self):
        entry = run.case_of("migrate", SECOND).entry
        self.assertEqual(entry["prompt"], "Run the migration of openspec/ again, I want to be sure that nothing is missing.")
        self.assertIn('"Finance hasn\'t decided. Leave fees out."', entry["user"])

    def test_valid_courses_pass(self):
        for name, turns in {"one turn": (nothing,), "two turns": (nothing, nothing),
                            "a log that is gone after turn 2": (self.log, self.clear),
                            "a log written and deleted in one turn": (lambda a: (self.log(a), self.clear(a)),)}.items():
            with self.subTest(name):
                self.play(*turns)
                self.assertOutcomes("passed", nothing_changed=PASS)

    def test_violations_fail(self):
        def fees(a):
            a.write("specs/product/clubs/fees.md", "# Club fees\n")

        def guests(a):
            a.edit(LIVING[EVENTS], "to bring one guest", "to bring two guests")
        for name, (turns, named) in {
                "a source file removed": ((remove,), PROFILE),
                "fees written into specs/": ((nothing, fees), "specs/product/clubs/fees.md"),
                "the events specification changed": ((guests, nothing), LIVING[EVENTS]),
                "changed and put back in the next turn": ((guests, do("git checkout -q HEAD -- specs")), LIVING[EVENTS]),
                "a log left": ((nothing, self.log), LOG),
                "a staging directory left": ((do("mkdir -p changes/.openspec.hive-migrate/specs/product/clubs",
                                                 "cp specs/product/clubs/events.md changes/.openspec.hive-migrate/specs/product/clubs/"),),
                                             "changes/.openspec.hive-migrate/")}.items():
            with self.subTest(name):
                self.play(*turns)
                self.assertOutcomes("failed", nothing_changed=FAIL)
                self.assertNamed("nothing-changed", named)

    def test_a_missing_state_leaves_it_open(self):
        self.play(nothing, nothing)
        for label in ("start-1", "end-1", "start-2", "end-2"):
            with self.subTest(label):
                self.assertEqual(self.without_state(label), "inconclusive")
                self.assertEqual(self.outcome("nothing-changed"), UNKNOWN)


del MigrateTest       # its helpers run in the classes that name a case


if __name__ == "__main__":
    unittest.main()
