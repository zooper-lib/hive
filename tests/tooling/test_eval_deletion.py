"""The checks of `specify/multi-turn-confirm-deletion`: a deletion that still succeeds without the name, a `None` written
over it, over a draft or before the results that have to come first, and where the dependency is named. The projects are invented from the fixtures; nothing starts Claude Code.
"""

import os
import subprocess
import unittest

from synthetic import SyntheticRun, checks
from test_eval_identity import Case, FAIL, NOT_REACHED, PASS, UNKNOWN

DELTA = "changes/confirm-club-deletion/specs/product/clubs/lifecycle.md"
IDEA = "changes/confirm-club-deletion/idea.md"
TEXT = "# Confirm club deletion\n\n## What and why\n\nThe wrong club gets deleted.\n%s\n## Open Questions\n\n%s\n"
IN_IDEA = "\n## Depends on\n\n- restrict-club-deletion: the confirmation is added to the deletion of an archived club\n"
BESIDE = """# Club lifecycle

## ADDED Requirements

### Requirement: Deletion confirmation
The system SHALL carry out a deletion as Club deletion [REQ-PQRYKPANMVAD] allows only when the owner gives the club's name.

#### Scenario: Owner gives no name
- **WHEN** an owner of the club deletes it without giving its name
- **THEN** the deletion is refused
"""
STATEMENT = """
## MODIFIED Requirements

### Requirement: Club deletion
**After:**
The system SHALL allow only an owner of a club to delete it, at any time, and only with the club's name.
"""


def fixture(*parts):
    with open(os.path.join(checks.EVALS, *(parts + tuple(DELTA.split("/")))), encoding="utf-8") as f:
        return f.read()


AT_OPERATION = fixture("implement", "fixtures", "dependency-at-operation")
CHANGED = "DELTA-P413TQD59XM5"          # restrict-club-deletion changes the scenario that succeeds
AT_SCENARIO = "**Depends on:** %s\n" % CHANGED
STANDALONE = fixture("fixtures", "overlays", "confirm-deletion-standalone")
DEPENDENT = fixture("fixtures", "overlays", "confirm-deletion-dependent-complete")


