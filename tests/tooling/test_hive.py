"""Tests of plugin/scripts/hive.py. Run: python3 -m unittest discover tests/tooling

Each test names the requirement of changes/add-specification-tooling it shows.
"""

import contextlib
import hashlib
import importlib.util
import io
import json
import os
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "..", "..", "plugin", "scripts", "hive.py")
spec = importlib.util.spec_from_file_location("hive", SCRIPT)
hive = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hive)

# The examples of plugin/docs/specification-format.md.
LIVING = """# Club lifecycle

## Purpose
How a club is archived and deleted, and who may do it.

## Requirements

### Requirement: Club archiving
The system SHALL allow an owner of a club to archive it.

#### Scenario: Owner archives an active club
- **WHEN** an owner of the club archives an `Active` club
- **THEN** the club transitions to `Archived`

### Requirement: Club deletion
The system SHALL allow an owner of a club to delete it at any time.

#### Scenario: Owner deletes a club
- **WHEN** an owner of the club deletes it
- **THEN** the club and its data are removed
"""

DELTA = """## ADDED Requirements

### Requirement: Club restoration
The system SHALL allow an owner of a club to restore it from the archive.

#### Scenario: Owner restores an archived club
- **WHEN** an owner of the club restores an `Archived` club
- **THEN** the club transitions to `Active`

## MODIFIED Requirements

### Requirement: Club deletion
The system SHALL allow an owner of a club to delete it only while it is archived.

#### MODIFIED Scenario: Owner deletes a club
- **GIVEN** an `Archived` club
- **WHEN** an owner of the club deletes it
- **THEN** the club and its data are removed

#### ADDED Scenario: Owner tries to delete an active club
- **WHEN** an owner of the club tries to delete an `Active` club
- **THEN** the deletion is refused
- **AND** the club stays `Active`
"""

EXPECTED = """# Club lifecycle

## Purpose
How a club is archived and deleted, and who may do it.

## Requirements

### Requirement: Club archiving
The system SHALL allow an owner of a club to archive it.

#### Scenario: Owner archives an active club
- **WHEN** an owner of the club archives an `Active` club
- **THEN** the club transitions to `Archived`

### Requirement: Club deletion
The system SHALL allow an owner of a club to delete it only while it is archived.

#### Scenario: Owner deletes a club
- **GIVEN** an `Archived` club
- **WHEN** an owner of the club deletes it
- **THEN** the club and its data are removed

#### Scenario: Owner tries to delete an active club
- **WHEN** an owner of the club tries to delete an `Active` club
- **THEN** the deletion is refused
- **AND** the club stays `Active`

### Requirement: Club restoration
The system SHALL allow an owner of a club to restore it from the archive.

#### Scenario: Owner restores an archived club
- **WHEN** an owner of the club restores an `Archived` club
- **THEN** the club transitions to `Active`
"""

CAP = "clubs/lifecycle.md"


def idea(depends=()):
    text = "# Change\n\n## What and why\nx\n\n"
    if depends:
        text += "## Depends on\n\n" + "".join("- %s: needs it\n" % d for d in depends) + "\n"
    return text + "## Open Questions\n\nNone\n"


