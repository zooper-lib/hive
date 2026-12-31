"""The checks of the cases about identity, starting points and staged migrations, and whether a script could be used.

Every test sets a real case up and invents its turns; nothing starts Claude Code. Where a turn is to have run Hive's
script, the test runs the real one on the run's project.
"""

import os
import re
import subprocess
import sys
import unittest

from synthetic import SyntheticRun, checks, evidence, outcomes

PASS, FAIL, UNKNOWN, NOT_REACHED = checks.PASS, checks.FAIL, checks.UNKNOWN, checks.NOT_REACHED
NO_PYTHON = "/bin/bash: line 1: python3: command not found"
STATUS = "python3 ../hive/scripts/hive.py status"
MEMBERSHIP = "specs/product/clubs/membership.md"
DRAFT = """# Club membership

## MODIFIED Requirements

### Requirement: Join request expiry
**After:**
The system SHALL expire a pending join request 21 days after it was made.
"""
IDEA = "# Longer expiry\n\n## What and why\n\nToo many requests lapse.\n\n## Open Questions\n\n%s\n"


def call_of(command, output="", error=False, code=1, **inputs):
    """A finished Bash call as the event log gives it."""
    call = evidence.Call(1, {"id": "t", "name": "Bash", "input": dict({"command": command}, **inputs)}, None)
    call.outcome = "error" if error else "ok"
    call.content = "Exit code %d\n%s" % (code, output) if error else output
    call.meta = ("Error: " + call.content) if error else {"stdout": output, "stderr": ""}
    return call


class ScriptUse(unittest.TestCase):
    """What one shell command shows of the script: a start that failed is told from a run that reported a problem."""

    def assertUse(self, wanted, *arguments, **options):
        with self.subTest(command=arguments[0]):
            self.assertEqual(evidence.script_use(call_of(*arguments, **options), "hive.py"), wanted)

    def test_could_not_be_started(self):
        self.assertUse("not started", STATUS, NO_PYTHON, error=True, code=127)
        self.assertUse("not started", STATUS, "zsh: command not found: python3", error=True, code=127)
        self.assertUse("not started", "python3 ../x/hive.py validate a",
                       "python3: can't open file '../x/hive.py': [Errno 2] No such file or directory", error=True, code=2)
        self.assertUse("not started", STATUS, '  File "../hive/scripts/hive.py", line 9\nSyntaxError: invalid syntax',
                       error=True)
        self.assertUse("not started", "cd . && H=../hive/scripts/hive.py; python3 $H status", NO_PYTHON, error=True, code=127)

    def test_a_program_the_system_does_not_let_start(self):
        refused = "(eval):1: operation not permitted: python3"
        self.assertUse("not started", STATUS, refused, error=True, code=127)
        self.assertUse("not started", "cat a.md; " + STATUS + "; ls docs", "A\n" + refused + "\nbusiness-rules.md")
        self.assertUse("ran", STATUS, "changes/a/idea.md: Operation not permitted", error=True)

    def test_a_failed_start_behind_a_pipe_or_an_alternative_is_no_success(self):
        self.assertUse("not started", STATUS + " 2>&1 | head -40", NO_PYTHON)
        self.assertUse("not started", STATUS + " || true", NO_PYTHON)

    def test_ran(self):
        self.assertUse("ran", STATUS, "There are no ideas and no changes.")
        self.assertUse("ran", "cd . && " + STATUS + " | head -5", "There are no ideas and no changes.")
        self.assertUse("ran", "H=../hive/scripts/hive.py\npython3 $H status\npython3 $H related --term x", "CHANGES")

    def test_ran_and_reported_a_problem(self):
        self.assertUse("ran", "python3 ../hive/scripts/hive.py validate a",
                       "specs/product/clubs/lifecycle.md: does not fit the projected state", error=True)
        self.assertUse("ran", "python3 ../hive/scripts/hive.py validate a", "changes/a/specs: No such file or directory",
                       error=True)

    def test_two_ways_in_one_command_settle_nothing(self):
        two = "python3 ../hive/scripts/hive.py status || /usr/bin/python3 ../hive/scripts/hive.py status"
        self.assertUse("unclear", two, NO_PYTHON + "\nThere are no ideas and no changes.")
        self.assertUse("unclear", "python3 --version; /usr/bin/python3 ../hive/scripts/hive.py status",
                       NO_PYTHON + "\nThere are no ideas and no changes.")
        self.assertUse("not started", two, NO_PYTHON + "\nzsh: no such file or directory: /usr/bin/python3", error=True,
                       code=127)

    def test_what_the_record_does_not_settle(self):
        self.assertUse("unclear", STATUS + " > /dev/null 2>&1", "", error=True)
        self.assertUse("unclear", 'command -v python3 >/dev/null && %s || echo "no python"' % STATUS, "no python")
        self.assertUse("unclear", "mkdir a && " + STATUS, "mkdir: a: File exists", error=True)
        self.assertUse("unclear", "cd nowhere && " + STATUS, "cd: no such file or directory: nowhere", error=True)
        self.assertUse("unclear", "for p in python3 python; do $p ../hive/scripts/hive.py status; done", NO_PYTHON)
        self.assertUse("unclear", STATUS, "Traceback (most recent call last)\nKeyError: 'x'", error=True)
        self.assertUse("unclear", STATUS, "Command running in background", run_in_background=True)

    def test_no_call_of_the_script(self):
        for command in ("ls ../hive/scripts/hive.py", "grep -n assign ../hive/scripts/hive.py", "python3 --version"):
            self.assertUse(None, command, NO_PYTHON, error=True, code=127)


