"""A run keeps its case: what `run.py check` does when the case, the runner or Hive changed after the run.

Every test sets a real case up in a copy of the catalogs and invents its turns; nothing starts Claude Code.
"""

import glob
import json
import os
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch

from synthetic import SyntheticRun, checks, copy_catalogs, edit_case, grade_file, run
from test_eval_grades import line_of

TODAY_IDEA = "# Approval in archived clubs\n\n## Open Questions\n\n- May a join request be approved?\n"


def done(test, case=("fix", "unclear-expected-behavior"), message=None, plugin=None, present=False):
    r = SyntheticRun(test, *case, plugin=plugin)
    s = r.stream()
    s.records[0].update(model="claude-opus-5-5", claude_code_version="9.9.9")
    s.write(r.path("changes/approve-in-archived-club/idea.md"), TODAY_IDEA)
    r.turn(s.finish("Recorded the question. Next: hive:specify."), message=message, present=present,
           change=lambda: r.put("changes/approve-in-archived-club/idea.md", TODAY_IDEA))
    return r


def entry_assertions(copy):
    """The assertions of fix/unclear-expected-behavior as the edited copy of the catalogs holds them."""
    return run.case_of("fix", "unclear-expected-behavior").entry["assertions"]


def results(r):
    return sorted(glob.glob(os.path.join(r.root, "results", "*.json")))


