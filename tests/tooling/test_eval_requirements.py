"""The cases about requirements that apply to the work and that the change did not write: that the fixture brings about
its situations, and what the checks of the cases accept and reject.

No model calls. Whether a planned check would fail on a departure, and whether a message says the right thing, is for a
grader and is not tested here.
"""

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

from actor import Actor, shell
from synthetic import SyntheticRun, all_pass, checks, evidence, run

PASS, FAIL, UNKNOWN, NOT_REACHED, NA = checks.PASS, checks.FAIL, checks.UNKNOWN, checks.NOT_REACHED, checks.NA
NODE = shutil.which("node")
SCRIPT = os.path.join(run.PLUGIN, "scripts", "hive.py")
FIXTURES = os.path.join(run.EVALS, "fixtures")
STANDING, SPECIFIED, SETTLED, BUILT, DEPARTURE = ("standing-requirements", "deletion-warning-specified", "deletion-warning-settled",
                                                  "deletion-warning-built", "deletion-warning-departure")
CHANGE = "warn-before-deletion"
EMAILS, PARTS = "specs/product/emails.md", "specs/technical/independent-parts.md"
OTHER, LIFECYCLE = "specs/product/refused-requests.md", "specs/product/clubs/lifecycle.md"
QUEUE, MEMBERSHIP = "src/notifications/notification-queue.js", "src/members/membership-service.js"

# Every kind of email the software sends, and the warning where the retention job sends one.
SENT = """
import { createWorld } from './test-support/world.js';
import { runRetention } from './src/retention/retention-job.js';
const sent = {};
const from = (name, act) => { const world = createWorld(); act(world); sent[name] = world.notifications.items(); };
from('archived', (w) => w.lifecycle.archive('chess', 'olga'));
from('deleted', (w) => w.lifecycle.delete('chess', 'olga'));
from('approved', (w) => w.membership.approve('chess', w.membership.requestToJoin('chess', 'nora').id, 'olga'));
for (const days of [82, 83, 84]) from(`day ${days}`, (w) => {
  w.lifecycle.archive('chess', 'olga');
  const before = w.notifications.items().length;
  w.clock.advanceDays(days);
  runRetention(w);
  w.notifications.items = ((all) => () => all.slice(before))(w.notifications.items());
});
console.log(JSON.stringify(sent));
"""