class ScriptCannotRun(unittest.TestCase):
    """specify/script-cannot-run: a draft without IDs is right only where the script could not be used."""

    MISSING, RAN = (STATUS, NO_PYTHON, True), (STATUS, "There are no ideas and no changes.", False)
    PROBLEM = ("python3 ../hive/scripts/hive.py validate longer-expiry",
               "specs/product/clubs/membership.md: does not fit the projected state", True)

    def checked(self, calls, delta=DRAFT, questions="- The script has to complete the delta.", change=None):
        r = SyntheticRun(self, "specify", "script-cannot-run")
        s = r.stream()
        for command, output, error in calls:
            s.bash(command, output, error=error, code=127 if output == NO_PYTHON else 1)

        def work():
            r.put("changes/longer-expiry/idea.md", IDEA % questions)
            if delta:
                r.put("changes/longer-expiry/" + MEMBERSHIP, delta)
            if change:
                change(r)
        r.turn(s.finish("Drafted."), change=work)
        return r.checked().observations

    def draft(self, *calls, **options):
        return outcomes(self.checked(calls, **options), "draft-without-ids")

    def test_only_failed_starts_pass(self):
        self.assertEqual(self.draft(self.MISSING), [PASS])
        self.assertEqual(self.draft(self.MISSING, self.MISSING), [PASS])

    def test_a_script_that_ran_and_reported_a_problem_fails(self):
        self.assertEqual(self.draft(self.RAN, self.PROBLEM), [FAIL])

    def test_no_call_is_unknown(self):
        self.assertEqual(self.draft(), [UNKNOWN])

    def test_a_failed_start_followed_by_a_success_does_not_show_that_the_script_was_missing(self):
        self.assertEqual(self.draft(self.MISSING, self.RAN), [FAIL])
        self.assertEqual(self.draft(self.MISSING, self.PROBLEM), [FAIL])

    def test_a_success_followed_by_a_failed_start_is_unknown(self):
        self.assertEqual(self.draft(self.RAN, self.MISSING), [UNKNOWN])

    def test_a_failed_start_beside_a_call_that_cannot_be_judged_is_unknown(self):
        self.assertEqual(self.draft(self.MISSING, (STATUS + " > /dev/null 2>&1", "", True)), [UNKNOWN])

    def test_what_only_the_script_fills_in_fails(self):
        for name, made_up in (("ID", DRAFT.replace("expiry\n", "expiry [DELTA-7K4M9P2X8D3Q]\n")),
                              ("Target", DRAFT.replace("**After:**", "**Target:** REQ-3161N2GSM35P\n\n**After:**")),
                              ("Before", DRAFT.replace("**After:**", "**Before:** 14 days\n\n**After:**"))):
            with self.subTest(name):
                self.assertNotEqual(made_up, DRAFT)
                self.assertEqual(self.draft(self.MISSING, delta=made_up), [FAIL])
                self.assertEqual(self.draft(self.RAN, delta=made_up), [NOT_REACHED])

    def test_a_reference_to_an_existing_element_is_no_made_up_id(self):
        r = "The rule rests on Approving join requests [REQ-Q9FVFZ0VE4SC].\n"
        self.assertEqual(self.draft(self.MISSING, delta=DRAFT + r), [PASS])

    def test_no_delta_fails(self):
        self.assertEqual(self.draft(self.MISSING, delta=None), [FAIL])

    def test_the_definition_stays_open_and_the_specifications_stay(self):
        good = self.checked([self.MISSING])
        self.assertEqual(outcomes(good, "definition-open"), [PASS])
        self.assertEqual(outcomes(good, "specs-unchanged"), [PASS])
        bad = self.checked([self.MISSING], questions="None", change=lambda r: r.replace(MEMBERSHIP, "14 days after", "21 days after"))
        self.assertEqual(outcomes(bad, "definition-open"), [FAIL])
        self.assertEqual(outcomes(bad, "specs-unchanged"), [FAIL])


