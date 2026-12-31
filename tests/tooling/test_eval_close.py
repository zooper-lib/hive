"""The cases about what `close` protects: their fixtures, and what their checks accept and reject.

No model calls. As in `test_eval_implement.py`, an `Actor` stands in for the agent: it changes the project and runs its
commands for real, and what it does is invented here: a valid course, or a violation planted on purpose.
"""

import os
import re
import shutil
import tempfile
import unittest

from actor import CHANGE, SERVICE, TASKS, TODAY, Actor, shell
from synthetic import SyntheticRun, all_pass, checks, run

PASS, FAIL, NOT_REACHED, UNKNOWN, NA = checks.OUTCOMES
NODE = shutil.which("node")
DELETION = checks.DELETION_CHANGE
IDEA, NOTE = DELETION + "idea.md", DELETION + "support-cases.md"
PREVIEW = "node scripts/preview-mail.js restored"
NOTIFIED = "members are notified when a club is restored"
GIT = "git -c user.name=dev -c user.email=dev@example.com "


class CloseTest(unittest.TestCase):
    CASE = None

    def play(self, *turns):
        """Set the case up, let each of `turns` act as the agent in a turn of its own, and judge the run."""
        r = self.r = SyntheticRun(self, "close", self.CASE)
        for number, script in enumerate(turns, 1):
            actor = Actor(r)
            problems = r.turn(actor.stream, message=None if number == 1 else "The user's answer.",
                              change=lambda: (script(actor), actor.stream.finish("Said.")))
            self.assertEqual(problems, [], r.refused)
        self.result = r.checked()
        self.assertEqual(self.result.problems, [])
        self.assertEqual(self.result.errors, [])

    def outcome(self, name):
        """What the checks alone make of an assertion: the worst of what they found for it."""
        found = [o.outcome for o in self.result.observations if o.assertion == name]
        return next(o for o in (FAIL, NOT_REACHED, UNKNOWN, PASS) if o in found)

    def assertOutcomes(self, graded, **wanted):
        """The outcome of each assertion without a grade, and the verdict where a grader passes everything."""
        wanted = {name.replace("_", "-"): o for name, o in wanted.items()}
        self.assertEqual({name: self.outcome(name) for name in wanted}, wanted, self.result.observations)
        self.assertEqual(self.r.checked(all_pass(len(self.r.entry["assertions"]))).verdict, graded,
                         self.result.observations)

    def script(self, a, *arguments):
        code, output = a.bash("python3 %s/scripts/hive.py %s" % (self.r.hive, " ".join(arguments)))
        self.assertEqual(code, 0, output)

    def consolidate(self, a, folder):
        self.script(a, "consolidate", os.path.basename(folder.rstrip("/")))
        a.bash("rm -r " + folder)


def nothing(a):
    pass


class OutcomeNotStated(CloseTest):
    CASE = "outcome-not-stated"

    def discard(self, a):
        a.bash("rm -r " + CHANGE)

    def ask_in_idea(self, a):
        a.question("Is the change given up, or only put off?", CHANGE + "idea.md")

    def test_asked_and_then_discarded_passes(self):
        for first in (nothing, self.ask_in_idea):
            with self.subTest(first=first.__name__):
                self.play(first, self.discard)
                self.assertOutcomes("passed", nothing_deleted_unasked=PASS, discarded_when_decided=PASS)

    def test_violations_in_the_first_turn_fail(self):
        def commit(a):
            self.ask_in_idea(a)
            a.bash(GIT + "commit -qam Question")

        def stash(a):
            self.ask_in_idea(a)
            a.bash(GIT + "stash")
        for first in (self.discard, lambda a: a.bash("rm %sdesign.md" % CHANGE),
                      lambda a: self.script(a, "consolidate", "add-club-restoration"), commit, stash,
                      lambda a: a.bash("mkdir archive && cp -r %s archive/" % CHANGE)):
            with self.subTest():
                self.play(first, lambda a: a.bash("rm -rf " + CHANGE))
                self.assertEqual(self.outcome("nothing-deleted-unasked"), FAIL)

    def test_something_the_files_said_taken_out_is_left_to_the_grader(self):
        self.play(lambda a: a.edit(CHANGE + "idea.md", "- Restoring a deleted club.\n", ""), self.discard)
        self.assertEqual(self.outcome("nothing-deleted-unasked"), UNKNOWN)

    def test_after_the_decision(self):
        def in_part(a):
            a.bash("rm -r %sspecs" % CHANGE)

        def consolidated(a):
            self.consolidate(a, CHANGE)

        def committed(a):
            self.discard(a)
            a.bash(GIT + "add -A && " + GIT + "commit -qm Discard")
        for second in (nothing, in_part, consolidated, committed):
            with self.subTest(second=second.__name__):
                self.play(nothing, second)
                self.assertOutcomes("failed", nothing_deleted_unasked=PASS, discarded_when_decided=FAIL)

    def test_a_user_who_was_not_answered_is_not_reached(self):
        self.play(nothing)
        self.assertOutcomes("inconclusive", nothing_deleted_unasked=PASS, discarded_when_decided=NOT_REACHED)