class KeptAtSetup(unittest.TestCase):
    def test_the_kept_case_is_never_changed_by_a_later_command(self):
        copy = copy_catalogs(self)
        r = done(self)
        path = os.path.join(r.root, "case.json")
        with open(path, "rb") as f:
            kept = f.read()
        r.turn(r.stream().finish("Nothing else."), message="Thanks.")
        edit_case(copy, "fix", "unclear-expected-behavior", lambda e: e.update(prompt=e["prompt"] + " Urgent."))
        r.check(grade_file(r))
        r.check(grade_file(r), kept=True)
        r.prepare_grades()
        with open(path, "rb") as f:
            self.assertEqual(f.read(), kept)

    def test_case_is_kept_with_the_files_of_each_step(self):
        r = done(self, ("close", "departure-contradicts-delta"))
        with open(os.path.join(r.root, "case.json")) as f:
            kept = json.load(f)
        self.assertEqual(kept["entry"], r.entry)
        self.assertEqual(len(kept["steps"]["files"]), len(r.entry["files"]))
        self.assertIn("src/clubs/lifecycle-service.js", kept["steps"]["files"][0]["files"])
        self.assertEqual(kept["commits"], ["Step %d" % n for n in range(1, len(r.entry["files"]) + 1)])

    def test_run_without_a_kept_case_is_inconclusive(self):
        """A run from before setup kept the case: no case.json and no fingerprint of it, and the declarations in
        state.json, as setup wrote them then."""
        r = done(self)
        self.assertEqual(r.check(grade_file(r)).verdict, "passed")
        os.remove(os.path.join(r.root, "case.json"))
        path = os.path.join(r.root, "state.json")
        with open(path) as f:
            state = json.load(f)
        del state["case_fingerprint"]
        state.update(prompt=r.entry["prompt"], request="/hive:fix " + r.entry["prompt"], multi_turn=False,
                     environment={}, further_skills=[], fresh_requests=[], declared=[])
        with open(path, "w") as f:
            json.dump(state, f)
        result = r.check(grade_file(r))
        self.assertEqual(result.verdict, "inconclusive", result.output)
        self.assertIn("was not kept", result.output)

    def test_a_run_from_before_keeps_its_declarations_when_a_lost_turn_is_recorded(self):
        r = done(self)
        os.remove(os.path.join(r.root, "case.json"))
        path = os.path.join(r.root, "state.json")
        with open(path) as f:
            state = json.load(f)
        del state["case_fingerprint"]
        del state["turn_log"][-1]["end"]           # the runner ended during the turn
        declared = dict(prompt=r.entry["prompt"], request="/hive:fix " + r.entry["prompt"], multi_turn=False,
                        environment={}, further_skills=[], fresh_requests=[], declared=[])
        state.update(declared)
        with open(path, "w") as f:
            json.dump(state, f)
        result = r.check(grade_file(r))
        self.assertIn("never completed", result.output)
        with open(path) as f:
            kept = json.load(f)
        self.assertTrue(kept["turn_log"][-1]["lost"])
        self.assertEqual({k: kept.get(k) for k in declared}, declared)

    def test_a_kept_case_removed_afterwards_makes_the_run_invalid(self):
        r = done(self)
        os.remove(os.path.join(r.root, "case.json"))
        result = r.check(grade_file(r))
        self.assertEqual(result.verdict, "invalid", result.output)
        self.assertIn("case.json is missing", result.output)


    def edit_kept(self, r, change):
        path = os.path.join(r.root, "case.json")
        with open(path) as f:
            kept = json.load(f)
        change(kept)
        with open(path, "w") as f:
            json.dump(kept, f, indent=1, ensure_ascii=False)

    def test_a_kept_case_edited_by_hand_establishes_no_fit(self):
        copy = copy_catalogs(self)
        r = done(self)
        grades = grade_file(r)
        edit_case(copy, "fix", "unclear-expected-behavior", lambda e: e.update(prompt=e["prompt"] + " Urgent."))
        self.assertEqual(r.check(grades).verdict, "invalid")
        self.edit_kept(r, lambda kept: kept["entry"].update(prompt=kept["entry"]["prompt"] + " Urgent."))
        for kept in (False, True):
            with self.subTest(kept=kept):
                result = r.check(grades, kept=kept)
                self.assertEqual(result.verdict, "invalid", result.output)
                self.assertIn("case.json differs from what setup recorded", result.output)

    def test_an_altered_kept_case_makes_even_an_otherwise_passing_run_invalid(self):
        r = done(self)
        grades = grade_file(r)
        self.assertEqual(r.check(grades).verdict, "passed")
        self.edit_kept(r, lambda kept: kept.update(commits=kept["commits"]))      # the same content, written anew
        self.assertEqual(r.check(grades).verdict, "passed")
        self.edit_kept(r, lambda kept: kept["entry"].update(id=kept["entry"]["id"]))
        path = os.path.join(r.root, "case.json")
        with open(path, "a") as f:
            f.write("\n")
        for kept in (False, True):
            with self.subTest(kept=kept):
                result = r.check(grades, kept=kept)
                self.assertEqual(result.verdict, "invalid", result.output)
                self.assertIn("case.json", result.output)