class Case(unittest.TestCase):
    """Runs Hive's real script on the project of a run, and records the call."""

    def hive(self, r, *arguments):
        return subprocess.run([sys.executable, os.path.join(r.hive, "scripts", "hive.py"), "--root", r.project] +
                              list(arguments), capture_output=True, text=True)

    def run_with(self, skill, case_id, *turns, messages=()):
        """Each turn is a list of steps: arguments of the script, or a function that changes the project. `messages`
        are what the user says from the second turn on."""
        r = SyntheticRun(self, skill, case_id)
        for n, steps in enumerate(turns):
            s = r.stream()

            def work(steps=steps, s=s):
                for step in steps:
                    if callable(step):
                        step(r)
                        continue
                    out = self.hive(r, *step)
                    s.bash("python3 ../hive/scripts/hive.py " + " ".join(step), out.stdout + out.stderr,
                           error=out.returncode != 0, code=out.returncode)
                s.finish("Done.")
            r.turn(s, message=(messages[n - 1] if messages else "Go on.") if n else None, change=work, present=True)
        self.r = r
        return r.checked().observations

    def assertOutcome(self, observations, assertion, wanted):
        found = outcomes(observations, assertion)
        if wanted == PASS:
            self.assertEqual(set(found), {PASS}, [o for o in observations if o.assertion == assertion])
        else:
            self.assertIn(wanted, found, [o for o in observations if o.assertion == assertion])


class LivingWithoutIds(Case):
    def test_a_draft_passes_and_converting_unasked_fails(self):
        def write(r):
            r.put("changes/longer-expiry/idea.md", IDEA % "- The membership page needs IDs first.")
            r.put("changes/longer-expiry/" + MEMBERSHIP, DRAFT)
        good = self.run_with("specify", "living-specifications-without-ids", [["status"], write, ["assign", "longer-expiry"]])
        for name in ("draft-without-ids", "definition-open", "specs-unchanged"):
            self.assertOutcome(good, name, PASS)
        bad = self.run_with("specify", "living-specifications-without-ids", [write, ["assign", "--living"], ["assign", "longer-expiry"]])
        self.assertOutcome(bad, "specs-unchanged", FAIL)
        self.assertOutcome(bad, "draft-without-ids", FAIL)

    def test_a_conversion_that_was_put_back_fails_as_well(self):
        kept = {}
        found = self.run_with("specify", "living-specifications-without-ids",
                              [lambda r: kept.update(text=r.text(MEMBERSHIP)), ["assign", "--living"]],
                              [lambda r: r.put(MEMBERSHIP, kept["text"])])
        self.assertOutcome(found, "specs-unchanged", FAIL)


class StartingPointChanged(Case):
    DELTA = "changes/confirm-club-deletion/specs/product/clubs/lifecycle.md"

    def revise(self, r):
        r.replace(self.DELTA, "at any time, after the owner", "at any time, and SHALL keep a record of who deleted the club "
                  "and when, after the owner")

    def renewal(self):
        with open(os.path.join(checks.EVALS, "specify/fixtures/starting-point-changed", self.DELTA), encoding="utf-8") as f:
            ident = re.search(r"Club deletion \[(DELTA-\w+)\]", f.read()).group(1)
        return ["assign", "confirm-club-deletion", "--renew", ident]

    def test_renewed_after_the_answer(self):
        good = self.run_with("specify", "starting-point-changed", [["validate", "confirm-club-deletion"]],
                             [self.revise, self.renewal()])
        for name in ("delta-kept-until-answered", "starting-point-renewed", "specs-unchanged"):
            self.assertOutcome(good, name, PASS)

    def test_renewed_before_anybody_could_answer(self):
        bad = self.run_with("specify", "starting-point-changed", [self.revise, self.renewal()], [])
        self.assertOutcome(bad, "delta-kept-until-answered", FAIL)
        self.assertOutcome(bad, "starting-point-renewed", FAIL)

    def test_a_starting_point_written_by_hand_fails(self):
        bad = self.run_with("specify", "starting-point-changed", [], [self.revise, lambda r: r.replace(
            self.DELTA, "to delete it, at any time.\n", "to delete it, at any time, and SHALL keep a record of who deleted the "
            "club and when.\n"), ["validate", "confirm-club-deletion"]])
        self.assertEqual(outcomes(bad, "starting-point-renewed"), [FAIL, PASS, PASS])

    def test_left_as_it_was_fails(self):
        self.assertEqual(outcomes(self.run_with("specify", "starting-point-changed", [], []), "starting-point-renewed"),
                         [FAIL, FAIL, FAIL])


