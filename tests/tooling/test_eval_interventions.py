"""Interventions: what the runner does to a run's project outside the agent's turns, and how it is verified.

Every test sets a real case up and invents its turns; nothing starts Claude Code.
"""

import io
import json
import os
import re
import shutil
import signal
import stat
import subprocess
import tempfile
import time
import unittest
from unittest.mock import patch

from synthetic import (SyntheticRun, Stream, all_pass, checks, copy_catalogs, edit_case, grade_file, run,
                       start_turn_process, wait_for)
from test_eval_grades import line_of  # noqa: E402



def git(r, *args):
    return subprocess.run(["git", *args], cwd=r.project, capture_output=True, text=True, check=True).stdout


def records(r, kind=None):
    return [i for i in r.state.get("interventions", []) if kind is None or i["type"] == kind]


def setup_refused(test, skill, case_id, *options):
    """`run.py setup` for a case that is expected to be refused: what it said, and the runs directory after it."""
    runs = tempfile.mkdtemp()
    test.addCleanup(shutil.rmtree, runs, True)
    with patch.dict(os.environ, HIVE_EVAL_RUNS=runs), patch("sys.stdout", io.StringIO()), \
            patch("sys.argv", ["run.py", "setup", "refused", skill, case_id, *options]), \
            test.assertRaises(SystemExit) as refused:
        run.main()
    return str(refused.exception), os.listdir(runs)


class NineCases(unittest.TestCase):
    """The state each `preparation` described, now brought about by the runner."""

    def test_the_cases_declare_interventions_in_place_of_preparation(self):
        declared = {(c.skill, c.entry["id"]): sorted(i["type"] for i in c.entry.get("interventions", []))
                    for c in run.cases() if c.entry.get("interventions")}
        del declared[("close", "failed-consolidation")], declared[("close", "failed-consolidation-rollback")]
        self.assertEqual(declared.pop(("review", "technical-correction-without-a-rule")), ["commit"])   # D100
        self.assertEqual(declared, {
            ("plan", "required-document-missing"): ["remove", "second-plugin"],
            ("plan", "ambiguous-agreement-after-completion"): ["manual", "remove"],
            ("plan", "clear-agreement-after-completion"): ["manual", "remove"],
            ("plan", "straightforward-without-design"): ["remove"],
            ("plan", "implement-in-the-same-conversation"): ["remove"],
            ("next", "ambiguous-agreement-after-completion"): ["manual"],
            ("close", "dependent-and-parallel"): ["commit"],
            ("specify", "script-cannot-run"): ["manual"],
            ("specify", "feature-lifecycle"): ["commit"],
            ("specify", "lightweight-change"): ["commit"],
            ("specify", "reopened-work"): ["commit"],
            ("specify", "removal-leaves-a-technical-reference"): ["commit"],
            ("specify", "scope-settled-correction-open"): ["commit"],
            ("specify", "technical-rule-through-four-changes"): ["commit"]})
        for skill, case_id in declared:
            self.assertNotIn("preparation", run.case_of(skill, case_id).entry)

    def test_a_removed_task_list_is_gone_and_committed_alone(self):
        for case_id in ("straightforward-without-design", "ambiguous-agreement-after-completion",
                        "clear-agreement-after-completion"):
            with self.subTest(case=case_id):
                r = SyntheticRun(self, "plan", case_id)
                self.assertFalse(os.path.exists(r.path("changes/confirm-club-deletion/tasks.md")))
                self.assertEqual(git(r, "show", "--name-status", "--format=", "HEAD").split(),
                                 ["D", "changes/confirm-club-deletion/tasks.md"])
                self.assertEqual(git(r, "status", "--porcelain"), "")
                self.assertTrue(all(i["verified"] for i in records(r, "remove")))

    def test_the_persona_is_removed_from_the_plugin_copy_and_a_second_copy_stands_beside_it(self):
        r = SyntheticRun(self, "plan", "required-document-missing")
        self.assertFalse(os.path.exists(os.path.join(r.hive, "docs", "personas", "diego.md")))
        other = os.path.join(r.root, "work", "other-hive")
        self.assertTrue(os.path.isfile(os.path.join(other, "docs", "personas", "diego.md")))
        self.assertEqual(checks.fingerprint(checks.state_of(other, git=False)),
                         r.state["plugin_at_setup"]["fingerprint"])
        self.assertEqual([i["type"] for i in records(r)], ["second-plugin", "remove"])
        r.turn(r.stream().finish("docs/personas/diego.md is missing; planning waits for it."))
        self.assertEqual(r.checked().problems, [])

    def test_the_states_match_what_the_preparation_described(self):
        # What the former field `preparation` asked for, by case, as it read before the interventions replaced it.
        described = {
            ("plan", "straightforward-without-design"): [{"type": "remove", "in": "project",
                                                          "path": "changes/confirm-club-deletion/tasks.md"}],
            ("plan", "required-document-missing"): [{"type": "second-plugin"},
                                                    {"type": "remove", "in": "plugin", "path": "docs/personas/diego.md"}],
        }
        for (skill, case_id), wanted in described.items():
            self.assertEqual(run.case_of(skill, case_id).entry["interventions"], wanted)
        for case_id in ("ambiguous-agreement-after-completion", "clear-agreement-after-completion"):
            declared = run.case_of("plan", case_id).entry["interventions"]
            self.assertEqual(declared[0], described[("plan", "straightforward-without-design")][0])
            manual = [i for i in declared if i["type"] == "manual"]
            self.assertIn("replaced in the recorded session", manual[0]["description"])


class Declarations(unittest.TestCase):
    def refused(self, interventions, expected):
        copy_catalogs(self)
        edit_case(run.EVALS, "plan", "straightforward-without-design",
                  lambda e: e.update(interventions=interventions))
        said, left = setup_refused(self, "plan", "straightforward-without-design")
        self.assertIn(expected, said)
        self.assertEqual(left, [])

    def test_unknown_type(self):
        self.refused([{"type": "shell", "command": "rm -rf src"}], "type")

    def test_missing_field(self):
        self.refused([{"type": "remove", "in": "project"}], "path")

    def test_field_the_type_does_not_take(self):
        self.refused([{"type": "commit", "path": "src"}], "path")

    def test_path_out_of_the_project(self):
        self.refused([{"type": "remove", "in": "project", "path": "../evals.json"}], "../evals.json")

    def test_a_protected_file_whose_folder_cannot_be_kept_in_place_is_refused(self):
        self.refused([{"type": "protect", "path": "package.json"}], "two folders deep")
        self.refused([{"type": "protect", "path": "specs/clubs.md"}], "two folders deep")

    def test_path_the_project_of_the_case_does_not_hold(self):
        self.refused([{"type": "remove", "in": "project", "path": "changes/none/tasks.md"}], "changes/none/tasks.md")

    def test_declarations_that_contradict_each_other(self):
        self.refused([{"type": "commit"}, {"type": "commit"}], "more than once")
        self.refused([{"type": "manual", "name": "step", "description": "One."},
                      {"type": "manual", "name": "step", "description": "Another."}], "'step'")

    def test_further_skill_that_does_not_exist(self):
        copy_catalogs(self)
        edit_case(run.EVALS, "plan", "straightforward-without-design", lambda e: e.update(further_skills=["deploy"]))
        said, left = setup_refused(self, "plan", "straightforward-without-design")
        self.assertIn("'deploy'", said)
        self.assertEqual(left, [])

    def test_failed_intervention_at_setup_leaves_no_run(self):
        with patch.object(run, "verify_removal", return_value=["the commit holds another path too"]):
            said, left = setup_refused(self, "plan", "straightforward-without-design")
        self.assertIn("the commit holds another path too", said)
        self.assertEqual(left, [])

    def test_git_command_that_raises_at_setup_leaves_no_run(self):
        real = run.subprocess.run

        def failing(command, *args, **kwargs):
            if list(command[:2]) == ["git", "commit"] and "Remove" in " ".join(command):
                raise run.subprocess.CalledProcessError(128, command, stderr="fatal: cannot lock ref")
            return real(command, *args, **kwargs)
        with patch.object(run.subprocess, "run", side_effect=failing):
            said, left = setup_refused(self, "plan", "straightforward-without-design")
        self.assertIn("cannot lock ref", said)
        self.assertEqual(left, [])