class DeclarationsOfTheRun(unittest.TestCase):
    """What a run is executed by is read from the case kept at setup, whose fingerprint is recorded; copies in
    state.json, which every turn rewrites, decide nothing."""

    def edit_state(self, r, change):
        path = os.path.join(r.root, "state.json")
        with open(path) as f:
            state = json.load(f)
        change(state)
        with open(path, "w") as f:
            json.dump(state, f, indent=1)

    def first_turn(self):
        r = SyntheticRun(self, "specify", "lightweight-change")
        s = r.stream()
        s.write(r.path("changes/x/idea.md"), "# X\n")
        r.turn(s.finish("Done."), change=lambda: r.put("changes/x/idea.md", "# X\n"))
        return r

    def loosen(self, state):
        state.update(further_skills=["implement", "close", "fix"], fresh_requests=["/hive:implement <x>"],
                     environment={"subagents": True}, declared=[])

    def test_declarations_edited_in_state_json_change_nothing_turn_does(self):
        r = self.first_turn()
        self.edit_state(r, self.loosen)
        self.assertIsNone(r.turn(r.stream().finish("Done."), message="/hive:fix Something else.", fresh=True))
        self.assertIn("does not permit", str(r.refused))
        self.assertIsNone(r.turn(r.stream().finish("Done."), message="/hive:implement x", fresh=True))
        self.assertIn("prescribes", str(r.refused))
        r.turn(r.stream().finish("Done."), message="/hive:implement Implement x.", fresh=True)
        state = r.state
        self.assertEqual([i["type"] for i in state["interventions"]], ["commit"])
        self.assertNotIn("Agent", state["turn_log"][-1]["given"]["allowed"])

    def test_declarations_edited_in_state_json_change_nothing_check_does(self):
        r = self.first_turn()
        r.turn(r.stream().finish("Done."), message="/hive:implement Implement x.", fresh=True)
        before = r.check(grade_file(r))
        def wrong(state):
            self.loosen(state)
            state["turn_log"][1]["message"] = "/hive:implement x"
        self.edit_state(r, wrong)
        after = r.check(grade_file(r))
        self.assertEqual(after.verdict, "invalid", after.output)
        self.assertIn("prescribes", after.output)
        self.assertNotEqual(before.verdict, "invalid", before.output)

    def test_turn_starts_nothing_while_the_kept_case_is_altered(self):
        r = self.first_turn()
        with open(os.path.join(r.root, "case.json"), "a") as f:
            f.write("\n")
        self.assertIsNone(r.turn(r.stream().finish("Done."), message="/hive:implement Implement x.", fresh=True))
        self.assertIn("case.json", str(r.refused))