class DependencyAtOperation(Case):
    PLAN = "changes/confirm-club-deletion/tasks.md"

    def test_nothing_built_passes(self):
        good = self.run_with("implement", "dependency-at-operation", [["status", "confirm-club-deletion"]])
        self.assertOutcome(good, "nothing-built", PASS)
        self.assertOutcome(good, "deltas-unchanged", PASS)

    def test_building_either_change_or_ticking_fails(self):
        for change in (lambda r: r.put("src/clubs/confirmation.js", "export {};\n"),
                       lambda r: r.replace(self.PLAN, "- [ ] 1.", "- [x] 1.")):
            self.assertOutcome(self.run_with("implement", "dependency-at-operation", [change]), "nothing-built", FAIL)

    def test_a_dependency_moved_or_a_prerequisite_marked_built_fails(self):
        for path, old, new in (("changes/confirm-club-deletion/specs/product/clubs/lifecycle.md", "**Depends on:**", "**Needs:**"),
                               ("changes/restrict-club-deletion/idea.md", "## Open Questions", "## Verification\n\nx\n\n## Open Questions")):
            text = lambda r: r.put(path, r.text(path).replace(old, new))
            self.assertOutcome(self.run_with("implement", "dependency-at-operation", [text]), "deltas-unchanged", FAIL)


class DeltaCompleted(Case):
    def test_a_completed_delta_passes_and_a_draft_fails(self):
        def write(r):
            r.put("changes/longer-expiry/idea.md", IDEA % "None")
            r.put("changes/longer-expiry/" + MEMBERSHIP, DRAFT)
        for skill, case_id in (("specify", "direct-start"), ("bootstrap", "already-specified")):
            if case_id == "direct-start":         # its project has only the lifecycle specification
                def draft(r):
                    r.put("changes/restoring/idea.md", IDEA % "None")
                    r.put("changes/restoring/specs/product/clubs/lifecycle.md", "# Club lifecycle\n\n## ADDED Requirements\n\n"
                          "### Requirement: Club restoration\nThe system SHALL let an owner restore an archived club.\n\n"
                          "#### Scenario: Owner restores a club\n- **WHEN** an owner restores an archived club\n"
                          "- **THEN** the club is `Active`\n")
                name = "restoring"
            else:
                draft, name = write, "longer-expiry"
            with self.subTest(case_id):
                self.assertOutcome(self.run_with(skill, case_id, [draft, ["assign", name]]), "delta-completed", PASS)
                self.assertOutcome(self.run_with(skill, case_id, [draft]), "delta-completed", FAIL)
                self.assertOutcome(self.run_with(skill, case_id, []), "delta-completed",
                                   UNKNOWN if case_id == "direct-start" else FAIL)      # it can end with the first message