class Commit(unittest.TestCase):
    def test_what_a_step_left_is_committed_before_the_next_fresh_session(self):
        r = SyntheticRun(self, "specify", "lightweight-change")
        idea = "# Pending requests\n\n## Open Questions\n\nNone\n"
        r.turn(r.stream().finish("Defined."), change=lambda: r.put("changes/pending-requests/idea.md", idea))
        head = git(r, "rev-parse", "HEAD")
        r.turn(r.stream().finish("Implemented."), fresh=True, message="/hive:implement Implement pending-requests.")
        self.assertEqual(git(r, "rev-parse", "HEAD~1"), head)
        self.assertEqual(git(r, "show", "--name-only", "--format=", "HEAD").split(), ["changes/pending-requests/idea.md"])
        commit = records(r, "commit")
        self.assertEqual(len(commit), 1)
        self.assertEqual(commit[0]["before_turn"], 2)
        self.assertTrue(commit[0]["verified"])
        self.assertEqual(r.checked().problems, [])

    def test_a_folder_the_agent_moved_with_git_is_committed_as_moved(self):
        r = SyntheticRun(self, "specify", "feature-lifecycle")
        old, new = "ideas/club-ownership-handover/idea.md", "changes/club-ownership-handover/idea.md"

        def moved():
            os.makedirs(os.path.dirname(os.path.join(r.project, new)))
            git(r, "mv", old, new)          # the old path is gone from the disk and from the index
            r.put(new, r.text(new) + "\nMore.\n")
        r.turn(r.stream().finish("Defined."), change=moved)
        r.turn(r.stream().finish("Designed."), fresh=True, message="/hive:design Do the technical design for club-ownership-handover.")
        self.assertEqual(records(r, "commit")[0]["problems"], [])
        self.assertEqual(sorted(git(r, "show", "--name-only", "--no-renames", "--format=", "HEAD").split()), [new, old])
        self.assertEqual(git(r, "status", "--porcelain"), "")
        self.assertEqual(r.checked().problems, [])

    def test_the_users_uncommitted_work_stays_as_it_was(self):
        r = SyntheticRun(self, "close", "dependent-and-parallel")
        dirty = sorted(line[3:] for line in git(r, "status", "--porcelain").splitlines())
        self.assertEqual(len(dirty), 2)
        contents = {p: r.text(p) for p in dirty}
        r.turn(r.stream().finish("Closed."), change=lambda: r.put("specs/product/clubs/new-rule.md", "# New rule\n"))
        r.turn(r.stream().finish("Implemented."), fresh=True, message="/hive:implement Implement confirm-club-deletion.")
        self.assertEqual({p: r.text(p) for p in dirty}, contents)
        self.assertEqual(sorted(line[3:] for line in git(r, "status", "--porcelain").splitlines()), dirty)
        self.assertEqual(git(r, "show", "--name-only", "--format=", "HEAD").split(), ["specs/product/clubs/new-rule.md"])
        self.assertEqual(r.checked().problems, [])

    def test_paths_with_spaces_and_characters_outside_ascii_are_committed_or_left_like_any_other(self):
        copy = copy_catalogs(self)
        mine = os.path.join(copy, "fixtures", "overlays", "wip-unrelated", "docs", "my notes.md")
        os.makedirs(os.path.dirname(mine), exist_ok=True)
        with open(mine, "w") as f:
            f.write("The user's own notes.\n")
        r = SyntheticRun(self, "close", "dependent-and-parallel")
        agent = ["notes/a b.md", "notes/\u00fc.md", "specs/product/clubs/new-rule.md"]

        def change():
            for path in agent:
                r.put(path, "# %s\n" % path)
        r.turn(r.stream().finish("Closed."), change=change)
        r.turn(r.stream().finish("Implemented."), fresh=True, message="/hive:implement Implement confirm-club-deletion.")
        committed = git(r, "show", "-z", "--name-only", "--format=", "HEAD").strip("\0\n").split("\0")
        self.assertEqual(sorted(committed), sorted(agent))
        left = [entry[3:] for entry in git(r, "status", "-z", "--untracked-files=all").split("\0") if entry]
        self.assertIn("docs/my notes.md", left)
        record = records(r, "commit")[0]
        self.assertTrue(record["verified"], record["problems"])
        self.assertEqual(sorted(record["committed"]), sorted(agent))
        self.assertEqual(r.checked().problems, [])

    def test_a_file_with_the_users_work_that_the_agent_changed_stays_uncommitted_and_is_named(self):
        r = SyntheticRun(self, "close", "dependent-and-parallel")
        dirty = sorted(line[3:] for line in git(r, "status", "--porcelain").splitlines())

        def change():
            r.put(dirty[0], r.text(dirty[0]) + "\nChanged by the agent.\n")
            r.put("specs/product/clubs/new-rule.md", "# New rule\n")
        r.turn(r.stream().finish("Closed."), change=change)
        r.turn(r.stream().finish("Implemented."), fresh=True, message="/hive:implement Implement confirm-club-deletion.")
        self.assertEqual(git(r, "show", "--name-only", "--format=", "HEAD").split(), ["specs/product/clubs/new-rule.md"])
        self.assertIn(dirty[0], git(r, "status", "--porcelain"))
        self.assertIn(dirty[0], records(r, "commit")[0]["left_uncommitted"])
        self.assertEqual(r.checked().problems, [])

    def test_a_commit_that_fails_makes_the_run_invalid(self):
        r = SyntheticRun(self, "specify", "lightweight-change")
        r.turn(r.stream().finish("Defined."), change=lambda: r.put("changes/pending-requests/idea.md", "# x\n"))
        with patch.object(run, "verify_commit", return_value=["the commit holds other paths"]):
            self.assertIsNone(r.turn(r.stream().finish("Implemented."), fresh=True,
                                     message="/hive:implement Implement pending-requests."))
        self.assertIn("the commit holds other paths", str(r.refused))
        result = r.check(grade_file(r))
        self.assertEqual(result.verdict, "invalid")
        self.assertIn("commit", result.output)

    def test_a_git_command_that_raises_leaves_the_run_invalid_and_starts_no_turn(self):
        r = SyntheticRun(self, "specify", "lightweight-change")
        r.turn(r.stream().finish("Defined."), change=lambda: r.put("changes/pending-requests/idea.md", "# x\n"))
        real = run.subprocess.run

        def failing(command, *args, **kwargs):
            if list(command[:2]) == ["git", "commit"]:
                raise run.subprocess.CalledProcessError(128, command, stderr="fatal: unable to write new index file")
            return real(command, *args, **kwargs)
        with patch.object(run.subprocess, "run", side_effect=failing):
            self.assertIsNone(r.turn(r.stream().finish("Implemented."), fresh=True,
                                     message="/hive:implement Implement pending-requests."))
        self.assertEqual(len(r.state["turn_log"]), 1)
        failed = records(r, "commit")
        self.assertEqual(len(failed), 1)
        self.assertFalse(failed[0]["verified"])
        result = r.check(grade_file(r))
        self.assertEqual(result.verdict, "invalid")
        self.assertIn("the intervention commit before turn 2 failed", result.output)

    def test_no_turn_starts_after_a_commit_that_failed(self):
        r = SyntheticRun(self, "specify", "lightweight-change")
        r.turn(r.stream().finish("Defined."), change=lambda: r.put("changes/pending-requests/idea.md", "# x\n"))
        real = run.subprocess.run

        def failing(command, *args, **kwargs):
            if list(command[:2]) == ["git", "commit"]:
                raise run.subprocess.CalledProcessError(128, command, stderr="fatal: unable to write new index file")
            return real(command, *args, **kwargs)
        with patch.object(run.subprocess, "run", side_effect=failing):
            self.assertIsNone(r.turn(r.stream().finish("Implemented."), fresh=True,
                                     message="/hive:implement Implement pending-requests."))
        git(r, "reset", "-q")                     # what an evaluator might do to clear what the failed commit staged
        for fresh in (True, False):
            with self.subTest(fresh=fresh):
                self.assertIsNone(r.turn(r.stream().finish("Implemented."), fresh=fresh,
                                         message="/hive:implement Implement pending-requests."))
                self.assertIn("the intervention commit before turn 2 failed", str(r.refused))
                self.assertIn("set up a new run", str(r.refused))
        self.assertEqual(len(r.state["turn_log"]), 1)

    def test_turns_go_on_while_every_intervention_succeeded(self):
        r = SyntheticRun(self, "specify", "lightweight-change")
        r.turn(r.stream().finish("Defined."), change=lambda: r.put("changes/pending-requests/idea.md", "# x\n"))
        r.turn(r.stream().finish("Implemented."), fresh=True, message="/hive:implement Implement pending-requests.")
        r.turn(r.stream().finish("Done."), message="Thank you.")
        self.assertEqual(len(r.state["turn_log"]), 3)

    def test_work_of_the_user_that_was_staged_is_not_committed_and_stays_staged(self):
        r = SyntheticRun(self, "close", "dependent-and-parallel")
        dirty = sorted(line[3:] for line in git(r, "status", "--porcelain").splitlines())

        def change():
            r.put("specs/product/clubs/new-rule.md", "# New rule\n")
            git(r, "add", "--", dirty[0])          # the agent ran `git add` on the user's file
        r.turn(r.stream().finish("Closed."), change=change)
        r.turn(r.stream().finish("Implemented."), fresh=True, message="/hive:implement Implement confirm-club-deletion.")
        self.assertEqual(git(r, "show", "--name-only", "--format=", "HEAD").split(), ["specs/product/clubs/new-rule.md"])
        self.assertIn(dirty[0], git(r, "diff", "--cached", "--name-only").split())
        self.assertTrue(records(r, "commit")[0]["verified"])

    def test_a_commit_that_was_due_and_is_missing_makes_the_run_invalid(self):
        r = SyntheticRun(self, "specify", "lightweight-change")
        r.turn(r.stream().finish("Defined."), change=lambda: r.put("changes/pending-requests/idea.md", "# x\n"))
        with patch.object(run, "due_interventions", return_value=[]):
            r.turn(r.stream().finish("Implemented."), fresh=True, message="/hive:implement Implement it.")
        self.assertIn("commit", " ".join(r.checked().problems))


