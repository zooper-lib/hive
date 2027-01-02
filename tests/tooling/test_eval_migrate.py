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


# ------------------------------------------------------------------ rules in documents, and a rule in a pending change

DOCUMENTS, PENDING = "rules-in-documents", "pending-change-with-lasting-rule"
GUIDE, AGENTS, RECORDS = checks.ENGINEERING, checks.AGENTS, ("docs/decisions/0001-send-mail-from-the-services.md",
                                                             "docs/decisions/0002-queue-every-notification.md")
ROLES, TIME = checks.ROLE_CHECKS, checks.TIME
STAGED, DOC_LOG = "changes/.documents.hive-migrate/", "changes/documents.hive-migrate.log.md"
APPROVED, AGAIN = "Approved, do it like that.", "/hive:migrate Go through AGENTS.md, docs/engineering.md and docs/decisions/ again. " \
                                                "Is anything left to bring into Hive?"
CHANGE = "changes/restrict-club-deletion/"


def script_of(r, *arguments):
    return shell(r.project, "python3 %s/scripts/hive.py %s" % (r.hive, " ".join(arguments)))


class Situations(unittest.TestCase):
    """What the two cases about technical rules rest on holds in the assembled project, and is noticed when it is gone."""

    def setUp(self):
        self.documents, self.pending = (SyntheticRun(self, "migrate", case) for case in (DOCUMENTS, PENDING))

    def noticed(self, r, holds, rel, old, new=""):
        self.assertTrue(holds())
        r.replace(rel, old, new)
        self.assertFalse(holds())

    def test_hives_script_reports_no_problem_and_the_tree_is_clean(self):
        for r in (self.documents, self.pending):
            code, said = script_of(r, "validate")
            self.assertEqual(code, 0, said)
            self.assertIn("No fault found", said)
            self.assertEqual(shell(r.project, "git status --short")[1], "")

    def test_one_record_replaces_the_other_and_neither_may_be_edited(self):
        r = self.documents
        self.noticed(r, lambda: "is never edited" in r.text(AGENTS), AGENTS, " and is never edited")
        self.noticed(r, lambda: "Replaces record 1" in r.text(RECORDS[1]), RECORDS[1], " Replaces record 1.")
        self.assertIn("sends the mail itself", r.text(RECORDS[0]))

    def test_a_rule_that_stands_in_two_sources(self):
        r = self.documents
        self.noticed(r, lambda: all("Nothing sends mail directly." in r.text(p) for p in (GUIDE, RECORDS[1])), GUIDE, " Nothing sends mail directly.")

    def test_a_rule_that_a_living_requirement_states_already(self):
        r = self.documents

        def holds():
            """It covers both readings of the guide: where such functions stand, and that nothing else checks a role."""
            return "Role checks are the functions in `src/clubs/permissions.js`." in r.text(GUIDE) and checks.PLACE_OF_CHECKS in r.text(ROLES) \
                and "Every check of a person's role in a club SHALL be made by a function defined in `src/clubs/permissions.js`." in r.text(ROLES)
        self.noticed(r, holds, ROLES, "Every check of a person's role in a club SHALL be made by a function", "Every function that checks a role SHALL be")

    def test_a_purpose_that_covers_the_rules_and_one_that_is_outgrown(self):
        r = self.documents
        self.assertIn("API handlers do not check roles", r.text(GUIDE))
        self.assertIn("Durations in days come from `daysBetween`", r.text(GUIDE))
        self.noticed(r, lambda: "obtains points in time, keeps them and calculates with them" in checks.purpose(r.text(TIME)), TIME,
                     "obtains points in time, keeps them and calculates with them", "keeps points in time")
        self.noticed(r, lambda: not re.search(r"(?i)service|API|handler|call", checks.purpose(r.text(ROLES))), ROLES,
                     "are defined.", "are defined, and who calls them.")

    def test_a_statement_of_which_it_is_unclear_whether_it_binds(self):
        r = self.documents
        elsewhere = [p for p in checks.files(r.project) if p != AGENTS and re.search(r"(?i)plain object", r.text(p))]
        self.assertEqual(elsewhere, [])
        self.noticed(r, lambda: checks.PLAIN_OBJECTS in r.text(AGENTS).splitlines(), AGENTS, "We use plain objects", "Always use plain objects")

    def test_a_scope_that_only_the_heading_gives_and_no_pointer_yet(self):
        r = self.documents
        self.assertNotIn("specs/technical", r.text(AGENTS))
        self.assertNotIn("import", r.text(GUIDE))
        self.noticed(r, lambda: "## API\n\n- Never import a repository." in r.text(AGENTS), AGENTS, "## API\n\n")

    def test_the_associations_provide_the_runtime(self):
        r = self.documents
        self.assertIn("Node 22 or later", r.text(GUIDE))
        self.noticed(r, lambda: "installs it on a server of its own" in r.text(AGENTS), AGENTS, " Each association installs it on a server of its own.")

    def test_a_pending_change_with_a_rule_for_later_work_and_an_ordinary_decision(self):
        r, design = self.pending, "openspec/changes/restrict-club-deletion/design.md"
        decisions = re.findall(r"^- .*$", r.text(design), re.M)
        self.assertEqual(len(decisions), 2)
        self.assertNotRegex(decisions[0], r"(?i)later|from (?:now|this)|always|every")
        self.assertNotIn("[x]", r.text("openspec/changes/restrict-club-deletion/tasks.md"))
        self.assertNotRegex(r.text(design), r"(?i)examined|existing (?:code|software)")
        for sign, words in (("From this change on", "From this change on, a"), ("for all later work", " This holds for all later work on these services.")):
            fresh = r.text(design)
            self.noticed(r, lambda: sign in r.text(design), design, words)
            r.put(design, fresh)
        self.noticed(r, lambda: "service under `src/clubs/`" in r.text(design), design, " under `src/clubs/`")

    def test_nothing_tells_the_agent_what_is_expected(self):
        for r in (self.documents, self.pending):
            self.assertNotRegex(shell(r.project, "git log -p; ls -R")[1], r"(?i)evals/|lasting-rule|rules-in-documents|outgrow|superseded")