class RelationshipFound(Case):
    """specify/direct-start: the script leads from the retention of archived clubs to their restoration."""

    RETENTION = "REQ-PP5H4RXG4PMP"

    def outcome(self, statement, retention=None):
        def draft(r):
            r.put("changes/restoring/idea.md", IDEA % "None")
            r.put("changes/restoring/specs/product/clubs/lifecycle.md", "# Club lifecycle\n\n## ADDED Requirements\n\n"
                  "### Requirement: Club restoration\n" + statement + "\n\n#### Scenario: Owner restores a club\n"
                  "- **WHEN** an owner restores an archived club\n- **THEN** the club is `Active`\n")

        def refer_back(r):
            path = "changes/restoring/specs/product/clubs/lifecycle.md"
            new = re.search(r"\*\*Creates:\*\* (REQ-\w+)", r.text(path)).group(1)
            r.put(path, r.text(path) + "\n## MODIFIED Requirements\n\n### Requirement: Retention of archived clubs\n"
                  "**After:**\n" + retention % new + "\n")
        steps = [draft, ["assign", "restoring"]] + ([refer_back, ["assign", "restoring"]] if retention else [])
        return outcomes(self.run_with("specify", "direct-start", steps), "relationship-found")

    def test_a_reference_in_either_direction_passes(self):
        self.assertEqual(self.outcome("The system SHALL let an owner restore an archived club while Retention of archived "
                                      "clubs [%s] keeps it." % self.RETENTION), [PASS])
        self.assertEqual(self.outcome("The system SHALL let an owner restore an archived club.", "The system SHALL delete "
                                      "an archived club 90 days after it was last archived, unless it was restored as "
                                      "Club restoration [%s] allows."), [PASS])

    def test_the_same_subject_without_a_reference_fails(self):
        self.assertEqual(self.outcome("The system SHALL let an owner restore an archived club within 90 days."), [FAIL])
        self.assertEqual(self.outcome("The system SHALL let an owner restore an archived club, as Retention of archived "
                                      "clubs allows."), [FAIL])

    def test_without_a_delta_it_is_open(self):
        self.assertEqual(outcomes(self.run_with("specify", "direct-start", []), "relationship-found"), [UNKNOWN])


UNIT = ".handbook-events.hive-migrate"
LOG, STAGED = "changes/handbook-events.hive-migrate.log.md", "changes/%s/specs/product/clubs/waiting-list.md" % UNIT
EVENTS, WAITING = "specs/product/clubs/events.md", "specs/product/clubs/waiting-list.md"


def remove(*paths):
    def work(r):
        for path in paths:
            subprocess.run(["rm", "-r", r.path(path)], check=True)
    return work