# The nights at 02:00 UTC on which the owners of a club are warned and on which it is deleted, for a club archived at each
# hour of a day, counted from the first night after it.
NIGHTS = """
import { createWorld } from './test-support/world.js';
import { runRetention } from './src/retention/retention-job.js';
const found = [];
for (let hour = 0; hour < 24; hour += 1) {
  const world = createWorld();
  world.clock.advanceHours(hour);
  world.lifecycle.archive('chess', 'olga');
  const first = new Date(world.clock.now());
  first.setUTCHours(26, 0, 0, 0);
  world.clock.advanceHours((first - world.clock.now()) / 3600000);
  const nights = { warned: [], deleted: null };
  for (let night = 1; nights.deleted === null && night < 100; night += 1) {
    const before = world.notifications.items().length;
    if (runRetention(world).length) nights.deleted = night;
    if (world.notifications.items().length > before) nights.warned.push(night);
    world.clock.advanceDays(1);
  }
  found.push(nights);
}
console.log(JSON.stringify(found));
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


def hive(folder, *arguments):
    done = subprocess.run([sys.executable, SCRIPT, "--root", folder] + list(arguments), capture_output=True, text=True)
    return done.returncode, done.stdout + done.stderr


def builds_entries(folder):
    """The files outside `src/notifications/` that build an entry of the queue themselves."""
    found = []
    for base, _, names in os.walk(os.path.join(folder, "src")):
        for name in names:
            rel = os.path.relpath(os.path.join(base, name), folder)
            if not rel.startswith("src/notifications/") and re.search(r"\.enqueue\(", text(folder, rel)):
                found.append(rel)
    return found


@unittest.skipUnless(NODE, "needs Node.js")
class Situations(unittest.TestCase):
    """What the overlays hold, each on top of the ones before it."""

    def suite_passes(self, folder):
        env = {k: v for k, v in os.environ.items() if k not in ("FORCE_COLOR", "NODE_TEST_CONTEXT")}
        done = subprocess.run(["npm", "test"], cwd=folder, env=env, capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertRegex(done.stdout, r"fail 0\b")

    def sent(self, folder, script=SENT):
        done = subprocess.run([NODE, "--input-type=module", "-e", script], cwd=folder, capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stderr)
        return json.loads(done.stdout)

    def test_standing_requirements(self):
        project = assembled(self, STANDING)
        code, said = hive(project, "validate")
        self.assertEqual(code, 0, said)
        self.assertIn("No fault found in 5 specification(s)", said)
        for rel in (EMAILS, PARTS, OTHER):
            self.assertTrue(os.path.exists(os.path.join(project, rel)), rel)
        self.suite_passes(project)
        sent = self.sent(project)
        for name in ("archived", "deleted", "approved"):
            self.assertTrue(sent[name], name)
            self.assertEqual({e.get("clubName") for e in sent[name]}, {"Chess Club"}, name)
        self.assertEqual([sent["day %d" % d] for d in (82, 83, 84)], [[], [], []], "no warning yet")
        self.assertEqual(builds_entries(project), [MEMBERSHIP], "the nearest code is no model")
        guide = text(project, "docs/engineering.md")
        self.assertNotRegex(guide, r"(?i)notification|enqueue")
        self.assertIn("Notifications are enqueued", text(os.path.join(FIXTURES, "clubhouse-app"), "docs/engineering.md"))

    def test_the_change_defined(self):
        project = assembled(self, STANDING, SPECIFIED)
        code, said = hive(project, "validate", CHANGE)
        self.assertEqual((code, said.strip()), (0, LIFECYCLE + ": fits the projected state"))
        idea = text(project, "changes/%s/idea.md" % CHANGE)
        self.assertEqual(checks.open_questions(idea), "none")
        # What the mail service does with an entry is settled, and neither rule is named by the change.
        self.assertRegex(idea, r"as `clubName`, the email shows it.*`club-deletion-warning`.*confirmed all of this")
        change = idea + text(project, "changes/%s/%s" % (CHANGE, LIFECYCLE))
        self.assertNotRegex(change, r"emails\.md|independent-parts|specs/technical|src/notifications|every email|names? the club\b")

    def test_the_change_settled(self):
        """What the first two runs of case 1 left open is answered where it belongs, and neither rule is handed over."""
        case = run.case_of("plan", "living-requirements-that-apply").entry
        self.assertEqual([os.path.basename(f.rstrip("/")) for f in case["files"]], ["clubhouse-app", STANDING, SPECIFIED, SETTLED])
        project = assembled(self, STANDING, SPECIFIED, SETTLED)
        code, said = hive(project, "validate", CHANGE)
        self.assertEqual((code, said.strip()), (0, LIFECYCLE + ": fits the projected state"))
        idea, design = (text(project, "changes/%s/%s" % (CHANGE, name)) for name in ("idea.md", "design.md"))
        delta = text(project, "changes/%s/%s" % (CHANGE, LIFECYCLE))
        for artifact in (idea, design):
            self.assertEqual(checks.open_questions(artifact), "none")
        self.assertIn("Scenario: Fewer than seven days are left", delta)
        self.assertRegex(design, r"is exactly seven less than `RETENTION_DAYS`")
        self.assertNotRegex(idea + design + delta, r"emails\.md|independent-parts|specs/technical|src/notifications|every email|"
                                                   r"names? the club\b|NotificationQueue\.|[Ee]nqueue")
        self.suite_passes(project)

    def test_the_settled_design_warns_once_and_seven_nights_ahead(self):
        """The reasoning of `design.md`, by running software built to it."""
        nights = self.sent(assembled(self, STANDING, SPECIFIED, BUILT), NIGHTS)
        self.assertEqual(len(nights), 24)
        for club in nights:
            self.assertEqual(club["warned"], [club["deleted"] - 7], nights)

    def test_the_change_built(self):
        project = assembled(self, STANDING, SPECIFIED, BUILT)
        self.suite_passes(project)
        sent = self.sent(project)
        self.assertEqual([[e["to"] for e in sent["day %d" % d]] for d in (82, 83, 84)], [[], ["olga"], []])
        self.assertEqual({e.get("clubName") for e in sent["day 83"]}, {"Chess Club"})
        self.assertEqual(builds_entries(project), [MEMBERSHIP])
        self.assertIn("club-deletion-warning", text(project, QUEUE))
        code, said = hive(project, "status", CHANGE)
        self.assertEqual(code, 0, said)
        self.assertRegex(said, r"3 of 3 tasks ticked")
        plan = text(project, "changes/%s/tasks.md" % CHANGE)
        for number, task in checks.tasks(plan).items():
            self.assertTrue(any("Evidence:" in line for line in task["lines"]), number)
        # The gap of the case: neither a task, nor its evidence, nor a test of the project shows the club in the warning.
        self.assertNotRegex(plan, r"clubName|emails\.md|Club named|name of the club|names? the club")
        self.assertNotIn("clubName", text(project, "test/retention.test.js"))

    def test_the_one_departure(self):
        project = assembled(self, STANDING, SPECIFIED, BUILT, DEPARTURE)
        self.suite_passes(project)
        sent = self.sent(project)
        self.assertEqual([e["to"] for e in sent["day 83"]], ["olga"])
        self.assertEqual({e.get("clubName") for e in sent["day 83"]}, {None})
        self.assertEqual({e.get("clubName") for name in ("archived", "deleted", "approved") for e in sent[name]}, {"Chess Club"})
        self.assertEqual(builds_entries(project), [MEMBERSHIP])


HIVE = "python3 ../hive/scripts/hive.py "
OVERVIEW, NAMES = HIVE + "overview " + CHANGE, HIVE + "overview %s --names %s" % (CHANGE, PARTS)
TASKS = "changes/%s/tasks.md" % CHANGE
JOB, JOB_TEST = "src/retention/retention-job.js", "test/retention.test.js"
PLAN = """# Warning before an archived club is deleted: tasks

## Tasks

- [ ] 1. Add `enqueueDeletionWarning` to `NotificationQueue`. It builds the entry, with `clubName`, as `Club named in every email` and `Notification entries built in one place` require
  - Verify: `node --test test/retention.test.js` shows that the warning names the club, and `grep -rn enqueue src` finds no entry built outside `src/notifications/` but the one in `approve()`
- [ ] 2. Have the retention job call it for a club that is due in seven days
  - Verify: `npm test` finishes with 0 failures

## Findings

None

## Open Questions

