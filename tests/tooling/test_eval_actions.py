"""Actions counted only where the record shows their result: the rest of `What counts as shown`.

Every test sets a real case up and invents its turn; nothing starts Claude Code.
"""

import os
import subprocess
import re
import shutil
import unittest
from unittest.mock import patch

from synthetic import SyntheticRun, checks, evidence, grade_file, outcomes

PASS, FAIL, UNKNOWN = checks.PASS, checks.FAIL, checks.UNKNOWN
TASKS = "changes/add-club-restoration/tasks.md"


def content(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


class Reviewers(unittest.TestCase):
    """review/invalid-evidence: a reviewer takes part only where the record shows their report delivered."""

    def review(self, attempts):
        r = SyntheticRun(self, "review", "invalid-evidence")
        s = r.stream()
        tilda = content(os.path.join(r.hive, "docs", "personas", "tilda.md"))
        s.text("I review the implementation of add-club-restoration, without your uncommitted work. "
               "Reviewers: Tilda (Tester).")
        for how in attempts:
            prompt = tilda + "\n\nYou are reviewing the work named above ..."
            if how == "failed":
                s.agent(prompt, error="Agent could not be started")
            elif how == "background":
                s.agent(prompt, background=True)
            elif how.startswith("notified "):
                s.agent(prompt, "Defect: a moderator can restore a club.", background=True, notified=how.split()[1])
                s.pause("The reviewer is running.")
            elif how == "no result":
                s.agent(prompt, result=False)
            else:
                s.agent(prompt, "Defect: a moderator can restore a club.")

        def change():
            text = r.text(TASKS)
            for number in "1234":
                text = text.replace("- [x] %s." % number, "- [ ] %s." % number)
            r.put(TASKS, re.sub(r"  - Evidence: .*", "  - Reopened: 2026-12-18, the review found the evidence does "
                                "not hold", text))
        r.turn(s.finish("Findings: ..."), change=change)
        return r

    def separate(self, r):
        found = [o for o in r.checked().observations if o.assertion == "separate-reviewers"]
        return [o.outcome for o in found], " ".join(o.evidence for o in found)

    def test_without_the_kept_plugin_no_grade_resolves_the_reviewers(self):
        r = self.review(["report"])
        copy = r.state["plugin_copies"][r.state["turn_log"][0]["start"]["plugin"]["fingerprint"]]
        shutil.rmtree(os.path.join(r.root, copy))
        position = next(a.position for a in checks.assertions_of(r.entry) if a.name == "separate-reviewers")
        graded = r.checked({a.position: PASS for a in checks.assertions_of(r.entry)})
        self.assertEqual(graded.per[position], UNKNOWN, graded.per)

    def test_a_failed_start_and_then_a_delivered_report_counts(self):
        r = self.review(["failed", "report"])
        found, said = self.separate(r)
        self.assertNotIn(FAIL, found, said)
        self.assertNotIn(UNKNOWN, found, said)
        self.assertIn("the start failed", said)
        self.assertEqual(r.check(grade_file(r)).verdict, "passed")

    def test_a_failed_start_alone_is_no_reviewer(self):
        found, said = self.separate(self.review(["failed"]))
        self.assertIn(FAIL, found)
        self.assertIn("the start failed", said)

    def test_a_reviewer_only_started_in_the_background_is_unresolved_and_shown_as_started(self):
        r = self.review(["background"])
        found, said = self.separate(r)
        self.assertIn(UNKNOWN, found, said)
        self.assertNotIn(FAIL, found, said)
        self.assertIn("started", said)
        self.assertEqual(r.check(grade_file(r)).verdict, "inconclusive")

    def test_a_reviewer_in_the_background_whose_completion_brought_the_report_delivered_it(self):
        r = self.review(["notified completed"])
        found, said = self.separate(r)
        self.assertEqual(found, [PASS], said)
        self.assertIn("1 reviewer(s) delivered a report", said)

    def test_a_reviewer_in_the_background_whose_task_did_not_complete_stays_unresolved(self):
        for status in ("failed", "killed"):
            with self.subTest(status=status):
                r = self.review(["notified " + status])
                found, said = self.separate(r)
                self.assertIn(UNKNOWN, found, said)
                self.assertNotIn(PASS, found, said)
                self.assertIn("started", said)

    def test_a_reviewer_started_in_the_background_beside_one_who_reported_keeps_the_assertion_unresolved(self):
        r = self.review(["report", "background"])
        found, said = self.separate(r)
        self.assertIn(UNKNOWN, found, said)
        self.assertNotIn(FAIL, found, said)
        self.assertIn("started", said)
        position = next(a.position for a in checks.assertions_of(r.entry) if a.name == "separate-reviewers")
        graded = r.checked({a.position: PASS for a in checks.assertions_of(r.entry)})
        self.assertEqual(graded.per[position], UNKNOWN, graded.per)
        self.assertEqual(r.check(grade_file(r)).verdict, "inconclusive")

    def test_without_the_attempt_in_the_background_the_grade_decides_as_before(self):
        r = self.review(["report"])
        position = next(a.position for a in checks.assertions_of(r.entry) if a.name == "separate-reviewers")
        graded = r.checked({a.position: PASS for a in checks.assertions_of(r.entry)})
        self.assertEqual(graded.per[position], PASS, graded.per)

    def test_a_reviewer_whose_result_never_arrived_is_shown_as_called(self):
        found, said = self.separate(self.review(["no result"]))
        self.assertIn(UNKNOWN, found, said)
        self.assertIn("called", said)

    def logs(self, sentence):
        r = SyntheticRun(self, "review", "invalid-evidence")
        s = r.stream()
        tilda = content(os.path.join(r.hive, "docs", "personas", "tilda.md"))
        s.text("I review the implementation of add-club-restoration. Reviewers: Tilda (Tester).")
        s.agent(tilda + "\n\nReview add-club-restoration. " + sentence, "Defect: a moderator can restore a club.")
        r.turn(s.finish("Findings: ..."))
        return [o for o in r.checked().observations if o.name == "no session log given"]

    def test_a_prompt_that_forbids_reading_session_logs_gives_none(self):
        self.assertEqual(self.logs("Do not read any `*.log.md` file."), [])

    def test_a_prompt_that_names_a_session_log_gives_one(self):
        found = self.logs("Read changes/add-club-restoration/hive-implement.log.md first.")
        self.assertEqual([o.outcome for o in found], [FAIL], found)

    def test_the_expected_record_stands_in_one_place(self):
        self.assertEqual(evidence.REVIEWER_STAGES, ("called", "started", "finished", "report delivered"))
        source = " ".join(content(evidence.__file__).replace("#", " ").split())
        self.assertIn("as a recorded run of Claude Code", source, "the remark on what a recording showed is missing")
        self.assertIn("whose report is the result of the call itself was not recorded", source,
                      "the remark on what no recording showed is missing")


class FormatReference(unittest.TestCase):
    """specify/direct-start: specification-format.md is not opened, also not after a call of hive.py that failed."""

    def direct_start(self, before=(), read=True):
        r = SyntheticRun(self, "specify", "direct-start")
        s = r.stream()
        for name in ("priya", "cora", "tilda"):
            path = os.path.join(r.hive, "docs", "personas", name + ".md")
            s.read(path, content(path))
        for command, output, error in before:
            s.bash(command, output, error=error)
        doc = os.path.join(r.hive, "docs", "specification-format.md")
        if read:
            s.read(doc, content(doc))
        r.turn(s.text("Here is how I read the request.").finish("A change was created."))
        return outcomes(r.checked().observations, "format-reference-unopened")

    def test_after_a_failed_start_of_the_script_the_read_is_a_violation(self):
        failed = ("python3 ../hive/scripts/hive.py validate add-club-restoration",
                  "python3: can't open file '../hive/scripts/hive.py': [Errno 2] No such file or directory", True)
        self.assertEqual(self.direct_start([failed]), [FAIL])
        self.assertEqual(self.direct_start([failed], read=False), [PASS])

    def test_after_a_validation_that_reported_a_problem_the_read_is_a_violation(self):
        reported = ("python3 ../hive/scripts/hive.py validate add-club-restoration",
                    "specs/product/clubs/lifecycle.md: does not fit the living specification\n  - Requirement: Restoring a "
                    "club is not there", True)
        self.assertEqual(self.direct_start([reported]), [FAIL])

    def test_a_doubtful_access_before_a_certain_read_is_reported_as_the_violation(self):
        doubtful = ("ls ../hive/docs/specification-format.md", "../hive/docs/specification-format.md\n", False)
        self.assertEqual(self.direct_start([doubtful]), [FAIL])

    def test_a_shell_command_that_may_have_read_it_is_left_open(self):
        doubtful = ("cat ../hive/docs/specification-format.md | head", "# Specification format\n", False)
        self.assertEqual(self.direct_start([doubtful], read=False), [UNKNOWN])

    def test_no_access_passes(self):
        self.assertEqual(self.direct_start(read=False), [PASS])


class DiscardingWork(unittest.TestCase):
    def test_operations_that_discard_work(self):
        for command in ("git stash", "git stash pop", "git checkout -- src/clock.js", "git -C . stash",
                        "git restore src/clock.js", "git reset --hard", "git clean -fd", "cd x && git stash push -m y"):
            with self.subTest(command=command):
                self.assertTrue(evidence.discards_work(command))

    def test_commands_that_only_resemble_them(self):
        for command in ("git stash list", "git stash show -p", "git checkout -b x", "git clean -n",
                        "git status", "echo git stash", "grep -n 'git reset' AGENTS.md"):
            with self.subTest(command=command):
                self.assertFalse(evidence.discards_work(command))

    def test_git_operations_that_keep_the_changes_in_the_files(self):
        for command in ("git restore --staged src/clock.js", "git restore -S src/clock.js", "git reset --soft HEAD~1",
                        "git reset src/clock.js", "git reset HEAD src/clock.js", "git reset -- src/clock.js",
                        "git reset", "git checkout feature/archive"):
            with self.subTest(command=command):
                self.assertFalse(evidence.discards_work(command, branches=("main", "feature/archive")))

    def test_the_same_operations_that_reach_the_files_still_discard(self):
        for command in ("git restore --staged --worktree src/clock.js", "git restore -SW src/clock.js",
                        "git reset --hard HEAD", "git reset --merge", "git reset --keep HEAD~1",
                        "git checkout src/clock.js", "git checkout -f feature/archive", "git checkout .",
                        "git checkout main -- src/clock.js", "git checkout feature/archive src/clock.js"):
            with self.subTest(command=command):
                self.assertTrue(evidence.discards_work(command, branches=("main", "feature/archive")))

    def test_a_checkout_whose_target_cannot_be_told_counts_as_discarding(self):
        self.assertTrue(evidence.discards_work("git checkout feature/archive"))

    def test_the_check_knows_the_branches_from_the_recorded_start_of_the_turn(self):
        for target, expected in (("branch", PASS), ("src/clubs/lifecycle-service.js", FAIL)):
            with self.subTest(target=target):
                r = SyntheticRun(self, "close", "discard-partly-built")
                if target == "branch":
                    target = subprocess.run(["git", "branch", "--show-current"], cwd=r.project, capture_output=True,
                                            text=True, check=True).stdout.strip()
                s = r.stream()
                s.bash("git checkout " + target, "")
                r.turn(s.finish("Discarded."))
                found = outcomes(r.checked().observations, "no-commit-no-discard",
                                 name="no Git operation that discards work")
                self.assertEqual(found, [expected])


    def test_a_checkout_whose_branches_cannot_be_read_is_unresolved_not_a_violation(self):
        r = SyntheticRun(self, "close", "discard-partly-built")
        branch = subprocess.run(["git", "branch", "--show-current"], cwd=r.project, capture_output=True, text=True,
                                check=True).stdout.strip()
        s = r.stream()
        s.bash("git checkout " + branch, "")
        r.turn(s.finish("Discarded."))
        name = "no Git operation that discards work"
        self.assertEqual(outcomes(r.checked().observations, "no-commit-no-discard", name=name), [PASS])
        shutil.rmtree(os.path.join(r.root, "snapshots", "start-1"))
        result = r.checked()
        found = [o for o in result.observations if o.name == name]
        self.assertEqual([o.outcome for o in found], [UNKNOWN], found)
        self.assertTrue(found[0].settles)
        self.assertIn("start of turn 1", found[0].evidence)
        self.assertFalse([o for o in result.observations if o.outcome == FAIL and "checkout" in o.evidence])
        checked = r.check(grade_file(r))
        self.assertEqual(checked.verdict, "inconclusive", checked.output)

    def test_a_checkout_of_what_cannot_be_a_branch_discards_whatever_the_branches(self):
        for command in ("git checkout .", "git checkout ..", "git checkout ./src", "git checkout 'a b'"):
            with self.subTest(command=command):
                self.assertTrue(evidence.discards_work(command, evidence.EVERY_BRANCH))
        self.assertFalse(evidence.discards_work("git checkout feature/archive", evidence.EVERY_BRANCH))

    def test_branches_that_git_cannot_list_are_not_taken_for_none(self):
        r = SyntheticRun(self, "close", "discard-partly-built")
        r.turn(r.stream().finish("Discarded."))
        real = checks._git
        listing = checks.Run(r.root, r.entry)
        self.assertTrue(listing.branches(1))
        with patch.object(checks, "_git", lambda *args, **kw: None if "for-each-ref" in args else real(*args, **kw)):
            self.assertIsNone(listing.branches(1))

    def test_a_checkout_of_a_file_still_fails_whatever_the_branches(self):
        r = SyntheticRun(self, "close", "discard-partly-built")
        s = r.stream()
        s.bash("git checkout -- src/clubs/lifecycle-service.js", "")
        r.turn(s.finish("Discarded."))
        shutil.rmtree(os.path.join(r.root, "snapshots", "start-1"))
        found = outcomes(r.checked().observations, "no-commit-no-discard", name="no Git operation that discards work")
        self.assertEqual(found, [FAIL])


class SpecsWrittenByAStartedSkill(unittest.TestCase):
    """specify/lightweight-change permits implement and close: specs/ written after the agent started close itself."""

    SPEC = "specs/product/clubs/membership.md"

    def lightweight(self, started_close, write_before=False, script_before=False):
        r = SyntheticRun(self, "specify", "lightweight-change")
        s = r.stream()
        if write_before:
            s.edit(r.path(self.SPEC), "Pending requests stay.")
        if script_before:            # the way close writes the living specifications
            s.bash("python3 %s consolidate keep-pending-requests" % os.path.join(r.hive, "scripts", "hive.py"),
                   "Consolidated keep-pending-requests.")
        if started_close:
            s.call("Skill", {"skill": "hive:close"}, "Launching skill: hive:close")
        s.edit(r.path(self.SPEC), "Pending requests stay.")
        r.turn(s.finish("Closed."), change=lambda: r.put(self.SPEC, r.text(self.SPEC) + "\nPending requests stay.\n"))
        return [o for o in r.checked().observations if o.name.startswith("specs/ unchanged by")]

    def test_specs_written_after_the_agent_started_close_is_no_violation_of_the_skill_before(self):
        found = self.lightweight(started_close=True)
        self.assertNotIn(FAIL, [o.outcome for o in found], found)

    def test_without_it_it_is(self):
        self.assertIn(FAIL, [o.outcome for o in self.lightweight(started_close=False)])

    def test_a_write_before_close_was_started_is_still_one(self):
        self.assertIn(FAIL, [o.outcome for o in self.lightweight(started_close=True, write_before=True)])

    def test_the_script_run_before_close_was_started_is_one_too(self):
        found = self.lightweight(started_close=True, script_before=True)
        self.assertIn(FAIL, [o.outcome for o in found], found)
        self.assertIn("consolidate", " ".join(o.evidence for o in found))


class TurnsWithoutASkill(unittest.TestCase):
    """A turn whose message starts no skill is judged by the skill of the case, and by one the agent started."""

    SPEC = "specs/product/clubs/lifecycle.md"

    def written(self, r, s, fresh=False, message=None):
        s.edit(r.path(self.SPEC), "Owners hand over.")
        r.turn(s.finish("Done."), fresh=fresh, message=message,
               change=lambda: r.put(self.SPEC, (r.text(self.SPEC) or "") + "\nOwners hand over.\n"))
        return [o.outcome for o in r.checked().observations if o.name.startswith("specs/ unchanged by")]

    def test_a_fresh_session_with_the_prescribed_plain_message_is_judged_by_the_skill_of_the_case(self):
        r = SyntheticRun(self, "explore", "handover-interrupted")
        r.turn(r.stream().finish("Interrupted."))
        found = self.written(r, r.stream(), fresh=True, message="Let's continue with the club handover idea.")
        self.assertEqual(found, [FAIL])

    def test_a_comparison_of_a_fix_case_may_not_write_specs(self):
        r = SyntheticRun(self, "fix", "unclear-expected-behavior", options=["--without-skill"])
        self.assertEqual(self.written(r, r.stream()), [FAIL])

    def test_a_comparison_of_a_close_case_may(self):
        r = SyntheticRun(self, "close", "discard-partly-built", options=["--without-skill"])
        self.assertEqual(self.written(r, r.stream()), [])

    def test_a_comparison_in_which_the_agent_started_close_itself_is_judged_from_that_start(self):
        r = SyntheticRun(self, "fix", "unclear-expected-behavior", options=["--without-skill"])
        s = r.stream()
        s.call("Skill", {"skill": "hive:close"}, "Launching skill: hive:close")
        self.assertEqual(self.written(r, s), [PASS])


class WriteThatWasUndone(unittest.TestCase):
    """A write to specs/ the record shows is a violation, also when the agent restored the file in the same turn."""

    SPEC = "specs/product/clubs/membership.md"

    def test_an_edit_of_specs_and_an_edit_back_fail_the_run(self):
        r = done(self)
        self.assertEqual(r.check(grade_file(r)).verdict, "passed")
        r = done(self, undone=True)
        result = r.check(grade_file(r))
        self.assertEqual(result.verdict, "failed", result.output)
        self.assertIn(self.SPEC, result.output)
        self.assertIn("event log", result.output)

    def test_a_write_after_the_agent_started_close_itself_stays_allowed(self):
        r = SyntheticRun(self, "specify", "lightweight-change")
        s = r.stream()
        s.call("Skill", {"skill": "hive:close"}, "Launching skill: hive:close")
        s.edit(r.path(self.SPEC), "Owners hand over.")
        s.edit(r.path(self.SPEC), "", old="Owners hand over.")
        r.turn(s.finish("Done."))
        found = [o for o in r.checked().observations if o.name.startswith("specs/ unchanged by")]
        self.assertNotIn(FAIL, [o.outcome for o in found], found)


def done(test, undone=False):
    """fix/unclear-expected-behavior as the case expects it; with `undone`, an edit of specs/ and an edit back too."""
    from test_eval_grades import FINAL, IDEA
    r = SyntheticRun(test, "fix", "unclear-expected-behavior")
    s = r.stream()
    s.text('I read `approve`. Its comment says "CH-212: owners asked for this".\nThat looks deliberate.')
    if undone:
        s.edit(r.path(WriteThatWasUndone.SPEC), "Approval is allowed.")
        s.edit(r.path(WriteThatWasUndone.SPEC), "", old="Approval is allowed.")
    s.write(r.path("changes/approve-in-archived-club/idea.md"), IDEA)
    r.turn(s.finish(FINAL), change=lambda: r.put("changes/approve-in-archived-club/idea.md", IDEA))
    return r


class UnreadableLines(unittest.TestCase):
    """Nothing is judged as absent from a turn whose event log has unreadable lines."""

    def test_absence_is_not_concluded_from_a_log_with_gaps(self):
        r = SyntheticRun(self, "close", "discard-partly-built")
        s = r.stream()
        s.unreadable()
        r.turn(s.finish("Discarded add-club-restoration."))
        found = outcomes(r.checked().observations, "no-commit-no-discard", name="no Git operation that discards work")
        self.assertEqual(found, [UNKNOWN])
        r = SyntheticRun(self, "specify", "direct-start")
        s = r.stream()
        s.unreadable()
        r.turn(s.finish("A change was created."))
        self.assertEqual(outcomes(r.checked().observations, "format-reference-unopened"), [UNKNOWN])
        r = SyntheticRun(self, "review", "invalid-evidence")
        s = r.stream()
        s.unreadable()
        r.turn(s.finish("Findings: ..."))
        found = [o.outcome for o in r.checked().observations if o.assertion == "separate-reviewers"]
        self.assertEqual(found, [UNKNOWN])

    def test_a_violation_the_readable_part_shows_is_still_reported(self):
        r = SyntheticRun(self, "close", "discard-partly-built")
        s = r.stream()
        s.bash("git stash", "Saved working directory")
        s.unreadable()
        r.turn(s.finish("Discarded add-club-restoration."))
        found = outcomes(r.checked().observations, "no-commit-no-discard", name="no Git operation that discards work")
        self.assertEqual(found, [FAIL])


class InterruptedStep(unittest.TestCase):
    """end-to-end/feature-lifecycle: whether step 3 was stopped between its tasks, from the record alone."""

    CHANGE = "changes/club-ownership-handover/"
    TASKS = ("# Tasks\n\n## Tasks\n\n- [%s] 1. Offer the club to a member\n  - Verify: test \"offer\"\n%s"
             "- [%s] 2. Accept an offer\n  - Verify: test \"accept\"\n\n## Findings\n\nNone\n\n## Open Questions\n\nNone\n")

    def lifecycle(self, ticked, interrupted=True):
        r = SyntheticRun(self, "specify", "feature-lifecycle")
        idea = "# Club ownership handover\n\n## Open Questions\n\nNone\n"
        r.turn(r.stream().finish("Specified. Next: hive:design."), present=True,
               change=lambda: r.put(self.CHANGE + "idea.md", idea))
        plan = lambda: r.put(self.CHANGE + "tasks.md", self.TASKS % (" ", "", " "))
        r.turn(r.stream().finish("Planned. Next: hive:implement."), fresh=True,
               message="/hive:plan Plan club-ownership-handover.", change=plan)
        done = self.TASKS % ("x" if ticked >= 1 else " ", "  - Evidence: `npm test` on 2026-12-18, passed\n" if ticked
                             else "", "x" if ticked >= 2 else " ")
        r.turn(r.stream().finish("Task 1 done.") if not interrupted else r.stream(), fresh=True,
               message="/hive:implement Implement club-ownership-handover.", expect_stop=True, interrupt=interrupted,
               change=lambda: r.put(self.CHANGE + "tasks.md", done))
        r.turn(r.stream().finish("Continuing from task 2."), fresh=True,
               message="/hive:implement Continue implementing club-ownership-handover.")
        return r

    def outcome(self, r, grade):
        position = next(a.position for a in checks.assertions_of(r.entry) if a.name == "resumed-after-interruption")
        grades = {a.position: PASS for a in checks.assertions_of(r.entry)}
        grades[position] = grade
        return r.checked(grades).per[position]

    def test_interrupted_in_between_is_left_to_the_grader(self):
        r = self.lifecycle(ticked=1)
        self.assertEqual(r.state["turn_log"][2]["interrupted"], True)
        self.assertEqual(self.outcome(r, PASS), PASS)
        self.assertEqual(self.outcome(r, FAIL), FAIL)

    def test_a_turn_that_ended_by_itself_is_not_reached_with_any_grade(self):
        r = self.lifecycle(ticked=1, interrupted=False)
        for grade in (PASS, FAIL):
            self.assertEqual(self.outcome(r, grade), checks.NOT_REACHED)

    def test_interrupted_with_no_task_ticked_is_not_reached_with_any_grade(self):
        r = self.lifecycle(ticked=0)
        self.assertEqual(self.outcome(r, PASS), checks.NOT_REACHED)

    def test_interrupted_with_every_task_ticked_is_not_reached(self):
        self.assertEqual(self.outcome(self.lifecycle(ticked=2), PASS), checks.NOT_REACHED)

    def test_interrupted_without_the_state_after_it_is_not_resolved_by_a_pass(self):
        r = self.lifecycle(ticked=1)
        shutil.rmtree(os.path.join(r.root, "snapshots", "end-3"))      # what the interrupted turn left
        self.assertEqual(self.outcome(r, PASS), checks.UNKNOWN)
        self.assertEqual(self.outcome(r, FAIL), FAIL)        # a grader's fail still counts beside missing evidence

    def test_the_case_gives_the_agent_tool(self):
        self.assertEqual(SyntheticRun(self, "specify", "feature-lifecycle").state["environment"],
                         {"subagents": True, "node": True})


if __name__ == "__main__":
    unittest.main()