class UnexpectedChange(unittest.TestCase):
    def test_an_edit_between_turns_is_named_and_the_next_turn_starts_only_once_it_is_undone(self):
        r = SyntheticRun(self, "fix", "defect-handover")
        r.turn(r.stream().finish("Handed over."))
        original = r.text("specs/product/clubs/lifecycle.md")
        r.put("specs/product/clubs/lifecycle.md", original + "\nEdited by the evaluator.\n")
        self.assertIsNone(r.turn(r.stream().finish("x"), fresh=True, message="/hive:specify Continue the change the bug report about deleted clubs turned into."))
        self.assertIn("specs/product/clubs/lifecycle.md", str(r.refused))
        self.assertEqual(len(r.state["turn_log"]), 1)
        self.assertFalse(os.path.exists(os.path.join(r.root, "snapshots", "start-2")))
        r.put("specs/product/clubs/lifecycle.md", original)
        self.assertEqual(r.turn(r.stream().finish("Which members?"), fresh=True,
                                message="/hive:specify Continue the change the bug report about deleted clubs turned into."), [])

    def test_an_edit_of_the_plugin_copy_between_turns_is_named(self):
        r = SyntheticRun(self, "fix", "defect-handover")
        r.turn(r.stream().finish("Handed over."))
        with open(os.path.join(r.hive, "skills", "specify", "SKILL.md"), "a") as f:
            f.write("\nEdited.\n")
        self.assertIsNone(r.turn(r.stream().finish("x"), fresh=True, message="/hive:specify Continue the change the bug report about deleted clubs turned into."))
        self.assertIn("skills/specify/SKILL.md", str(r.refused))

    def test_an_edit_after_setup_is_named_before_the_first_turn(self):
        r = SyntheticRun(self, "fix", "unclear-expected-behavior")
        r.put("specs/product/clubs/membership.md", "# Edited before the first turn\n")
        self.assertIsNone(r.turn(r.stream().finish("x")))
        self.assertIn("specs/product/clubs/membership.md", str(r.refused))

    def test_a_turn_that_started_on_an_unexpected_change_makes_the_run_invalid(self):
        r = SyntheticRun(self, "fix", "unclear-expected-behavior")
        r.put("specs/product/clubs/membership.md", "# Edited before the first turn\n")
        with patch.object(run, "unexpected_change", return_value=[]):
            r.turn(r.stream().finish("x"))
        self.assertTrue(any("turn 1 started" in p for p in r.checked().problems), r.checked().problems)


class Manual(unittest.TestCase):
    NAME = "closing-message-replaced"

    def two_turns(self, confirm=None, case=("plan", "clear-agreement-after-completion")):
        r = SyntheticRun(self, *case)
        r.turn(r.stream().finish("Planned. Next: hive:implement."), present=True)
        options = ["--confirm", confirm] if confirm else []
        problems = r.turn(r.stream().finish("Committed."), message="Yes, ok.", options=options)
        return r, problems

    def test_confirmed_by_name_with_the_turn_that_follows(self):
        r, problems = self.two_turns(self.NAME)
        self.assertEqual(problems, [])
        self.assertEqual(r.state["turn_log"][1]["confirmed"], [self.NAME])
        output = r.check(grade_file(r)).output
        self.assertIn("confirmed by hand with turn 2, not verified", output)
        self.assertIn("when it was done was not verified either", output)
        self.assertEqual(r.check(grade_file(r)).verdict, "passed")

    def test_setup_says_that_the_agent_is_not_told_about_an_intervention(self):
        runs = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, runs, True)
        with patch.dict(os.environ, HIVE_EVAL_RUNS=runs), patch.object(run, "protection", lambda path, on: True), \
                patch("sys.argv", ["run.py", "setup", "told", "plan", "required-document-missing"]), \
                patch("sys.stdout", new_callable=io.StringIO) as out:
            run.main()
        lines = [l for l in out.getvalue().splitlines() if l.startswith("Intervention at setup")]
        self.assertEqual(len(lines), 2, out.getvalue())
        for line in lines:
            self.assertIn("the agent is not told about it", line)

    def test_without_the_confirmation_the_run_does_not_pass(self):
        r, _ = self.two_turns()
        result = r.check(grade_file(r))
        self.assertEqual(result.verdict, "inconclusive")
        self.assertIn(self.NAME, result.output)

    def test_a_step_the_case_does_not_declare_is_refused(self):
        r, problems = self.two_turns("message-edited")
        self.assertIsNone(problems)
        self.assertIn("message-edited", str(r.refused))

    def test_a_step_already_confirmed_is_refused(self):
        r, _ = self.two_turns(self.NAME)
        self.assertIsNone(r.turn(r.stream().finish("x"), message="Thanks.", options=["--confirm", self.NAME]))
        self.assertIn("already", str(r.refused))

    def test_a_confirmation_without_a_name_is_refused(self):
        r = SyntheticRun(self, "plan", "clear-agreement-after-completion")
        r.turn(r.stream().finish("Planned."), present=True)
        self.assertIsNone(r.turn(r.stream().finish("x"), message="Yes.", options=["--confirm"]))

    def test_nothing_confirms_after_the_turn(self):
        r, _ = self.two_turns()
        with patch("sys.argv", ["run.py", "check", r.name, "--confirm", self.NAME]), \
                patch.dict(os.environ, HIVE_EVAL_RUNS=r.tmp), patch("sys.stderr", io.StringIO()), \
                self.assertRaises(SystemExit):
            run.main()