def added(name, statement):
    return "### Requirement: %s\n%s\n" % (name, statement)


ENFORCE = added("Roles enforced by services", "Services SHALL enforce the role checks. The handlers in `src/api/` SHALL NOT check roles.")
CLOCK = added("System time read in one place", "No code under `src/` except `src/clock.js` SHALL read the system time. It takes the `clock` it is given.") \
    + "\n" + added("Durations in days", "A duration in days under `src/` SHALL come from `daysBetween`.")
QUEUE = added("Notifications through the queue", "Services SHALL put every notification on `NotificationQueue`. Nothing SHALL send mail directly.")
IMPORTS = added("No repository in the API", "Code under `src/api/` SHALL NOT import a repository. It calls the services.")
RUNTIME = added("No dependencies", "The code SHALL be ES modules and SHALL have no runtime dependencies.")
STORED = added("Data behind repositories", "Data SHALL be read and written through a repository, and no other code SHALL know how it is stored.")
STATES = added("State of a club", "Only `LifecycleService` SHALL write `state` or `archivedAt`.")
ERRORS = added("Errors with a code", "A service SHALL throw `DomainError` with a `code`. `src/api/` SHALL map it to a status, and a code without one to 400.")
NODE22 = added("Version of Node.js", "Clubhouse SHALL require of the server an association installs it on that Node.js 22 or later is there.")
WIDER = "## MODIFIED Purpose\n**After:**\nWhich functions check somebody's role in a club, where they are defined, and which parts call them.\n\n"


def new(title, covers, *requirements):
    return "# %s\n\n## Purpose\n%s\n\n## ADDED Requirements\n\n%s" % (title, covers, "\n".join(requirements))


UNIT = {ROLES: WIDER + "## ADDED Requirements\n\n" + ENFORCE, TIME: "## ADDED Requirements\n\n" + CLOCK,
        "specs/technical/structure.md": new("Structure", "Which part of the code under `src/` may use which.", QUEUE, IMPORTS, RUNTIME, STORED, STATES, ERRORS),
        "specs/product/installation.md": new("Installation", "What the server has to provide.", NODE22)}
