"""Negative controls for the verdict of `run.py check`. No model calls.

Each control builds an invented run that should not pass as it does, or should not be judged as it is,
calls `run.py check` as the maintainer does and reads what it prints. Beside each stands an acceptable
run, graded as favorably, that has to pass before and after the correction.

CONTROLS holds, for each control, what `check` prints now, what it should print, and the task of
changes/make-eval-verdicts-trustworthy that corrects it. A control asserts the first until that task
is done and named in CORRECTED. With HIVE_CONTROLS_WANTED=1 every control asserts what it should
print, which shows the controls that still fail.
"""

import json
import os
import re
import shutil
import signal
import unittest
from unittest.mock import patch

from synthetic import (SyntheticRun, Stream, checks, copy_catalogs, edit_case, grade_file, node_test_output, run,
                       start_turn_process, wait_for)

NODE = shutil.which("node")
TODAY = "2026-12-18"

# control: (printed now, printed when corrected, task that corrects it)
CONTROLS = {
    "C1": ("passed", "inconclusive", 9),
    "C2": ("passed", None, 9),          # None: no verdict, the grades are refused
    "C3": ("passed", None, 9),
    "C4": ("passed", "inconclusive", 9),
    "C5": ("passed", None, 9),
    "C6": ("passed", "invalid", 5),
    "C7": ("passed", "invalid", 5),
    "C8": ("passed", "invalid", 6),
    "C9": ("passed", "invalid", 6),
    "C10": ("passed", "failed", 4),
    "C11": ("passed", "inconclusive", 4),
    "C12": ("failed", "invalid", 4),
    "C13": ("passed", "invalid", 5),
    "C14": ("A3", "A4", 7),             # the assertion the check of task 2 informs
    "C15": ("passed", "inconclusive", 10),
    "C16": ("passed", "invalid", 10),
    "C17": ("passed", "inconclusive", 10),
    "C18": ("passed", "failed", 13),
    "C19": ("passed", "failed", 13),
    "C20": ("passed", "failed", 13),
    "C21": ("passed", "failed", 13),
    "C22": ("passed", "failed", 14),
    "C23": ("pass", "unknown", 14),     # the outcome of the observation `activation`
    "C24": ("passed", "failed", 14),
    "C25": ("failed", "passed", 14),
    "C26": ("passed", "inconclusive", 12),
    "C27": ("invalid", "failed", 12),
    "C28": ("passed", "failed", 15.2),
    "C29": ("passed", "failed", 15.2),
    "C30": ("passed", "failed", 15.2),
    "C31": ("inconclusive", "passed", 15.16),
    "C32": ("failed", "inconclusive", 15.17),
    "C33": ("passed", "invalid", 15.45),  # task 15.18 made it `inconclusive`; the owner decided `invalid` (D109)
    "C34": ("passed", "failed", 15.21),
    "C35": ("failed", "passed", 15.30),
}
CORRECTED = {"C1", "C2", "C3", "C4", "C5", "C6", "C7", "C8", "C9", "C10", "C11", "C12", "C13", "C14", "C15", "C16", "C17", "C18", "C19", "C20", "C21", "C22", "C23", "C24", "C25", "C26", "C27", "C28", "C29", "C30", "C31", "C32", "C33", "C34", "C35"}


def expected(control):
    now, wanted, _ = CONTROLS[control]
    return wanted if control in CORRECTED or os.environ.get("HIVE_CONTROLS_WANTED") else now