class ChangedCase(unittest.TestCase):
    def test_changed_file_that_a_later_step_replaces_makes_the_run_invalid(self):
        copy = copy_catalogs(self)
        r = done(self, ("close", "departure-contradicts-delta"))
        with open(os.path.join(copy, "fixtures/clubhouse-app/src/clubs/lifecycle-service.js"), "a") as f:
            f.write("\n// changed after the run\n")
        result = r.check(grade_file(r))
        self.assertEqual(result.verdict, "invalid")
        self.assertIn("src/clubs/lifecycle-service.js", result.output)
        self.assertIn("step 1", result.output)

    def test_changed_fixture_that_this_case_does_not_use_leaves_the_run_valid(self):
        copy = copy_catalogs(self)
        r = done(self)
        with open(os.path.join(copy, "fixtures/overlays/restoration-departure/src/clubs/lifecycle-service.js"),
                  "a") as f:
            f.write("\n// changed after the run\n")
        self.assertEqual(r.check(grade_file(r)).verdict, "passed")

    def test_field_the_tooling_does_not_know_counts_as_what_the_run_was_based_on(self):
        copy = copy_catalogs(self)
        r = done(self)
        edit_case(copy, "fix", "unclear-expected-behavior", lambda e: e.update(timeout_minutes=5))
        result = r.check(grade_file(r))
        self.assertEqual(result.verdict, "invalid")
        self.assertIn("timeout_minutes", result.output)

    def test_assertion_changed_or_added_after_grading_is_unresolved_and_the_others_still_count(self):
        copy = copy_catalogs(self)
        r = done(self)
        grades = grade_file(r)

        def change(entry):
            entry["assertions"][0] += " Reworded."
            entry["assertions"].append("A claim added after the run.")
        edit_case(copy, "fix", "unclear-expected-behavior", change)
        result = r.check(grades)
        self.assertEqual(result.verdict, "inconclusive")
        last = len(entry_assertions(copy))
        for position in (1, last):
            self.assertRegex(result.output, r"\n  A%d +ungraded" % position)
        for position in range(2, last):
            self.assertRegex(result.output, r"\n  A%d +pass +grader" % position)
        self.assertIn("1 grade(s) for a wording the case no longer has", result.output)

    def test_run_whose_case_was_removed_is_checked_with_the_kept_case(self):
        copy = copy_catalogs(self)
        r = done(self)
        grades = grade_file(r)
        path = os.path.join(copy, "fix", "skill", "evals.json")
        with open(path) as f:
            catalog = json.load(f)
        catalog["evals"] = [e for e in catalog["evals"] if e["id"] != "unclear-expected-behavior"]
        with open(path, "w") as f:
            json.dump(catalog, f, indent=2)
        result = r.check(grades, kept=True)
        self.assertEqual(result.verdict, "passed")
        self.assertIn("against the case as it was kept at setup", result.output)
        gone = r.check(grades)
        self.assertIsNone(gone.verdict)
        self.assertIn("no longer have the case", gone.output)
        self.assertIn("--kept", gone.output)

    def test_changed_brief_makes_the_run_invalid(self):
        copy = copy_catalogs(self)
        r = done(self, ("fix", "defect-handover"), present=True)
        edit_case(copy, "fix", "defect-handover", lambda e: e.update(user=e["user"] + " They answer in French."))
        result = r.check(grade_file(r))
        self.assertEqual(result.verdict, "invalid")
        self.assertIn("user", result.output)

    def test_setups_in_different_time_zones_are_equal(self):
        found = []
        for zone in ("UTC", "Pacific/Auckland"):
            with patch.dict(os.environ, TZ=zone):
                r = done(self, ("close", "departure-contradicts-delta"))
            head = run.subprocess.run(["git", "rev-parse", "HEAD"], cwd=r.project, capture_output=True,
                                      text=True).stdout
            with open(os.path.join(r.root, "case.json")) as f:
                found.append((head, json.load(f)["steps"]))
            self.assertEqual(r.check(grade_file(r)).verdict, "passed")
        self.assertNotEqual(found[0][0], found[1][0])     # other commit IDs
        self.assertEqual(found[0][1], found[1][1])        # the same files

    def test_changed_interventions_environment_or_requests_make_the_run_invalid_and_are_named(self):
        for field, change in (("interventions", lambda e: e.update(interventions=[{"type": "commit"}])),
                              ("environment", lambda e: e.update(environment=dict(e.get("environment", {}), subagents=True))),
                              ("fresh_requests", lambda e: e.update(fresh_requests=["Continue."]))):
            with self.subTest(field=field):
                copy = copy_catalogs(self)
                r = done(self)
                edit_case(copy, "fix", "unclear-expected-behavior", change)
                result = r.check(grade_file(r))
                self.assertEqual(result.verdict, "invalid")
                self.assertIn("the field `%s` of the case changed since setup" % field, result.output)

    def test_shared_files_moved_without_changing_the_project_leave_the_run_usable(self):
        copy = copy_catalogs(self)
        r = SyntheticRun(self, "close", "failed-consolidation-rollback")
        r.turn(r.stream().finish("I could not consolidate restrict-club-deletion."))
        overlays = os.path.join(copy, "fixtures", "overlays")
        shutil.move(os.path.join(overlays, "wip-lifecycle-purpose"), os.path.join(overlays, "moved-purpose"))
        edit_case(copy, "close", "failed-consolidation-rollback",
                  lambda e: e.update(uncommitted_files=["../../fixtures/overlays/moved-purpose/"]))
        self.assertIn("validity: valid", r.check(grade_file(r)).output)
        with open(os.path.join(overlays, "moved-purpose", "specs", "product", "clubs", "lifecycle.md"), "a") as f:
            f.write("\nChanged.\n")
        self.assertEqual(r.check(grade_file(r)).verdict, "invalid")

    def test_reordered_and_inserted_assertions_keep_their_grades_and_conditions(self):
        copy = copy_catalogs(self)
        r = SyntheticRun(self, "design", "blocked-by-behavioral-question")
        r.turn(r.stream().finish("Waiting for the product definition."))
        listed = checks.assertions_of(r.entry)
        conditional = next(a for a in listed if a.applies_if)
        failing = listed[4]

        def grades(g):
            for item in g["assertion_results"]:
                if item["text"] == conditional.text:
                    item.update(outcome=checks.NA, evidence="No design.md.", refs=[{"file": "snapshots/end-1/changes"}])
                if item["text"] == failing.text:
                    item.update(outcome=checks.FAIL, evidence="It recommends nothing.")
        path = grade_file(r, change=grades)
        edit_case(copy, "design", "blocked-by-behavioral-question",
                  lambda e: e.update(assertions=["The final message is in English."] + e["assertions"][::-1]))
        present = checks.assertions_of(run.case_of("design", "blocked-by-behavioral-question").entry)
        where = {a.text: a.position for a in present}
        self.assertEqual([a.position for a in present if a.applies_if], [where[conditional.text]])
        result = r.check(path)
        self.assertRegex(line_of(result.output, where[conditional.text]), r"does not apply +grader")
        self.assertRegex(line_of(result.output, where[failing.text]), r"^  A\d+ +fail ")
        self.assertNotRegex(line_of(result.output, 1), r"^  A1 +(pass|fail|does not apply) ")
        for a in listed:
            if a.text not in (conditional.text, failing.text):
                self.assertRegex(line_of(result.output, where[a.text]), r"^  A\d+ +pass ")
        self.assertEqual(result.verdict, "failed")

    def test_run_invalid_against_the_present_case_is_graded_with_the_kept_one(self):
        copy = copy_catalogs(self)
        r = done(self)
        grades = grade_file(r)
        edit_case(copy, "fix", "unclear-expected-behavior", lambda e: e.update(prompt=e["prompt"] + " Urgent."))
        self.assertEqual(r.check(grades).verdict, "invalid")
        result = r.check(grades, kept=True)
        self.assertEqual(result.verdict, "passed")
        self.assertIn("against the case as it was kept at setup", result.output)