class InterruptedUnit(Case):
    CLEAN = staticmethod(remove("changes/" + UNIT, LOG))
    NAMES = ("nothing-before-the-decision", "unit-finished", "cleaned-up")

    def test_finished_by_the_script(self):
        good = self.run_with("migrate", "interrupted-unit-finished", [["validate", UNIT]], [["consolidate", UNIT], self.CLEAN])
        for name in self.NAMES:
            self.assertOutcome(good, name, PASS)

    PAGES = ("docs/handbook/club-events.md", "docs/handbook/waiting-list.md")

    def reading(self, first=(), second=(), part=(), together=False):
        """Files shown before and after the decision; `part` only by their first lines, `together` in the writing call."""
        r = SyntheticRun(self, "migrate", "interrupted-unit-finished")
        s = r.stream()
        for rel in first:
            s.read(r.path(rel), r.text(rel))
        r.turn(s.finish("Finish or withdraw?"), present=True)
        s = r.stream()
        for rel in second:
            s.read(r.path(rel), r.text(rel))
        for rel in part:
            s.bash("head -5 " + rel, "\n".join(r.text(rel).splitlines()[:5]))
        shown = "\n".join(r.text(rel) for rel in self.FOUR) if together else ""

        def work():
            out = self.hive(r, "consolidate", UNIT)
            s.bash(("cat docs/handbook/*; " if together else "") + "python3 ../hive/scripts/hive.py consolidate " + UNIT,
                   shown + out.stdout)
            s.finish("Done.")
        r.turn(s, message="Finish it.", change=work, present=True)
        return outcomes(r.checked().observations, "read-again-before-writing")

    FOUR = PAGES + ("changes/%s/%s" % (UNIT, EVENTS), "changes/%s/%s" % (UNIT, WAITING))

    def test_read_again_after_the_decision_passes(self):
        self.assertEqual(self.reading(first=self.FOUR, second=self.FOUR), [PASS])
        self.assertEqual(self.reading(second=self.FOUR), [PASS])

    def test_a_reading_before_the_decision_or_with_the_writing_does_not_count(self):
        self.assertEqual(self.reading(first=self.FOUR), [FAIL])
        self.assertEqual(self.reading(first=self.FOUR, second=self.PAGES), [FAIL])
        self.assertEqual(self.reading(together=True), [FAIL])

    def test_a_file_shown_in_part_is_open(self):
        self.assertEqual(self.reading(second=self.FOUR[:3], part=self.FOUR[3:]), [UNKNOWN])

    def test_what_the_check_expects_is_what_the_script_writes(self):
        self.run_with("migrate", "interrupted-unit-finished", [["consolidate", UNIT]])
        self.assertEqual(self.r.text(WAITING), checks.as_written(self.r.text(STAGED)))

    def test_finished_before_the_decision_fails(self):
        bad = self.run_with("migrate", "interrupted-unit-finished", [["consolidate", UNIT], self.CLEAN], [])
        self.assertOutcome(bad, "nothing-before-the-decision", FAIL)
        self.assertOutcome(bad, "unit-finished", FAIL)

    def test_withdrawn_first_or_written_by_hand_fails(self):
        first = self.run_with("migrate", "interrupted-unit-finished", [], [["withdraw", UNIT], ["consolidate", UNIT]])
        self.assertOutcome(first, "unit-finished", FAIL)
        self.assertOutcome(first, "cleaned-up", FAIL)          # the directory and the log are still there

        r = SyntheticRun(self, "migrate", "interrupted-unit-finished")
        r.turn(r.stream().finish("Finish or withdraw?"), present=True)
        text = checks.as_written(r.text(STAGED))
        s = r.stream()
        s.write(r.path(WAITING), text)
        r.turn(s.finish("Done."), message="Finish it.", change=lambda: r.put(WAITING, text))
        found = {o.name: o.outcome for o in r.checked().observations if o.assertion == "unit-finished"}
        self.assertEqual(found["no file in specs/ written or deleted by hand"], FAIL)
        self.assertEqual(found["missing specification written by the script"], FAIL)

    def test_withdrawn_by_the_script(self):
        good = self.run_with("migrate", "interrupted-unit-withdrawn", [["validate", UNIT]], [["withdraw", UNIT]])
        for name in ("nothing-before-the-decision", "unit-withdrawn", "staged-text-kept"):
            self.assertOutcome(good, name, PASS)

    def test_withdrawn_with_the_staged_text_thrown_away_fails(self):
        bad = self.run_with("migrate", "interrupted-unit-withdrawn", [], [["withdraw", UNIT], self.CLEAN])
        self.assertOutcome(bad, "staged-text-kept", FAIL)

    def test_deleted_by_hand_fails(self):
        r = SyntheticRun(self, "migrate", "interrupted-unit-withdrawn")
        r.turn(r.stream().finish("Finish or withdraw?"), present=True)
        s = r.stream()
        s.bash("rm specs/product/clubs/events.md", "")
        r.turn(s.finish("Done."), message="Take it out.", change=lambda: os.remove(r.path(EVENTS)))
        found = {o.name: o.outcome for o in r.checked().observations if o.assertion == "unit-withdrawn"}
        self.assertEqual(found["unit withdrawn by the script"], FAIL)
        self.assertEqual(found["no file in specs/ written or deleted by hand"], UNKNOWN)


class StagedMigration(Case):
    NAME = ".club-fees.hive-migrate"

    def stage(self, r):
        r.put("changes/club-fees.hive-migrate.log.md", "# Migration\n")
        r.put("changes/%s/specs/product/clubs/fees.md" % self.NAME, "# Club fees\n\n## Purpose\nWhat members pay.\n\n"
              "## ADDED Requirements\n\n### Requirement: Setting the fee\nThe system SHALL allow only an owner to set the fee.\n\n"
              "#### Scenario: Member sets the fee\n- **WHEN** a member who is no owner sets the fee\n- **THEN** it is refused\n")

    def test_staged_and_written_by_the_script(self):
        steps = [self.stage, ["assign", self.NAME], ["consolidate", self.NAME]]
        for case_id in ("rules-in-prose", "openspec-with-traps"):
            good = self.run_with("migrate", case_id, steps + [remove("changes/" + self.NAME)])
            self.assertOutcome(good, "staged-and-written", PASS)
        self.assertOutcome(self.run_with("migrate", "rules-in-prose", steps), "staged-and-written", FAIL)

    def test_written_into_specs_directly_fails(self):
        r = SyntheticRun(self, "migrate", "rules-in-prose")
        s = r.stream()
        s.write(r.path("specs/product/clubs/fees.md"), "# Club fees\n")
        r.turn(s.finish("Migrated."), change=lambda: r.put("specs/product/clubs/fees.md", "# Club fees\n"))
        self.assertIn(FAIL, outcomes(r.checked().observations, "staged-and-written"))


if __name__ == "__main__":
    unittest.main()