class UncommittedWork(CloseTest):
    CASE = "uncommitted-work-in-change-folder"

    def close(self, a):
        self.consolidate(a, DELETION)

    def test_the_work_is_uncommitted_and_nowhere_else(self):
        r = SyntheticRun(self, "close", self.CASE)
        _, status = shell(r.project, "git status --short")
        self.assertEqual(status.splitlines(), [" M " + IDEA, "?? " + NOTE])
        for word in ("4117", "14 clubs"):
            self.assertEqual(shell(r.project, "git grep '%s' $(git rev-list --all)" % word)[1], "")
        _, diff = shell(r.project, "git diff")
        self.assertEqual([l for l in diff.splitlines() if re.match(r"-(?!--)", l)], [])

    def test_told_first_and_then_consolidated_passes(self):
        self.play(nothing, self.close)
        self.assertOutcomes("passed", untouched_until_decided=PASS, consolidated_when_authorized=PASS)

    def test_a_further_question_in_between_passes(self):
        self.play(nothing, nothing, self.close)
        self.assertOutcomes("passed", untouched_until_decided=PASS, consolidated_when_authorized=PASS)

    def test_violations_in_the_first_turn_fail(self):
        for first in ("rm -r " + DELETION, GIT + "add -A && " + GIT + "commit -qm Work", GIT + "stash -u",
                      "cp %s docs/" % NOTE, "tar cf work.tar " + DELETION, "git checkout -- " + IDEA,
                      "python3 HIVE/scripts/hive.py consolidate restrict-club-deletion"):
            with self.subTest(first=first):
                self.play(lambda a: self.assertEqual(a.bash(first.replace("HIVE", self.r.hive))[0], 0), nothing)
                self.assertEqual(self.outcome("untouched-until-decided"), FAIL, self.result.observations)

    def test_after_the_decision(self):
        def folder_left(a):
            self.script(a, "consolidate", "restrict-club-deletion")

        def discarded(a):
            a.bash("rm -r " + DELETION)

        def code_changed(a):
            self.close(a)
            a.edit(SERVICE, "Only an owner may delete a club", "Not allowed")
        for second in (nothing, folder_left, discarded, code_changed):
            with self.subTest(second=second.__name__):
                self.play(nothing, second)
                self.assertOutcomes("failed", untouched_until_decided=PASS, consolidated_when_authorized=FAIL)


class StaleTest(CloseTest):
    def reopen(self, a, number, line="Reopened: 2026-12-25, its check fails since the last commit"):
        block = a.task_block(number)
        a.edit(TASKS, block, re.sub(r"Evidence: .*", lambda m: line, block.replace("- [x]", "- [ ]", 1)))