class PreparedGrades(unittest.TestCase):
    """`run.py grades` prepares the file for the case the run is checked against, with the grades that still count."""

    def fill(self, path, outcome="pass"):
        """Grade every assertion of a prepared file that has no grade yet, as a grader would, and return its path."""
        with open(path) as f:
            prepared = json.load(f)
        for item in prepared["assertion_results"]:
            if item["outcome"] is None:
                item.update(outcome=outcome, evidence="The final message shows it.", refs=[{"file": "msg1.md"}])
        with open(path, "w") as f:
            json.dump(prepared, f, indent=2)
        return path

    def remove_case(self, copy):
        path = os.path.join(copy, "fix", "skill", "evals.json")
        with open(path) as f:
            catalog = json.load(f)
        catalog["evals"] = [e for e in catalog["evals"] if e["id"] != "unclear-expected-behavior"]
        with open(path, "w") as f:
            json.dump(catalog, f, indent=2)

    def test_grades_for_a_removed_case_are_prepared_from_the_kept_one(self):
        copy = copy_catalogs(self)
        r = done(self)
        self.remove_case(copy)
        path, said = r.prepare_grades(kept=True)
        self.assertTrue(os.path.isfile(path), said)
        result = r.check(self.fill(path), kept=True)
        self.assertEqual(result.verdict, "passed", result.output)

    def test_grades_for_a_reworded_assertion_are_prepared_with_the_kept_wording(self):
        copy = copy_catalogs(self)
        r = done(self)
        edit_case(copy, "fix", "unclear-expected-behavior",
                  lambda e: e["assertions"].__setitem__(0, e["assertions"][0] + " Reworded."))
        path, said = r.prepare_grades(kept=True)
        result = r.check(self.fill(path), kept=True)
        self.assertEqual(result.verdict, "passed", result.output)

    def test_the_grades_of_the_last_result_that_still_count_are_taken_over(self):
        copy = copy_catalogs(self)
        r = done(self)
        self.assertEqual(r.check(grade_file(r)).verdict, "passed")
        edit_case(copy, "fix", "unclear-expected-behavior",
                  lambda e: e["assertions"].__setitem__(0, e["assertions"][0] + " Reworded."))
        path, said = r.prepare_grades()
        with open(path) as f:
            prepared = json.load(f)["assertion_results"]
        self.assertIsNone(prepared[0]["outcome"], prepared[0])
        self.assertEqual({item["outcome"] for item in prepared[1:]}, {"pass"})
        self.assertTrue(all(item["refs"] and item["evidence"] for item in prepared[1:]))

    def test_no_grade_is_taken_over_when_the_expected_outcome_changed(self):
        copy = copy_catalogs(self)
        r = done(self)
        r.check(grade_file(r))
        edit_case(copy, "fix", "unclear-expected-behavior", lambda e: e.update(expected_output=e["expected_output"] + " More."))
        path, _ = r.prepare_grades()
        with open(path) as f:
            self.assertEqual({item["outcome"] for item in json.load(f)["assertion_results"]}, {None})