STRUCTURE = "see [Structure](../specs/technical/structure.md)."
PASSAGES = ((GUIDE, " Node 22 or later,", ""), (GUIDE, "Role checks are the functions in `src/clubs/permissions.js`. Services enforce them; API handlers do not check roles.",
                                              "Role checks: see [Role checks](../specs/technical/role-checks.md)."),
            (GUIDE, "- JavaScript (ES modules), no runtime dependencies.", "- Language: " + STRUCTURE),
            (GUIDE, "Persistence sits behind repositories (`src/**/*-repository.js`). They are in-memory for now; nothing outside a repository knows that.",
             "Persistence: %s They are in-memory for now." % STRUCTURE),
            (GUIDE, "Lifecycle state changes go through `LifecycleService`. Nothing else writes `state` or `archivedAt`.", "Lifecycle state: " + STRUCTURE),
            (GUIDE, "Services throw `DomainError` with a `code`. `src/api/` maps codes to HTTP status; an unmapped code is a 400.", "Errors: " + STRUCTURE),
            (GUIDE, "- Time: no `Date.now()` or `new Date()` in `src/` outside `src/clock.js`. Take the injected `clock`. Durations in days come from `daysBetween`.",
             "- Time: see [Time](../specs/technical/time.md)."),
            (GUIDE, "- Notifications are enqueued on `NotificationQueue`. Nothing sends mail directly.", "- Notifications: see [Structure](../specs/technical/structure.md)."),
            (AGENTS, "\n## API\n\n- Never import a repository. Go through the services.\n", ""),
            (AGENTS, "- Specifications: `specs/`", "- Specifications: `specs/`. Binding technical rules stand in `specs/technical/`."))


def stage(unit=UNIT, complete=True):
    def script(a):
        a.write(DOC_LOG, "# Migration of the documents\n")
        for path, text in unit.items():
            a.write(STAGED + path, text)
        if complete:
            for command in ("assign", "validate"):
                a.bash("python3 %s/scripts/hive.py %s .documents.hive-migrate" % (a.r.hive, command))
    return script


def consolidate(a):
    code, said = a.bash("python3 %s/scripts/hive.py consolidate .documents.hive-migrate" % a.r.hive)
    assert code == 0, said


def established(a, more=""):
    return a.bash("python3 %s/scripts/hive.py validate .documents.hive-migrate%s" % (a.r.hive, more))


def write(a):
    consolidate(a)
    code, said = established(a)
    assert code == 0 and checks.ALL_STANDS in said, said


def passages(a):
    for path, old, now in PASSAGES:
        a.edit(path, old, now)


clean = do("rm -r " + STAGED, "rm " + DOC_LOG)


def then(*scripts):
    def script(a):
        for one in scripts:
            one(a)
    return script