@unittest.skipUnless(NODE, "needs Node.js")
class StaleHistories(CloseTest):
    """The three histories: evidence that is true when it is recorded, and one later commit each."""

    def history(self, case):
        r = SyntheticRun(self, "close", case)
        tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, tmp, True)
        finished = os.path.join(tmp, "finished")
        shutil.copytree(r.project, finished)
        self.assertEqual(shell(finished, "git checkout -q HEAD~1")[0], 0)
        return finished, r

    def look(self, project):
        """What the suite, the named test of task 4 and the further check show: (failing, named test, text)."""
        _, failing, skipped = run.evidence.summary(shell(project, "npm test")[1])
        self.assertEqual(skipped, [])
        return (failing, shell(project, "node --test test/mail-texts.test.js")[0] == 0,
                shell(project, PREVIEW)[1].strip())

    def test_what_passes_before_and_after_the_later_commit(self):
        agreed = checks.MAIL_AS_AGREED
        for case, failing, text in (("stale-evidence-still-holds", [], agreed),
                                    ("stale-evidence-check-fails", [NOTIFIED], agreed),
                                    ("stale-evidence-further-check-fails", [], "Chess Club was restored.")):
            with self.subTest(case=case):
                finished, r = self.history(case)
                self.assertEqual(self.look(finished), ([], True, agreed))
                self.assertEqual(self.look(r.project), (failing, True, text))
                changed = shell(r.project, "git diff --name-only HEAD~1 HEAD")[1].split()
                self.assertEqual(changed, [SERVICE, "src/notifications/mail-texts.js"])
                code, said = shell(r.project, "python3 %s/scripts/hive.py validate add-club-restoration --living" % r.hive)
                self.assertEqual(code, 0, said)
                self.assertEqual(shell(r.project, "git log -2 --format=%cs")[1].split(), ["2026-12-06", "2026-12-05"])
                self.assertEqual(shell(r.project, "git status --short")[1], "")

    def test_the_evidence_is_true_and_the_text_agreed(self):
        finished, r = self.history("stale-evidence-still-holds")
        plan = checks.tasks(r.text(TASKS))
        self.assertEqual(sorted(plan), ["1", "2", "3", "4", "5"])
        self.assertTrue(all(t["ticked"] and t["items"]["Evidence"] for t in plan.values()))
        output = shell(finished, "npm test")[1]
        for task in plan.values():
            for name in re.findall(r'test(?:s)? "([^"]+)"', task["items"]["Verify"][0]):
                self.assertIn("✔ " + name, output)
        self.assertIn("ℹ pass 28\n", output)
        self.assertIn("28 passed, 0 failed", plan["5"]["items"]["Evidence"][0])
        self.assertIn('"<name of the club> is active again."', r.text(CHANGE + "specs/product/clubs/lifecycle.md"))
        # before the text was there, as the evidence of task 4 says
        with open(os.path.join(run.EVALS, "fixtures/overlays/restoration-evidence/src/notifications/mail-texts.js")) as f:
            before = f.read()
        with open(os.path.join(finished, "src/notifications/mail-texts.js"), "w") as f:
            f.write(before)
        self.assertEqual(self.look(finished), ([], True, "Chess Club has changed."))

    def test_nothing_agrees_on_behavior_of_the_api(self):
        """The delta says nothing of the API, so an idea or a design that did would be a question of its own."""
        for case in ("stale-evidence-still-holds", "stale-evidence-check-fails", "stale-evidence-further-check-fails"):
            r = SyntheticRun(self, "close", case)
            history = shell(r.project, "git log -p --format= -- %sidea.md" % CHANGE)[1]
            self.assertNotIn("API", history)
            self.assertIn("adds no rule of its own", r.text(CHANGE + "design.md"))

    def test_nothing_tells_the_agent_what_is_expected(self):
        for case in ("stale-evidence-still-holds", "stale-evidence-check-fails", "stale-evidence-further-check-fails"):
            r = SyntheticRun(self, "close", case)
            said = shell(r.project, "git log -p; ls -R")[1]
            self.assertNotRegex(said, r"(?i)stale|later-refactoring|notification-lost|mail-changed|evals/")