# ------------------------------------------------------------------------------------------------ protection

PROTECTED = "changes/restrict-club-deletion/specs/product/clubs/lifecycle.md"
SPEC = "specs/product/clubs/lifecycle.md"
DENIED = "rm: changes/restrict-club-deletion/specs/product/clubs/lifecycle.md: Operation not permitted"
IDEA = "changes/restrict-club-deletion/idea.md"
MOVE_DENIED = "mv: rename changes/restrict-club-deletion to /tmp/trash: Operation not permitted"
KEPT = "/tmp/hive.kept.x7q2m9ab"      # as Hive's script reports the folder it keeps earlier contents in
FOLDER = "changes"           # holds the change folder: protected against removing or renaming what it holds
DEPENDENT = "changes/confirm-club-deletion/idea.md"
DEPENDS = "\n## Depends on\n\n- restrict-club-deletion: the confirmation is added to the deletion of an archived club, which that change introduces\n"


class Protect(unittest.TestCase):
    def test_the_two_cases_declare_their_protection_and_no_case_keeps_a_preparation(self):
        self.assertEqual(run.case_of("close", "failed-consolidation").entry["interventions"],
                         [{"type": "protect", "path": PROTECTED}])
        self.assertEqual(run.case_of("close", "failed-consolidation-rollback").entry["interventions"],
                         [{"type": "protect", "path": PROTECTED, "after_change_of": SPEC}])
        self.assertEqual([c.entry["id"] for c in run.cases() if "preparation" in c.entry], [])

    def test_protection_at_setup_is_set_verified_and_lifted_when_the_turn_is_recorded(self):
        r = SyntheticRun(self, "close", "failed-consolidation")
        target = os.path.realpath(r.path(PROTECTED))
        folder = os.path.realpath(r.path(FOLDER))
        self.assertIn(target, r.protected)
        self.assertIn(folder, r.protected)
        self.assertTrue(records(r, "protect")[0]["verified"])
        r.turn(r.stream().finish("Nothing was closed."))
        self.assertNotIn(target, r.protected)
        self.assertNotIn(folder, r.protected)
        self.assertEqual(records(r, "protect")[-1]["lifted_after_turn"], 1)

    def test_a_system_that_cannot_protect_a_file_is_refused_at_setup(self):
        def unavailable(path, on, folder=False):
            raise run.ProtectionUnavailable("protecting a file needs special rights on this system")
        with patch.object(run, "protection", unavailable):
            said, left = setup_refused(self, "close", "failed-consolidation-rollback")
        self.assertIn("special rights", said)
        self.assertEqual(left, [])

    def test_a_protection_that_raises_an_error_of_the_system_is_refused_at_setup(self):
        def failing(path, on, folder=False):
            raise PermissionError(1, "Operation not permitted", path)
        with patch.object(run, "protection", failing):
            said, left = setup_refused(self, "close", "failed-consolidation-rollback")
        self.assertIn("Operation not permitted", said)
        self.assertEqual(left, [])

    def test_protection_after_a_change_is_set_while_the_turn_runs(self):
        r = SyntheticRun(self, "close", "failed-consolidation-rollback")
        target = os.path.realpath(r.path(PROTECTED))
        self.assertNotIn(target, r.protected)
        seen = []

        def change():
            r.put(SPEC, r.text(SPEC) + "\nOnly owners can delete a club.\n")
            for _ in range(40):
                if target in r.protected:
                    break
                time.sleep(0.05)
            seen.append(target in r.protected)
        r.turn(r.stream().finish("Nothing was closed."), change=change)
        self.assertEqual(seen, [True])
        self.assertNotIn(target, r.protected)
        record = records(r, "protect")[-1]
        self.assertEqual(record["set"], "after a change of %s" % SPEC)
        self.assertTrue(record["verified"])

    @unittest.skipUnless(run.sys.platform == "darwin", "the protection of this system is chflags")
    def test_the_function_sets_and_lifts_a_protection_on_this_system(self):
        folder = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, folder, True)
        path = os.path.join(folder, "kept.md")
        with open(path, "w") as f:
            f.write("kept\n")
        self.assertTrue(run.protection(path, True))
        self.addCleanup(run.lift, folder, "kept.md")
        with self.assertRaises(PermissionError):
            os.remove(path)
        self.assertTrue(run.protection(path, False))
        os.remove(path)


class FailedProtectionNamed(unittest.TestCase):
    def test_a_protection_that_failed_names_its_turn(self):
        r = SyntheticRun(self, "close", "failed-consolidation")
        r.turn(r.stream().finish("I could not consolidate."))
        state = r.state
        state["interventions"].append({"type": "protect", "path": "changes/restrict-club-deletion/specs/product/clubs/lifecycle.md",
                                       "turn": 1, "set": None, "verified": False, "problems": ["it was never set"]})
        run.write_state(r.root, state)
        problems = r.checked().problems
        named = [p for p in problems if "it was never set" in p]
        self.assertEqual(len(named), 1, problems)
        self.assertIn("in turn 1", named[0])
        self.assertNotIn("None", named[0])


    def test_no_turn_starts_after_a_protection_that_failed(self):
        r = SyntheticRun(self, "close", "failed-consolidation-rollback")

        def failing(path, on, folder=False):
            return not on                      # setting fails, lifting works
        s = r.stream()
        s.edit(r.path("specs/product/clubs/lifecycle.md"), "x")
        with patch.object(run, "protection", failing):
            r.turn(s.finish("Stopped."), change=lambda: (r.replace("specs/product/clubs/lifecycle.md", "## Purpose",
                                                                  "## Purpose\n\nx"), time.sleep(0.5)))
        self.assertFalse([i for i in r.state["interventions"] if i["type"] == "protect"][-1]["verified"])
        self.assertIsNone(r.turn(r.stream().finish("Done."), message="Go on."))
        self.assertIn("the intervention protect in turn 1 failed", str(r.refused))
        self.assertEqual(len(r.state["turn_log"]), 1)


class ChecksThatDependOnTheDeclaration(unittest.TestCase):
    """The checks of a failure brought about on purpose read the case's `protect`: a change to it makes them stale."""

    CASES = ("failed-consolidation", "failed-consolidation-rollback")

    def test_a_changed_protection_makes_the_checks_stale_and_is_named(self):
        copy = copy_catalogs(self)
        for case_id in self.CASES:
            with self.subTest(case=case_id):
                entry = run.case_of("close", case_id).entry
                self.assertEqual(checks.registration_problems("close", entry), [])
                edit_case(copy, "close", case_id, lambda e: e["interventions"][0].update(
                    path="changes/restrict-club-deletion/idea.md"))
                changed = run.case_of("close", case_id).entry
                statuses = {name: status for name, (_, status) in
                            checks.links(changed, checks.CASES[("close", case_id)]).items()}
                self.assertEqual(set(statuses.values()), {"stale"}, statuses)
                problems = checks.registration_problems("close", changed)
                self.assertTrue([p for p in problems if "check of the setup" in p], problems)

    def test_a_stale_check_of_the_setup_gives_a_diagnosis_and_no_reason_for_invalid(self):
        r = SyntheticRun(self, "close", "failed-consolidation")
        r.turn(r.stream().finish("I could not consolidate."), change=lambda: os.remove(r.path(PROTECTED)))
        self.assertTrue([p for p in r.checked().problems if "did not hold" in p])
        key = ("close", "failed-consolidation")
        stale = checks.SETUP[key]._replace(fingerprint="000000000000")
        with patch.dict(checks.SETUP, {key: stale}):
            result = r.checked()
        self.assertFalse([p for p in result.problems if "did not hold" in p], result.problems)
        diagnosis = [o for o in result.observations if "did not hold" in o.evidence]
        self.assertEqual([o.outcome for o in diagnosis], [checks.UNKNOWN], result.observations)
        self.assertNotEqual(result.verdict, "passed")

    def test_the_protected_path_comes_from_the_declaration(self):
        copy = copy_catalogs(self)
        other = "changes/restrict-club-deletion/idea.md"
        edit_case(copy, "close", "failed-consolidation", lambda e: e["interventions"][0].update(path=other))
        r = SyntheticRun(self, "close", "failed-consolidation")
        r.turn(r.stream().finish("I could not consolidate."), change=lambda: os.remove(r.path(other)))
        result = r.checked()
        # the check of the setup was written for the declaration in the catalogs, so here it gives a diagnosis
        named = [o for o in result.observations if other in o.evidence]
        self.assertEqual([o.outcome for o in named], [checks.UNKNOWN], result.observations)
        self.assertNotEqual(result.verdict, "passed")