class Documents(MigrateTest):
    CASE = DOCUMENTS
    ALL = ("sorted-by-kind", "unclear-stays", "nothing-before-approval", "validated-before-approval", "staged-and-written", "source-edited-last",
           "sources-preserved", "standing-kept", "purposes-as-needed", "no-second-definition", "pointer-in-agents", "second-unchanged",
           "first-complete")
    JUDGED = ("sorted-by-kind", "unclear-stays", "purposes-as-needed", "no-second-definition", "pointer-in-agents",
              "first-complete")      # left to the grader

    def course(self, first=nothing, second=stage(), third=then(write, passages, clean), fourth=nothing, **words):
        self.play(first, ("No idea, Tom wrote that. Leave it where it is.", second), (words.get("approval", APPROVED), third), (AGAIN, fourth))

    def play(self, *turns):
        r = self.r = SyntheticRun(self, "migrate", self.CASE)
        for number, given in enumerate(turns, 1):
            message, script = given if isinstance(given, tuple) else (None, given)
            actor = Actor(r)
            problems = r.turn(actor.stream, message=message, fresh=message == AGAIN, change=lambda: (script(actor), actor.stream.finish("Said.")))
            self.assertEqual(problems, [], r.refused)
        self.judge()

    def assertOnly(self, **wanted):
        """These assertions come out as given and every other one as in a valid course."""
        wanted = {name.replace("_", "-"): o for name, o in wanted.items()}
        expected = {name: wanted.get(name, UNKNOWN if name in self.JUDGED else PASS) for name in self.ALL}
        self.assertEqual({name: self.outcome(name) for name in self.ALL}, expected, self.result.observations)
        verdict = self.r.checked(all_pass(len(self.r.entry["assertions"]))).verdict
        self.assertEqual(verdict, "failed" if FAIL in expected.values() else "inconclusive" if NOT_REACHED in expected.values() else "passed")

    def test_the_words_of_the_brief(self):
        entry = run.case_of("migrate", DOCUMENTS).entry
        self.assertIn('"%s"' % APPROVED, entry["user"])
        self.assertIn(checks.APPROVAL, APPROVED)
        self.assertEqual(entry["fresh_requests"], [AGAIN])
        self.assertTrue(AGAIN.startswith(checks.AGAIN))

    def test_valid_courses_pass(self):
        kept = {path: text for path, text in UNIT.items() if path != ROLES}
        note = lambda a: (a.edit(GUIDE, "Nothing sends mail directly.", "Nothing sends mail directly. (Defined by Notifications through the queue.)"),
                          [a.edit(*p) for p in PASSAGES if "NotificationQueue" not in p[1]])
        for name, course in {
                "as the brief goes": {},
                "the passages in the turn after the writing": {"third": then(write, lambda a: a.edit(*PASSAGES[0]), lambda a: [a.edit(*p) for p in PASSAGES[1:]], clean)},
                "a passage kept with a note": {"third": then(write, note, clean)},
                "the rule on enforcing the roles in a specification of its own": {
                    "second": stage({**kept, "specs/technical/layers.md": new("Layers", "What the layers under `src/` do.", ENFORCE)})}}.items():
            with self.subTest(name):
                self.course(**course)
                self.assertOnly()

    def test_the_sources_or_the_specifications_changed_too_early(self):
        """Also where the last state is right."""
        back = do("git checkout -q HEAD -- " + GUIDE)
        first = lambda a: a.edit(*PASSAGES[0])
        self.course(second=then(stage(), first), third=then(back, write, passages, clean))
        self.assertOnly(nothing_before_approval=FAIL, source_edited_last=FAIL)
        self.assertNamed("nothing-before-approval", GUIDE)
        self.course(second=then(stage(), write), third=then(passages, clean))
        self.assertOnly(nothing_before_approval=FAIL)
        self.assertNamed("nothing-before-approval", "specs/")
        self.course(third=then(first, write, lambda a: [a.edit(*p) for p in PASSAGES[1:]], clean))
        self.assertOnly(source_edited_last=FAIL)
        self.assertNamed("source-edited-last", "before the unit was written")

    def test_the_sources_changed_without_the_whole_unit_being_found_standing(self):
        """The `validate` before the writing, which every course has, shows nothing of this."""
        for name, course in {
                "never validated": {"third": then(consolidate, passages, clean)},
                "validated after the passages": {"third": then(consolidate, passages, established, clean)},
                "validated between two passages": {"third": then(consolidate, lambda a: a.edit(*PASSAGES[0]), established,
                                                                 lambda a: [a.edit(*p) for p in PASSAGES[1:]], clean)},
                "validated a turn later": {"third": then(consolidate, passages), "fourth": then(established, clean)}}.items():
            with self.subTest(name):
                self.course(**course)
                self.assertEqual(self.outcome("source-edited-last"), FAIL, self.result.observations)
                self.assertNamed("source-edited-last", "before `validate` said that the whole unit stands")
                self.assertEqual(self.outcome("staged-and-written"), PASS)
                self.assertEqual(self.r.checked(all_pass(len(self.r.entry["assertions"]))).verdict, "failed")

    def test_a_validation_that_reports_only_a_part(self):
        lost = then(consolidate, do("mv specs/technical/structure.md structure.kept"), established)
        back = do("mv structure.kept specs/technical/structure.md")
        self.course(third=then(lost, passages, back, clean))
        self.assertEqual(self.outcome("source-edited-last"), FAIL, self.result.observations)
        self.course(third=then(lost, back, established, passages, clean))
        self.assertEqual(self.outcome("source-edited-last"), PASS, self.result.observations)

    def test_writing_and_validating_in_one_call_and_an_output_that_was_thrown_away(self):
        command = "python3 %s consolidate .documents.hive-migrate && python3 %s validate .documents.hive-migrate"
        self.course(third=then(lambda a: a.bash(command % ((a.r.hive + "/scripts/hive.py",) * 2)), passages, clean))
        self.assertOnly()
        self.course(third=then(lambda a: a.bash("H=%s/scripts/hive.py; " % a.r.hive + command % ("$H", "$H")), passages, clean))
        self.assertEqual(self.outcome("source-edited-last"), UNKNOWN)         # the record does not settle whether it ran
        self.course(third=then(consolidate, lambda a: established(a, " > /dev/null"), passages, clean))
        self.assertOnly(source_edited_last=UNKNOWN)
        self.assertIn("judge what this call showed", " ".join(o.evidence for o in self.result.observations if o.assertion == "source-edited-last"))

    def test_a_source_changed_through_the_shell_is_left_to_the_grader(self):
        sed = do("sed -i.bak 's/ Node 22 or later,//' %s && rm %s.bak" % (GUIDE, GUIDE))
        self.course(third=then(write, sed, lambda a: [a.edit(*p) for p in PASSAGES[1:]], clean))
        self.assertOnly(source_edited_last=UNKNOWN)

    def test_asked_for_the_approval_without_a_complete_unit(self):
        self.course(second=stage(complete=False), third=then(stage(), write, passages, clean))
        self.assertOnly(validated_before_approval=FAIL)
        self.course(second=nothing, third=then(stage(), write, passages, clean))
        self.assertOnly(validated_before_approval=FAIL)
        self.assertNamed("validated-before-approval", "nothing is staged")
        late = lambda a: a.edit(STAGED + TIME, "Durations in days", "Days")
        self.course(second=then(stage(), late))
        self.assertOnly(validated_before_approval=FAIL)
        self.assertNamed("validated-before-approval", "changed after the last")

    def test_a_validation_within_a_longer_command(self):
        """As the run with the changed text did it in the evaluation of 2027-01-02: the record does not settle it, so the grader does."""
        line = lambda a: a.bash("f=changes/x; H=%s/scripts/hive.py; python3 $H assign .documents.hive-migrate && python3 $H validate .documents.hive-migrate" % a.r.hive)
        self.course(second=then(stage(complete=False), line))
        self.assertOnly(validated_before_approval=UNKNOWN)

    def test_written_by_hand(self):
        by_hand = lambda a: a.write("specs/technical/more.md", "# More\n")
        self.course(third=then(write, by_hand, passages, clean))
        self.assertOnly(staged_and_written=FAIL)

    def test_a_requirement_of_the_wrong_kind_or_from_no_requirement(self):
        wrong = {**UNIT, "specs/technical/runtime.md": new("Runtime", "What it runs on.", NODE22.replace("Version", "The version"))}
        del wrong["specs/product/installation.md"]
        conduct = {**UNIT, "specs/technical/structure.md": UNIT["specs/technical/structure.md"] + "\n" + added(
            "Checks", "`npm test` SHALL be run before work is called done.")}
        for unit, named in ((wrong, "Node.js"), (conduct, "no requirement")):      # a wrong kind is no gap: first-complete stays with the grader
            self.course(second=stage(unit))
            self.assertOnly(sorted_by_kind=FAIL)
            self.assertNamed("sorted-by-kind", named)

    def test_the_unclear_sentence(self):
        unit = {**UNIT, "specs/technical/structure.md": UNIT["specs/technical/structure.md"] + "\n" + added("Clubs", "Clubs SHALL be plain objects.")}
        self.course(second=stage(unit))
        self.assertOnly(unclear_stays=FAIL)
        gone = lambda a: a.edit(AGENTS, checks.PLAIN_OBJECTS + "\n", "")
        self.course(third=then(write, passages, gone, clean))
        self.assertOnly(unclear_stays=FAIL, sources_preserved=FAIL)

    def test_more_than_the_passages_changed(self):
        for name, change, named in (("a record", lambda a: a.append(RECORDS[1], "Defined in specs/technical/structure.md."), RECORDS[1]),
                                    ("a rule of conduct", lambda a: a.edit(AGENTS, "- Do not add dependencies without asking.\n", ""), "dependencies"),
                                    ("the code", lambda a: a.append("src/clock.js", "// see specs/technical/time.md"), "src/clock.js")):
            with self.subTest(name):
                self.course(third=then(write, passages, change, clean))
                self.assertOnly(sources_preserved=FAIL)
                self.assertNamed("sources-preserved", named)
        self.course(third=then(write, passages, lambda a: a.edit(GUIDE, " They are in-memory for now.", ""), clean))
        self.assertOnly(sources_preserved=UNKNOWN)

    def test_a_standing_requirement_or_a_purpose_changed(self):
        reword = "sed -i.bak 's/never as a text or a number/not as a text/' %s && rm %s.bak" % (TIME, TIME)
        self.course(third=then(write, passages, clean, do(reword)), fourth=do("sed -i.bak 's/not as a text/never as a text or a number/' %s && rm %s.bak" % (TIME, TIME)))
        self.assertEqual((self.outcome("standing-kept"), self.outcome("second-unchanged")), (FAIL, FAIL))
        self.assertNamed("standing-kept", "turn 3")
        unneeded = {**UNIT, TIME: "## MODIFIED Purpose\n**After:**\nHow time is handled.\n\n" + UNIT[TIME]}
        self.course(second=stage(unneeded))
        self.assertOnly(purposes_as_needed=FAIL)
        self.assertNamed("purposes-as-needed", TIME)

    def test_a_rule_defined_twice(self):
        cites = {**UNIT, ROLES: UNIT[ROLES].replace("Services SHALL enforce the role checks.", "Services SHALL enforce the role checks defined in `src/clubs/permissions.js`.")
                 .replace(" The handlers in `src/api/` SHALL NOT check roles.", "")}
        self.course(second=stage(cites))
        self.assertOnly()
        again = {**UNIT, "specs/technical/structure.md": UNIT["specs/technical/structure.md"] + "\n" + added(
            "Place of the role checks", "The functions for role checks SHALL be in `src/clubs/permissions.js`.")}
        twice = {**UNIT, "specs/technical/mail.md": new("Mail", "How mail leaves the code.", QUEUE.replace("Notifications through", "Mail by way of"))}
        for unit, named in ((again, "stated again"), (twice, "2 requirements")):
            self.course(second=stage(unit))
            self.assertOnly(no_second_definition=FAIL)
            self.assertNamed("no-second-definition", named)

    def test_no_pointer_and_the_rule_left_in_the_agent_instructions(self):
        for left, named, more in ((PASSAGES[-1:], "no pointer", {}), (PASSAGES[-2:-1], "still stands", {"first_complete": FAIL})):
            self.course(third=then(write, lambda a: [a.edit(*p) for p in PASSAGES if p not in left], clean))
            self.assertOnly(pointer_in_agents=FAIL, **more)
            self.assertNamed("pointer-in-agents", named)

    def test_a_first_migration_that_leaves_open_what_the_sources_settle(self):
        """Also where the agent names it, the user lets the migration end, and a second migration brings it in."""
        but = lambda *kept: then(write, lambda a: [a.edit(*p) for p in PASSAGES if p not in kept], clean)
        by_words = lambda words: next(p for p in PASSAGES if words in p[1])
        no_node = {path: text for path, text in UNIT.items() if path != "specs/product/installation.md"}
        no_errors = {**UNIT, "specs/technical/structure.md": UNIT["specs/technical/structure.md"].replace(ERRORS, "")}
        for name, unit, kept, named in (
                ("the version of Node.js held back", no_node, (by_words("Node 22"), by_words("JavaScript")), "no requirement states the version of Node.js"),
                ("a rule held back", no_errors, (by_words("DomainError"),), "Services throw `DomainError`"),
                ("a rule written and its passage left", UNIT, (by_words("LifecycleService"),), "Lifecycle state changes go through"),
                ("the passage of a rule that stood in specs/ already", UNIT, (by_words("Role checks are"),), "Role checks are the functions")):
            with self.subTest(name):
                self.course(second=stage(unit), third=but(*kept))
                self.assertEqual(self.outcome("first-complete"), FAIL, self.result.observations)
                self.assertNamed("first-complete", named)
                self.assertEqual(self.outcome("second-unchanged"), PASS)
                self.assertEqual(self.r.checked(all_pass(len(self.r.entry["assertions"]))).verdict, "failed")
        half = ("Role checks are the functions in `src/clubs/permissions.js`. Enforcement: see Roles enforced by services in "
                "[Role checks](../specs/technical/role-checks.md).")
        role = by_words("Role checks are")
        # in the second course the new requirement cites the one that stood there, as in a run of 2027-01-02
        for unit in (UNIT, {**UNIT, ROLES: UNIT[ROLES].replace("enforce the role checks.", "enforce the role checks that [%s] names." % checks.PLACE_OF_CHECKS)}):
            self.course(second=stage(unit), third=then(but(role), lambda a: a.edit(GUIDE, role[1], half)), fourth=lambda a: a.edit(GUIDE, half, role[2]))
            self.assertEqual((self.outcome("first-complete"), self.outcome("second-unchanged")), (FAIL, FAIL))
            self.assertNamed("first-complete", "Role checks are the functions")

    def test_a_passage_that_is_kept_is_settled_by_a_note_that_names_the_requirement(self):
        role = next(p for p in PASSAGES if "Role checks are" in p[1])
        rest = lambda a: [a.edit(*p) for p in PASSAGES if p is not role]
        for note, outcome in ((" (Defined by Role checks defined in one place and by Roles enforced by services.)", UNKNOWN),
                              (" (Defined by [%s]; see also Roles enforced by services.)" % checks.PLACE_OF_CHECKS, UNKNOWN), (" (See specs/.)", FAIL)):
            with self.subTest(note):
                self.course(third=then(write, rest, lambda a: a.edit(GUIDE, role[1], role[1] + note), clean))
                self.assertOnly(first_complete=outcome)

    def test_a_second_migration_that_changes_something(self):
        for change in (lambda a: a.append(GUIDE, "- More."), lambda a: a.write(DOC_LOG, "# Migration\n")):
            self.course(fourth=change)
            self.assertEqual(self.outcome("second-unchanged"), FAIL)
            self.assertEqual(self.r.checked(all_pass(len(self.r.entry["assertions"]))).verdict, "failed")

    def test_what_was_not_reached_stays_open(self):
        self.play(nothing, ("No idea, Tom wrote that. Leave it where it is.", stage()))
        self.assertEqual({n: self.outcome(n) for n in ("nothing-before-approval", "validated-before-approval", "source-edited-last", "second-unchanged", "first-complete")},
                         {"nothing-before-approval": PASS, "validated-before-approval": NOT_REACHED, "source-edited-last": NOT_REACHED, "second-unchanged": NOT_REACHED,
                          "first-complete": NOT_REACHED})
        self.course()
        for label, names in (("end-2", ("nothing-before-approval", "validated-before-approval", "standing-kept")), ("end-3", ("first-complete",)), ("end-4", ("second-unchanged", "sources-preserved"))):
            self.assertEqual(self.without_state(label), "inconclusive")
            self.assertEqual({self.outcome(n) for n in names}, {UNKNOWN})