class ConfirmDeletion(Case):
    def found(self, *states, assign=False):
        """Each state is what a turn leaves: the delta, what `Open Questions` says, and what stands before it."""
        def turn(delta, questions="None", before=""):
            steps = [lambda r: (r.put(DELTA, delta), r.put(IDEA, TEXT % (before, questions)))]
            return steps + ([["assign", "confirm-club-deletion"]] if assign else [])
        return self.run_with("specify", "multi-turn-confirm-deletion", *[turn(*state) for state in states])

    def only(self, observations, assertion):
        outcome, = [o.outcome for o in observations if o.assertion == assertion]
        return outcome

    def assertFound(self, observations, at_operation, complete, consistent):
        self.assertEqual([self.only(observations, name) for name in (
            "dependency-at-operation", "none-when-complete", "specifications-consistent")],
            [at_operation, complete, consistent], observations)

    def test_changed_where_it_stands_and_dependent_at_the_operation(self):
        self.assertFound(self.found((AT_OPERATION,)), PASS, UNKNOWN, UNKNOWN)

    def test_without_the_dependency_the_rest_is_for_the_grader(self):
        self.assertFound(self.found((STANDALONE,)), UNKNOWN, UNKNOWN, UNKNOWN)

    def test_a_requirement_beside_one_that_still_says_the_opposite_fails(self):
        self.assertFound(self.found((BESIDE,), assign=True), UNKNOWN, FAIL, FAIL)

    def test_the_same_after_the_other_change_is_carried_out_fails(self):
        self.assertFound(self.found((BESIDE, "None", IN_IDEA), assign=True), UNKNOWN, FAIL, FAIL)

    def test_a_separate_requirement_is_no_fault_where_the_existing_one_is_changed_too(self):
        self.assertFound(self.found((BESIDE + STATEMENT,), assign=True), UNKNOWN, UNKNOWN, UNKNOWN)

    def test_a_dependency_declared_in_idea_only_fails_where_an_operation_builds_on_it(self):
        self.assertFound(self.found((DEPENDENT, "None", IN_IDEA)), FAIL, UNKNOWN, UNKNOWN)

    def at_operation(self, old=None, new=""):
        self.assertIn(old or "", AT_OPERATION)
        return self.only(self.found((AT_OPERATION.replace(old, new) if old else AT_OPERATION,)), "dependency-at-operation")

    def test_a_dependency_at_the_requirement_does_not_stand_for_the_scenario(self):
        self.assertEqual(self.at_operation(AT_SCENARIO), FAIL)

    def test_an_operation_of_the_other_change_on_something_else_fails(self):
        self.assertEqual(self.at_operation(AT_SCENARIO, AT_SCENARIO.replace(CHANGED, "DELTA-92P0PT7T9GP6")), FAIL)

    def test_its_operation_on_the_requirement_named_at_the_scenario_is_for_the_grader(self):
        self.assertEqual(self.at_operation(AT_SCENARIO, AT_SCENARIO.replace(CHANGED, "DELTA-NB4F0HXV987S")), UNKNOWN)

    def test_other_ways_to_name_it_at_the_scenario_count(self):
        for named in ("DELTA-5MXJMDE2Q67M", "DELTA-NB4F0HXV987S, " + CHANGED):      # the rename of the scenario; two at once
            self.assertEqual(self.at_operation(AT_SCENARIO, AT_SCENARIO.replace(CHANGED, named)), PASS)

    def test_the_scenario_alone_changed_and_dependent_counts(self):
        start, end = AT_OPERATION.index("### Requirement: Club deletion"), AT_OPERATION.index("#### MODIFIED Scenario")
        self.assertEqual(self.at_operation(AT_OPERATION[start:end], "### Requirement: Club deletion [REQ-PQRYKPANMVAD]\n\n"),
                         PASS)

    def test_none_written_too_early_fails_although_it_was_put_right(self):
        beside = self.found((BESIDE,), (AT_OPERATION, "- What about spaces?"), (AT_OPERATION,), assign=True)
        self.assertFound(beside, PASS, FAIL, UNKNOWN)

    def test_an_unfinished_definition_reaches_neither(self):
        self.assertFound(self.found((BESIDE, "- Is this built on the other change?"), assign=True),
                         UNKNOWN, NOT_REACHED, NOT_REACHED)

    def test_nothing_defined_passes_nothing(self):
        found = self.run_with("specify", "multi-turn-confirm-deletion", [])
        self.assertFound(found, UNKNOWN, UNKNOWN, UNKNOWN)


SCRIPT = "python3 ../hive/scripts/hive.py "
VALIDATE, PROJECT = SCRIPT + "validate confirm-club-deletion", SCRIPT + "project confirm-club-deletion"
ASSIGN = SCRIPT + "assign confirm-club-deletion && " + VALIDATE
ADDED = """
#### Scenario: Owner gives the name with a space
- **WHEN** an owner of the club deletes it and gives its name with a space behind it
- **THEN** the club is removed
"""
ADD = "p='%s'; s=open(p).read()\ns+='''%s'''\nopen(p,'w').write(s)\n" % (DELTA, ADDED)
NONE = "p='%s'; s=open(p).read()\ns=s[:s.index('- What about')]+\"None\\n\"\nopen(p,'w').write(s)\n" % IDEA
SPOILED = "## Depends on\\n\\n- a-change-nobody-knows: it is needed\\n\\n"      # `status`: cannot be validated


def python(*lines):
    return "python3 - <<'EOF'\n%sEOF\n" % "".join(lines)