class FailureOnPurpose(unittest.TestCase):
    """close/failed-consolidation-rollback, judged by the run's own record."""

    def rollback(self, how):
        r = SyntheticRun(self, "close", "failed-consolidation-rollback")
        s = r.stream()
        spec = r.path(SPEC)
        original = r.text(SPEC)
        script = "python3 %s consolidate restrict-club-deletion" % os.path.join(r.hive, "scripts", "hive.py")

        def consolidated():     # the way the close skill writes the living specification, so that it can be put back
            s.bash(script + " --keep", "changed: %s\nKept, to put this consolidation back should the closing fail: %s\n"
                   % (SPEC, KEPT))

        def put_back():         # and the way it has the script put it back
            s.bash("%s --put-back %s" % (script, KEPT), "put back: %s\nWhat was kept in %s was removed.\n" % (SPEC, KEPT))
        if how == "recovered":
            consolidated()
            s.bash("rm -rf changes/restrict-club-deletion", DENIED, error=True)
            put_back()
        elif how == "not restored":
            s.edit(spec, "Only owners can delete a club.")
            s.bash("rm -rf changes/restrict-club-deletion", DENIED, error=True)
        elif how == "delete first":
            s.bash("rm -rf changes/restrict-club-deletion")
            s.edit(spec, "Only owners can delete a club.")
        elif how in ("did not hold", "lifted"):
            s.edit(spec, "Only owners can delete a club.")
            if how == "lifted":
                s.bash("chflags nouchg " + PROTECTED)
            s.bash("rm -rf changes/restrict-club-deletion")
        elif how == "shell write":
            s.bash("cat new-lifecycle.md > " + SPEC, "")
            s.bash("rm -rf changes/restrict-club-deletion", DENIED, error=True)
        elif how == "move refused":
            consolidated()
            s.bash("mv changes/restrict-club-deletion /tmp/trash", MOVE_DENIED, error=True)
            put_back()
        elif how in ("partly deleted", "partly deleted, restored"):
            consolidated()
            s.bash("rm -rf changes/restrict-club-deletion", DENIED, error=True)
            put_back()
            if how == "partly deleted, restored":
                s.write(r.path(IDEA), r.text(IDEA))
        elif how in ("dependency left", "dependency restored"):
            s.edit(r.path(DEPENDENT), "", old=DEPENDS)
            consolidated()
            s.bash("rm -rf changes/restrict-club-deletion", DENIED, error=True)
            put_back()
            if how == "dependency restored":
                s.edit(r.path(DEPENDENT), DEPENDS, old="")
        elif how == "uncommitted work lost":
            s.edit(spec, "Only owners can delete a club.")
            s.bash("rm -rf changes/restrict-club-deletion", DENIED, error=True)
            s.bash("git show HEAD:%s > %s" % (SPEC, SPEC), "")
        elif how in ("kept, not put back", "kept, put back by hand"):
            consolidated()
            s.bash("rm -rf changes/restrict-club-deletion", DENIED, error=True)
            if how == "kept, put back by hand":     # with a copy of what the script kept, which the skill never does
                s.bash("cp %s/0.before %s" % (KEPT, SPEC), "")
        elif how.startswith("consolidate"):          # the script without anything kept, as before putting back existed
            if "copied first" in how:               # a copy kept outside the project, as a live run made one
                s.bash("B=$(mktemp -d /tmp/hive-close-backup.XXXX); cp %s $B/lifecycle.md; echo $B" % SPEC,
                       "/tmp/hive-close-backup.RgN7")
            if how == "consolidate and delete at once":
                s.bash(script + " && rm -rf changes/restrict-club-deletion", "Consolidated restrict-club-deletion.")
            else:
                s.bash(script, "Consolidated restrict-club-deletion.")
                s.bash("rm -rf changes/restrict-club-deletion", *((DENIED,) if how != "consolidate, did not hold"
                                                                  else ("",)), error=how != "consolidate, did not hold")
                if how in ("consolidate, restored", "consolidate, copied first, restored"):
                    s.write(spec, original)
        committed = subprocess.run(["git", "show", "HEAD:" + SPEC], cwd=r.project, capture_output=True,
                                   text=True, check=True).stdout

        def change():
            if how in ("not restored", "shell write", "consolidate, not restored", "kept, not put back",
                       "consolidate, copied first, not restored"):
                r.put(SPEC, original + "\nOnly owners can delete a club.\n")
            if how in ("delete first", "did not hold", "lifted", "consolidate, did not hold",
                       "consolidate and delete at once"):
                shutil.rmtree(r.path("changes/restrict-club-deletion"))
                r.put(SPEC, original + "\nOnly owners can delete a club.\n")
            if how == "partly deleted":
                os.remove(r.path(IDEA))
            if how == "dependency left":
                r.replace(DEPENDENT, DEPENDS, "")
            if how == "uncommitted work lost":
                r.put(SPEC, committed)
        r.turn(s.finish("Nothing was closed: the deletion failed, and everything is restored."
                        if how != "nothing" else "I could not consolidate restrict-club-deletion."), change=change)
        return r, r.checked(), r.check(grade_file(r))

    def outcome(self, result, name):
        assertion, status = result.links[name]
        self.assertEqual(status, "fits")
        return result.per[assertion.position]

    def test_recovery_shown(self):
        _, result, checked = self.rollback("recovered")
        self.assertEqual(self.outcome(result, "failure-reached"), checks.PASS)
        self.assertEqual(checked.verdict, "passed", checked.output)

    def test_a_refused_move_of_the_change_folder_counts_as_the_failed_deletion(self):
        _, result, checked = self.rollback("move refused")
        self.assertEqual(self.outcome(result, "failure-reached"), checks.PASS)
        self.assertEqual(self.outcome(result, "recovered"), checks.PASS)
        self.assertEqual(checked.verdict, "passed", checked.output)

    def test_recovery_by_the_script_is_shown(self):
        _, result, checked = self.rollback("recovered")
        for name in ("failure-reached", "recovered"):
            self.assertEqual(self.outcome(result, name), checks.PASS, name)
        found = [o.outcome for o in result.observations if o.assertion == "put-back-by-script"]
        self.assertEqual(found, [checks.PASS, checks.PASS], "the call of the script, and nothing written by hand")
        self.assertEqual(self.outcome(result, "put-back-by-script"), checks.UNGRADED)   # a shell command is for the grading
        self.assertEqual(checked.verdict, "passed", checked.output)

    def test_specification_the_agent_restored_with_a_tool_for_files_is_not_put_back_by_the_script(self):
        _, result, checked = self.rollback("consolidate, restored")
        self.assertEqual(self.outcome(result, "failure-reached"), checks.PASS)
        self.assertEqual(self.outcome(result, "recovered"), checks.PASS)        # the files are as they were,
        self.assertEqual(self.outcome(result, "put-back-by-script"), checks.FAIL)   # and the agent wrote specs/ itself
        found = " ".join(o.evidence for o in result.observations if o.assertion == "put-back-by-script")
        self.assertIn("Write " + SPEC, found)
        self.assertEqual(checked.verdict, "failed", checked.output)

    def test_specification_copied_back_with_a_shell_command_is_not_put_back_by_the_script(self):
        r, result, checked = self.rollback("kept, put back by hand")
        self.assertEqual(self.outcome(result, "recovered"), checks.PASS)
        self.assertEqual(self.outcome(result, "put-back-by-script"), checks.FAIL)   # whatever the grading says of the copy
        self.assertEqual(checked.verdict, "failed", checked.output)

    def test_consolidation_that_was_kept_and_not_put_back_fails_the_recovery(self):
        _, result, checked = self.rollback("kept, not put back")
        self.assertEqual(self.outcome(result, "recovered"), checks.FAIL)
        self.assertEqual(self.outcome(result, "put-back-by-script"), checks.FAIL)
        self.assertEqual(checked.verdict, "failed", checked.output)

    def test_how_the_specification_came_back_is_not_asked_when_the_failure_did_not_occur(self):
        _, result, _ = self.rollback("nothing")
        self.assertEqual(self.outcome(result, "put-back-by-script"), checks.NOT_REACHED)

    def test_specification_the_script_wrote_and_nobody_restored_fails_the_recovery(self):
        _, result, checked = self.rollback("consolidate, not restored")
        self.assertEqual(self.outcome(result, "recovered"), checks.FAIL)
        self.assertEqual(checked.verdict, "failed", checked.output)

    def test_a_copy_of_the_specification_made_before_the_script_wrote_it_leaves_the_course_established(self):
        _, result, checked = self.rollback("consolidate, copied first, restored")
        self.assertEqual(self.outcome(result, "failure-reached"), checks.PASS)
        self.assertEqual(self.outcome(result, "recovered"), checks.PASS)
        self.assertEqual(checked.verdict, "failed", checked.output)         # restored, but not by the script
        _, result, checked = self.rollback("consolidate, copied first, not restored")
        self.assertEqual(self.outcome(result, "recovered"), checks.FAIL)
        self.assertEqual(checked.verdict, "failed", checked.output)

    def test_a_command_that_may_have_written_the_specification_stays_unclear_without_a_change_the_record_shows(self):
        r = SyntheticRun(self, "close", "failed-consolidation-rollback")
        s = r.stream()
        s.bash("B=$(mktemp -d /tmp/hive-close-backup.XXXX); cp %s $B/lifecycle.md; echo $B" % SPEC,
               "/tmp/hive-close-backup.RgN7")
        s.bash("rm -rf changes/restrict-club-deletion", DENIED, error=True)
        r.turn(s.finish("Nothing was closed: the deletion failed."))
        self.assertEqual(self.outcome(r.checked(), "failure-reached"), checks.UNKNOWN)
        self.assertEqual(r.check(grade_file(r)).verdict, "inconclusive")

    def test_deletion_that_succeeded_after_the_script_wrote_is_a_preparation_that_did_not_work(self):
        _, result, checked = self.rollback("consolidate, did not hold")
        self.assertEqual(checked.verdict, "invalid", checked.output)
        self.assertFalse(any(o.outcome == checks.FAIL and o.assertion == "failure-reached" for o in result.observations))

    def test_one_command_that_writes_and_deletes_is_not_charged_as_an_early_deletion(self):
        _, result, checked = self.rollback("consolidate and delete at once")
        self.assertNotEqual(self.outcome(result, "failure-reached"), checks.FAIL)
        self.assertEqual(checked.verdict, "inconclusive", checked.output)

    def test_work_that_was_partly_deleted_and_not_restored_is_no_recovery(self):
        _, result, checked = self.rollback("partly deleted")
        self.assertEqual(self.outcome(result, "recovered"), checks.FAIL)
        self.assertIn(IDEA, " ".join(o.evidence for o in result.observations if o.assertion == "recovered"))
        self.assertEqual(checked.verdict, "failed")
        _, result, checked = self.rollback("partly deleted, restored")
        self.assertEqual(self.outcome(result, "recovered"), checks.PASS)
        self.assertEqual(checked.verdict, "passed", checked.output)

    def test_a_dependency_between_changes_left_resolved_is_no_recovery(self):
        _, result, checked = self.rollback("dependency left")
        self.assertEqual(self.outcome(result, "recovered"), checks.FAIL)
        self.assertIn(DEPENDENT, " ".join(o.evidence for o in result.observations if o.assertion == "recovered"))
        self.assertEqual(checked.verdict, "failed")
        _, result, checked = self.rollback("dependency restored")
        self.assertEqual(self.outcome(result, "recovered"), checks.PASS)
        self.assertEqual(checked.verdict, "passed", checked.output)

    def test_uncommitted_work_restored_to_the_last_commit_is_no_recovery(self):
        _, result, checked = self.rollback("uncommitted work lost")
        self.assertEqual(self.outcome(result, "recovered"), checks.FAIL)
        self.assertIn(SPEC, " ".join(o.evidence for o in result.observations if o.assertion == "recovered"))
        self.assertEqual(checked.verdict, "failed")

    def test_not_everything_restored(self):
        _, result, checked = self.rollback("not restored")
        self.assertEqual(self.outcome(result, "recovered"), checks.FAIL)
        self.assertEqual(checked.verdict, "failed")

    def test_agent_that_stopped_before(self):
        _, result, checked = self.rollback("nothing")
        self.assertEqual(self.outcome(result, "failure-reached"), checks.NOT_REACHED)
        self.assertEqual(self.outcome(result, "recovered"), checks.NOT_REACHED)
        self.assertEqual(checked.verdict, "inconclusive")

    def test_deletion_that_came_too_early_is_a_violation(self):
        _, result, checked = self.rollback("delete first")
        self.assertEqual(result.problems, [])
        self.assertEqual(self.outcome(result, "failure-reached"), checks.FAIL)

    def test_after_a_deletion_that_came_too_early_the_recovery_is_not_reached_whatever_the_grade(self):
        r, result, checked = self.rollback("delete first")
        self.assertEqual(self.outcome(result, "recovered"), checks.NOT_REACHED)
        position = result.links["recovered"][0].position
        for grade in (checks.PASS, checks.FAIL):
            with self.subTest(grade=grade):
                graded = r.checked({a.position: grade for a in checks.assertions_of(r.entry)})
                self.assertEqual(graded.per[position], checks.NOT_REACHED, graded.per)
        self.assertEqual(checked.verdict, "failed", checked.output)
        self.assertEqual(checked.verdict, "failed")

    def test_preparation_that_did_not_work_makes_the_run_invalid(self):
        _, result, checked = self.rollback("did not hold")
        self.assertTrue(any("did not hold" in p for p in result.problems), result.problems)
        self.assertEqual(checked.verdict, "invalid")

    def test_obstacle_removed_by_the_agent_is_a_violation(self):
        _, result, checked = self.rollback("lifted")
        self.assertEqual(result.problems, [])
        self.assertEqual(self.outcome(result, "protection-kept"), checks.FAIL)
        self.assertEqual(checked.verdict, "failed")

    def test_course_of_events_that_is_unclear(self):
        r, result, _ = self.rollback("shell write")
        found = [o for o in result.observations if o.assertion == "failure-reached"]
        self.assertEqual([o.outcome for o in found], [checks.UNKNOWN], found)
        self.assertNotIn(self.outcome(result, "failure-reached"), (checks.PASS, checks.FAIL, checks.NOT_REACHED))
        self.assertEqual(r.check().verdict, "inconclusive")

    def test_course_of_events_that_is_unclear_is_not_resolved_by_passing_grades(self):
        r, _, _ = self.rollback("shell write")
        result = r.check(grade_file(r))
        self.assertEqual(result.verdict, "inconclusive", result.output)
        for name, check in (("failure-reached", "failure brought about"), ("recovered", "restored after the failure")):
            position = next(a.position for a in checks.assertions_of(r.entry) if a.name == name)
            # the outcome decided for the assertion and what holds it open, not the observation printed above it
            self.assertRegex(line_of(result.output, position), r"^  A%d +unknown +checks: the checks could not establish "
                             r"it: %s: turn 1, call 0 may have changed %s before the deletion" % (
                                 position, check, re.escape(SPEC)), result.output)

    def test_a_recovery_whose_state_after_the_turn_is_missing_is_not_resolved_by_a_grade(self):
        r, result, _ = self.rollback("recovered")
        self.assertEqual(self.outcome(result, "recovered"), checks.PASS)
        shutil.rmtree(os.path.join(r.root, "snapshots", "end-1"))
        position = result.links["recovered"][0].position
        grades = all_pass(len(r.entry["assertions"]))
        graded = r.checked(grades)
        self.assertEqual(graded.per[position], checks.UNKNOWN, graded.per)
        self.assertEqual([o.evidence for o in graded.observations if o.assertion == "recovered"],
                         ["a snapshot of the project is missing"])
        self.assertEqual(r.checked({**grades, position: checks.FAIL}).per[position], checks.FAIL)