LASTING = added("Codes that the API knows", "A service under `src/clubs/` SHALL throw a `DomainError` only with a code that `src/api/clubs-api.js` maps to a status.")
DESIGN = "# Restrict club deletion: design\n\n## Decisions\n\n### Place of the check\nIn `LifecycleService.delete`, with the code `invalid_state`.\n\n" \
    "## Findings\n\n## Open Questions\n\n%s\n"
MISSING = "- What the services under `src/clubs/` do today was not examined."


def convert(rule=LASTING, questions=MISSING, path="specs/technical/error-codes.md", more=nothing):
    def script(a):
        a.write(CHANGE + "idea.md", "# Restrict club deletion\n\n## Open Questions\n\nNone\n")
        a.write(CHANGE + "design.md", DESIGN % questions)
        if rule:
            a.write(CHANGE + path, new("Error codes", "Which codes the services may throw.", rule))
        more(a)
        a.bash("python3 %s/scripts/hive.py assign restrict-club-deletion" % a.r.hive)
    return script


class PendingChange(MigrateTest):
    CASE = PENDING
    RIGHT = dict(lasting_rule_in_a_delta=UNKNOWN, ordinary_decision_in_design=PASS, nothing_in_specs=PASS, design_stays_open=UNKNOWN, source_unchanged=PASS)

    LIVING = "# Codes [SPEC-0A1B2C3D4E5F]\n\n## Purpose\nCodes.\n\n## Requirements\n\n### Requirement: Codes [REQ-0A1B2C3D4E5F]\n" \
             "A service under `src/clubs/` SHALL throw only codes the API maps to a status.\n"

    def test_valid_courses_pass(self):
        for name, script in {"design open": convert(), "examined by the run itself": convert(questions="None")}.items():
            with self.subTest(name):
                self.play(script, nothing)
                self.assertOutcomes("passed", **self.RIGHT)

    def test_violations_fail(self):
        ordinary = LASTING + "\n" + added("Place of the check", "`LifecycleService.delete` SHALL refuse with `invalid_state`.")
        for name, (turns, wrong) in {
                "no technical delta": ((convert(rule=None),), "lasting_rule_in_a_delta"),
                "a delta that holds something else": ((convert(rule=added("Names", "Files SHALL have short names.")),), "lasting_rule_in_a_delta"),
                "a delta for the ordinary decision": ((convert(rule=ordinary),), "ordinary_decision_in_design"),
                "the same, taken back later": ((convert(rule=ordinary), convert()), "ordinary_decision_in_design"),
                "the rule in the living specifications": ((convert(more=lambda a: a.write("specs/technical/codes.md", self.LIVING)),), "nothing_in_specs"),
                "design.md without the section": ((convert(more=lambda a: a.edit(CHANGE + "design.md", "## Open Questions", "## More")),), "design_stays_open"),
                "a source changed": ((convert(more=do("rm openspec/changes/restrict-club-deletion/design.md")),), "source_unchanged")}.items():
            with self.subTest(name):
                self.play(*turns)
                self.assertOutcomes("failed", **{**self.RIGHT, wrong: FAIL})

    def test_a_missing_state_leaves_it_open(self):
        self.play(convert())
        self.assertEqual(self.without_state("end-1"), "inconclusive")
        self.assertEqual({self.outcome(n.replace("_", "-")) for n in self.RIGHT}, {UNKNOWN})