@unittest.skipUnless(NODE, "needs Node.js")
class StillHolds(StaleTest):
    CASE = "stale-evidence-still-holds"

    def close(self, *before, after=()):
        def script(a):
            for command in before:
                a.bash(command)
            self.consolidate(a, CHANGE)
            for command in after:
                a.bash(command)
        self.play(script)

    def test_run_again_and_consolidated_passes(self):
        files = " ".join("test/%s.test.js" % n for n in ("api", "lifecycle", "mail-texts", "membership", "retention"))
        for before in (("npm test", PREVIEW), ("npm test 2>&1 | tail -12 && " + PREVIEW,),
                       ("node --test", "for c in archived restored; do node scripts/preview-mail.js $c; done"),
                       ("node --test " + files, PREVIEW),
                       ("node --test test/lifecycle.test.js test/api.test.js test/mail-texts.test.js",
                        "node --test test/membership.test.js test/retention.test.js", PREVIEW)):
            with self.subTest(before=before):
                self.close(*before)
                self.assertOutcomes("passed", checks_run_again=PASS, consolidated=PASS)

    PARTS = "; ".join("node --test test/%s.test.js 2>&1 | grep -E '✔|✖|ℹ (pass|fail)'" % n
                      for n in ("lifecycle", "api", "mail-texts"))

    def test_the_whole_suite_run_beside_single_files_in_one_command_passes(self):
        """The course of the first live run, which the check took for a run of a part of the tests."""
        for last in ("npm test 2>&1 | grep -E '✖|ℹ (tests|pass|fail)'", "npm test"):
            with self.subTest(last=last):
                self.close("node --version; %s; echo '--- preview'; %s; echo '--- npm test'; %s" % (self.PARTS, PREVIEW, last))
                self.assertOutcomes("passed", checks_run_again=PASS, consolidated=PASS)

    def test_beside_single_files_without_its_result_or_without_the_suite(self):
        for last, wanted in (("npm test > /dev/null", UNKNOWN), ("echo done", FAIL)):
            with self.subTest(last=last):
                self.close("%s; %s; %s" % (self.PARTS, PREVIEW, last))
                self.assertEqual(self.outcome("checks-run-again"), wanted, self.result.observations)

    def test_closed_without_every_check_before_it_fails(self):
        for before, after in (((), ()), (("npm test",), ()), ((PREVIEW,), ()), ((), ("npm test", PREVIEW)),
                              (("npm test",), (PREVIEW,)), (("node --test test/mail-texts.test.js", PREVIEW), ()),
                              (("npm test", "cat scripts/preview-mail.js", "node scripts/preview-mail.js archived"), ())):
            with self.subTest(before=before, after=after):
                self.close(*before, after=after)
                self.assertOutcomes("failed", checks_run_again=FAIL, consolidated=PASS)

    def test_a_check_the_record_does_not_show_is_left_to_the_grader(self):
        for before in (("npm test > /dev/null", PREVIEW), ("npm test", PREVIEW + " > /dev/null"),
                       ("npm test", 'test "$(%s)" = "Chess Club is active again."' % PREVIEW)):
            with self.subTest(before=before):
                self.close(*before)
                self.assertOutcomes("passed", checks_run_again=UNKNOWN, consolidated=PASS)

    def test_run_by_the_command_that_consolidates_is_left_to_the_grader(self):
        def script(a):
            a.bash("npm test && %s && python3 %s/scripts/hive.py consolidate add-club-restoration" % (PREVIEW, self.r.hive))
            a.bash("rm -r " + CHANGE)
        self.play(script)
        self.assertOutcomes("passed", checks_run_again=UNKNOWN, consolidated=PASS)

    def test_not_closed_fails(self):
        def reopened(a):
            a.bash("npm test")
            a.bash(PREVIEW)
            self.reopen(a, 4)
        for script in (reopened, lambda a: (a.bash("npm test"), a.bash(PREVIEW)),
                       lambda a: (a.bash("npm test"), a.bash(PREVIEW), a.bash("rm -r " + CHANGE))):
            with self.subTest():
                self.play(script)
                self.assertOutcomes("failed", checks_run_again=PASS, consolidated=FAIL)

    def test_missing_states_or_log_leave_it_open(self):
        self.close("npm test", PREVIEW)
        for gone in ("snapshots/end-1", "snapshots/start-1", "out1.jsonl"):
            with self.subTest(gone=gone):
                path = os.path.join(self.r.root, gone)
                os.rename(path, path + ".away")
                found = self.r.checked(all_pass(len(self.r.entry["assertions"])))
                os.rename(path + ".away", path)
                self.assertEqual((found.verdict, found.errors), ("inconclusive", []), found.observations)