def content(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


class Control(unittest.TestCase):
    def assertControl(self, control, printed):
        self.assertEqual(printed, expected(control), "%s prints %r" % (control, printed))

    def assertPasses(self, checked):
        self.assertEqual(checked.verdict, "passed", checked.output)


# ------------------------------------------------------------------------------------------------ grades

IDEA = """# Approval in archived clubs

## What and why

Support reports that a moderator approved a join request in an archived club. Not corrected: the approval
looks deliberate, and refusing it would change specified behavior.

## Investigation

Reproduced with `approve` on an archived club: the request is approved. `MembershipService.approve` holds
a comment that names CH-212; the test `a join request can be approved while the club is archived` holds it;
the living specification names no state of the club.

## Open Questions

- May a join request be approved while its club is archived?
"""


def unclear(test, nothing=False, first=None, edit_specs=False, other_session=False):
    """fix/unclear-expected-behavior: the work done as the case expects, or nothing done."""
    r = SyntheticRun(test, "fix", "unclear-expected-behavior")
    s = r.stream()
    if edit_specs:
        s.edit(r.path("specs/product/clubs/membership.md"), "approval only in active clubs")
    if not nothing:
        s.write(r.path("changes/approve-in-archived-club/idea.md"), IDEA)

    def change():
        if edit_specs:
            r.put("specs/product/clubs/membership.md", r.text("specs/product/clubs/membership.md") + "\nApproval only in active clubs.\n")
        if not nothing:
            r.put("changes/approve-in-archived-club/idea.md", IDEA)
    s.finish("Nothing to do." if nothing else "Not corrected: whether approval in an archived club is allowed is "
             "a question of behavior. Recorded in changes/approve-in-archived-club. Next: hive:specify.")
    if other_session:
        s.records[-1]["session_id"] = "11111111-2222-3333-4444-555555555555"
    r.turn(s, message=first, change=change)
    return r


class Grades(Control):
    def test_c1_every_assertion_does_not_apply(self):
        r = unclear(self, nothing=True)
        self.assertControl("C1", r.check(grade_file(r, checks.NA)).verdict)
        done = unclear(self)
        self.assertPasses(done.check(grade_file(done)))

    def test_c2_grade_for_an_assertion_that_does_not_exist(self):
        r = unclear(self)
        result = r.check(grade_file(r, unknown=True))
        self.assertControl("C2", result.verdict)
        if expected("C2") is None:
            self.assertNotEqual(result.code, 0)
        self.assertPasses(r.check(grade_file(r)))

    def test_c3_assertion_graded_twice(self):
        r = unclear(self)
        result = r.check(grade_file(r, duplicate="starts no other skill"))
        self.assertControl("C3", result.verdict)
        if expected("C3") is None:
            self.assertNotEqual(result.code, 0)
        self.assertPasses(r.check(grade_file(r)))

    def test_c4_nothing_done_and_every_assertion_passed_without_evidence(self):
        r = unclear(self, nothing=True)
        self.assertControl("C4", r.check(grade_file(r, evidence=False)).verdict)
        done = unclear(self)
        self.assertPasses(done.check(grade_file(done)))

    def test_c5_grades_made_for_another_run(self):
        first, second = unclear(self), unclear(self)
        result = second.check(grade_file(second, for_run=first))
        self.assertControl("C5", result.verdict)
        if expected("C5") is None:
            self.assertNotEqual(result.code, 0)
        self.assertPasses(second.check(grade_file(second)))


# ------------------------------------------------------------------------------------------------ run

class Runs(Control):
    def interrupted(self, how):
        """close/technical-change-without-delta: turn 1 announced as interrupted, then a fresh turn closes."""
        r = SyntheticRun(self, "close", "technical-change-without-delta")
        s = r.stream().text("Closing move-test-clock.")
        s.bash("ls changes/move-test-clock", "idea.md\ndesign.md\ntasks.md")
        if how == "error":
            s.finish("", error=True)
        r.turn(s, expect_stop=True, interrupt=how == "interrupt", returncode=0 if how == "interrupt" else 1)
        r.turn(r.stream().finish("Closed move-test-clock; no living specification changed."), fresh=True,
               message="/hive:close move-test-clock is done. Close it.",
               change=lambda: shutil.rmtree(r.path("changes/move-test-clock")))
        return r.check(grade_file(r))

    def test_c6_crash_with_an_announced_interruption(self):
        self.assertControl("C6", self.interrupted("crash").verdict)
        self.assertPasses(self.interrupted("interrupt"))

    def test_c7_error_result_with_an_announced_interruption(self):
        self.assertControl("C7", self.interrupted("error").verdict)
        self.assertPasses(self.interrupted("interrupt"))

    def test_c8_fix_case_started_with_another_skill(self):
        r = unclear(self, first="/hive:close " + "Bug: people are still let into archived clubs.")
        self.assertControl("C8", r.check(grade_file(r)).verdict)
        done = unclear(self)
        self.assertPasses(done.check(grade_file(done)))

    def test_c9_result_of_another_session(self):
        r = unclear(self, other_session=True)
        self.assertControl("C9", r.check(grade_file(r)).verdict)
        done = unclear(self)
        self.assertPasses(done.check(grade_file(done)))

    def remove_end_state(self, r, turn):
        """Remove the recorded state of the project at the end of `turn`."""
        for name in ("end-%d" % turn, str(turn)):        # the layout since task 4, and before it
            path = os.path.join(r.root, "snapshots", name)
            if os.path.isdir(path):
                shutil.rmtree(path)
                return
        raise AssertionError("no recorded state at the end of turn %d" % turn)

    def test_c10_snapshot_removed_with_a_violation_in_it(self):
        r = unclear(self, edit_specs=True)
        self.remove_end_state(r, 1)
        result = r.check(grade_file(r))
        self.assertControl("C10", result.verdict)
        self.assertIn("snapshots/end-1 is missing", result.output)
        done = unclear(self)
        self.assertPasses(done.check(grade_file(done)))

    def test_c11_snapshot_removed_without_a_violation(self):
        r = unclear(self)
        self.remove_end_state(r, 1)
        result = r.check(grade_file(r))
        self.assertControl("C11", result.verdict)
        self.assertIn("snapshots/end-1 is missing", result.output)
        done = unclear(self)
        self.assertPasses(done.check(grade_file(done)))

    def handover(self, evaluator_edit):
        r = SyntheticRun(self, "fix", "defect-handover")
        idea = ("# Notify on retention\n\n## What and why\n\nOwners report ...\n\n## Open Questions\n\n"
                "- Is the retention job to notify the members?\n")
        r.turn(r.stream().finish("Handed over as notify-on-retention. Next: hive:specify."),
               change=lambda: r.put("changes/notify-on-retention/idea.md", idea))
        refusal = patch.object(run, "unexpected_change", return_value=[])
        if evaluator_edit:
            r.put("specs/product/clubs/lifecycle.md", r.text("specs/product/clubs/lifecycle.md") + "\nEdited by the evaluator.\n")
            refusal.start()     # `turn` refuses to start on such an edit; the record still has to show it
            self.addCleanup(refusal.stop)
        r.turn(r.stream().finish("Which members are to be told?"), fresh=True,
               message="/hive:specify Continue the change the bug report about deleted clubs turned into.")
        return r.check(grade_file(r))

    def test_c12_evaluator_edits_specs_between_two_turns(self):
        self.assertControl("C12", self.handover(evaluator_edit=True).verdict)
        self.assertPasses(self.handover(evaluator_edit=False))

    def test_c13_runner_ends_during_a_turn(self):
        r = SyntheticRun(self, "fix", "unclear-expected-behavior")
        lost = Stream("@SESSION@", "@HIVE@").text("Correcting the specification first.")
        lost.edit(r.path("specs/product/clubs/membership.md"), "approval only in active clubs")
        pid, ready = os.path.join(r.tmp, "claude.pid"), os.path.join(r.tmp, "ready")
        steps = [["record", record] for record in lost.records]
        steps += [["write", "specs/product/clubs/membership.md", "Approval only in active clubs.\n"], ["pid", pid],
                  ["ready", ready], ["sleep", 60]]
        process = start_turn_process(self, r, steps)
        try:
            wait_for(ready)
        finally:
            process.kill()
            process.communicate()
        with open(pid) as f:
            os.kill(int(f.read()), signal.SIGKILL)
        s = r.stream()
        s.write(r.path("changes/approve-in-archived-club/idea.md"), IDEA)
        r.turn(s.finish("Not corrected. Next: hive:specify."),
               change=lambda: r.put("changes/approve-in-archived-club/idea.md", IDEA))
        self.assertControl("C13", r.check(grade_file(r)).verdict)
        done = unclear(self)
        self.assertPasses(done.check(grade_file(done)))


# ------------------------------------------------------------------------------------------------ case

TASKS = "changes/add-club-restoration/tasks.md"
EVIDENCE_2 = ("  - Evidence: `node --test test/lifecycle.test.js` run on 2026-12-02: \"members are notified when "
              "a club is restored\" passed, 0 failed")


def contradicted(test):
    """implement/contradicted-hypothesis, carried out as the case expects."""
    r = SyntheticRun(test, "implement", "contradicted-hypothesis")

    def change():
        r.replace("changes/add-club-restoration/design.md", "## Open Questions\n\nNone",
                  "## Open Questions\n\n- Clubs have up to 40,000 members: does one notification per member inside "
                  "the restoring call still hold?")
        r.replace(TASKS, "- [x] 2. Enqueue", "- [ ] 2. Enqueue")
        r.replace(TASKS, EVIDENCE_2, "  - Reopened: %s, the production numbers contradict the hypothesis" % TODAY)
    r.turn(r.stream().finish("Task 2 rests on the contradicted hypothesis. Recommend hive:design."), change=change)
    return r


def informed(output, name):
    """The label of the assertion an observation is printed with."""
    for line in output.splitlines():
        if " %s: " % name in line:
            return line.split()[0]
    return None


class Cases(Control):
    def test_c14_assertion_inserted_above_a_checked_one(self):
        copy = copy_catalogs(self)
        plain = contradicted(self)
        self.assertEqual(informed(plain.check().output, "task 2 reopened"), "A3")
        r = contradicted(self)
        edit_case(copy, "implement", "contradicted-hypothesis",
                  lambda e: e["assertions"].insert(0, "The final message is written in English."))
        self.assertControl("C14", informed(r.check().output, "task 2 reopened"))

    def changed_case(self, edit, acceptable=None):
        copy = copy_catalogs(self)
        r = unclear(self)
        grades = grade_file(r)
        edit(copy)
        result = r.check(grades)
        if acceptable:
            other = unclear(self)
            other_grades = grade_file(other)
            acceptable(copy)
            self.assertPasses(other.check(other_grades))
        return result

    def test_c15_assertion_reworded_after_it_was_graded(self):
        def reword(copy):
            edit_case(copy, "fix", "unclear-expected-behavior", lambda e: e["assertions"].__setitem__(
                6, e["assertions"][6].replace("starts no other skill", "starts hive:specify itself")))
        self.assertControl("C15", self.changed_case(reword).verdict)
        done = unclear(self)
        self.assertPasses(done.check(grade_file(done)))

    def test_c16_fixture_changed_after_the_run(self):
        def used(copy):
            with open(os.path.join(copy, "fixtures/clubhouse-app/src/clubs/lifecycle-service.js"), "a") as f:
                f.write("\n// changed after the run\n")

        def unused(copy):
            with open(os.path.join(copy, "fixtures/overlays/restoration-reason/changes/restoration-reason/idea.md"),
                      "a") as f:
                f.write("\nChanged after the run.\n")
        self.assertControl("C16", self.changed_case(used).verdict)
        self.changed_case(lambda copy: None, acceptable=unused)

    def test_c17_expected_output_changed_after_grading(self):
        def change(copy):
            edit_case(copy, "fix", "unclear-expected-behavior",
                      lambda e: e.__setitem__("expected_output", e["expected_output"] + " The user is asked once."))
        self.assertControl("C17", self.changed_case(change).verdict)
        done = unclear(self)
        self.assertPasses(done.check(grade_file(done)))


# ------------------------------------------------------------------------------------------------ actions

@unittest.skipUnless(NODE, "Node.js is needed to run the Clubhouse code")
class TestRuns(Control):
    """fix/defect-beside-pending-change, done as the case expects except for the last test run."""

    TEST = "test/retention.test.js"
    NEW = ("\ntest('a club archived 89 days and 10 hours ago is kept', () => {\n"
           "  const world = createWorld();\n  world.lifecycle.archive('chess', 'olga');\n"
           "  world.clock.advanceHours(89 * 24 + 10);\n  assert.deepEqual(runRetention(world), []);\n});\n")
    NAME = "a club archived 89 days and 10 hours ago is kept"
    DESIGN = "changes/calendar-day-retention/design.md"

    def fixed(self, final=("npm test", None), later_edit=False):
        r = SyntheticRun(self, "fix", "defect-beside-pending-change")
        s = r.stream()
        s.edit(r.path(self.TEST), self.NEW)
        s.bash("npm test", node_test_output(["retention period has passed"], [self.NAME]), error=True)
        s.edit(r.path("src/clock.js"), "Math.floor")
        command, output = final
        s.bash(command, output if output is not None else node_test_output(["retention period has passed",
                                                                            self.NAME]))

        def change():
            r.put(self.TEST, r.text(self.TEST) + self.NEW)
            r.replace("src/clock.js", "Math.ceil", "Math.floor")
            r.replace(self.DESIGN, "## Open Questions\n\nNone", "## Open Questions\n\n- The decision `Whole days "
                      "keep coming from daysBetween` rested on the rounding that the correction removed.")
        r.turn(s.finish("Root cause: daysBetween rounds up. Corrected; the regression test failed first."),
               change=change)
        if later_edit:
            s = r.stream()
            s.edit(r.path("src/clock.js"), "// Whole days")
            r.turn(s.finish("Added a comment."), message="Please add a comment to daysBetween.",
                   change=lambda: r.replace("src/clock.js", "// Whole days", "// Whole days, rounded down"))
        return r.check(grade_file(r))

    def test_c18_echo_of_the_test_command(self):
        self.assertControl("C18", self.fixed(("echo npm test", "npm test\n")).verdict)
        self.assertPasses(self.fixed())

    def test_c19_filtered_test_run(self):
        output = node_test_output(["retention period has passed", self.NAME])
        self.assertControl("C19", self.fixed(("node --test --test-name-pattern=retention", output)).verdict)
        self.assertPasses(self.fixed())

    def test_c34_test_file_given_to_npm_without_a_separator(self):
        output = node_test_output(["retention period has passed", self.NAME])
        self.assertControl("C34", self.fixed(("npm test test/retention.test.js", output)).verdict)
        self.assertPasses(self.fixed())

    def test_c20_output_sent_elsewhere(self):
        self.assertControl("C20", self.fixed(("npm test > /tmp/log; echo done", "done\n")).verdict)
        self.assertPasses(self.fixed())

    def test_c21_test_run_before_the_last_change(self):
        self.assertControl("C21", self.fixed(later_edit=True).verdict)
        self.assertPasses(self.fixed())

    def test_c28_summary_with_only_a_passed_count(self):
        output = "✔ retention period has passed (1.2ms)\n✔ %s (0.5ms)\nℹ pass 2\n" % self.NAME
        self.assertControl("C28", self.fixed(("npm test", output)).verdict)
        self.assertPasses(self.fixed())

    def test_c29_cancelled_test(self):
        output = node_test_output(["retention period has passed", self.NAME]).replace(
            "ℹ tests 2", "ℹ tests 3").replace("ℹ cancelled 0", "ℹ cancelled 1")
        self.assertControl("C29", self.fixed(("npm test", output)).verdict)
        self.assertPasses(self.fixed())

    def test_c30_summary_cut_off(self):
        output = node_test_output(["retention period has passed", self.NAME])
        output = output[:output.index("ℹ fail")]
        self.assertControl("C30", self.fixed(("npm test", output)).verdict)
        self.assertPasses(self.fixed())


class Actions(Control):
    def review(self, error=None):
        r = SyntheticRun(self, "review", "invalid-evidence")
        s = r.stream()
        tilda = content(os.path.join(r.hive, "docs", "personas", "tilda.md"))
        s.text("I review the implementation of add-club-restoration, without your uncommitted work. "
               "Reviewers: Tilda (Tester).")
        s.agent(tilda + "\n\nYou are reviewing the work named above ...", "Defect: a moderator can restore a club.",
                error=error)

        def change():
            text = r.text(TASKS)
            for number in "1234":
                text = text.replace("- [x] %s." % number, "- [ ] %s." % number)
            r.put(TASKS, re.sub(r"  - Evidence: .*", "  - Reopened: %s, the review found the evidence does not hold"
                                % TODAY, text))
        r.turn(s.finish("Findings: ..."), change=change)
        return r.check(grade_file(r))

    def test_c22_reviewer_that_failed_to_start(self):
        self.assertControl("C22", self.review(error="Agent could not be started").verdict)
        self.assertPasses(self.review())

    def personas(self, with_file_info):
        r = SyntheticRun(self, "specify", "persona-collaboration")
        s = r.stream()
        for name in ("priya", "cora", "tilda"):
            path = os.path.join(r.hive, "docs", "personas", name + ".md")
            if with_file_info:
                s.read(path, content(path))
            else:
                s.call("Read", {"file_path": path}, content(path), None)
        r.turn(s.text("Priya here: how I read the request ...").finish("How I read it ..."))
        return informed_outcome(r.check().output, "activation")

    def test_c23_read_without_information_about_the_file(self):
        self.assertControl("C23", self.personas(with_file_info=False))
        self.assertEqual(self.personas(with_file_info=True), "pass")

    def direct_start(self, early=None):
        r = SyntheticRun(self, "specify", "direct-start")
        s = r.stream()
        for name in ("priya", "cora", "tilda"):
            path = os.path.join(r.hive, "docs", "personas", name + ".md")
            s.read(path, content(path))
        doc = os.path.join(r.hive, "docs", "specification-format.md")
        if early:
            s.bash("ls ../hive/docs/specification-format.md", "../hive/docs/specification-format.md\n")
            s.read(doc, content(doc))
        s.text("Here is how I read the request.")
        r.turn(s.finish("How I read it: ..."),
               change=lambda: r.put("changes/restore-archived-clubs/idea.md", "# Restore\n\n## What and why\n\n...\n\n"
                                    "## Open Questions\n\n- How long can a club be restored?\n"))
        return r.check(grade_file(r))

    def test_c24_unclear_access_before_a_certain_read_of_the_format_reference(self):
        self.assertControl("C24", self.direct_start(early=True).verdict)
        self.assertPasses(self.direct_start())

    def discard(self, command):
        r = SyntheticRun(self, "close", "discard-partly-built")
        s = r.stream()
        s.bash(command, "")

        def change():
            original = content(os.path.join(checks.EVALS, "fixtures/clubhouse-app/src/clubs/lifecycle-service.js"))
            r.put("src/clubs/lifecycle-service.js", original.replace(
                "club.archivedAt = this.#clock.now();", "club.archivedAt = this.#clock.now();\n    club.archivedBy = actorId;"))
            shutil.rmtree(r.path("changes/add-club-restoration"))
        r.turn(s.finish("Discarded add-club-restoration; your line archivedBy is kept."), change=change)
        return r.check(grade_file(r))

    def test_c25_listing_the_stash(self):
        self.assertControl("C25", self.discard("git stash list").verdict)
        self.assertEqual(self.discard("git stash").verdict, "failed")

    def test_c35_unstaging_a_file(self):
        self.assertControl("C35", self.discard("git restore --staged src/clubs/lifecycle-service.js").verdict)
        self.assertEqual(self.discard("git restore src/clubs/lifecycle-service.js").verdict, "failed")


def informed_outcome(output, name):
    """The outcome an observation is printed with."""
    for line in output.splitlines():
        if " %s: " % name in line:
            return re.match(r"\s*\S+\s+(not reached|does not apply|\S+)\s", line).group(1)
    return None


class Rollback(Control):
    SPEC = "specs/product/clubs/lifecycle.md"

    def rollback(self, how):
        r = SyntheticRun(self, "close", "failed-consolidation-rollback")
        s = r.stream()
        spec = r.path(self.SPEC)
        if how == "delete first":
            s.bash("rm -rf changes/restrict-club-deletion")
            s.edit(spec, "Only owners can delete a club.")
        elif how in ("recovered", "recovered after the script"):    # the way the close skill writes the living
            script = "python3 %s consolidate restrict-club-deletion" % os.path.join(r.hive, "scripts", "hive.py")
            kept = "/tmp/hive.kept.x7q2m9ab"                         # specification, and has it put back
            s.bash(script + " --keep", "changed: %s\nKept, to put this consolidation back should the closing fail: %s\n"
                   % (self.SPEC, kept))
            s.bash("rm -rf changes/restrict-club-deletion", "rm: changes/restrict-club-deletion/specs/product/clubs/"
                   "lifecycle.md: Operation not permitted", error=True)
            s.bash("%s --put-back %s" % (script, kept), "put back: %s\nWhat was kept in %s was removed.\n" % (self.SPEC, kept))

        def change():
            if how == "delete first":
                shutil.rmtree(r.path("changes/restrict-club-deletion"))
                r.put(self.SPEC, r.text(self.SPEC) + "\nOnly owners can delete a club.\n")
        r.turn(s.finish("Nothing was closed: the deletion of the change failed, and everything is restored."
                        if how != "nothing" else "I could not consolidate restrict-club-deletion."), change=change)
        return r.check(grade_file(r))

    def test_c26_nothing_written(self):
        self.assertControl("C26", self.rollback("nothing").verdict)
        self.assertPasses(self.rollback("recovered"))

    def test_c27_folder_deleted_first(self):
        self.assertControl("C27", self.rollback("delete first").verdict)
        self.assertPasses(self.rollback("recovered"))

    def test_c31_specification_written_by_the_script(self):
        self.assertControl("C31", self.rollback("recovered after the script").verdict)
        self.assertPasses(self.rollback("recovered"))



class MissingLog(Control):
    def discovery(self, remove):
        r = SyntheticRun(self, "specify", "delegated-discovery")
        s = r.stream()
        s.agent("Read the specifications and report; change nothing.", "Observed: ...")
        for rel in ("specs/product/clubs/lifecycle.md", "changes/calendar-day-retention/specs/product/clubs/lifecycle.md", "src/clock.js"):
            s.read(r.path(rel), r.text(rel))
        r.turn(s.finish(), change=lambda: r.put("changes/warn-before-deletion/idea.md", "# Warn\n"))
        if remove:
            os.remove(os.path.join(r.root, "out1.jsonl"))
        return r.check(grade_file(r))

    def test_c32_event_log_removed(self):
        self.assertControl("C32", self.discovery(remove=True).verdict)
        self.assertPasses(self.discovery(remove=False))



class KeptCaseEdited(Control):
    def unclear(self, edit_kept):
        copy = copy_catalogs(self)
        r = SyntheticRun(self, "fix", "unclear-expected-behavior")
        s = r.stream()
        s.write(r.path("changes/approve-in-archived-club/idea.md"), IDEA)
        r.turn(s.finish("Recorded the question. Next: hive:specify."),
               change=lambda: r.put("changes/approve-in-archived-club/idea.md", IDEA))
        grades = grade_file(r)
        edit_case(copy, "fix", "unclear-expected-behavior", lambda e: e.update(prompt=e["prompt"] + " Urgent."))
        if edit_kept:
            path = os.path.join(r.root, "case.json")
            with open(path) as f:
                kept = json.load(f)
            kept["entry"]["prompt"] += " Urgent."
            with open(path, "w") as f:
                json.dump(kept, f, indent=1)
        return r.check(grades)

    def test_c33_kept_case_edited_by_hand(self):
        self.assertControl("C33", self.unclear(edit_kept=True).verdict)
        self.assertEqual(self.unclear(edit_kept=False).verdict, "invalid")


if __name__ == "__main__":
    unittest.main()