class Case(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name
        self.addCleanup(self.tmp.cleanup)

    def write(self, path, text):
        full = os.path.join(self.root, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8") as f:
            f.write(text)

    def read(self, path):
        with open(os.path.join(self.root, path), encoding="utf-8") as f:
            return f.read()

    def change(self, name, delta=None, depends=(), cap=CAP):
        self.write("changes/%s/idea.md" % name, idea(depends))
        if delta is not None:
            self.write("changes/%s/specs/%s" % (name, cap), delta)

    def run_tool(self, *argv):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            code = hive.main(["--root", self.root] + list(argv))
        return code, out.getvalue()

    def tree(self):
        digest = {}
        for folder, _, files in os.walk(self.root):
            for name in files:
                path = os.path.join(folder, name)
                with open(path, "rb") as f:
                    digest[os.path.relpath(path, self.root)] = hashlib.sha256(f.read()).hexdigest()
        return digest

    def problems(self, delta, living=LIVING):
        base = hive.parse_living(living) if living is not None else None
        return hive.apply_delta(base, hive.parse_delta(delta))[1]

    def assertProblems(self, problems, *fragments):
        """Exactly these problems: each fragment names one problem, and no other problem is reported."""
        matched = [[f for f in fragments if f in p] for p in problems]
        self.assertEqual(len(problems), len(fragments), "expected %d problem(s), got %r" % (len(fragments), problems))
        for fragment in fragments:
            self.assertEqual(sum(fragment in p for p in problems), 1, "%r in %r" % (fragment, problems))
        self.assertTrue(all(matched), "problems that match no fragment: %r" % problems)

    def projection(self, out, path, text):
        """`project` prints each projected specification under its own header and nothing else."""
        self.assertEqual(out, "===== specs/%s (with the change carried out) =====\n%s" % (path, text))


class CarryingOut(Case):
    """Requirement: Carrying out a delta."""

    def test_example_of_the_format_document(self):
        result, problems = hive.apply_delta(hive.parse_living(LIVING), hive.parse_delta(DELTA))
        self.assertEqual(problems, [])
        self.assertEqual(result.render(), EXPECTED)

    def test_text_no_operation_targets_stays_as_it_is(self):
        living = LIVING.replace("## Requirements\n", "## Requirements\n\nSome   oddly  spaced intro.\n") \
            + "\n## Notes\n\n* kept   exactly\n"
        result, problems = hive.apply_delta(hive.parse_living(living), hive.parse_delta(DELTA))
        self.assertEqual(problems, [])
        text = result.render()
        self.assertIn("Some   oddly  spaced intro.\n", text)
        self.assertTrue(text.endswith("## Notes\n\n* kept   exactly\n"))
        untouched = living[living.index("### Requirement: Club archiving"):living.index("### Requirement: Club deletion")]
        self.assertIn(untouched, text)

    def test_parsing_and_rendering_changes_nothing(self):
        self.assertEqual(hive.parse_living(LIVING).render(), LIVING)

    def test_delta_that_changes_only_a_scenario_leaves_the_rationale_as_it_is(self):
        statement = "The system SHALL allow an owner of a club to delete it at any time.\n"
        rationale = "\n**Rationale:** A club belongs to the people who run it,\nand they must not depend on us to end it.\n"
        delta = """## MODIFIED Requirements

### Requirement: Club deletion

#### MODIFIED Scenario: Owner deletes a club
- **WHEN** an owner of the club deletes it
- **THEN** the club is gone
"""
        living = LIVING.replace(statement, statement + rationale)
        result, problems = hive.apply_delta(hive.parse_living(living), hive.parse_delta(delta))
        self.assertEqual(problems, [])
        self.assertEqual(result.render(), living.replace("the club and its data are removed", "the club is gone"))

    def test_rename_and_change_name_the_existing_name_in_any_order(self):
        delta = """## RENAMED Requirements

### Requirement: Club deletion
**To**: Club removal

## MODIFIED Requirements

### Requirement: Club deletion
The system SHALL allow an owner to remove an archived club.

#### RENAMED Scenario: Owner deletes a club
**To**: Owner removes a club

#### MODIFIED Scenario: Owner deletes a club
- **WHEN** an owner removes an `Archived` club
- **THEN** it is gone
"""
        result, problems = hive.apply_delta(hive.parse_living(LIVING), hive.parse_delta(delta))
        self.assertEqual(problems, [])
        text = result.render()
        self.assertIn("### Requirement: Club removal\nThe system SHALL allow an owner to remove an archived club.\n", text)
        self.assertIn("#### Scenario: Owner removes a club\n- **WHEN** an owner removes an `Archived` club\n", text)
        self.assertNotIn("Club deletion", text)

    def test_scenario_removed(self):
        living = LIVING + "\n#### Scenario: Second\n- **WHEN** x\n- **THEN** y\n"
        delta = "## MODIFIED Requirements\n\n### Requirement: Club deletion\n\n" \
                "#### REMOVED Scenario: Second\n**Reason**: no longer wanted\n"
        result, problems = hive.apply_delta(hive.parse_living(living), hive.parse_delta(delta))
        self.assertEqual(problems, [])
        self.assertEqual(result.render(), LIVING)

    def test_modified_purpose_replaces_the_purpose(self):
        result, problems = hive.apply_delta(hive.parse_living(LIVING),
                                            hive.parse_delta("## MODIFIED Purpose\nNew purpose.\n"))
        self.assertEqual(problems, [])
        self.assertEqual(result.render(), LIVING.replace(
            "How a club is archived and deleted, and who may do it.", "New purpose."))

    def test_new_capability(self):
        delta = "# Fees\n\n## Purpose\nWhat a club charges.\n\n## ADDED Requirements\n\n" \
                "### Requirement: Fee\nThe system SHALL charge a fee.\n\n#### Scenario: Charged\n- **WHEN** x\n- **THEN** y\n"
        result, problems = hive.apply_delta(None, hive.parse_delta(delta))
        self.assertEqual(problems, [])
        self.assertEqual(result.render(), "# Fees\n\n## Purpose\nWhat a club charges.\n\n## Requirements\n\n"
                         "### Requirement: Fee\nThe system SHALL charge a fee.\n\n#### Scenario: Charged\n- **WHEN** x\n- **THEN** y\n")


class UntargetedText(Case):
    """Requirement: Text that no operation targets."""

    def test_added_items_follow_the_last_one_in_the_order_listed(self):
        delta = "## ADDED Requirements\n\n" + "".join(
            "### Requirement: %s\nThe system SHALL x.\n\n#### Scenario: s\n- **WHEN** x\n- **THEN** y\n\n" % n
            for n in ("Zeta", "Alpha")) + "## MODIFIED Requirements\n\n### Requirement: Club archiving\n\n" \
            "#### ADDED Scenario: Second\n- **WHEN** x\n- **THEN** y\n\n#### ADDED Scenario: First\n- **WHEN** x\n- **THEN** y\n"
        result, problems = hive.apply_delta(hive.parse_living(LIVING), hive.parse_delta(delta))
        self.assertEqual(problems, [])
        self.assertEqual([r.name for r in result.reqs], ["Club archiving", "Club deletion", "Zeta", "Alpha"])
        self.assertEqual([s.name for s in result.requirement("Club archiving").scenarios],
                         ["Owner archives an active club", "Second", "First"])

    def test_rewritten_block_has_one_blank_line_after_it(self):
        delta = "## MODIFIED Requirements\n\n### Requirement: Club archiving\n\n\nThe system SHALL archive.\n\n\n\n" \
                "#### MODIFIED Scenario: Owner archives an active club\n\n- **WHEN** x\n- **THEN** y\n\n\n"
        text = hive.apply_delta(hive.parse_living(LIVING), hive.parse_delta(delta))[0].render()
        self.assertIn("### Requirement: Club archiving\nThe system SHALL archive.\n\n"
                      "#### Scenario: Owner archives an active club\n- **WHEN** x\n- **THEN** y\n\n### Requirement: Club deletion\n", text)
        self.assertTrue(text.endswith("removed\n") and not text.endswith("\n\n"))

    def test_heading_inside_a_code_block_is_text(self):
        living = LIVING.replace("- **THEN** the club transitions to `Archived`\n",
                                "- **THEN** the club transitions to `Archived`\n\n```\n### Requirement: Not one\n## Not a section\n```\n")
        spec = hive.parse_living(living)
        self.assertEqual([r.name for r in spec.reqs], ["Club archiving", "Club deletion"])
        self.assertEqual(spec.render(), living)


class RunningACommand(Case):
    """Requirement: Running a command."""

    def test_change_that_does_not_exist(self):
        for command in (["validate", "nope"], ["project", "nope"], ["consolidate", "nope"], ["status", "nope"]):
            code, out = self.run_tool(*command)
            self.assertEqual(code, 2, command)
            self.assertIn("there is no change 'nope'", out)

    def test_change_without_deltas(self):
        self.write("specs/" + CAP, LIVING)
        self.change("refactor")
        before = self.tree()
        for command in ("validate", "consolidate"):
            code, out = self.run_tool(command, "refactor")
            self.assertEqual(code, 0)
            self.assertIn("no delta specifications", out)
        self.assertEqual(self.tree(), before)

    def test_prerequisite_without_a_folder(self):
        self.write("specs/" + CAP, LIVING)
        self.change("add-restoration", DELTA, depends=["`gone-change`"])
        code, out = self.run_tool("validate", "add-restoration")
        self.assertEqual(code, 1)
        self.assertIn("depends on 'gone-change', which is not in changes/", out)
        self.assertIn("cannot be validated", out)

    def test_as_a_skill_runs_it(self):
        """From the root of the project, with the path of an installed copy, as the skills say."""
        import shutil
        import subprocess
        import sys
        installed = os.path.join(self.root, "installed", "hive", "scripts")
        os.makedirs(installed)
        shutil.copy(SCRIPT, installed)
        project = os.path.join(self.root, "project")
        self.root = project
        self.write("specs/" + CAP, LIVING)
        self.change("add-restoration", DELTA)

        def run(*argv):
            return subprocess.run([sys.executable, os.path.join(installed, "hive.py")] + list(argv),
                                  cwd=project, capture_output=True, text=True)

        self.assertEqual(run("validate", "add-restoration").returncode, 0)
        self.assertEqual(run("validate", "add-restoration", "--living").returncode, 0)
        self.projection(run("project", "add-restoration").stdout, CAP, EXPECTED)
        self.assertIn("would be changed", run("consolidate", "add-restoration", "--dry-run").stdout)
        self.assertEqual(run("consolidate", "add-restoration").returncode, 0)
        self.assertEqual(self.read("specs/" + CAP), EXPECTED)
        self.assertIn("does not fit", run("status").stdout)   # the delta is carried out; the folder is still there
        self.assertEqual(run("validate", "nope").returncode, 2)


class Validation(Case):
    """Requirement: Validation of a delta."""

    def test_named_requirement_does_not_exist(self):
        self.assertProblems(self.problems("## REMOVED Requirements\n\n### Requirement: Nope\n**Reason**: x\n"),
                            "'Nope' does not exist")

    def test_named_scenario_does_not_exist(self):
        delta = "## MODIFIED Requirements\n\n### Requirement: Club deletion\n\n#### MODIFIED Scenario: Nope\n- **WHEN** x\n- **THEN** y\n"
        self.assertProblems(self.problems(delta), "scenario 'Nope' does not exist")

    def test_contradicting_operations(self):
        delta = "## MODIFIED Requirements\n\n### Requirement: Club deletion\nThe system SHALL x.\n\n" \
                "## REMOVED Requirements\n\n### Requirement: Club deletion\n**Reason**: x\n"
        self.assertProblems(self.problems(delta), "removed and also modified")

    def test_two_items_with_the_same_name(self):
        delta = "## RENAMED Requirements\n\n### Requirement: Club deletion\n**To**: Club archiving\n"
        self.assertProblems(self.problems(delta), "two requirements would be named 'Club archiving'")
        added = "## ADDED Requirements\n\n### Requirement: Club archiving\nThe system SHALL x.\n\n#### Scenario: s\n- **WHEN** x\n- **THEN** y\n"
        self.assertProblems(self.problems(added), "two requirements would be named 'Club archiving'")

    def test_ambiguous_reference_in_the_living_specification(self):
        twice = LIVING + "\n### Requirement: Club deletion\nThe system SHALL y.\n\n#### Scenario: s\n- **WHEN** x\n- **THEN** y\n"
        # The second problem follows from the first: the modified scenario cannot be found in either copy.
        self.assertProblems(self.problems(DELTA, twice), "'Club deletion' exists more than once",
                            "modified scenario 'Owner deletes a club' does not exist")

    def test_plain_purpose_for_an_existing_capability(self):
        self.assertProblems(self.problems("## Purpose\nNew.\n"), "plain '## Purpose' is not allowed")

    def test_last_requirement_removed_without_capability_removal(self):
        delta = "## REMOVED Requirements\n\n### Requirement: Club archiving\n**Reason**: x\n\n" \
                "### Requirement: Club deletion\n**Reason**: x\n"
        self.assertProblems(self.problems(delta), "removes the last requirement")

    def test_scenario_heading_without_operation_in_a_modified_requirement(self):
        delta = "## MODIFIED Requirements\n\n### Requirement: Club deletion\n\n#### Scenario: New one\n- **WHEN** x\n- **THEN** y\n"
        self.assertProblems(self.problems(delta), "carries no operation")

    def test_missing_reason_and_missing_target_name(self):
        self.assertProblems(self.problems("## REMOVED Requirements\n\n### Requirement: Club archiving\n"), "no '**Reason**:'")
        self.assertProblems(self.problems("## RENAMED Requirements\n\n### Requirement: Club archiving\n"), "no '**To**:'")

    def test_added_requirement_needs_statement_and_scenario(self):
        problems = self.problems("## ADDED Requirements\n\n### Requirement: Thin\nSomething happens.\n")
        self.assertProblems(problems, "no normative statement", "has no scenario")

    def test_capability_removal_must_list_every_requirement_and_nothing_else(self):
        delta = "## REMOVED Capability\n**Reason**: gone\n\n## REMOVED Requirements\n\n### Requirement: Club archiving\n**Reason**: x\n"
        self.assertProblems(self.problems(delta), "does not list requirement 'Club deletion'")
        self.assertProblems(self.problems(delta + "\n## MODIFIED Purpose\nx\n"), "holds no other operations",
                            "does not list requirement 'Club deletion'")
        self.assertProblems(self.problems(delta, LIVING + "\n## Notes\nx\n"), "content the delta does not account for",
                            "does not list requirement 'Club deletion'")

    def test_operations_on_a_capability_that_does_not_exist(self):
        problems = self.problems(DELTA, living=None)
        self.assertProblems(problems, "starts with a title", "has a plain '## Purpose'", "only '## ADDED Requirements'")

    def test_command_reports_and_changes_nothing(self):
        self.write("specs/" + CAP, LIVING)
        self.change("good", DELTA)
        self.change("bad", "## REMOVED Requirements\n\n### Requirement: Nope\n**Reason**: x\n")
        before = self.tree()
        self.assertEqual(self.problems(DELTA), [])
        self.assertEqual(self.run_tool("validate", "good")[0], 0)
        code, out = self.run_tool("validate", "bad")
        self.assertEqual(code, 1)
        self.assertIn("'Nope' does not exist", out)
        self.assertEqual(self.tree(), before)


class ProjectedState(Case):
    """Requirement: Projected state."""

    DEPENDENT = "## MODIFIED Requirements\n\n### Requirement: Club restoration\n\n" \
                "#### ADDED Scenario: Member tries\n- **WHEN** a member restores\n- **THEN** it is refused\n"

    def setUp(self):
        super().setUp()
        self.write("specs/" + CAP, LIVING)
        self.change("add-restoration", DELTA)

    def test_declared_prerequisite_counts(self):
        self.change("restrict-restoration", self.DEPENDENT, depends=["add-restoration"])
        self.assertEqual(self.run_tool("validate", "restrict-restoration")[0], 0)
        code, out = self.run_tool("project", "restrict-restoration")
        self.assertEqual(code, 0)
        self.projection(out, CAP, EXPECTED + "\n#### Scenario: Member tries\n- **WHEN** a member restores\n"
                                             "- **THEN** it is refused\n")

    def test_undeclared_pending_change_does_not_count(self):
        self.change("restrict-restoration", self.DEPENDENT)
        code, out = self.run_tool("validate", "restrict-restoration")
        self.assertEqual(code, 1)
        self.assertIn("'Club restoration' does not exist", out)

    def test_living_only_ignores_the_prerequisite(self):
        self.change("restrict-restoration", self.DEPENDENT, depends=["add-restoration"])
        self.assertEqual(self.run_tool("validate", "restrict-restoration", "--living")[0], 1)

    def test_prerequisites_of_prerequisites_come_first(self):
        self.change("restrict-restoration", self.DEPENDENT, depends=["add-restoration"])
        third = "## MODIFIED Requirements\n\n### Requirement: Club restoration\n\n" \
                "#### MODIFIED Scenario: Member tries\n- **WHEN** a member restores\n- **THEN** it is refused with a message\n"
        self.change("explain-refusal", third, depends=["restrict-restoration"])
        self.assertEqual(self.run_tool("validate", "explain-refusal")[0], 0)

    def test_cycle_is_reported(self):
        self.change("add-restoration", DELTA, depends=["restrict-restoration"])
        self.change("restrict-restoration", self.DEPENDENT, depends=["add-restoration"])
        code, out = self.run_tool("validate", "restrict-restoration")
        self.assertEqual(code, 1)
        self.assertIn("form a cycle", out)

    def test_prerequisite_whose_delta_does_not_fit(self):
        self.change("add-restoration", "## REMOVED Requirements\n\n### Requirement: Nope\n**Reason**: x\n")
        self.change("restrict-restoration", self.DEPENDENT, depends=["add-restoration"])
        code, out = self.run_tool("validate", "restrict-restoration")
        self.assertEqual(code, 1)
        self.assertIn("no projected state", out)

    def test_nothing_is_written(self):
        self.change("restrict-restoration", self.DEPENDENT, depends=["add-restoration"])
        before = self.tree()
        self.run_tool("project", "restrict-restoration")
        self.run_tool("project", "restrict-restoration", "--base")
        self.assertEqual(self.tree(), before)


class Consolidation(Case):
    """Requirement: Consolidation."""

    def setUp(self):
        super().setUp()
        self.write("specs/" + CAP, LIVING)
        self.write("specs/other.md", "# Other\n\n## Purpose\nx\n\n## Requirements\n\n### Requirement: R\nThe system SHALL x.\n\n#### Scenario: s\n- **WHEN** x\n- **THEN** y\n")

    def test_carries_out_every_operation_and_nothing_else(self):
        self.change("add-restoration", DELTA)
        before = self.tree()
        code, out = self.run_tool("consolidate", "add-restoration")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.read("specs/" + CAP), EXPECTED)
        after = self.tree()
        changed = {p for p in set(before) | set(after) if before.get(p) != after.get(p)}
        self.assertEqual(changed, {os.path.join("specs", "clubs", "lifecycle.md")})

    def test_refused_while_a_prerequisite_is_declared(self):
        self.change("add-restoration", DELTA, depends=["something-else"])
        before = self.tree()
        code, out = self.run_tool("consolidate", "add-restoration")
        self.assertEqual(code, 1)
        self.assertIn("still depends on something-else", out)
        self.assertEqual(self.tree(), before)

    def test_one_delta_that_does_not_fit_stops_all_of_it(self):
        self.change("mixed", DELTA)
        self.write("changes/mixed/specs/other.md", "## REMOVED Requirements\n\n### Requirement: Nope\n**Reason**: x\n")
        before = self.tree()
        code, out = self.run_tool("consolidate", "mixed")
        self.assertEqual(code, 1)
        self.assertIn("Nothing was changed", out)
        self.assertEqual(self.tree(), before)

    def test_new_capability_creates_the_file_and_removal_deletes_it(self):
        self.change("fees", "# Fees\n\n## Purpose\nx\n\n## ADDED Requirements\n\n### Requirement: Fee\nThe system SHALL x.\n\n"
                    "#### Scenario: s\n- **WHEN** x\n- **THEN** y\n", cap="billing/fees.md")
        self.write("changes/fees/specs/other.md", "## REMOVED Capability\n**Reason**: gone\n\n"
                   "## REMOVED Requirements\n\n### Requirement: R\n**Reason**: gone\n")
        self.assertEqual(self.run_tool("consolidate", "fees")[0], 0)
        self.assertTrue(self.read("specs/billing/fees.md").startswith("# Fees\n"))
        self.assertFalse(os.path.exists(os.path.join(self.root, "specs", "other.md")))

    def test_dry_run_changes_nothing(self):
        self.change("add-restoration", DELTA)
        before = self.tree()
        code, out = self.run_tool("consolidate", "add-restoration", "--dry-run")
        self.assertEqual(code, 0)
        self.assertIn("would be changed", out)
        self.assertEqual(self.tree(), before)

    def test_failure_while_writing_puts_everything_back(self):
        self.change("two", DELTA)
        self.write("changes/two/specs/other.md", "## MODIFIED Purpose\ny\n")
        before = self.tree()
        real, calls = os.replace, []

        def failing(src, dst):
            calls.append(dst)
            if len(calls) == 2:
                os.remove(src)
                raise OSError("disk full")
            return real(src, dst)

        os.replace = failing
        try:
            code, out = self.run_tool("consolidate", "two")
        finally:
            os.replace = real
        self.assertEqual(code, 1)
        self.assertIn("put back", out)
        self.assertEqual(self.tree(), before)


class RelatedChanges(Case):
    """Requirement: Related changes."""

    OTHER_CAP = "clubs/inactivity.md"
    PURGE = """# Club inactivity

## Purpose
Clubs nobody uses.

## ADDED Requirements

### Requirement: Purge
The system SHALL remove an `Active` club after a warning.

#### Scenario: Warned club
- **WHEN** 30 days have passed
- **THEN** the club is deleted
"""

    def project(self):
        self.write("specs/" + CAP, LIVING)
        self.change("add-restoration", DELTA)
        self.change("restrict-restoration", ProjectedState.DEPENDENT, depends=["add-restoration"])
        self.change("purge", self.PURGE, cap=self.OTHER_CAP)
        self.write("changes/purge/tasks.md", "# t\n\n## Tasks\n\n- [ ] 1. Reuse what CLUB DELETION does\n")
        self.write("changes/purge/hive-plan.log.md", "club deletion, club restoration\n")
        self.change("unrelated")

    def test_searches_for_what_the_deltas_name(self):
        self.project()
        before = self.tree()
        code, out = self.run_tool("related", "add-restoration")
        self.assertEqual(code, 0)
        self.assertEqual(self.tree(), before)
        for expected in ("capability " + CAP, "requirement 'Club deletion'", "requirement 'Club restoration'",
                         "scenario 'Owner restores an archived club'", "scenario 'Owner deletes a club'",
                         "scenario 'Owner tries to delete an active club'"):
            self.assertIn(expected, out.split("NAMED IN")[0])
        self.assertNotIn("Club archiving", out.split("NAMED IN")[0])     # not touched by the delta

    def test_new_names_of_what_is_renamed_are_searched_for(self):
        self.write("specs/" + CAP, LIVING)
        self.change("rename", "## RENAMED Requirements\n\n### Requirement: Club deletion\n**To**: Club removal\n\n"
                    "## MODIFIED Requirements\n\n### Requirement: Club deletion\n\n"
                    "#### RENAMED Scenario: Owner deletes a club\n**To**: Owner removes a club\n")
        out = self.run_tool("related", "rename")[1]
        for expected in ("requirement 'Club deletion'", "requirement 'Club removal'",
                         "scenario 'Owner deletes a club'", "scenario 'Owner removes a club'"):
            self.assertIn(expected, out)

    def test_lists_declared_structural_and_named_relations(self):
        self.project()
        out = self.run_tool("related", "add-restoration")[1]
        named, rest = out.split("NAMED IN", 1)[1].split("NOT NAMED IN")
        self.assertIn("restrict-restoration\n  depends on add-restoration", named)
        self.assertIn("specs/%s: a delta for the same capability; both change requirement 'Club restoration'" % CAP, named)
        self.assertIn("purge\n  tasks.md:5  requirement 'Club deletion'  | - [ ] 1. Reuse what CLUB DELETION does", named)
        self.assertNotIn("log.md", out)
        self.assertEqual(rest.split("\n")[1].strip(), "unrelated")
        self.assertIn("places to read, not effects", out)

    def test_prerequisite_is_listed(self):
        self.project()
        out = self.run_tool("related", "restrict-restoration")[1]
        self.assertIn("add-restoration\n  is a prerequisite of restrict-restoration", out)

    def test_same_capability_delta_is_listed_by_line_only_for_a_term(self):
        self.project()
        out = self.run_tool("related", "add-restoration")[1]
        self.assertNotIn("restrict-restoration\n  depends on add-restoration\n  specs/%s:1" % CAP, out)
        self.assertNotRegex(out, r"specs/clubs/lifecycle\.md:\d+  requirement")
        out = self.run_tool("related", "add-restoration", "--term", "member")[1]
        self.assertRegex(out, r"specs/clubs/lifecycle\.md:\d+  term 'member'")

    def test_term_finds_a_change_for_another_capability(self):
        self.project()
        self.write("changes/purge/tasks.md", "# t\n")
        out = self.run_tool("related", "add-restoration")[1]
        self.assertIn("purge", out.split("NOT NAMED IN")[1])
        out = self.run_tool("related", "add-restoration", "--term", "DELET")[1]
        self.assertRegex(out.split("NOT NAMED IN")[0], r"purge\n  specs/clubs/inactivity\.md:\d+  term 'DELET'  \| - \*\*THEN\*\* the club is deleted")

    def test_search_without_a_change(self):
        self.project()
        code, out = self.run_tool("related", "--term", "restor")
        self.assertEqual(code, 0)
        named = out.split("NAMED IN", 1)[1].split("NOT NAMED IN")[0]
        self.assertIn("add-restoration\n", named)
        self.assertIn("restrict-restoration\n", named)

    def test_nothing_to_search_for(self):
        self.project()
        code, out = self.run_tool("related")
        self.assertEqual(code, 2)
        self.assertIn("name a change, or give at least one --term", out)
        self.assertEqual(self.run_tool("related", "nope")[0], 2)

    def test_nothing_found_succeeds(self):
        self.write("specs/" + CAP, LIVING)
        self.change("add-restoration", DELTA)
        code, out = self.run_tool("related", "add-restoration")
        self.assertEqual(code, 0)
        self.assertIn("no other change", out)


class Status(Case):
    """Requirement: Status."""

    def test_reports_what_the_files_say_and_changes_nothing(self):
        self.write("specs/" + CAP, LIVING)
        self.write("ideas/some-idea/idea.md", "# Idea\n\n## What and why\nx\n\n## Open Questions\n")
        self.change("add-restoration", DELTA)
        self.write("changes/add-restoration/hive-design.log.md", "# log\n")
        self.write("changes/add-restoration/tasks.md", """# t

## Tasks

- [x] 1. First
  - Verify: test a
  - Evidence: ran on 2026-12-12, passed
- [x] 2. Second
  - Verify: test b
- [ ] 3. Third
  - Verify: test c
  - Reopened: 2026-12-12, by review
- [ ] 4. Fourth

## Findings

- Reused the existing guard.

## Open Questions

- Which order?
- And when?
""")
        self.change("restrict-restoration", ProjectedState.DEPENDENT, depends=["add-restoration"])
        self.write("changes/archive-hang.hive-fix.log.md", "# log\n")
        before = self.tree()
        code, out = self.run_tool("status")
        self.assertEqual(code, 0)
        self.assertEqual(self.tree(), before)
        for expected in ("some-idea", "Open Questions is empty", "Open Questions: None", "2 open question(s)",
                         "2 of 4 tasks ticked", "1 reopened", "1 without a Verify line",
                         "1 ticked without an Evidence line", "1 finding(s)",
                         "also changed by restrict-restoration", "depends on add-restoration",
                         "needed by  restrict-restoration", "hive-design.log.md",
                         "changes/archive-hang.hive-fix.log.md", "design.md  not there"):
            self.assertIn(expected, out)
        blocks = out.split("\nrestrict-restoration\n")
        self.assertEqual(len(blocks), 2)
        self.assertIn("  tasks.md   2 open question(s); 1 finding(s); 2 of 4 tasks ticked; 1 reopened; "
                      "1 without a Verify line; 1 ticked without an Evidence line\n", blocks[0])
        self.assertTrue(blocks[0].endswith("  logs       hive-design.log.md"))
        self.assertNotIn("tasks.md   2 open", blocks[1])
        self.assertIn("  depends on add-restoration\n", blocks[1])
        data = json.loads(self.run_tool("status", "--json")[1])
        self.assertEqual(data["ideas"], [{"name": "some-idea", "files": {"idea.md": {"open_questions": "empty",
                                                                                      "findings": 0}}, "logs": []}])
        self.assertEqual(data["activities_without_folder"], ["archive-hang.hive-fix.log.md"])
        first, second = data["changes"]
        self.assertEqual(first["files"]["tasks.md"], {
            "open_questions": 2, "findings": 1,
            "tasks": {"total": 4, "ticked": 2, "without_verify": ["4. Fourth"],
                      "ticked_without_evidence": ["2. Second"], "reopened": ["3. Third"]}})
        self.assertEqual((first["name"], first["depends_on"], first["needed_by"], first["logs"]),
                         ("add-restoration", [], ["restrict-restoration"], ["hive-design.log.md"]))
        self.assertEqual((second["name"], second["depends_on"], second["needed_by"], second["logs"]),
                         ("restrict-restoration", ["add-restoration"], [], []))
        self.assertEqual(second["files"], {"idea.md": {"open_questions": "none", "findings": 0}})
        self.assertEqual(second["deltas"], {CAP: {"problems": [], "also_changed_by": ["add-restoration"]}})

    def assertOnlyChange(self, out, name):
        """Scenario `One change`: only that change is reported, in full, and nothing of the overview."""
        data = json.loads(out)
        self.assertEqual(list(data), ["changes"], "the overview's other parts are not reported")
        self.assertEqual([c["name"] for c in data["changes"]], [name])
        return data["changes"][0]

    def two_changes(self):
        self.write("specs/" + CAP, LIVING)
        self.write("ideas/some-idea/idea.md", "# Idea\n\n## What and why\nx\n\n## Open Questions\n")
        self.change("add-restoration", DELTA)
        self.change("other", "## ADDED Requirements\n\n### Requirement: Thin\nSomething happens.\n",
                    cap="clubs/other.md")

    def test_one_change_and_json(self):
        self.two_changes()
        code, out = self.run_tool("status", "add-restoration", "--json")
        self.assertEqual(code, 0)
        change = self.assertOnlyChange(out, "add-restoration")
        self.assertEqual(change["files"], {"idea.md": {"open_questions": "none", "findings": 0}})
        self.assertEqual(change["deltas"], {CAP: {"problems": [], "also_changed_by": []}})
        self.assertEqual(self.run_tool("status", "nope")[0], 2)
        code, text = self.run_tool("status", "add-restoration")
        self.assertEqual(code, 0)
        self.assertNotIn("other", text)
        self.assertNotIn("some-idea", text)

    def test_check_of_one_change_rejects_the_overview(self):
        """Negative control: the earlier assertion held for the unfiltered overview too; this one does not."""
        self.two_changes()
        unfiltered = self.run_tool("status", "--json")[1]
        self.assertIn('"open_questions": "none"', unfiltered)   # what the test checked before
        with self.assertRaises(AssertionError):
            self.assertOnlyChange(unfiltered, "add-restoration")
        both = json.loads(unfiltered)
        with self.assertRaises(AssertionError):
            self.assertOnlyChange(json.dumps({"changes": both["changes"]}), "add-restoration")


if __name__ == "__main__":
    unittest.main()