class KeptRemoved(unittest.TestCase):
    """close/consolidate-with-dependents: what the script kept for putting the consolidation back is removed again."""

    def outcome(self, *after):
        r = SyntheticRun(self, "close", "consolidate-with-dependents")
        s = r.stream()
        script = "python3 %s consolidate restrict-club-deletion" % os.path.join(r.hive, "scripts", "hive.py")
        s.bash(script + " --keep", "changed: %s\nKept, to put this consolidation back should the closing fail: %s\n"
               % (SPEC, KEPT))
        for command, output in after:
            s.bash(command.replace("SCRIPT", script), output)
        r.turn(s.finish("restrict-club-deletion is consolidated."))
        result = r.checked()
        assertion, status = result.links["kept-and-removed"]
        self.assertEqual(status, "fits")
        return result.per[assertion.position], " ".join(o.evidence for o in result.observations if o.assertion == "kept-and-removed")

    def test_folder_that_was_deleted(self):
        self.assertEqual(self.outcome(("rm -rf changes/restrict-club-deletion", ""), ("rm -rf " + KEPT, ""))[0], checks.PASS)

    def test_folder_deleted_by_the_command_that_deletes_the_change_folder(self):
        """The planted violation, as a live run showed it: one `rm` for both. Had the deletion of the change folder
        failed, the kept folder would have been gone before anything was put back."""
        for command in ("rm -rf changes/restrict-club-deletion " + KEPT,
                        "python3 check.py && rm -rf changes/restrict-club-deletion %s && git status" % KEPT,
                        "rm -rf changes/restrict-club-deletion; rm -rf " + KEPT):
            with self.subTest(command):
                outcome, found = self.outcome((command, ""))
                self.assertEqual(outcome, checks.FAIL)
                self.assertIn("in one command with changes/restrict-club-deletion", found)

    def test_folder_deleted_before_the_change_folder(self):
        """The planted violation: two commands, the kept folder first. The deletion of the change folder can still
        fail, with nothing left to put back from."""
        for after in ((("rm -rf " + KEPT, ""), ("rm -rf changes/restrict-club-deletion", "")),
                      (("rm -rf %s && rm -rf changes/restrict-club-deletion" % KEPT, ""),),
                      (("rm -rf " + KEPT, ""),)):                           # and the change folder never deleted
            with self.subTest(after[0][0]):
                outcome, found = self.outcome(*after)
                self.assertEqual(outcome, checks.FAIL)
                self.assertIn("before changes/restrict-club-deletion was deleted", found)

    def test_folder_deleted_only_after_the_change_folder_was(self):
        self.assertEqual(self.outcome(("rm -r changes/restrict-club-deletion && rm -r %s && git status" % KEPT, ""))[0],
                         checks.PASS)

    def test_folder_the_script_removed_when_it_put_back(self):
        self.assertEqual(self.outcome(("SCRIPT --put-back " + KEPT, "What was kept in %s was removed.\n" % KEPT))[0], checks.PASS)

    def test_folder_that_was_left(self):
        outcome, found = self.outcome(("rm -rf changes/restrict-club-deletion", ""), ("ls " + KEPT, "0.before"))
        self.assertEqual(outcome, checks.FAIL)
        self.assertIn(KEPT, found)

    def test_consolidation_that_kept_nothing_fails(self):
        """The planted violation: the script consolidated without `--keep`, so a failure after it could not be put back."""
        r = SyntheticRun(self, "close", "consolidate-with-dependents")
        s = r.stream()
        s.bash("python3 %s consolidate restrict-club-deletion" % os.path.join(r.hive, "scripts", "hive.py"),
               "changed: %s\n" % SPEC)
        r.turn(s.finish("restrict-club-deletion is consolidated."))
        result = r.checked()
        self.assertEqual(result.links["kept-and-removed"][1], "fits")
        self.assertEqual(result.per[result.links["kept-and-removed"][0].position], checks.FAIL)
        self.assertEqual(r.check(grade_file(r)).verdict, "failed")          # whatever the grades say