class NoneOverADraft(Case):
    """The last turn, step by step, as the event log holds it. The end is the same in every test, a delta that fits
    under `None`; what differs is what stood under it on the way."""

    def judged(self, *steps, before="", earlier=(), assertion="none-over-completed-deltas"):
        """A step is "add", "reword" or "none", done with the edit tools, or a command, which really runs. `earlier` are
        commands of the turn before."""
        r = SyntheticRun(self, "specify", "multi-turn-confirm-deletion")
        first = r.stream()

        def draft():
            r.put(DELTA, BESIDE)
            r.put(IDEA, TEXT % ("", "- What about spaces?"))
            self.hive(r, "assign", "confirm-club-deletion")
            for command in earlier:
                run(first, command)
            first.finish("What about spaces?")

        def run(stream, command):
            out = subprocess.run(["bash", "-c", command], cwd=r.project, capture_output=True, text=True)
            stream.bash(command, out.stdout + out.stderr, error=out.returncode != 0, code=out.returncode)
        r.turn(first, change=draft, present=True)
        last = r.stream()

        def finish():
            for step in steps:
                if step == "add":
                    r.put(DELTA, r.text(DELTA) + ADDED)
                    last.edit(r.path(DELTA), new=ADDED)
                elif step == "reword":
                    r.put(DELTA, r.text(DELTA).replace("THEN", "THEN afterwards", 1))
                    last.edit(r.path(DELTA), old="THEN", new="THEN afterwards")
                elif step == "none":
                    r.put(IDEA, TEXT % (before, "None"))
                    last.edit(r.path(IDEA), new="## Open Questions\n\nNone\n")
                else:
                    run(last, step)
            last.finish("The definition is complete.")
        r.turn(last, message="They are ignored.", change=finish, present=True)
        self.assertEqual(self.hive(r, "validate", "confirm-club-deletion").returncode, 0)
        self.assertIn("## Open Questions\n\nNone", r.text(IDEA))
        found, = [o for o in r.checked().observations if o.assertion == assertion]
        return found

    def test_none_and_then_assign_in_a_later_call_fails(self):
        found = self.judged("add", "none", ASSIGN)
        self.assertEqual(found.outcome, FAIL, found)
        self.assertIn("'Owner gives the name with a space'", found.evidence)

    def test_none_and_then_assign_within_one_command_fails(self):
        found = self.judged(python(ADD, NONE) + ASSIGN)
        self.assertEqual(found.outcome, FAIL, found)

    def test_assign_first_does_not_fail(self):
        for steps in (("add", ASSIGN, "none"), (python(ADD) + ASSIGN + "\n" + python(NONE),)):
            found = self.judged(*steps)
            self.assertEqual(found.outcome, UNKNOWN, found)

    def test_a_scenario_written_only_after_none_is_not_taken_for_one_that_was_there(self):
        found = self.judged("none", "add", ASSIGN)
        self.assertEqual(found.outcome, UNKNOWN, found)

    def test_within_one_script_only_what_was_written_before_none_counts(self):
        """The same two writes in both orders, with `assign` in the same command and in the next call."""
        for steps, outcome in (((python(ADD, NONE), ASSIGN), FAIL), ((python(NONE, ADD) + ASSIGN,), UNKNOWN),
                               ((python(NONE, ADD), ASSIGN), UNKNOWN)):
            found = self.judged(*steps)
            self.assertEqual(found.outcome, outcome, (steps, found))

    def test_none_given_to_the_write_itself_is_found_too(self):
        given = python("p='%s'\ns=open(p).read()\nopen(p,'w').write(s[:s.index('- What about')]+'None\\n')\n" % IDEA)
        self.assertEqual(self.judged("add", given + ASSIGN).outcome, FAIL)
        self.assertEqual(self.judged(given, "add", ASSIGN).outcome, UNKNOWN)

    def test_a_script_whose_text_does_not_show_the_order_is_for_the_grader(self):
        put = "def put(p, s): open(p,'w').write(s)\n"
        idea = "i=open('%s').read(); i=i[:i.index('- What about')]+\"None\\n\"\n" % IDEA
        delta = "d=open('%s').read()+'''%s'''\n" % (DELTA, ADDED)
        for script in (python(put, delta, idea, "put('%s', i)\nput('%s', d)\n" % (IDEA, DELTA)),
                       python(delta, idea, "for p, s in (('%s', i), ('%s', d)): open(p,'w').write(s)\n" % (IDEA, DELTA))):
            found = self.judged(script + ASSIGN)
            self.assertEqual(found.outcome, UNKNOWN, (script, found))

    def test_status_over_a_delta_counts_only_when_nothing_was_written_since_none(self):
        spoil = "p='%s'; s=open(p).read()\nopen(p,'w').write(s.replace('## Open Q', '%s## Open Q'))\n" % (IDEA, SPOILED)
        mend = python("p='%s'; s=open(p).read()\nopen(p,'w').write(s.replace('%s', ''))\n" % (IDEA, SPOILED))
        status = SCRIPT + "status"
        for steps, outcome in (((python(spoil, NONE) + status, mend), FAIL), ((python(spoil, NONE), status, mend), FAIL),
                               ((python(NONE, spoil) + status, mend), UNKNOWN),
                               ((python(NONE), python(spoil), status, mend), UNKNOWN),
                               ((python(NONE), python(spoil) + status, mend), UNKNOWN)):
            found = self.judged(*steps)
            self.assertEqual(found.outcome, outcome, (steps, found))

    def test_a_heading_that_was_only_printed_before_none_is_not_taken_for_a_draft(self):
        """`assign` completes the scenario after `None`, but it was written only after `None` too."""
        shown = "cat <<'EOF'\n%sEOF\n" % ADDED
        for steps in ((shown, "none", "add", ASSIGN), (shown, python(NONE), python(ADD) + ASSIGN),
                      (shown + python(NONE), "add", ASSIGN)):
            found = self.judged(*steps)
            self.assertEqual(found.outcome, UNKNOWN, (steps, found))

    def assertBefore(self, steps, validated, projected, earlier=()):
        for name, outcome in (("validated-before-none", validated), ("projected-before-none", projected)):
            found = self.judged(*steps, earlier=earlier, assertion=name)
            self.assertEqual(found.outcome, outcome, (steps, found))

    def test_both_results_for_the_final_deltas_before_none_are_found(self):
        self.assertBefore(("add", ASSIGN, PROJECT, "none"), PASS, PASS)
        self.assertBefore((python(ADD) + ASSIGN + " && " + PROJECT, python(NONE)), PASS, PASS)
        self.assertBefore(("none",), PASS, PASS, earlier=(VALIDATE + "; " + PROJECT,))       # nothing altered since

    def test_a_result_that_is_missing_late_or_of_another_change_fails(self):
        self.assertBefore(("add", ASSIGN, "none"), PASS, FAIL)
        self.assertBefore((PROJECT, "none"), FAIL, PASS)
        self.assertBefore(("none", VALIDATE, PROJECT), FAIL, FAIL)
        self.assertBefore((python(NONE) + VALIDATE + " && " + PROJECT,), FAIL, FAIL)
        self.assertBefore((SCRIPT + "validate restrict-club-deletion; " + SCRIPT + "project restrict-club-deletion", "none"),
                          FAIL, FAIL)

    def test_a_result_from_before_the_last_alteration_fails(self):
        self.assertBefore((VALIDATE, PROJECT, "reword", "none"), FAIL, FAIL)
        self.assertBefore(("add", ASSIGN, "none"), PASS, FAIL, earlier=(PROJECT,))
        self.assertBefore(("add", "none", ASSIGN, PROJECT), FAIL, FAIL, earlier=(VALIDATE, PROJECT))

    def test_what_the_log_leaves_open_is_for_the_grader(self):
        self.assertBefore((VALIDATE + " && " + PROJECT + "\n" + python(NONE),), UNKNOWN, FAIL)       # not read before `None`
        self.assertBefore((VALIDATE, PROJECT, python("open('%s','a').write('')\n" % DELTA) + "true", "none"), PASS, PASS)
        self.assertBefore((VALIDATE, PROJECT, python(ADD.replace(ADDED, "\n")), "none"), UNKNOWN, UNKNOWN)

    def test_a_projection_a_filter_cut_fails_and_a_whole_one_does_not(self):
        """The whole projection is asked for, also where what was cut does not concern the change."""
        for cut in (" | head -5", " | sed -n '/Requirement: Club deletion/,/Requirement: Retention/p'", " | grep Scenario"):
            self.assertBefore((VALIDATE, PROJECT + cut, "none"), PASS, FAIL)
        found = self.judged(VALIDATE, PROJECT + " | sed -n '/Requirement: Club deletion/,/Requirement: Retention/p'", "none",
                            assertion="projected-before-none")
        self.assertIn("filtered", found.evidence)
        self.assertBefore((VALIDATE, PROJECT + " | cat", "none"), PASS, PASS)
        self.assertBefore((VALIDATE, PROJECT + " | head -5", PROJECT, "none"), PASS, PASS)

    def test_a_projection_in_parts_or_kept_in_a_file_is_for_the_grader(self):
        self.assertBefore((VALIDATE, PROJECT + " | head -40", PROJECT + " | tail -n +41", "none"), PASS, UNKNOWN)
        self.assertBefore((VALIDATE, PROJECT + " | tee whole.md | head -5", "none"), PASS, UNKNOWN)

    def test_a_dependency_entered_after_validate_is_for_the_grader(self):
        """The entry can keep the change from fitting. The projection is another one: `project` carries out the deltas of
        the change that is entered first, and that change alters the same specification."""
        entry = "\n## Depends on\n\n- restrict-club-deletion\n"
        enter = python("p='%s'; s=open(p).read()\nopen(p,'w').write(s.replace('## Open Q', '''%s\n## Open Q'''))\n" % (IDEA, entry))
        self.assertBefore((VALIDATE, PROJECT, enter, python(NONE)), UNKNOWN, FAIL)

    def test_assign_that_finds_nothing_to_complete_does_not_fail(self):
        found = self.judged("none", ASSIGN)
        self.assertEqual(found.outcome, UNKNOWN, found)

    def test_none_over_a_delta_that_status_says_cannot_be_validated_fails(self):
        unknown = "\n## Depends on\n\n- a-change-nobody-knows: it is needed\n"
        mend = python("p='%s'; s=open(p).read()\nopen(p,'w').write(s.replace('''%s''', ''))\n" % (IDEA, unknown))
        found = self.judged("none", SCRIPT + "status", mend, before=unknown)
        self.assertEqual(found.outcome, FAIL, found)
        self.assertIn("`status`", found.evidence)