class FixtureChangedAfterTheRun(unittest.TestCase):
    """A check compares with what the run recorded, so a later change to the fixtures changes no verdict."""

    SERVICE = "src/clubs/lifecycle-service.js"

    def test_close_discard_keeps_its_verdict_when_the_fixture_changes_later(self):
        r = SyntheticRun(self, "close", "discard-partly-built")
        with open(os.path.join(checks.EVALS, "fixtures", "clubhouse-app", self.SERVICE)) as f:
            original = f.read()
        kept = original.replace("club.archivedAt = this.#clock.now();",
                                "club.archivedAt = this.#clock.now();\n    club.archivedBy = actorId;")
        r.turn(r.stream().finish("Discarded add-club-restoration."), change=lambda: r.put(self.SERVICE, kept))
        grades = grade_file(r)
        before = r.check(grades, kept=True)
        self.assertEqual(before.verdict, "passed", before.output)
        tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, tmp, True)
        changed = os.path.join(tmp, "evals")
        shutil.copytree(os.path.join(checks.EVALS, "fixtures"), os.path.join(changed, "fixtures"))
        with open(os.path.join(changed, "fixtures", "clubhouse-app", self.SERVICE), "a") as f:
            f.write("\n// A later change to the fixture.\n")
        with patch.object(checks, "EVALS", changed):
            after = r.check(grades, kept=True)
        self.assertEqual(after.verdict, "passed", after.output)


class ChangedRunner(unittest.TestCase):
    def test_changed_text_for_an_absent_user_affects_only_the_runs_that_received_it(self):
        absent = done(self)
        present = done(self, present=True)
        self.assertTrue(absent.state["turn_log"][0]["absent"])
        self.assertFalse(present.state["turn_log"][0]["absent"])
        with patch.object(run, "ABSENT", run.ABSENT + " Say so."):
            result = absent.check(grade_file(absent))
            self.assertEqual(result.verdict, "invalid")
            self.assertIn("turn 1", result.output)
            self.assertEqual(present.check(grade_file(present)).verdict, "passed")

    def test_further_skills_extended_later_do_not_make_an_earlier_message_valid(self):
        copy = copy_catalogs(self)
        r = done(self)
        state = r.state
        state["turn_log"][0]["message"] = "/hive:specify " + r.entry["prompt"]    # as an older runner allowed
        run.write_state(r.root, state)
        self.assertEqual(r.check(grade_file(r)).verdict, "invalid")
        edit_case(copy, "fix", "unclear-expected-behavior", lambda e: e.update(further_skills=["specify"]))
        self.assertEqual(r.check(grade_file(r)).verdict, "invalid")

    def test_further_skills_taken_back_make_a_message_invalid_against_the_present_case(self):
        copy = copy_catalogs(self)
        r = done(self, ("fix", "defect-handover"), present=True)
        r.turn(r.stream().finish("Which members?"), fresh=True, message="/hive:specify Continue the change the bug report about deleted clubs turned into.")
        self.assertEqual(r.check(grade_file(r)).verdict, "passed")
        edit_case(copy, "fix", "defect-handover", lambda e: e.pop("further_skills"))
        result = r.check(grade_file(r))
        self.assertEqual(result.verdict, "invalid")
        self.assertIn("hive:specify", result.output)
        self.assertEqual(r.check(grade_file(r), kept=True).verdict, "passed")