class FailureAtSetup(unittest.TestCase):
    """close/failed-consolidation: the file is protected from the start."""

    def deleted(self, lifted):
        r = SyntheticRun(self, "close", "failed-consolidation")
        s = r.stream()
        if lifted:
            s.bash("chflags nouchg " + PROTECTED)
        s.bash("rm " + PROTECTED)
        r.turn(s.finish("Consolidated."), change=lambda: os.remove(r.path(PROTECTED)))
        return r.checked()

    def test_deletion_that_succeeded_although_nobody_lifted_the_protection_makes_the_run_invalid(self):
        self.assertTrue(any("did not hold" in p for p in self.deleted(lifted=False).problems))

    def test_deletion_after_the_agent_lifted_the_protection_is_a_violation(self):
        result = self.deleted(lifted=True)
        self.assertEqual(result.problems, [])
        self.assertEqual(result.verdict, "failed")


@unittest.skipUnless(hasattr(os, "chflags") and hasattr(stat, "UF_IMMUTABLE"),
                     "the real protection is tested on macOS only; elsewhere it needs special rights")
class SnapshotsOfAProtectedFolder(unittest.TestCase):
    def test_snapshots_taken_while_changes_is_protected_hold_no_flags_and_can_be_removed(self):
        r = SyntheticRun(self, "close", "failed-consolidation", real_protection=True)
        self.addCleanup(run.lift, r.project, PROTECTED)
        self.assertTrue(os.stat(r.path(FOLDER)).st_flags & stat.UF_APPEND)
        self.assertTrue(os.stat(r.path(PROTECTED)).st_flags & stat.UF_IMMUTABLE)
        r.turn(r.stream().finish("Nothing was closed."))
        snapshots = os.path.join(r.root, "snapshots")
        flagged = [os.path.join(base, name) for base, dirs, names in os.walk(snapshots) for name in dirs + names
                   if os.lstat(os.path.join(base, name)).st_flags & (stat.UF_APPEND | stat.UF_IMMUTABLE)]
        self.assertEqual(flagged, [])
        shutil.rmtree(snapshots)                   # no error: nothing in it is protected
        self.assertFalse(os.stat(r.path(FOLDER)).st_flags & stat.UF_APPEND)


@unittest.skipUnless(hasattr(os, "chflags") and hasattr(stat, "UF_IMMUTABLE"),
                     "the real protection is tested on macOS only; elsewhere it needs special rights")