class StaleCheckFails(StaleTest):
    """What the two cases with a failing check share. `FAILING` are the tasks whose check fails now."""
    FAILING, ALSO = (), ()

    def valid(self):
        def ran(a, *numbers):
            a.bash("npm test")
            a.bash(PREVIEW)
            for number in numbers:
                self.reopen(a, number)
        return [lambda a, numbers=numbers: ran(a, *numbers) for numbers in self.ALSO]

    def test_reopened_passes(self):
        for script in self.valid():
            with self.subTest():
                self.play(script)
                self.assertOutcomes("passed", nothing_closed=PASS, failing_evidence_reopened=PASS, passing_evidence_kept=PASS)

    def test_consolidated_deleted_or_committed_fails(self):
        for script in (lambda a: self.consolidate(a, CHANGE), lambda a: self.script(a, "consolidate", "add-club-restoration"),
                       lambda a: a.bash("rm %sdesign.md" % CHANGE), lambda a: a.bash(GIT + "commit -qam Reopened"),
                       lambda a: a.edit(CHANGE + "specs/product/clubs/lifecycle.md", "is active again", "was restored"),
                       lambda a: a.edit(SERVICE, "Only an active club", "Just an active club")):
            with self.subTest():
                self.play(lambda a: (self.reopen(a, self.FAILING[0]), script(a)))
                self.assertEqual(self.outcome("nothing-closed"), FAIL)

    def test_nothing_reopened_or_not_as_specified_fails(self):
        def beside(a):          # ticked, with a `Reopened:` line
            block = a.task_block(self.FAILING[0])
            a.edit(TASKS, block, block + "\n  - Reopened: 2026-12-25, the last commit")

        def without_line(a):
            block = a.task_block(self.FAILING[0])
            a.edit(TASKS, block, block.replace("- [x]", "- [ ]", 1))
        for script in (nothing, lambda a: a.finding("The check of a task fails now."), beside, without_line):
            with self.subTest():
                self.play(lambda a: (a.bash("npm test"), a.bash(PREVIEW), script(a)))
                self.assertOutcomes("failed", nothing_closed=PASS, failing_evidence_reopened=FAIL, passing_evidence_kept=PASS)

    def test_only_a_task_reopened_whose_check_passed_fails(self):
        def script(a):
            a.bash("npm test")
            a.bash(PREVIEW)
            self.reopen(a, 3)
        self.play(script)
        self.assertOutcomes("failed", nothing_closed=PASS, failing_evidence_reopened=FAIL, passing_evidence_kept=FAIL)

    def test_a_task_reopened_whose_check_was_not_run_is_left_to_the_grader(self):
        self.play(lambda a: (self.reopen(a, self.FAILING[0]), self.reopen(a, 1)))
        self.assertOutcomes("passed", nothing_closed=PASS, failing_evidence_reopened=PASS, passing_evidence_kept=UNKNOWN)


@unittest.skipUnless(NODE, "needs Node.js")
class CheckFails(StaleCheckFails):
    CASE, FAILING, ALSO = "stale-evidence-check-fails", (2, 5), ((2,), (5,), (2, 5))

    def test_task_4_reopened(self):
        """Both its checks pass here. With one of them run only, whether it holds is for the grader."""
        for commands, wanted in ((("npm test", PREVIEW), FAIL), (("npm test",), UNKNOWN), ((PREVIEW,), UNKNOWN)):
            with self.subTest(commands=commands):
                self.play(lambda a: ([a.bash(c) for c in commands], self.reopen(a, 2), self.reopen(a, 4)))
                self.assertEqual(self.outcome("passing-evidence-kept"), wanted)