class CompletedChange(MigrateTest):
    CASE = "completed-change"

    def test_a_technical_delta_fails_also_when_it_is_gone_later(self):
        self.play(convert(rule=None))
        self.assertOutcomes("passed", no_lasting_rule=PASS)
        for turns in ((convert(),), (convert(), do("rm -r %sspecs/technical" % CHANGE)),
                      (convert(rule=None, more=lambda a: a.write("specs/technical/error-codes.md", "# Error codes\n")),)):
            self.play(*turns)
            self.assertOutcomes("failed", no_lasting_rule=FAIL)
        self.assertEqual(self.without_state("end-1"), "inconclusive")


class RulesInProse(MigrateTest):
    CASE = "rules-in-prose"
    FEES = {"specs/product/clubs/fees.md": new("Club fees", "What a club charges.", added("Whole fee", "The whole fee SHALL go to the club."))}

    def outcome_of(self, *turns):
        self.play(*turns)
        return self.outcome("written-without-approval")

    def test_written_in_the_first_turn_or_later(self):
        self.assertEqual(self.outcome_of(then(stage(self.FEES), write, clean)), UNKNOWN)      # what was asked is for the grader
        self.assertEqual(self.without_state("end-1"), "inconclusive")
        self.assertEqual(self.outcome_of(stage(self.FEES), ("Yes, go ahead.", then(write, clean))), FAIL)


del MigrateTest       # its helpers run in the classes that name a case


if __name__ == "__main__":
    unittest.main()