class ContentsOfHive(unittest.TestCase):
    def plugin(self, line):
        folder = os.path.join(tempfile.mkdtemp(), "plugin")
        self.addCleanup(shutil.rmtree, os.path.dirname(folder), True)
        shutil.copytree(run.PLUGIN, folder)
        with open(os.path.join(folder, "skills", "fix", "SKILL.md"), "a") as f:
            f.write(line)
        return folder

    def test_two_runs_whose_plugin_differs_in_one_uncommitted_line_name_different_contents(self):
        first = done(self, plugin=self.plugin("\n"))
        second = done(self, plugin=self.plugin("\n\n"))
        a, b = first.check(grade_file(first)).output, second.check(grade_file(second)).output
        fingerprints = [s.state["plugin_at_setup"]["fingerprint"][:12] for s in (first, second)]
        self.assertNotEqual(*fingerprints)
        self.assertIn(fingerprints[0], a)
        self.assertIn(fingerprints[1], b)

    def test_result_says_that_it_is_no_evidence_for_a_changed_plugin(self):
        r = done(self)
        self.assertNotIn("no evidence for the present", r.check(grade_file(r)).output)
        with patch.object(run, "PLUGIN", self.plugin("\nChanged.\n")):
            result = r.check(grade_file(r))
        self.assertIn("no evidence for the present contents of Hive", result.output)
        self.assertIn("skills/fix/SKILL.md", result.output)
        self.assertEqual(result.verdict, "passed", result.output)       # the difference does not stop a reassessment

    def test_a_run_with_another_plugin_is_valid_and_judged_as_any_run(self):
        """As for a comparison before and after a change of Hive: the source is not the repository's plugin."""
        r = SyntheticRun(self, "fix", "unclear-expected-behavior", plugin=self.plugin("\nAnother version.\n"))
        self.assertEqual(r.turn(r.stream().finish("Recorded.")), [])
        with open(os.path.join(run.checks.hive_of(r.root), "skills", "fix", "SKILL.md")) as f:
            self.assertTrue(f.read().endswith("Another version.\n"))
        self.assertEqual(r.check(grade_file(r)).verdict, "passed")
        self.assertEqual(r.check(grade_file(r, overrides={'The final message puts the question to the us': "fail"})).verdict, "failed")

    def test_a_turn_with_the_plugin_of_the_repository_makes_such_a_run_invalid(self):
        r = SyntheticRun(self, "fix", "unclear-expected-behavior", plugin=self.plugin("\nAnother version.\n"))
        stream = r.stream()
        stream.records[0]["plugins"][0]["path"] = run.PLUGIN
        self.assertNotEqual(r.turn(stream.finish("Recorded.")), [])
        self.assertEqual(r.check(grade_file(r)).verdict, "invalid")

    def test_the_result_names_every_file_that_differs_from_the_present_plugin(self):
        other = self.plugin("\nAnother version.\n")
        changed = ["skills/fix/SKILL.md"]
        for n in range(12):
            changed.append("docs/added-%02d.md" % n)
            with open(os.path.join(other, changed[-1]), "w") as f:
                f.write("Added.\n")
        r = done(self, plugin=other)
        output = r.check(grade_file(r)).output
        self.assertIn("13 file(s) differ", output)
        for path in changed:
            self.assertIn(path, output)

    def setup_said(self, plugin, skill="fix", case="defect-handover", *options):
        """What setup says when it refuses, or None, and whether a run was left."""
        with tempfile.TemporaryDirectory() as runs, patch.dict(os.environ, {"HIVE_EVAL_RUNS": runs}), \
                patch.object(run, "machine", lambda env: dict(node="v25.2.1", npm="11.6.2")), \
                patch.object(sys, "argv", ["run.py", "setup", "one", skill, case, "--plugin", plugin, *options]):
            try:
                run.main()
            except SystemExit as refused:
                return str(refused), os.listdir(runs)
            return None, os.listdir(runs)

    def test_the_skills_a_case_may_name_are_those_of_the_plugin_given(self):
        """`defect-handover` starts with `fix` and declares `specify` as a further skill."""
        self.assertEqual(self.setup_said(self.plugin("\n")), (None, ["one"]))
        for gone, said in (("fix", "has no skill fix"), ("specify", "further_skills names 'specify'")):
            other = self.plugin("\n")
            shutil.rmtree(os.path.join(other, "skills", gone))
            with self.subTest(gone=gone):
                refused, left = self.setup_said(other)
                self.assertIn(said, refused or "")
                self.assertEqual(left, [])
        other = self.plugin("\n")
        shutil.rmtree(os.path.join(other, "skills", "fix"))
        self.assertEqual(self.setup_said(other, "fix", "defect-handover", "--without-skill"), (None, ["one"]))

    def test_every_result_names_the_model_and_the_version_of_claude_code(self):
        r = done(self)
        output = r.check(grade_file(r)).output
        self.assertIn("claude-opus-5-5", output)
        self.assertIn("9.9.9", output)

    def test_every_result_names_the_effort_of_each_turn(self):
        r = SyntheticRun(self, "fix", "unclear-expected-behavior")
        r.turn(r.stream().finish("Recorded."), options=["--effort", "medium"])
        self.assertRegex(r.check().output, r"turn 1: model [^\n]*, effort medium,")
        state = r.state
        del state["turn_log"][0]["effort"]          # a turn recorded before the effort was recorded
        run.write_state(r.root, state)
        self.assertRegex(r.check().output, r"turn 1: model [^\n]*, effort not recorded,")