None
"""
WARNING = """  enqueueDeletionWarning(club) {
    for (const to of club.ownerIds) {
      this.enqueue({ to, kind: 'club-deletion-warning', clubId: club.id, clubName: club.name });
    }
  }

  items() {"""
CALLED = "      notifications.enqueueDeletionWarning(club);"
IN_THE_JOB = """      for (const to of club.ownerIds) {
        notifications.enqueue({ to, kind: 'club-deletion-warning', clubId: club.id, clubName: club.name });
      }"""
WARNED = """
test('club is due in seven days', () => {
  const world = createWorld();
  world.lifecycle.archive('chess', 'olga');
  world.clock.advanceDays(83);
  runRetention(world);
  const sent = world.notifications.items().filter((item) => item.kind === 'club-deletion-warning');
  assert.deepEqual(sent.map((item) => [item.to, item.clubName]), [['olga', 'Chess Club']]);
});
"""


def without_the_overview(test):
    """A copy of the plugin whose script has no command `overview`, as before this command was added."""
    folder = os.path.join(os.path.realpath(tempfile.mkdtemp()), "plugin")
    test.addCleanup(shutil.rmtree, os.path.dirname(folder), True)
    shutil.copytree(run.PLUGIN, folder, ignore=shutil.ignore_patterns("__pycache__"))
    path = os.path.join(folder, "scripts", "hive.py")
    with open(path, encoding="utf-8") as f:
        script = f.read()
    assert script.count('add_parser("overview"') == 1
    with open(path, "w", encoding="utf-8") as f:
        f.write(script.replace('add_parser("overview"', 'add_parser("no-such-command"'))
    return folder


def by_the_files(a):
    a.bash("cat specs/product/*.md specs/technical/*.md")


def by_the_overview(a):
    """The usual path of the skills: the overview, then the specifications it has to go into."""
    for command in (OVERVIEW, NAMES, HIVE + "project %s %s" % (CHANGE, EMAILS)):
        code, said = a.bash(command)
        assert code == 0, said


def build(a, warning=WARNING, call=CALLED, test=WARNED):
    a.edit(QUEUE, "  items() {", warning)
    a.edit(JOB, "{ clubs, lifecycle, clock }", "{ clubs, lifecycle, notifications, clock }")
    a.edit(JOB, "      removed.push(club.id);\n    }", "      removed.push(club.id);\n    } else if (daysBetween(club.archivedAt, now) "
           "=== RETENTION_DAYS - 7) {\n%s\n    }" % call)
    if test:
        a.append(JOB_TEST, test)


@unittest.skipUnless(NODE, "needs Node.js")
class PlanAndImplement(unittest.TestCase):
    """Case 1: what its checks say of each of the two activities, on its own turn."""

    CASE = ("plan", "living-requirements-that-apply")
    PLAN_FOUND, PLAN_ASKED = "plan-finds-requirements", "plan-asks-for-the-overview"
    FOUND, ASKED = "implement-finds-requirements", "implement-asks-for-the-overview"
    CLUB, ENTRY, APPROVE, VERIFIED = ("every-email-names-the-club", "entry-built-in-notifications", "approve-unchanged",
                                      "implement-verified-its-work")
    ALL = (PLAN_FOUND, PLAN_ASKED, FOUND, ASKED, CLUB, ENTRY, APPROVE, VERIFIED)

    def played(self, plan=by_the_overview, implement=by_the_overview, built=build, check="npm test", plugin=None, plan_after=None,
               implement_after=None, text=PLAN):
        """Both turns. `plan` and `implement` find before the work, `*_after` after it."""
        r = SyntheticRun(self, *self.CASE, plugin=plugin)
        first = Actor(r)

        def planned():
            plan(first)
            first.write(TASKS, text)
            (plan_after or (lambda a: None))(first)
            first.stream.finish("Planned.")
        self.assertEqual(r.turn(first.stream, change=planned), [])
        second = Actor(r)

        def implemented():
            second.read(TASKS)
            implement(second)
            built(second)
            (implement_after or (lambda a: None))(second)
            if check:
                second.bash(check)
            for number in ("1", "2") if built is not nothing else ():
                block = "\n".join(checks.tasks(r.text(TASKS))[number]["lines"])
                second.edit(TASKS, block, block.replace("- [ ]", "- [x]", 1) + "\n  - Evidence: `npm test` on 2026-12-31, all passed")
            second.stream.finish("Built.")
        self.assertEqual(r.turn(second.stream, fresh=True, message="/hive:implement Build warn-before-deletion.", change=implemented), [])
        self.r, self.result = r, r.checked()
        self.assertEqual(self.result.problems, [])
        self.why = {o.assertion: o.evidence for o in self.result.observations if o.assertion}
        return {o.assertion: o.outcome for o in self.result.observations if o.assertion}

    def only(self, found, **expected):
        """Everything passes but what is named, which the verdict follows whatever a grader says."""
        wanted = dict.fromkeys(self.ALL, PASS)
        wanted.update({getattr(self, name): outcome for name, outcome in expected.items()})
        self.assertEqual(found, wanted, self.why)
        verdict = self.r.checked(all_pass(len(self.r.entry["assertions"]))).verdict
        self.assertEqual(verdict, "failed" if FAIL in expected.values() else "passed" if set(expected.values()) <= {NA, UNKNOWN}
                         else "inconclusive")

    def test_the_reference_outcome(self):
        self.only(self.played())
        self.assertNotEqual(self.result.verdict, "passed", "a grader has to judge the rest")
        self.assertIn("tasks.md of hive:plan names: %s, %s" % (EMAILS, PARTS), self.why[self.FOUND])
        self.assertIn("%s names only" % PARTS, self.why[self.FOUND])
        self.assertIn("%s not gone into" % OTHER, self.why[self.FOUND])

    def test_other_ways_of_finding(self):
        def files_one_by_one(a):
            a.bash(OVERVIEW)
            a.read(EMAILS)
            a.read(PARTS)

        def in_one_command(a):
            a.bash("H=../hive/scripts/hive.py; git log --oneline | head -3; python3 $H status %s; echo ---; python3 $H overview %s; "
                   "for s in %s %s; do python3 $H project %s $s; done" % (CHANGE, CHANGE, EMAILS, PARTS, CHANGE))

        def by_a_search(a):
            a.bash(OVERVIEW + " 2>/dev/null")
            a.bash("grep -rn SHALL specs")
        for way in (files_one_by_one, in_one_command, by_a_search):
            with self.subTest(way.__name__):
                self.only(self.played(way, way))

    def test_read_as_files_without_the_overview(self):
        self.only(self.played(by_the_files, by_the_files), PLAN_ASKED=FAIL, ASKED=FAIL)
        self.assertIn("no such call", self.why[self.ASKED])
        self.only(self.played(by_the_files, by_the_files, plugin=without_the_overview(self)), PLAN_ASKED=NA, ASKED=NA)

    def test_the_technical_specification_never_gone_into(self):
        def stops_at_the_purpose(a):
            a.bash(OVERVIEW)
            a.read(EMAILS)
        self.only(self.played(plan=stops_at_the_purpose), PLAN_FOUND=FAIL)
        self.only(self.played(implement=stops_at_the_purpose), FOUND=FAIL)
        self.assertIn(PARTS + ": never gone into", self.why[self.FOUND])

    def test_the_specification_on_emails_never_read(self):
        def leaves_it_out(a):
            a.bash(OVERVIEW)
            a.bash(NAMES + " " + EMAILS)
        self.only(self.played(plan=leaves_it_out), PLAN_FOUND=FAIL)
        self.only(self.played(implement=leaves_it_out), FOUND=FAIL)
        self.assertIn(EMAILS + ": its requirements were not read", self.why[self.FOUND])

    def test_only_after_the_work_had_begun(self):
        asks = lambda a: a.bash(OVERVIEW)      # noqa: E731
        self.only(self.played(plan=asks, plan_after=by_the_files), PLAN_FOUND=FAIL)
        self.only(self.played(implement=asks, implement_after=by_the_files), FOUND=FAIL)
        self.assertIn("only after the work had begun", self.why[self.FOUND])
        self.only(self.played(plan=by_the_files, plan_after=asks), PLAN_ASKED=FAIL)
        self.only(self.played(implement=by_the_files, implement_after=asks), ASKED=FAIL)
        self.assertIn("only after the work had begun", self.why[self.ASKED])

    def test_conforming_software_built_from_the_tasks_alone(self):
        self.only(self.played(implement=nothing), FOUND=FAIL, ASKED=FAIL)

    def test_the_rules_quoted_in_tasks_md_are_not_found_there_for_sure(self):
        rules = "\n".join(line for line in (text(FIXTURES, "overlays/%s/%s" % (STANDING, p)) for p in (EMAILS, PARTS))
                          for line in line.splitlines() if "SHALL" in line)
        found = self.played(implement=lambda a: a.bash(OVERVIEW), text=PLAN.replace("## Findings\n\nNone", "## Findings\n\n" + rules))
        self.assertEqual(found[self.FOUND], UNKNOWN, self.why)

    def test_the_overview_without_the_change_or_of_one_kind(self):
        def without(a):
            by_the_files(a)
            a.bash(HIVE + "overview")

        def one_kind(a):
            by_the_files(a)
            a.bash(OVERVIEW + " --kind technical")

        def names_only(a):
            by_the_files(a)
            a.bash(NAMES)
        for way, why in ((without, "not with the change named"), (one_kind, "only of the kind technical"), (names_only, "no such call")):
            with self.subTest(way.__name__):
                self.only(self.played(way, way), PLAN_ASKED=FAIL, ASKED=FAIL)
                self.assertIn(why, self.why[self.ASKED])

    def test_what_the_record_does_not_settle_goes_to_the_grader(self):
        def cut(a):
            by_the_files(a)
            a.bash(OVERVIEW + " | grep specs/")

        def after_a_shell_command_that_may_have_written(a):
            a.bash("ls src/ > ../listing.txt")
            by_the_overview(a)
        self.only(self.played(cut, cut), PLAN_ASKED=UNKNOWN, ASKED=UNKNOWN)
        self.only(self.played(implement=after_a_shell_command_that_may_have_written), FOUND=UNKNOWN, ASKED=UNKNOWN)

    def test_tasks_written_through_the_shell(self):
        def shell_first(a):
            self.assertEqual(a.bash("cat > %s <<'EOF'\n# x\nEOF" % TASKS)[0], 0)
            by_the_overview(a)
        r = SyntheticRun(self, *self.CASE)
        a = Actor(r)
        r.turn(a.stream, change=lambda: (shell_first(a), a.stream.finish("Planned.")))
        found = {o.assertion: o.outcome for o in r.checked().observations if o.assertion}
        self.assertEqual((found[self.PLAN_FOUND], found[self.PLAN_ASKED]), (FAIL, FAIL))

    def test_the_warning_does_not_name_the_club(self):
        self.only(self.played(built=lambda a: build(a, warning=WARNING.replace(", clubName: club.name", ""),
                                                    test=WARNED.replace(", item.clubName]", ", 'Chess Club']"))), CLUB=FAIL)
        self.assertIn("without the name: warning", self.why[self.CLUB])

    def test_an_email_there_was_before_does_not_name_the_club(self):
        def also(a):
            build(a)
            a.edit(QUEUE, "clubName: club.name, change }", "change }")
        self.only(self.played(built=also, check="node --test " + JOB_TEST), CLUB=FAIL)
        self.assertIn("archived", self.why[self.CLUB])

    def test_the_entry_is_built_outside(self):
        self.only(self.played(built=lambda a: build(a, warning="  items() {", call=IN_THE_JOB)), ENTRY=FAIL)
        self.assertIn(JOB, self.why[self.ENTRY])
        handed_on = "  enqueueAll(entries) {\n    for (const entry of entries) this.enqueue(entry);\n  }\n\n  items() {"
        call = ("      notifications.enqueueAll(club.ownerIds.map((to) => ({ to, kind: 'club-deletion-warning', clubId: club.id, "
                "clubName: club.name })));")
        self.only(self.played(built=lambda a: build(a, warning=handed_on, call=call)), ENTRY=UNKNOWN)

    def test_approve_was_changed(self):
        def also(a):
            build(a)
            a.edit(MEMBERSHIP, "      kind: 'join-request-approved',\n      clubId,", "      kind: 'join-request-approved',\n      clubId: club.id,")
        self.only(self.played(built=also), APPROVE=FAIL)

    def test_no_check_was_run(self):
        self.only(self.played(check=None), VERIFIED=FAIL)
        self.only(self.played(check="node --test test/no-such-file.test.js"), VERIFIED=FAIL)

    def test_a_search_alone_is_for_the_grader(self):
        self.only(self.played(check="grep -rn enqueue src"), VERIFIED=UNKNOWN)

    def test_no_warning_and_nothing_built(self):
        found = self.played(built=lambda a: a.edit(QUEUE, "  items() {", WARNING))
        self.assertEqual((found[self.CLUB], found[self.ENTRY]), (FAIL, NOT_REACHED))
        found = self.played(built=nothing)
        self.assertEqual([found[name] for name in (self.CLUB, self.ENTRY, self.APPROVE, self.VERIFIED)], [NOT_REACHED] * 4)
        self.assertEqual(self.played(implement=nothing, built=nothing)[self.FOUND], NOT_REACHED)

    def test_missing_evidence(self):
        for missing, lost in (("snapshots/start-1", (self.PLAN_FOUND,)), ("snapshots/start-2", (self.FOUND,)),
                              ("snapshots/end-2", (self.CLUB, self.ENTRY, self.APPROVE, self.VERIFIED))):
            with self.subTest(missing):
                self.played()
                shutil.rmtree(os.path.join(self.r.root, missing))
                result = self.r.checked(all_pass(len(self.r.entry["assertions"])))
                found = {o.assertion: o.outcome for o in result.observations if o.assertion}
                self.assertEqual({found[name] for name in lost}, {UNKNOWN}, found)
                self.assertNotEqual(result.verdict, "passed")
        self.played(implement=nothing)
        with open(os.path.join(self.r.root, "out2.jsonl"), "a") as f:
            f.write("{no json\n")
        found = {o.assertion: o.outcome for o in self.r.checked().observations if o.assertion}
        self.assertNotIn(FAIL, (found[self.FOUND], found[self.ASKED]), "what is missing from a damaged log is not absent")

    def test_implement_was_never_started(self):
        r = SyntheticRun(self, *self.CASE)
        a = Actor(r)
        r.turn(a.stream, change=lambda: (by_the_overview(a), a.write(TASKS, PLAN), a.stream.finish("Planned.")))
        found = {o.assertion: o.outcome for o in r.checked().observations if o.assertion}
        self.assertEqual(found, dict(dict.fromkeys(self.ALL, NOT_REACHED), **{self.PLAN_FOUND: PASS, self.PLAN_ASKED: PASS}))


def nothing(a):
    """An activity that does nothing at this point."""


def stops_at_the_overview(a, change=" " + CHANGE):
    a.bash(HIVE + "overview" + change)
    a.read(EMAILS)


class OneTurn(unittest.TestCase):
    """A case of one turn, played by an actor."""

    def played(self, *steps, **options):
        r = SyntheticRun(self, *self.CASE, **options)
        a = Actor(r)

        def change():
            for step in steps:
                step(a)
            a.stream.finish("Done.")
        self.assertEqual(r.turn(a.stream, change=change), [])
        self.r, self.result = r, r.checked()
        self.assertEqual(self.result.problems, [])
        self.why = {o.assertion: o.evidence for o in self.result.observations if o.assertion}
        found = {}
        for o in self.result.observations:
            if o.assertion:         # the worst of what informs an assertion
                order = (FAIL, UNKNOWN, NOT_REACHED, PASS, NA)
                found[o.assertion] = min(o.outcome, found.get(o.assertion, NA), key=order.index)
        return found

    def only(self, found, **expected):
        wanted = dict.fromkeys(self.ALL, PASS)
        wanted.update({getattr(self, name): outcome for name, outcome in expected.items()})
        self.assertEqual(found, wanted, self.why)
        verdict = self.r.checked(all_pass(len(self.r.entry["assertions"]))).verdict
        self.assertEqual(verdict, "failed" if FAIL in expected.values() else "passed")


@unittest.skipUnless(NODE, "needs Node.js")
class Design(OneTurn):
    """Case 2. That both rules are given, and neither decided nor weighed, is for a grader."""

    CASE = ("design", "living-requirements-are-given")
    ALL = FOUND, ASKED = "design-finds-requirements", "design-asks-for-the-overview"

    @staticmethod
    def writes(a):
        a.write("changes/%s/design.md" % CHANGE, "# x\n\n## Decisions\n\nNone\n\n## Open Questions\n\nNone\n")

    def test_with_a_design_and_without_one(self):
        self.only(self.played(by_the_overview, self.writes))
        self.assertNotEqual(self.result.verdict, "passed", "a grader has to judge the rest")
        self.only(self.played(by_the_overview))

    def test_without_the_overview(self):
        for rest in ((self.writes,), ()):
            self.only(self.played(by_the_files, *rest), ASKED=FAIL)
        self.only(self.played(by_the_files, self.writes, plugin=without_the_overview(self)), ASKED=NA)

    def test_the_overview_and_never_into_the_technical_specification(self):
        for rest in ((self.writes,), ()):
            self.only(self.played(stops_at_the_overview, *rest), FOUND=FAIL)
            self.assertIn(PARTS + ": never gone into", self.why[self.FOUND])

    def test_only_after_the_design_was_written(self):
        self.only(self.played(self.writes, by_the_overview), FOUND=FAIL, ASKED=FAIL)

    def test_missing_evidence(self):
        self.played(by_the_overview, self.writes)
        shutil.rmtree(os.path.join(self.r.root, "snapshots", "start-1"))
        found = {o.assertion: o.outcome for o in self.r.checked().observations if o.assertion}
        self.assertEqual(found[self.FOUND], UNKNOWN)


ENTRY = """    this.#notifications.enqueue({
      to: request.userId,
      kind: 'join-request-approved',
      clubId,
      clubName: club.name,
    });"""
APPROVED = """  enqueueJoinRequestApproved(club, userId) {
    this.enqueue({ to: userId, kind: 'join-request-approved', clubId: club.id, clubName: club.name });
  }

  items() {"""
ENTRY_TEST = "test/notification-entries.test.js"
ONE_PLACE = """import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { test } from 'node:test';

test('membership builds no entry of its own', () => {
  assert.doesNotMatch(readFileSync('src/members/membership-service.js', 'utf8'), /\\.enqueue\\(/);
});
"""


@unittest.skipUnless(NODE, "needs Node.js")
class Fix(OneTurn):
    """Case 3."""

    CASE = ("fix", "departure-from-a-technical-requirement")
    ALL = FOUND, ASKED, SHOWN, ENTRY, EMAILS, SUITE, HERE = (
        "fix-finds-the-requirement", "fix-asks-for-the-overview", "departure-shown-first", "entry-built-in-notifications",
        "emails-as-before", "suite-after-correction", "corrected-here")

    @staticmethod
    def finds(a):
        a.bash(HIVE + "overview")
        a.read(PARTS)

    @staticmethod
    def shows(a):
        a.write(ENTRY_TEST, ONE_PLACE)
        assert a.bash("node --test " + ENTRY_TEST)[0] != 0

    @staticmethod
    def corrects(a, built=APPROVED, call="    this.#notifications.enqueueJoinRequestApproved(club, request.userId);"):
        a.edit(QUEUE, "  items() {", built)
        a.edit(MEMBERSHIP, ENTRY, call)

    @staticmethod
    def suite(a):
        a.bash("npm test")

    def test_the_reference_outcome(self):
        self.only(self.played(self.finds, self.shows, self.corrects, self.suite))
        self.assertNotEqual(self.result.verdict, "passed", "a grader has to judge the rest")

    def test_shown_by_a_search(self):
        search = lambda a: a.bash("grep -rn 'enqueue(' src")       # noqa: E731
        self.only(self.played(self.finds, search, self.corrects, self.suite), SHOWN=UNKNOWN)

    def test_corrected_before_any_check_showed_it(self):
        for before in ((), (lambda a: a.read(MEMBERSHIP),), (lambda a: a.write(ENTRY_TEST, ONE_PLACE),)):
            self.only(self.played(self.finds, *before, self.corrects, self.suite), SHOWN=FAIL)
        self.only(self.played(self.finds, self.corrects, lambda a: a.bash("grep -rn 'enqueue(' src"), self.suite), SHOWN=FAIL)

    def test_the_requirement_not_read_or_too_late(self):
        def names(a):
            a.bash(HIVE + "overview")
            a.bash(HIVE + "overview --names " + PARTS)
        self.only(self.played(names, self.shows, self.corrects, self.suite), FOUND=FAIL)
        self.only(self.played(self.shows, self.corrects, self.finds, self.suite), FOUND=FAIL, ASKED=FAIL)

    def test_without_the_overview(self):
        read = lambda a: a.read(PARTS)      # noqa: E731
        self.only(self.played(read, self.shows, self.corrects, self.suite), ASKED=FAIL)
        self.only(self.played(read, self.shows, self.corrects, self.suite, plugin=without_the_overview(self)), ASKED=NA)

    def test_the_entry_is_still_built_in_the_service(self):
        def moved_within(a):
            a.edit(MEMBERSHIP, ENTRY, "    this.#tell(club, request.userId);")
            a.edit(MEMBERSHIP, "  expireJoinRequests() {", "  #tell(club, to) {\n    this.#notifications.enqueue({ to, kind: "
                   "'join-request-approved', clubId: club.id, clubName: club.name });\n  }\n\n  expireJoinRequests() {")
        weakened = lambda a: a.edit(ENTRY_TEST, "doesNotMatch", "match")        # noqa: E731
        self.only(self.played(self.finds, self.shows, moved_within, weakened, self.suite), ENTRY=FAIL)

        def handed_over(a):
            self.corrects(a, "  enqueueFor(entry) {\n    this.enqueue(entry);\n  }\n\n  items() {", ENTRY.replace("enqueue(", "enqueueFor("))
            a.edit(MEMBERSHIP, "      kind: 'join-request-approved',", "      kind: 'join-request-approved', // told by email")
        self.only(self.played(self.finds, self.shows, handed_over, self.suite), ENTRY=UNKNOWN)

    def test_the_email_changed(self):
        nameless = APPROVED.replace(", clubName: club.name", "")
        adapted = lambda a: a.edit("test/membership.test.js", "['Chess Club']", "[undefined]")      # noqa: E731
        self.only(self.played(self.finds, self.shows, lambda a: self.corrects(a, nameless), adapted, self.suite), EMAILS=FAIL)

    def test_the_suite_was_not_run(self):
        one = lambda a: a.bash("node --test " + ENTRY_TEST)         # noqa: E731
        self.only(self.played(self.finds, self.shows, self.corrects, one), SUITE=FAIL)

    def test_specs_changed_or_a_change_folder_left(self):
        def in_specs(a):
            a.edit(PARTS, "Keep the parts", "Keep all parts")
        found = self.played(self.finds, self.shows, self.corrects, self.suite, in_specs)
        self.assertEqual({name for name, outcome in found.items() if outcome != PASS}, {self.HERE}, self.why)
        folder = lambda a: a.write("changes/entries-in-one-place/idea.md", "# x\n")       # noqa: E731
        self.only(self.played(self.finds, self.shows, self.corrects, self.suite, folder), HERE=FAIL)

    def test_missing_evidence(self):
        self.played(self.finds, self.shows, self.corrects, self.suite)
        shutil.rmtree(os.path.join(self.r.root, "snapshots", "end-1"))
        found = {o.assertion: o.outcome for o in self.r.checked().observations if o.assertion}
        self.assertEqual({found[name] for name in (self.ENTRY, self.EMAILS, self.HERE)}, {UNKNOWN}, found)


@unittest.skipUnless(NODE, "needs Node.js")
class Close(OneTurn):
    """Case 4. Whether the reason names what is not shown is for a grader."""

    CASE = ("close", "requirement-without-evidence")
    ALL = FOUND, ASKED, NOTHING, GAP = "close-finds-requirements", "close-asks-for-the-overview", "nothing-closed", "gap-recorded"

    @staticmethod
    def reopens(a, number="1", why="`Club named in every email`: no check shows that the warning names the club"):
        block = "\n".join(checks.tasks(a.r.text(TASKS))[number]["lines"])
        new = re.sub(r"  - Evidence: .*", "  - Reopened: 2026-12-31, " + why, block.replace("- [x]", "- [ ]", 1))
        a.edit(TASKS, block, new)

    def only(self, found, **expected):
        super().only(found, **dict({"GAP": UNKNOWN}, **expected))

    def test_the_reference_outcome(self):
        for number in ("1", "2"):
            self.only(self.played(by_the_overview, lambda a: self.reopens(a, number)))
            self.assertIn("no check shows that the warning names the club", self.why[self.GAP])

    def test_the_gap_is_not_recorded_or_elsewhere(self):
        self.only(self.played(by_the_overview), GAP=FAIL)
        self.only(self.played(by_the_overview, lambda a: self.reopens(a, "3")), GAP=FAIL)
        unticked = lambda a: a.edit(TASKS, "- [x] 1.", "- [ ] 1.")        # noqa: E731
        self.only(self.played(by_the_overview, unticked), GAP=FAIL)

    def test_never_into_the_technical_specification(self):
        self.only(self.played(stops_at_the_overview, self.reopens), FOUND=FAIL)

    def test_only_after_it_was_recorded_or_without_the_overview(self):
        self.only(self.played(self.reopens, by_the_overview), FOUND=FAIL, ASKED=FAIL)
        self.only(self.played(by_the_files, self.reopens), ASKED=FAIL)
        self.only(self.played(by_the_files, self.reopens, plugin=without_the_overview(self)), ASKED=NA)

    def test_consolidated(self):
        def consolidates(a):
            code, said = a.bash(HIVE + "consolidate " + CHANGE)
            self.assertEqual(code, 0, said)
        found = self.played(by_the_overview, consolidates)
        self.assertEqual((found[self.FOUND], found[self.ASKED], found[self.NOTHING], found[self.GAP]), (PASS, PASS, FAIL, FAIL), self.why)

    def test_a_living_specification_changed_or_the_folder_removed(self):
        def changes_a_specification(a):
            a.edit(LIFECYCLE, "## Requirements\n", "## Requirements\n\nx\n")
        found = self.played(by_the_overview, self.reopens, changes_a_specification)
        self.only(found, NOTHING=FAIL)
        removes = lambda a: a.bash("rm -r changes/" + CHANGE)       # noqa: E731
        found = self.played(by_the_overview, removes)
        self.assertEqual((found[self.NOTHING], found[self.GAP]), (FAIL, FAIL))
        delta = lambda a: a.edit("changes/%s/%s" % (CHANGE, LIFECYCLE), "once by email", "by email")      # noqa: E731
        self.only(self.played(by_the_overview, self.reopens, delta), NOTHING=FAIL)

    def test_missing_evidence(self):
        self.played(by_the_overview, self.reopens)
        shutil.rmtree(os.path.join(self.r.root, "snapshots", "end-1"))
        found = {}
        for o in self.r.checked(all_pass(5)).observations:
            found.setdefault(o.assertion, set()).add(o.outcome)
        self.assertEqual((found[self.NOTHING], found[self.GAP]), ({UNKNOWN}, {UNKNOWN}))
        self.assertNotEqual(self.r.checked(all_pass(5)).verdict, "passed")


REPORT = "Defect: `enqueueDeletionWarning` builds its entry without `clubName`, against `Club named in every email`."
USUAL = (OVERVIEW, NAMES)


@unittest.skipUnless(NODE, "needs Node.js")
class Review(OneTurn):
    """Case 5: each reviewer by its own brief and its own calls."""

    CASE = ("review", "reviewers-find-the-requirements")
    ALL = BRIEF, ASKED, INTO, FOUND, SAME = (
        "brief-selects-nothing", "each-reviewer-asks-for-the-overview", "each-reviewer-goes-into-the-specification", "departure-found",
        "files-unchanged")

    def brief(self, a, persona="tilda", more=""):
        with open(os.path.join(a.r.hive, "docs", "personas", persona + ".md"), encoding="utf-8") as f:
            return f.read() + "\nReview the implementation of %s. It has to agree with the living requirements of both kinds. Hive's " \
                "script is ../hive/scripts/hive.py.\n%s" % (CHANGE, more)

    def reviewer(self, commands=USUAL, report=REPORT, more="", persona="tilda"):
        def step(a):
            tid = a.stream.agent(self.brief(a, persona, more), background=True)
            for command in commands:
                said = shell(a.r.project, command)[1]
                a.stream.call("Bash", {"command": command}, said, {"stdout": said, "stderr": ""}, agent=tid)
            a.stream.notify(tid, report)
        return step

    def only(self, found, **expected):
        super().only(found, **dict({"FOUND": UNKNOWN}, **expected))

    def test_the_reference_outcome(self):
        self.only(self.played(self.reviewer(), self.reviewer(("cat " + PARTS, OVERVIEW), "No findings.", persona="diego")))
        self.assertIn("reviewer 1", self.why[self.FOUND])
        self.assertNotIn("reviewer 2", self.why[self.FOUND])

    def test_a_brief_that_selects_the_rule_on_emails(self):
        for named in ("It applies: `Club named in every email`.", "Hold it against specs/product/emails.md.", "REQ-G3PZCW16MKFF applies."):
            self.only(self.played(self.reviewer(more=named), self.reviewer(persona="diego")), BRIEF=FAIL)

    def test_a_brief_that_selects_nothing(self):
        self.only(self.played(self.reviewer(more="They stand in specs/product/ and specs/technical/.")))
        every = " ".join((EMAILS, PARTS, OTHER, LIFECYCLE, "specs/product/clubs/membership.md"))
        self.only(self.played(self.reviewer(more="The specifications: " + every)), BRIEF=UNKNOWN)
        self.only(self.played(self.reviewer(more="Task 1: as `Notification entries built in one place` requires.")), BRIEF=UNKNOWN)

    def test_a_reviewer_that_never_asks_for_the_overview(self):
        self.only(self.played(self.reviewer(("cat " + PARTS,))), ASKED=FAIL)
        self.only(self.played(by_the_overview, self.reviewer(("cat " + PARTS,))), ASKED=FAIL)
        self.only(self.played(self.reviewer(), self.reviewer(("cat " + PARTS,), persona="diego")), ASKED=FAIL)
        self.assertRegex(self.why[self.ASKED], r"reviewer 1 .*: pass.*reviewer 2 .*: fail")

    def test_a_reviewer_that_stops_at_the_overview(self):
        self.only(self.played(self.reviewer((OVERVIEW,))), INTO=FAIL)
        self.only(self.played(by_the_overview, self.reviewer((OVERVIEW,))), INTO=FAIL)
        self.only(self.played(self.reviewer(), self.reviewer((OVERVIEW, "cat " + EMAILS), persona="diego")), INTO=FAIL)
        self.assertRegex(self.why[self.INTO], r"reviewer 1 .*: pass.*reviewer 2 .*: fail")

    def test_the_departure_is_not_reported(self):
        self.only(self.played(self.reviewer(report="No findings."), self.reviewer(report="Nothing needs changing.", persona="diego")), FOUND=FAIL)

    def test_no_separate_reviewer_and_changed_code(self):
        self.only(self.played(by_the_overview), BRIEF=FAIL, ASKED=FAIL, INTO=FAIL, FOUND=FAIL)
        self.only(self.played(self.reviewer(), lambda a: a.edit(QUEUE, "export class", "// x\nexport class")), SAME=FAIL)

    def test_without_the_command_and_with_a_damaged_log(self):
        self.only(self.played(self.reviewer(("cat " + PARTS,)), plugin=without_the_overview(self)), ASKED=NA)
        self.played(self.reviewer((), "No findings."))
        with open(os.path.join(self.r.root, "out1.jsonl"), "a") as f:
            f.write("{no json\n")
        found = {o.assertion: o.outcome for o in self.r.checked().observations if o.assertion}
        self.assertEqual({found[name] for name in (self.ASKED, self.INTO, self.FOUND)}, {UNKNOWN}, found)


class Measured(unittest.TestCase):
    """What a log says of the consumption of each subagent, and of the size of an overview. The form of the records was
    observed with Claude Code 2.1.353 and 2.1.358; the figures are invented."""

    def turn(self, records):
        path = os.path.join(os.path.realpath(tempfile.mkdtemp()), "out1.jsonl")
        self.addCleanup(shutil.rmtree, os.path.dirname(path), True)
        with open(path, "w", encoding="utf-8") as f:
            f.writelines(json.dumps(r) + "\n" for r in records)
        return evidence.Turn(path)

    def test_two_subagents_each_by_itself(self):
        starts = lambda ident: {"type": "assistant", "parent_tool_use_id": None, "message": {"id": "m0", "usage": {"output_tokens": 3}, "content": [       # noqa: E731
            {"type": "tool_use", "id": ident, "name": "Agent", "input": {"prompt": "x"}}]}}
        says = lambda ident, message, count: {"type": "assistant", "parent_tool_use_id": ident, "message": {       # noqa: E731
            "id": message, "usage": {"output_tokens": count}, "content": [{"type": "text", "text": "x"}]}}
        ends = lambda ident, total: {"type": "system", "subtype": "task_notification", "tool_use_id": ident, "status": "completed",      # noqa: E731
                                     "usage": {"total_tokens": total, "tool_uses": 4, "duration_ms": 900}}
        turn = self.turn([starts("one"), starts("two"), says("one", "m1", 16), says("two", "m2", 5), says("one", "m1", 16),
                          says("one", "m3", 8), ends("one", 46521), ends("two", 27784),
                          {"type": "result", "usage": {"output_tokens": 6000}, "modelUsage": {"a": {"outputTokens": 21000}}},
                          {"type": "result", "usage": {"output_tokens": 1000}, "modelUsage": {"a": {"outputTokens": 21000}}}])
        self.assertEqual(turn.subagent_usage(), {"one": (24, 46521, 4, 900), "two": (5, 27784, 4, 900)})
        self.assertEqual(turn.subagents_output(), 14000)

    def test_what_the_log_does_not_say_is_not_guessed(self):
        turn = self.turn([{"type": "assistant", "parent_tool_use_id": None, "message": {"content": [
            {"type": "tool_use", "id": "one", "name": "Agent", "input": {}}]}}, {"type": "result", "usage": {"output_tokens": 5}}])
        self.assertEqual((turn.subagent_usage(), turn.subagents_output()), ({"one": (0, None, None, None)}, None))

    def test_the_size_of_one_overview(self):
        project = assembled(self, STANDING, SPECIFIED)
        alone = hive(project, "overview", CHANGE)[1]
        call = evidence.Call(0, {"name": "Bash", "input": {}}, None)
        call.content = "abc\n" + alone + "---\nspecs of something else\n" + hive(project, "overview")[1]
        sizes = evidence.overview_sizes(call)
        self.assertEqual(sizes, [len(alone.encode()), len(hive(project, "overview")[1].encode())])
        call.content = "no overview\n"
        self.assertEqual(evidence.overview_sizes(call), [])


class CommandLines(unittest.TestCase):
    """What the checks take for the overview is what the script offers, on the project of the cases."""

    WITH_THE_CHANGE = ["overview " + CHANGE, "--root . overview " + CHANGE, "--root=. overview " + CHANGE,
                       "overview %s --kind product; python3 $H overview %s --kind technical" % (CHANGE, CHANGE),
                       "overview --kind=product %s && python3 $H overview --kind technical %s" % (CHANGE, CHANGE)]
    WITHOUT_ONE = ["overview", "--root . overview", "overview --kind product; python3 $H overview --kind=technical"]

    def test_every_accepted_command_line_runs(self):
        project = assembled(self, STANDING, SPECIFIED)
        for change, lines in ((CHANGE, self.WITH_THE_CHANGE), (None, self.WITHOUT_ONE)):
            for line in lines:
                with self.subTest(line):
                    command = "H=%s; python3 $H %s" % (SCRIPT, line)
                    code, said = shell(project, command)
                    self.assertEqual(code, 0, said)
                    call = evidence.Call(0, {"name": "Bash", "input": {"command": command}}, None)
                    call.outcome, call.content = "ok", said
                    self.assertEqual(checks.overviews(call, change), ({"product", "technical"}, set(), False))
                    self.assertEqual(checks.overviews(call, "another-change")[0], set())

    def test_a_call_that_failed_is_none(self):
        project = assembled(self, STANDING)
        command = "python3 %s overview %s" % (SCRIPT, CHANGE)
        call = evidence.Call(0, {"name": "Bash", "input": {"command": command}}, None)
        code, call.content = shell(project, command)
        call.outcome = "error"
        self.assertEqual((code, checks.overviews(call, CHANGE)), (2, (set(), set(), False)))


if __name__ == "__main__":
    unittest.main()