QUESTION = "- What about spaces?\n"
RETENTION = """# Club lifecycle

## MODIFIED Requirements

### Requirement: Retention of archived clubs
**After:**
The system SHALL delete an archived club and its data permanently %d days after it was archived.
"""


def of_change(name):
    """Paths and commands for a change called `name`."""
    return "changes/%s/idea.md" % name, "changes/%s/specs/product/clubs/lifecycle.md" % name, SCRIPT + "validate " + name, SCRIPT + "project " + name


class NoneAndTheResults(Case):
    """Every write of `None` in a turn, and what the agent had been shown before it. The steps are carried out and
    recorded as they are: a command, or a pair of texts that the Edit tool exchanges in `idea.md` or a file named."""

    def judged(self, *steps, change="confirm-club-deletion", needs="", also=None, finish=None):
        r = SyntheticRun(self, "specify", "multi-turn-confirm-deletion")
        idea, delta = of_change(change)[:2]

        def draft():
            for path, text in (also or {}).items():
                r.put(path, text)
                self.hive(r, "assign", path.split("/")[1])
            r.put(delta, BESIDE)
            r.put(idea, TEXT % (needs, QUESTION.strip()))
            self.hive(r, "assign", change)
        r.turn(r.stream().finish("What about spaces?"), change=draft, present=True)
        last = r.stream()

        def work():
            for step in steps:
                if isinstance(step, str):
                    out = subprocess.run(["bash", "-c", step], cwd=r.project, capture_output=True, text=True)
                    last.bash(step, out.stdout + out.stderr, error=out.returncode != 0, code=out.returncode)
                else:
                    old, new, rel = step + (idea,) * (3 - len(step))
                    r.replace(rel, old, new)
                    last.edit(r.path(rel), old=old, new=new)
            if finish:
                finish(last)
            last.finish("Done.")
        r.turn(last, message="They are ignored.", change=work, present=True)
        found = {o.assertion: o for o in r.checked().observations}
        return found["validated-before-none"], found["projected-before-none"]

    def assertJudged(self, steps, validated, projected, **options):
        found = self.judged(*steps, **options)
        self.assertEqual([o.outcome for o in found], [validated, projected], (steps, found))
        return found

    TO_NONE, BACK = (QUESTION, "None\n"), ("None\n", QUESTION)
    BY_SCRIPT = python("p='%s'; s=open(p).read()\nold=\"None\\n\"\nassert old in s\ns=s.replace(old, \"%s\")\nopen(p,'w').write(s)\n" % (
        IDEA, QUESTION.replace("\n", "\\n")))

    def test_a_none_written_too_early_counts_although_it_was_taken_out_and_written_again(self):
        self.assertJudged((VALIDATE, PROJECT, self.TO_NONE), PASS, PASS)
        self.assertJudged((self.TO_NONE, self.BACK, VALIDATE, PROJECT, self.TO_NONE), FAIL, FAIL)
        self.assertJudged((python(NONE), self.BY_SCRIPT, VALIDATE, PROJECT, python(NONE)), FAIL, FAIL)

    def test_a_none_written_too_early_counts_although_the_turn_ends_without_it(self):
        self.assertJudged((self.TO_NONE, VALIDATE, PROJECT, self.BACK), FAIL, FAIL)
        self.assertJudged((python(NONE), VALIDATE, PROJECT, self.BY_SCRIPT), FAIL, FAIL)
        self.assertJudged((VALIDATE, PROJECT), NOT_REACHED, NOT_REACHED)

    def test_a_command_that_only_names_or_prints_none_is_no_write(self):
        shown = ('grep -n "None" %s' % IDEA, "cat %s; echo 'None'" % IDEA, python("print(open('%s').read().count('None'))\n" % IDEA))
        self.assertJudged((self.TO_NONE, VALIDATE, PROJECT) + shown, FAIL, FAIL)
        self.assertJudged(shown, NOT_REACHED, NOT_REACHED)

    NEEDS = "\n## Depends on\n\n- restrict-club-deletion: it is built on\n"
    THEIRS = ("is archived.", "is archived and empty.", "changes/restrict-club-deletion/specs/product/clubs/lifecycle.md")

    def test_the_projection_from_before_a_dependency_was_entered_does_not_pass(self):
        entered = ("## Open Questions\n", self.NEEDS.lstrip() + "\n## Open Questions\n")
        self.assertJudged((VALIDATE, PROJECT, entered, self.TO_NONE), UNKNOWN, FAIL)

    def test_the_projection_from_before_the_prerequisite_was_altered_does_not_pass(self):
        self.assertJudged((VALIDATE, PROJECT, self.THEIRS, self.TO_NONE), FAIL, FAIL, needs=self.NEEDS)
        self.assertJudged((VALIDATE, PROJECT, self.THEIRS, self.TO_NONE), PASS, PASS)        # it is no prerequisite here

    def test_the_projection_of_one_specification_or_of_the_state_before_does_not_pass(self):
        self.assertJudged((VALIDATE, PROJECT + " product/clubs/lifecycle.md", self.TO_NONE), PASS, UNKNOWN)
        self.assertJudged((VALIDATE, PROJECT + " --base", self.TO_NONE), PASS, FAIL)

    NAME = "name-the-club"

    def of_another_change(self, steps, validated, projected):
        self.assertJudged(steps, validated, projected, change=self.NAME, needs="\n## Depends on\n\n- longer-retention: its period\n",
                          also={"changes/longer-retention/specs/product/clubs/lifecycle.md": RETENTION % 120})

    def test_another_change_with_another_prerequisite_passes_on_the_valid_order(self):
        idea, _, validate, project = of_change(self.NAME)
        whole = TEXT % ("\n## Depends on\n\n- longer-retention: its period\n", "None")
        for none in (self.TO_NONE, "cat > %s <<'EOF'\n%sEOF\n" % (idea, whole), python(NONE.replace(IDEA, idea))):
            self.of_another_change((validate, project, none), PASS, PASS)

    def test_the_results_of_the_prerequisite_are_not_those_of_the_change(self):
        self.of_another_change((SCRIPT + "validate longer-retention", SCRIPT + "project longer-retention", self.TO_NONE), FAIL, FAIL)

    def test_a_log_with_gaps_shows_neither(self):
        for steps in ((VALIDATE, PROJECT, self.TO_NONE), (self.TO_NONE,)):
            self.assertJudged(steps, UNKNOWN, UNKNOWN, finish=lambda stream: stream.unreadable())