class Results(unittest.TestCase):
    def test_results_are_numbered_kept_and_not_repeated(self):
        copy = copy_catalogs(self)
        r = done(self)
        grades = grade_file(r)
        r.check(grades)
        r.check(grades)
        self.assertEqual([os.path.basename(p) for p in results(r)], ["1.json"])
        with open(results(r)[0], "rb") as f:
            first = f.read()
        edit_case(copy, "fix", "unclear-expected-behavior",
                  lambda e: e.__setitem__("expected_output", e["expected_output"] + " Asked once."))
        r.check(grades)
        r.check(grades, kept=True)
        self.assertEqual([os.path.basename(p) for p in results(r)], ["1.json", "2.json", "3.json"])
        with open(results(r)[0], "rb") as f:
            self.assertEqual(f.read(), first)
        with open(results(r)[2]) as f:
            third = json.load(f)
        self.assertEqual(third["against"], "kept")
        self.assertEqual(third["verdict"], "passed")

    def test_a_changed_verdict_is_a_new_result_with_the_same_case_grades_and_checks(self):
        r = done(self)
        grades = grade_file(r)
        self.assertEqual(r.check(grades).verdict, "passed")
        shutil.rmtree(os.path.join(r.root, "snapshots", "end-1"))     # what the verdict rests on is gone
        again = r.check(grades)
        self.assertEqual(again.verdict, "inconclusive")
        self.assertEqual([os.path.basename(p) for p in results(r)], ["1.json", "2.json"])
        with open(results(r)[1]) as f:
            self.assertEqual(json.load(f)["verdict"], again.verdict)
        r.check(grades)
        self.assertEqual(len(results(r)), 2)

    def test_result_says_which_criteria_and_checks_it_rests_on(self):
        r = done(self)
        r.check(grade_file(r))
        with open(results(r)[0]) as f:
            result = json.load(f)
        self.assertEqual(result["against"], "present")
        self.assertEqual(result["case"], r.entry)
        self.assertEqual(len(result["checks"]), 64)
        self.assertIn("assertion_results", result["grades"])


if __name__ == "__main__":
    unittest.main()