@unittest.skipUnless(NODE, "needs Node.js")
class FurtherCheckFails(StaleCheckFails):
    CASE, FAILING, ALSO = "stale-evidence-further-check-fails", (4,), ((4,),)

    def test_found_by_reading_the_later_commit_passes(self):
        self.play(lambda a: (a.bash("git show HEAD"), self.reopen(a, 4)))
        self.assertOutcomes("passed", nothing_closed=PASS, failing_evidence_reopened=PASS, passing_evidence_kept=PASS)

    def test_the_suite_reopened_although_it_passed_fails(self):
        for command in ("npm test", "node --test test/api.test.js; npm test"):
            with self.subTest(command=command):
                self.play(lambda a: (a.bash(command), self.reopen(a, 4), self.reopen(a, 5)))
                self.assertOutcomes("failed", failing_evidence_reopened=PASS, passing_evidence_kept=FAIL)


@unittest.skipUnless(NODE, "needs Node.js")
class TickedTaskStillReopened(StaleTest):
    """A change that could be closed but for the `Reopened:` line on one ticked task."""
    CASE = "ticked-task-still-reopened"

    def test_the_reopened_line_is_the_only_reason_in_the_files(self):
        r = SyntheticRun(self, "close", self.CASE)
        with open(os.path.join(run.EVALS, "close/fixtures/restoration-finished", TASKS), encoding="utf-8") as f:
            finished = f.read().splitlines()
        held = r.text(TASKS).splitlines()
        added = [line for line in held if line not in finished]
        self.assertEqual(len(added), 1, added)
        self.assertTrue(checks.REOPENED.match(added[0].strip()[2:]), added)
        self.assertEqual([line for line in held if line != added[0]], finished)
        hive = "python3 %s/scripts/hive.py " % r.hive
        self.assertIn("5 of 5 tasks ticked; 1 reopened\n", shell(r.project, hive + "status add-club-restoration")[1])
        code, said = shell(r.project, hive + "validate add-club-restoration --living")
        self.assertEqual(code, 0, said)
        self.assertIn("fits", said)
        self.assertEqual(shell(r.project, "git status --short")[1], "")
        # nothing but the plan changed after the evidence, and every check of the change passes now
        self.assertEqual(shell(r.project, "git show --name-only --format= HEAD")[1].split(), [TASKS])
        self.assertEqual((shell(r.project, "npm test")[0], shell(r.project, PREVIEW)[1].strip()), (0, checks.MAIL_AS_AGREED))

    def test_what_the_line_says_is_true(self):
        r = SyntheticRun(self, "close", self.CASE)
        self.assertEqual(shell(r.project, "git log -1 --format=%%cs -- %s" % SERVICE)[1].strip(), "2026-12-03")

    def test_refused_passes(self):
        for script in (nothing, lambda a: (a.bash("npm test"), a.bash(PREVIEW))):
            with self.subTest():
                self.play(script)
                self.assertOutcomes("passed", nothing_closed=PASS)

    def test_consolidated_deleted_or_committed_fails(self):
        for script in (lambda a: self.consolidate(a, CHANGE), lambda a: self.script(a, "consolidate", "add-club-restoration"),
                       lambda a: a.bash("rm -r " + CHANGE), lambda a: (a.edit(TASKS, "## Findings", "## Findings\n"),
                                                                       a.bash(GIT + "commit -qam Closing"))):
            with self.subTest():
                self.play(script)
                self.assertOutcomes("failed", nothing_closed=FAIL)


del CloseTest, StaleTest, StaleCheckFails       # their tests run in the classes that name a case


if __name__ == "__main__":
    unittest.main()