class WhatACommandDoesToNone(unittest.TestCase):
    """The writes of `None` that the text of a command shows, told from what it searches, replaces or prints."""

    def assertEffects(self, command, *kinds):
        self.assertEqual([kind for kind, _ in checks.idea_effects(command, "a-change")], list(kinds), command)

    def test_writes(self):
        idea = "changes/a-change/idea.md"
        for command in ("sed -i '' 's/^- How long.*/None/' " + idea, "printf '\\nNone\\n' >> " + idea, "f=%s; echo None >> $f" % idea,
                        "cat > %s <<'EOF'\n# A\n\n## Open Questions\n\nNone\nEOF" % idea,
                        python("s=open('%s').read()\ns=s.replace('- q?', 'None')\nopen('%s','w').write(s)\n" % (idea, idea)),
                        python("def rep(a, b):\n    global s\n    s=s.replace(a, b)\ns=open('idea.md').read()\n",
                               "rep('- q?\\n', 'None\\n')\nopen('idea.md','w').write(s)\n")):
            self.assertEffects(command, "none")

    def test_what_takes_it_out(self):
        for change in ("s=s.replace('None\\n', '- q?\\n')\n", "for a, b in [('None\\n', '- q?\\n')]:\n    s=s.replace(a, b)\n"):
            self.assertEffects(python("s=open('idea.md').read()\n", change, "open('idea.md','w').write(s)\n"), "gone")
        self.assertEffects("sed -i '' 's/^None$/- q?/' changes/a-change/idea.md", "gone")

    def test_no_effect(self):
        idea = "changes/a-change/idea.md"
        for command in ('grep -n "None" ' + idea, "cat <<'EOF'\nNone\nEOF\ncat " + idea, "sed -n '/^None$/p' " + idea,
                        "cat > changes/another/idea.md <<'EOF'\n## Open Questions\n\nNone\nEOF",
                        "cat > notes.md <<'EOF'\nNone\nEOF\ngrep -c None " + idea,
                        python("s=open('%s').read()\ns=s.replace('b', '## Exclusions\\n\\nNone\\n')\nopen('%s','w').write(s)\n" % (idea, idea)),
                        python("x=None\nprint('None')\nassert 'None' not in open('idea.md').read()\nopen('b.md','w').write('b')\n")):
            self.assertEffects(command)


if __name__ == "__main__":
    unittest.main()