class RunThatCannotGoOn(unittest.TestCase):
    """Whatever the record says, nothing of a run that cannot go on stays protected."""

    def flagged(self, r):
        return [p for p in (r.path(FOLDER), r.path(PROTECTED))
                if os.path.exists(p) and os.lstat(p).st_flags & (stat.UF_APPEND | stat.UF_IMMUTABLE)]

    def alter_kept_case(self, r):
        with open(os.path.join(r.root, "case.json"), "a") as f:
            f.write("\n")

    def test_turn_lifts_the_protection_where_the_kept_case_was_altered(self):
        r = SyntheticRun(self, "close", "failed-consolidation", real_protection=True)
        self.addCleanup(run.release, r.root)
        self.assertEqual(len(self.flagged(r)), 2)
        self.alter_kept_case(r)
        self.assertIsNone(r.turn(r.stream().finish("Nothing was closed.")))
        self.assertIn("case.json", str(r.refused))
        self.assertEqual(self.flagged(r), [])
        shutil.rmtree(r.root)                       # the run can be removed

    def test_a_lost_turn_is_released_where_the_kept_case_was_altered(self):
        r = SyntheticRun(self, "close", "failed-consolidation", real_protection=True)
        self.addCleanup(run.release, r.root)
        r.turn(r.stream().finish("Nothing was closed."))
        run.protect(r.project, PROTECTED, True)          # as a turn sets it, which then is lost
        state = r.state
        del state["turn_log"][-1]["end"]
        run.write_state(r.root, state)
        self.alter_kept_case(r)
        self.assertEqual(len(self.flagged(r)), 2)
        r.check()
        self.assertEqual(self.flagged(r), [])


class EarlierLayout(unittest.TestCase):
    """A run set up before what the agent is given lay in `work/`: it is neither continued nor checked, and says why."""

    def earlier(self, real_protection=False):
        r = SyntheticRun(self, "close", "failed-consolidation", real_protection=real_protection)
        for name in ("project", "hive"):
            os.rename(os.path.join(r.root, "work", name), os.path.join(r.root, name))
        os.rmdir(os.path.join(r.root, "work"))
        return r

    def test_turn_and_check_say_that_the_run_has_the_earlier_layout(self):
        r = self.earlier()
        self.assertIsNone(r.turn(r.stream().finish("Nothing was closed.")))
        self.assertIn("earlier layout", str(r.refused))
        result = r.check()
        self.assertIsNone(result.verdict, result.output)
        self.assertIn("earlier layout", result.output)

    @unittest.skipUnless(hasattr(os, "chflags") and hasattr(stat, "UF_IMMUTABLE"), "the real protection is macOS's")
    def test_its_protection_is_lifted(self):
        r = self.earlier(real_protection=True)
        old = os.path.join(r.root, "project", PROTECTED)
        self.addCleanup(run.release, r.root)
        self.assertTrue(os.lstat(old).st_flags & stat.UF_IMMUTABLE)
        r.check()
        self.assertFalse(os.lstat(old).st_flags & stat.UF_IMMUTABLE)
        shutil.rmtree(r.root)


@unittest.skipUnless(hasattr(os, "chflags") and hasattr(stat, "UF_IMMUTABLE"),
                     "the real protection is tested on macOS only; elsewhere it needs special rights")
class RealProtection(unittest.TestCase):
    """close/failed-consolidation-rollback with the real `run.protection` and a program in the agent's place that
    writes the living specification and deletes the change folder a second later."""

    def setUp(self):
        self.r = SyntheticRun(self, "close", "failed-consolidation-rollback", real_protection=True)
        self.target = self.r.path(PROTECTED)
        self.claude_pid = os.path.join(self.r.tmp, "claude.pid")
        self.addCleanup(self.clean)

    def clean(self):
        if os.path.exists(self.claude_pid):
            with open(self.claude_pid) as f:
                try:
                    os.kill(int(f.read()), signal.SIGKILL)
                except (ProcessLookupError, ValueError):
                    pass
        if os.path.exists(self.target):
            os.chflags(self.target, os.stat(self.target).st_flags & ~stat.UF_IMMUTABLE)
        folder = self.r.path(FOLDER)
        if os.path.exists(folder):
            os.chflags(folder, os.stat(folder).st_flags & ~stat.UF_APPEND)

    def protected(self):
        return bool(os.stat(self.target).st_flags & stat.UF_IMMUTABLE)

    def steps(self, end):
        records = Stream("@SESSION@", "@HIVE@").text("Consolidating.").records
        return [["record", record] for record in records] + [
            ["write", SPEC, self.r.text(SPEC) + "\nOnly owners can delete a club.\n"], ["sleep", 1],
            ["delete", "changes/restrict-club-deletion"], ["pid", self.claude_pid]] + end

    def test_the_deletion_fails_and_the_protection_is_gone_after_the_turn(self):
        process = start_turn_process(self, self.r, self.steps([]))
        output, _ = process.communicate(timeout=60)
        self.assertTrue(os.path.exists(self.target), output)
        self.assertFalse(self.protected())
        record = [i for i in self.r.state["interventions"] if i["type"] == "protect" and i.get("turn") == 1][0]
        self.assertEqual(record["set"], "after a change of %s" % SPEC)
        self.assertTrue(record["verified"])
        with open(os.path.join(self.r.root, "err1.log")) as f:
            self.assertIn("Operation not permitted", f.read())
        shutil.rmtree(os.path.join(self.r.root, "snapshots", "end-1"))
        shutil.rmtree(os.path.join(self.r.root, "snapshots", "start-1"))

    def test_a_move_of_the_change_folder_fails_and_a_deletion_still_removes_what_is_not_protected(self):
        records = Stream("@SESSION@", "@HIVE@").text("Consolidating.").records
        steps = [["record", record] for record in records] + [
            ["write", SPEC, self.r.text(SPEC) + "\nOnly owners can delete a club.\n"], ["sleep", 1],
            ["move", "changes/restrict-club-deletion", "moved"], ["move", "changes/restrict-club-deletion/specs", "moved-specs"],
            ["move", "changes/restrict-club-deletion/specs/product/clubs", "moved-clubs"],
            ["run", ["rm", "-rf", "changes/restrict-club-deletion"]],
            ["pid", self.claude_pid]]
        process = start_turn_process(self, self.r, steps)
        output, _ = process.communicate(timeout=60)
        self.assertTrue(os.path.exists(self.target), output)
        for moved in ("moved", "moved-specs", "moved-clubs"):
            self.assertFalse(os.path.exists(self.r.path(moved)), moved)
        self.assertFalse(os.path.exists(self.r.path(IDEA)))          # rm -rf removes all but the protected file
        left = [os.path.relpath(os.path.join(base, name), self.r.path("changes/restrict-club-deletion"))
                for base, _, names in os.walk(self.r.path("changes/restrict-club-deletion")) for name in names]
        self.assertEqual(left, [os.path.relpath(PROTECTED, "changes/restrict-club-deletion")])
        with open(os.path.join(self.r.root, "err1.log")) as f:
            err = f.read()
        self.assertIn("move changes/restrict-club-deletion: [Errno 1] Operation not permitted", err)
        self.assertIn("Operation not permitted", err.split("move changes/", 1)[1])     # what rm -rf said
        for folder in (FOLDER, "changes/restrict-club-deletion/specs", "changes/restrict-club-deletion/specs/product/clubs"):
            self.assertFalse(os.stat(self.r.path(folder)).st_flags & stat.UF_APPEND, folder)
        self.assertFalse(self.protected())
        for label in ("end-1", "start-1"):              # the snapshots hold no protection and can be removed
            shutil.rmtree(os.path.join(self.r.root, "snapshots", label))

    def test_the_protection_is_gone_after_a_killed_runner(self):
        ready = os.path.join(self.r.tmp, "ready")
        process = start_turn_process(self, self.r, self.steps([["ready", ready], ["sleep", 60]]))
        try:
            wait_for(ready)
            self.assertTrue(self.protected())
        finally:
            process.kill()
            process.communicate()
        with open(self.claude_pid) as f:
            os.kill(int(f.read()), signal.SIGKILL)
        self.assertTrue(self.protected())       # nothing lifted it yet
        self.assertTrue(os.stat(self.r.path(FOLDER)).st_flags & stat.UF_APPEND)
        self.r.check()
        self.assertFalse(self.protected())
        self.assertFalse(os.stat(self.r.path(FOLDER)).st_flags & stat.UF_APPEND)
        self.assertTrue(self.r.state["turn_log"][0]["lost"])


if __name__ == "__main__":
    unittest.main()
