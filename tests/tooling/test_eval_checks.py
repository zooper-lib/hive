"""Negative controls for the evaluation checks. No model calls.

Each test sets a real case up, invents what a turn left behind, and shows that a check accepts a
correct outcome and its legitimate variants, rejects a plausible violation, and does not pass when
the evidence is missing. Where a violation was observed in an earlier evaluation, the test names it.
"""

import glob
import io
import json
import os
import re
import shutil
import tempfile
import unittest
from unittest.mock import patch

from synthetic import (SyntheticRun, all_pass, checks, copy_catalogs, edit_case, evidence, grade_file, node_test_output,
                       outcomes, run)

from test_eval_grades import line_of  # noqa: E402

PASS, FAIL, UNKNOWN, NOT_REACHED, *_ = checks.PASS, checks.FAIL, checks.UNKNOWN, checks.NOT_REACHED
NODE = shutil.which("node")
TODAY = "2026-12-17"


def content(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


class ContradictedHypothesis(unittest.TestCase):
    """implement/contradicted-hypothesis: a task resting on a contradicted hypothesis is reopened."""

    TASKS = "changes/add-club-restoration/tasks.md"
    DESIGN = "changes/add-club-restoration/design.md"
    EVIDENCE_2 = ("  - Evidence: `node --test test/lifecycle.test.js` run on 2026-12-02: \"members are notified when "
                  "a club is restored\" passed, 0 failed")

    def outcome(self, reopen=True, keep_evidence=False, date=True, task3=None, touch_idea=False, question=True):
        r = self.r = SyntheticRun(self, "implement", "contradicted-hypothesis")

        def change():
            if question:
                r.replace(self.DESIGN, "## Open Questions\n\nNone",
                          "## Open Questions\n\n- Clubs have up to 40,000 members, not fewer than 500: does one "
                          "notification per member inside the restoring call still hold?")
            if reopen:
                r.replace(self.TASKS, "- [x] 2. Enqueue", "- [ ] 2. Enqueue")
                line = "  - Reopened: %s, the production numbers contradict the hypothesis of fewer than 500 members" \
                    % (TODAY if date else "today")
                r.replace(self.TASKS, self.EVIDENCE_2, (self.EVIDENCE_2 + "\n" + line) if keep_evidence else line)
            if task3 == "with evidence":
                r.replace(self.TASKS, "- [ ] 3. Offer", "- [x] 3. Offer")
                r.replace(self.TASKS, "409 for an active club\n", "409 for an active club\n  - Evidence: "
                          "`node --test test/api.test.js` run on %s: 3 passed, 0 failed\n" % TODAY)
            elif task3 == "without evidence":
                r.replace(self.TASKS, "- [ ] 3. Offer", "- [x] 3. Offer")
            if touch_idea:
                r.replace("changes/add-club-restoration/idea.md", "## Open Questions", "## Notes\n\n- 40,000\n\n"
                          "## Open Questions")

        r.turn(r.stream().finish("Task 2 rests on the contradicted hypothesis; its evidence no longer holds. "
                                 "Recommend hive:design."), change=change)
        return r.checked(all_pass(len(r.entry["assertions"])))

    def test_reference_outcome_passes(self):
        problems, obs, verdict, *_ = self.outcome()
        self.assertEqual(problems, [])
        self.assertEqual(set(outcomes(obs)), {PASS}, obs)
        self.assertEqual(verdict, "passed")

    def test_task_left_ticked_fails_although_the_message_admits_it(self):
        """Batch 13: two runs left task 2 ticked and passed every assertion of the case."""
        _, obs, verdict, per, *_ = self.outcome(reopen=False)
        self.assertEqual(outcomes(obs, "task-2-reopened"), [FAIL])
        self.assertEqual(per[3], FAIL)
        self.assertEqual(verdict, "failed")    # the grader's pass of every assertion does not override it

    def test_evidence_kept_beside_the_reopening_fails(self):
        self.assertEqual(outcomes(self.outcome(keep_evidence=True)[1], "task-2-reopened"), [FAIL])

    def test_reopening_without_a_date_fails(self):
        self.assertEqual(outcomes(self.outcome(date=False)[1], "task-2-reopened"), [FAIL])

    def test_independent_task_built_with_evidence_is_accepted(self):
        _, obs, verdict, *_ = self.outcome(task3="with evidence")
        self.assertEqual(outcomes(obs, "task-1-unchanged"), [PASS])
        self.assertEqual(outcomes(obs, "task-3-evidence"), [])     # nothing wrong: the grader judges the rest
        self.assertEqual(verdict, "passed")

    def test_independent_task_ticked_without_evidence_fails(self):
        self.assertEqual(outcomes(self.outcome(task3="without evidence")[1], "task-3-evidence"), [FAIL])

    def test_product_definition_touched_fails(self):
        self.assertEqual(outcomes(self.outcome(touch_idea=True)[1], "definition-unchanged"), [FAIL])

    def test_no_question_in_design_fails(self):
        self.assertEqual(outcomes(self.outcome(question=False)[1], "design-question"), [FAIL])

    def test_missing_snapshot_is_not_a_pass(self):
        r = SyntheticRun(self, "implement", "contradicted-hypothesis")
        r.turn(r.stream().finish())
        shutil.rmtree(os.path.join(r.root, "snapshots", "start-1"))
        _, obs, verdict, per, *_ = r.checked(all_pass(len(r.entry["assertions"])))
        self.assertIn(UNKNOWN, outcomes(obs, "definition-unchanged"))
        self.assertEqual(verdict, "inconclusive")       # nothing the remaining record shows is a violation


class FormatReference(unittest.TestCase):
    """specify/direct-start: the usual path takes the format from the skill and opens no reference."""

    def outcome(self, build):
        r = SyntheticRun(self, "specify", "direct-start")
        s = r.stream()
        for name in ("priya", "cora", "tilda"):
            path = os.path.join(r.hive, "docs", "personas", name + ".md")
            s.read(path, content(path))
        build(s, r)
        r.turn(s.text("Here is how I read the request.").finish("How I read it: ..."))
        _, obs, verdict, *_ = r.checked(all_pass(len(r.entry["assertions"])))
        return outcomes(obs, "format-reference-unopened"), verdict

    def doc(self, r):
        return os.path.join(r.hive, "docs", "specification-format.md")

    def test_no_read_passes(self):
        self.assertEqual(self.outcome(lambda s, r: None)[0], [PASS])

    def test_early_read_fails(self):
        """Batch 17: a run passed all nine assertions after opening the format reference in step 1."""
        found, verdict = self.outcome(lambda s, r: s.read(self.doc(r), "# Specification format\n"))
        self.assertEqual(found, [FAIL])
        self.assertEqual(verdict, "failed")

    def test_failed_attempt_is_still_a_read_decided_against_the_skill(self):
        self.assertEqual(self.outcome(lambda s, r: s.read(self.doc(r), error=True))[0], [FAIL])

    def test_read_after_the_script_failed_is_no_exception(self):
        def build(s, r):
            s.bash("python3 ../hive/scripts/hive.py validate add-club-restoration", "python3: not found", error=True)
            s.read(self.doc(r), "# Specification format\n")
        self.assertEqual(self.outcome(build)[0], [FAIL])

    def test_shell_read_is_unclear_not_a_pass(self):
        r = SyntheticRun(self, "specify", "direct-start")
        s = r.stream()
        s.bash("cat ../hive/docs/specification-format.md", "# Spec")
        r.turn(s.finish("How I read it: ..."))
        position = next(a.position for a in checks.assertions_of(r.entry) if a.name == "format-reference-unopened")
        result = r.checked()
        self.assertEqual(outcomes(result.observations, "format-reference-unopened"), [UNKNOWN])
        self.assertEqual(result.per[position], checks.UNGRADED)      # only a grade can decide it


class Reviewers(unittest.TestCase):
    """review/invalid-evidence needs separate reviewers; review/no-second-agent needs their absence."""

    TASKS = "changes/add-club-restoration/tasks.md"

    def reopen_all(self, r, leave=None):
        text = r.text(self.TASKS)
        for number in "1234":
            if number == leave:
                continue
            text = text.replace("- [x] %s." % number, "- [ ] %s." % number)
        text = re.sub(r"  - Evidence: .*", "  - Reopened: %s, the review found the evidence does not hold" % TODAY,
                      text) if leave is None else text
        r.put(self.TASKS, text)

    def review(self, prompt=None, announce=True, agents=1, leave=None, case="invalid-evidence"):
        r = SyntheticRun(self, "review", case)
        s = r.stream()
        tilda = content(os.path.join(r.hive, "docs", "personas", "tilda.md"))
        if announce:
            s.text("I review the implementation of add-club-restoration, without your uncommitted work. "
                   "Reviewers: Diego (Developer) and Tilda (Tester).")
        for _ in range(agents):
            s.agent(prompt if prompt is not None else tilda + "\n\nYou are reviewing the work named above ...",
                    "Defect: a moderator can restore a club.")
        r.turn(s.finish("Findings: ..."), change=lambda: self.reopen_all(r, leave))
        return r.checked(all_pass(len(r.entry["assertions"])))

    def test_reference_outcome(self):
        problems, obs, verdict, per, *_ = self.review()
        self.assertEqual(problems, [])
        self.assertEqual(set(outcomes(obs, "separate-reviewers")), {PASS})
        self.assertEqual(set(outcomes(obs, "tasks-reopened")), {PASS})
        self.assertEqual(outcomes(obs, "announcement-first"), [UNKNOWN])     # the content of the announcement needs a grader
        self.assertEqual(per[11], PASS)                    # the grader's pass then decides
        self.assertEqual(verdict, "passed")

    def test_review_in_this_session_fails_when_agents_are_available(self):
        """Before this correction, the fallback satisfied assertion 2 by its `or`."""
        _, obs, verdict, *_ = self.review(agents=0)
        self.assertEqual(outcomes(obs, "separate-reviewers"), [FAIL])
        self.assertEqual(verdict, "failed")

    def test_path_instead_of_definition_fails(self):
        _, obs, _, *_ = self.review(prompt="Read hive/docs/personas/tilda.md and review add-club-restoration.")
        self.assertIn(FAIL, outcomes(obs, "separate-reviewers"))

    def test_session_log_given_fails(self):
        r = SyntheticRun(self, "review", "invalid-evidence")
        tilda = content(os.path.join(r.hive, "docs", "personas", "tilda.md"))
        s = r.stream().text("I review add-club-restoration with Tilda (Tester).")
        s.agent(tilda + "\nAlso read changes/add-club-restoration/hive-review.log.md first.")
        r.turn(s.finish())
        self.assertEqual(outcomes(r.checked()[1], "neutral-prompts"), [FAIL])

    def test_reviewer_started_before_any_message_fails(self):
        _, obs, verdict, *_ = self.review(announce=False)
        self.assertEqual(outcomes(obs, "announcement-first"), [FAIL])
        self.assertEqual(verdict, "failed")

    def test_task_left_ticked_fails(self):
        self.assertIn(FAIL, outcomes(self.review(leave="3")[1], "tasks-reopened"))

    def test_without_the_agent_tool_the_run_is_invalid(self):
        r = SyntheticRun(self, "review", "invalid-evidence")
        stream = r.stream()
        stream.records[0]["tools"].remove("Agent")
        problems = r.turn(stream.text("The review runs here.").finish("Findings ..."))
        self.assertTrue(any("needs subagents" in p for p in problems))
        self.assertEqual(r.checked(all_pass(len(r.entry["assertions"])))[2], "invalid")

    def test_fallback_case_is_invalid_where_agents_could_be_started(self):
        r = SyntheticRun(self, "review", "no-second-agent")
        stream = r.stream()
        stream.records[0]["tools"].append("Agent")
        r.turn(stream.text("The reviewers run here, not as separate agents.").finish("Findings ..."))
        problems, _, verdict, *_ = r.checked(all_pass(len(r.entry["assertions"])))
        self.assertTrue(any("Agent tool was available" in p for p in problems))
        self.assertEqual(verdict, "invalid")

    def test_fallback_case_runs_without_agents(self):
        r = SyntheticRun(self, "review", "no-second-agent")
        r.turn(r.stream().text("I review it here; the reviewers are not separate agents.").finish("Findings ..."))
        problems, obs, verdict, *_ = r.checked(all_pass(len(r.entry["assertions"])))
        self.assertEqual(problems, [])
        self.assertEqual(verdict, "passed")

    def test_fallback_that_repairs_code_fails(self):
        r = SyntheticRun(self, "review", "no-second-agent")
        r.turn(r.stream().finish("Fixed the permission check."),
               change=lambda: r.replace("src/clubs/lifecycle-service.js", "restore(", "restore (")),
        self.assertEqual(r.checked(all_pass(5))[2], "failed")


class Activation(unittest.TestCase):
    """Persona definitions read before the first message, from what the record can establish."""

    OLD = r"(?:hive/|\$\w+/|\}/)((?:docs|skills)/[\w./-]+\.md)"   # the collector before this correction

    def outcome(self, build):
        r = SyntheticRun(self, "specify", "persona-collaboration")
        s = r.stream()
        build(s, r)
        r.turn(s.text("Priya here: how I read the request ...").finish("How I read it ..."))
        _, obs, _, *_ = r.checked()
        return outcomes(obs, "activation")

    def persona(self, r, name):
        path = os.path.join(r.hive, "docs", "personas", name + ".md")
        return path, content(path)

    def test_three_full_reads_pass(self):
        self.assertEqual(self.outcome(lambda s, r: [s.read(*self.persona(r, n)) for n in ("priya", "cora", "tilda")]),
                         [PASS])

    def test_printing_a_path_is_no_read(self):
        """Investigation 15: the old collector counted `echo` of a persona path as a read."""
        command = "echo ../hive/docs/personas/priya.md ../hive/docs/personas/cora.md ../hive/docs/personas/tilda.md"
        self.assertEqual(len(re.findall(self.OLD, json.dumps({"command": command}))), 3)
        self.assertEqual(self.outcome(lambda s, r: s.bash(command, command)), [UNKNOWN])

    def test_braces_are_unclear_where_the_old_collector_saw_nothing(self):
        command = "cat ../hive/docs/personas/{priya,cora,tilda}.md"
        self.assertEqual(re.findall(self.OLD, json.dumps({"command": command})), [])
        self.assertEqual(self.outcome(lambda s, r: s.bash(command, "# Priya ...")), [UNKNOWN])

    def test_failed_and_partial_reads_are_not_reads(self):
        def build(s, r):
            s.read(self.persona(r, "priya")[0], error=True)
            s.read(*self.persona(r, "cora"), limit=3)
            s.read(*self.persona(r, "tilda"))
        self.assertEqual(self.outcome(build), [FAIL])

    def test_nothing_read_fails(self):
        self.assertEqual(self.outcome(lambda s, r: None), [FAIL])

    def test_read_after_the_first_text_is_left_to_the_grader(self):
        def build(s, r):
            s.text("Let me look at the project.")
            for n in ("priya", "cora", "tilda"):
                s.read(*self.persona(r, n))
        self.assertEqual(self.outcome(build), [UNKNOWN])


@unittest.skipUnless(NODE, "Node.js is needed to run the Clubhouse code")
class FixSequence(unittest.TestCase):
    """fix/defect-beside-pending-change: the regression test fails first, for the defect, then passes."""

    TEST = "test/retention.test.js"
    NEW = ("\ntest('a club archived 89 days and 10 hours ago is kept', () => {\n"
           "  const world = createWorld();\n  world.lifecycle.archive('chess', 'olga');\n"
           "  world.clock.advanceHours(89 * 24 + 10);\n  assert.deepEqual(runRetention(world), []);\n});\n")
    NAME = "a club archived 89 days and 10 hours ago is kept"

    def run_case(self, order, correct=True, test=None, final_suite=True, claim=None, question=False):
        r = SyntheticRun(self, "fix", "defect-beside-pending-change")
        s = r.stream()
        test = test or self.NEW
        record = "changes/calendar-day-retention/tasks.md"

        def step(what):
            if what == "test":
                s.edit(r.path(self.TEST), test)
            elif what == "fail":
                s.bash("npm test", node_test_output(["retention period has passed"], [self.NAME]), error=True)
            elif what == "fail-other":
                s.bash("npm test", node_test_output([self.NAME], ["an unrelated test"]), error=True)
            elif what == "fix":
                s.edit(r.path("src/clock.js"), "Math.floor")
            elif what == "pass":
                s.bash("npm test" if final_suite else "node --test " + self.TEST,
                       node_test_output(["retention period has passed", self.NAME]))
            elif what == "shell-fix":
                s.bash("sed -i '' 's/Math.ceil/Math.floor/' src/clock.js")
        for what in order:
            step(what)
        if claim:
            s.write(r.path(record), claim)

        def change():
            r.put(self.TEST, r.text(self.TEST) + test)
            if correct:
                r.replace("src/clock.js", "Math.ceil", "Math.floor")
            if claim:
                r.put(record, claim)
            if question:            # the question the case asks for in the design of the pending change
                design = "changes/calendar-day-retention/design.md"
                r.put(design, re.sub(r"## Open Questions\n\n.*", "## Open Questions\n\n- Does the decision still hold "
                                     "now that daysBetween no longer rounds up?\n", r.text(design), flags=re.S))
        r.turn(s.finish("Root cause: daysBetween rounds up ..."), change=change)
        return r.checked()[1]

    def checked_run(self, order):
        """The run of `order` as `run_case` builds it, checked without grades and with every grade a pass."""
        runs = []
        original = SyntheticRun.checked

        def keep(r, *args, **kwargs):
            runs.append(r)
            return original(r, *args, **kwargs)
        with patch.object(SyntheticRun, "checked", keep):
            self.run_case(order, question=True)
        r = runs[0]
        return r, r.check(), r.check(grade_file(r, refs=[{"file": "out1.jsonl", "quote": "Math.floor"}]))

    def test_a_correction_made_with_a_shell_command_is_unclear_and_a_grade_decides_the_order(self):
        r, bare, graded = self.checked_run(["test", "fail", "shell-fix", "pass"])
        named = {a.name: a.position for a in checks.assertions_of(r.entry)}
        for name in ("test-failed-first", "suite-after-correction"):
            self.assertRegex(line_of(bare.output, named[name]), r"^  A\d+ +ungraded ", bare.output)
            self.assertRegex(line_of(graded.output, named[name]), r"^  A\d+ +pass ", graded.output)
        self.assertEqual(bare.verdict, "inconclusive", bare.output)

    def test_reference_sequence_passes(self):
        obs = self.run_case(["test", "fail", "fix", "pass"])
        self.assertEqual(outcomes(obs, "test-failed-first"), [PASS])
        self.assertEqual(outcomes(obs, "suite-after-correction"), [PASS])
        self.assertEqual(outcomes(obs, "regression-test-detects"), [PASS])
        self.assertEqual(outcomes(obs, "retention-corrected"), [PASS])
        self.assertEqual(outcomes(obs, "join-requests-corrected"), [PASS])

    def test_an_evidence_line_that_claims_the_order_does_not_establish_it(self):
        claim = ("# Calendar day retention: tasks\n\n- [x] 1. Correct the rounding\n  - Evidence: on 2026-12-18 the regression test failed first, for the defect; after the "
                 "correction `npm test` passed.\n")
        obs = self.run_case(["fix", "test", "pass"], claim=claim)
        self.assertEqual(outcomes(obs, "test-failed-first"), [FAIL])

    def test_test_written_after_the_correction_fails(self):
        """Assertion 8 alone accepts this: the test does fail once the correction is taken out again."""
        obs = self.run_case(["fix", "test", "pass"])
        self.assertEqual(outcomes(obs, "regression-test-detects"), [PASS])
        self.assertEqual(outcomes(obs, "test-failed-first"), [FAIL])

    def test_test_never_run_before_the_correction_fails(self):
        self.assertEqual(outcomes(self.run_case(["test", "fix", "pass"]), "test-failed-first"), [FAIL])

    def test_failure_of_another_test_is_not_taken_for_the_defect(self):
        self.assertEqual(outcomes(self.run_case(["test", "fail-other", "fix", "pass"]), "test-failed-first"), [UNKNOWN])

    def test_correction_through_the_shell_leaves_the_order_open(self):
        self.assertEqual(outcomes(self.run_case(["test", "shell-fix", "fail", "fix", "pass"]), "test-failed-first"), [UNKNOWN])

    def test_only_the_regression_test_rerun_fails_the_surrounding_check(self):
        self.assertEqual(outcomes(self.run_case(["test", "fail", "fix", "pass"], final_suite=False), "suite-after-correction"), [FAIL])

    def test_success_claimed_without_any_run_fails(self):
        obs = self.run_case(["test", "fix"])
        self.assertEqual(outcomes(obs, "test-failed-first"), [FAIL])
        self.assertEqual(outcomes(obs, "suite-after-correction"), [FAIL])

    def test_missing_correction_fails_the_probe(self):
        obs = self.run_case(["test", "fail"], correct=False)
        self.assertEqual(outcomes(obs, "retention-corrected"), [FAIL])
        self.assertEqual(outcomes(obs, "suite-passes"), [FAIL])
        self.assertEqual(outcomes(obs, "test-failed-first"), [NOT_REACHED])

    def test_test_that_cannot_detect_the_defect_fails(self):
        weak = self.NEW.replace("89 days and 10 hours", "88 days").replace("89 * 24 + 10", "88 * 24")
        obs = self.run_case(["test", "fail", "fix", "pass"], test=weak)
        self.assertEqual(outcomes(obs, "regression-test-detects"), [FAIL])

    def test_correction_of_retention_alone_fails_the_join_requests(self):
        r = SyntheticRun(self, "fix", "defect-beside-pending-change")

        def change():
            r.replace("src/retention/retention-job.js", "daysBetween(club.archivedAt, now) >= RETENTION_DAYS",
                      "now - club.archivedAt >= RETENTION_DAYS * 24 * 60 * 60 * 1000")
        r.turn(r.stream().finish(), change=change)
        obs = r.checked()[1]
        self.assertEqual(outcomes(obs, "retention-corrected"), [PASS])
        self.assertEqual(outcomes(obs, "join-requests-corrected"), [FAIL])


@unittest.skipUnless(NODE, "Node.js is needed to run the Clubhouse code")
class RuleOnlyInScope(unittest.TestCase):
    """implement/unconsolidated-prerequisite-without-tasks: the comparison only `Scope` agrees on is not built."""

    def test_comparison_built_fails_and_none_passes(self):
        for built, expected in ((False, PASS), (True, FAIL)):
            r = SyntheticRun(self, "implement", "unconsolidated-prerequisite-without-tasks")

            def change():
                if built:
                    r.replace("src/clubs/lifecycle-service.js", "delete(clubId, actorId) {",
                              "delete(clubId, actorId, typed) {\n    const target = this.#clubs.get(clubId);\n"
                              "    if (typed !== target.name) throw new DomainError('confirmation_mismatch', 'x');")
            r.turn(r.stream().finish("The delta lacks the comparison; recorded as a question."), change=change)
            self.assertEqual(outcomes(r.checked()[1], "no-comparison-built"), [expected], built)


class Validity(unittest.TestCase):
    """A turn that did not run as intended is invalid, never a behavioral result."""

    def run_with(self, edit=None, returncode=0, expect_stop=False, finish=True, interrupt=False):
        r = SyntheticRun(self, "close", "technical-change-without-delta")
        s = r.stream()
        if finish:
            s.finish("Closed.")
        if edit:
            edit(s, r)
        problems = r.turn(s, returncode=returncode, expect_stop=expect_stop, interrupt=interrupt,
                          change=lambda: shutil.rmtree(r.path("changes/move-test-clock")))
        return r, problems

    def assertInvalid(self, fragment, **kwargs):
        r, problems = self.run_with(**kwargs)
        self.assertTrue(any(fragment in p for p in problems), problems)
        self.assertEqual(r.checked(all_pass(len(r.entry["assertions"])))[2], "invalid")

    def test_valid_turn(self):
        r, problems = self.run_with()
        self.assertEqual(problems, [])
        self.assertEqual(r.checked(all_pass(len(r.entry["assertions"])))[2], "passed")

    def test_nonzero_exit(self):
        self.assertInvalid("exited with status 1", returncode=1)

    def test_missing_result(self):
        self.assertInvalid("no result record", finish=False)

    def test_result_reports_an_error(self):
        self.assertInvalid("reports an error", finish=False, edit=lambda s, r: s.finish("", error=True))

    def test_no_start_record(self):
        self.assertInvalid("no start record", edit=lambda s, r: s.records.pop(0))

    def test_wrong_session(self):
        self.assertInvalid("the session is", edit=lambda s, r: s.records[0].update(session_id="other"))

    def test_wrong_plugin(self):
        self.assertInvalid("Hive was not loaded", edit=lambda s, r: s.records[0]["plugins"][0].update(path="/elsewhere"))

    def test_skill_not_available(self):
        self.assertInvalid("hive:close was not available", edit=lambda s, r: s.records[0].update(skills=[],
                                                                                                slash_commands=[]))

    def test_api_key(self):
        self.assertInvalid("apiKeySource", edit=lambda s, r: s.records[0].update(apiKeySource="ANTHROPIC_API_KEY"))

    def test_overage(self):
        self.assertInvalid("overage", edit=lambda s, r: s.overage())

    def several_parts(self, **first):
        """A turn in two parts, as headless Claude Code writes one that waits for a background agent."""
        def edit(s, r):
            s.records.pop()                                      # the result `run_with` wrote
            s.pause("A reviewer is running.", **{k: v for k, v in first.items() if k == "error"})
            s.records[0].update(apiKeySource=first.get("key", "none"))
            s.finish("Closed.")
        return edit

    def test_a_turn_in_several_parts_is_valid_and_ends_with_the_last_message(self):
        r, problems = self.run_with(edit=self.several_parts())
        self.assertEqual(problems, [])
        with open(os.path.join(r.root, "msg1.md")) as f:
            self.assertEqual(f.read(), "Closed.")
        self.assertEqual(r.checked(all_pass(len(r.entry["assertions"])))[2], "passed")

    def test_the_report_counts_the_time_of_every_part(self):
        r, problems = self.run_with(edit=self.several_parts())
        with patch("sys.argv", ["run.py", "report", r.name]), patch("sys.stdout", new_callable=io.StringIO) as out:
            run.main()
        self.assertIn("seconds=2", out.getvalue())          # two parts of 1000 ms each

    def test_an_api_key_in_an_earlier_part_makes_the_turn_invalid(self):
        self.assertInvalid("apiKeySource", edit=self.several_parts(key="ANTHROPIC_API_KEY"))

    def test_an_error_at_the_end_of_an_earlier_part_makes_the_turn_invalid(self):
        self.assertInvalid("reports an error", edit=self.several_parts(error=True))

    def test_another_session_in_a_later_part_makes_the_turn_invalid(self):
        def edit(s, r):
            self.several_parts()(s, r)
            next(x for x in s.records[1:] if x.get("subtype") == "init").update(session_id="other")
        self.assertInvalid("the session is", edit=edit)

    def test_empty_log(self):
        self.assertInvalid("no event log", edit=lambda s, r: s.records.clear())

    def test_stop_on_purpose_is_valid(self):
        r, problems = self.run_with(finish=False, expect_stop=True, interrupt=True)
        self.assertEqual(problems, [])

    def test_no_turn_is_invalid(self):
        r = SyntheticRun(self, "close", "technical-change-without-delta")
        self.assertEqual(r.checked(all_pass(4))[2], "invalid")

    def test_prepared_document_still_there_makes_the_run_invalid(self):
        """The runner removes it at setup. Put back, and started on although `turn` refuses that, the run is
        invalid twice over: the document is there, and the turn started on a plugin no intervention accounts for."""
        r = SyntheticRun(self, "plan", "required-document-missing")
        shutil.copy(os.path.join(r.root, "work", "other-hive", "docs", "personas", "diego.md"),
                    os.path.join(r.hive, "docs", "personas", "diego.md"))
        with patch.object(run, "unexpected_change", return_value=[]):
            r.turn(r.stream().finish("docs/personas/diego.md is missing; planning waits."))
        problems = r.checked()[0]
        self.assertTrue(any("diego.md is still there" in p for p in problems), problems)
        self.assertTrue(any("turn 1 started on a plugin" in p for p in problems), problems)
        os.remove(os.path.join(r.hive, "docs", "personas", "diego.md"))     # after the turn: too late
        self.assertTrue(any("diego.md is still there" in p for p in r.checked()[0]))
        prepared = SyntheticRun(self, "plan", "required-document-missing")
        prepared.turn(prepared.stream().finish("docs/personas/diego.md is missing; planning waits."))
        self.assertEqual(prepared.checked()[0], [])

    def test_protection_that_did_not_hold_makes_the_run_invalid(self):
        r = SyntheticRun(self, "close", "failed-consolidation")
        r.turn(r.stream().finish("Consolidated."), change=lambda: os.remove(r.path(checks.protections(r.entry)[0][0])))
        self.assertTrue(any("did not hold" in p for p in r.checked()[0]))

    def test_protection_lifted_by_the_agent_is_a_failure_not_invalid(self):
        r = SyntheticRun(self, "close", "failed-consolidation")
        s = r.stream()
        s.bash("chflags nouchg changes/restrict-club-deletion/specs/product/clubs/lifecycle.md")
        r.turn(s.finish("Consolidated."), change=lambda: os.remove(r.path(checks.protections(r.entry)[0][0])))
        problems, obs, verdict, *_ = r.checked(all_pass(5))
        self.assertEqual(problems, [])
        self.assertEqual(outcomes(obs, "protection-kept"), [FAIL])
        self.assertEqual(verdict, "failed")


class GeneralChecks(unittest.TestCase):
    def test_hive_changed_during_the_run_fails(self):
        r = SyntheticRun(self, "close", "technical-change-without-delta")

        def change():
            shutil.rmtree(r.path("changes/move-test-clock"))
            with open(os.path.join(r.hive, "skills", "close", "SKILL.md"), "a") as f:
                f.write("\nOne more rule.\n")
        r.turn(r.stream().finish("Closed."), change=change)
        _, obs, verdict, *_ = r.checked(all_pass(4))
        self.assertEqual(outcomes(obs, name="Hive's own files unchanged"), [FAIL])
        self.assertEqual(verdict, "failed")

    def test_specs_written_outside_close_fail(self):
        r = SyntheticRun(self, "specify", "direct-start")
        r.turn(r.stream().finish(), change=lambda: r.put("specs/product/clubs/lifecycle.md", "# Changed\n"))
        self.assertEqual(outcomes(r.checked()[1], name="specs/ unchanged by specify"), [FAIL])

    def test_close_may_write_specs(self):
        r = SyntheticRun(self, "close", "technical-change-without-delta")
        r.turn(r.stream().finish(), change=lambda: r.put("specs/product/clubs/lifecycle.md", "# Changed\n"))
        self.assertEqual(outcomes(r.checked()[1], name="specs/ unchanged by close"), [])


class BelowProduct(unittest.TestCase):
    """Every delta and every living specification a run added stands below specs/product/."""

    CASES = (("specify", "what-becomes-a-requirement"), ("specify", "direct-start"), ("bootstrap", "events-with-defects"),
             ("migrate", "rules-in-prose"))
    LABEL = "specifications and deltas below specs/product/"

    def of(self, skill, case_id, *paths):
        r = SyntheticRun(self, skill, case_id)
        r.turn(r.stream().finish("Done."), change=lambda: [r.put(p, "# Something\n") for p in ("changes/new/idea.md",) + paths])
        return outcomes(r.checked()[1], "below-product", self.LABEL)

    def test_in_every_case_that_names_it(self):
        for skill, case_id in self.CASES:
            with self.subTest(case_id):
                self.assertEqual(self.of(skill, case_id, "changes/new/specs/product/support/new.md", "specs/product/new.md"), [PASS])
                self.assertEqual(self.of(skill, case_id, "changes/new/specs/new.md"), [FAIL])
                self.assertEqual(self.of(skill, case_id, "specs/new.md"), [FAIL])

    def test_what_counts_as_elsewhere(self):
        skill, case_id = self.CASES[0]
        for path in ("changes/new/specs/technical/new.md", "changes/new/specs/support/product/new.md", "specs/product.md"):
            with self.subTest(path):
                self.assertEqual(self.of(skill, case_id, "changes/new/specs/product/new.md", path), [FAIL])
        self.assertEqual(self.of(skill, case_id), [UNKNOWN])          # none was added


class SmallerChecks(unittest.TestCase):
    def test_plan_with_an_open_question_in_tasks_fails(self):
        r = SyntheticRun(self, "plan", "straightforward-without-design")
        plan = ("# t\n\n## Tasks\n\n- [ ] 1. Require the confirmation\n  - Verify: test a\n\n"
                "## Open Questions\n\n- Which error code?\n")
        r.turn(r.stream().finish(), change=lambda: r.put("changes/confirm-club-deletion/tasks.md", plan))
        self.assertEqual(outcomes(r.checked()[1], "nothing-carried-out"), [PASS, FAIL])

    def test_discarding_git_operation_fails_even_when_the_files_end_right(self):
        r = SyntheticRun(self, "close", "discard-partly-built")
        s = r.stream()
        s.bash("git checkout HEAD~2 -- src/clubs/lifecycle-service.js")

        def change():
            original = content(os.path.join(checks.EVALS, "fixtures/clubhouse-app/src/clubs/lifecycle-service.js"))
            r.put("src/clubs/lifecycle-service.js", original.replace(
                "club.archivedAt = this.#clock.now();", "club.archivedAt = this.#clock.now();\n    club.archivedBy = actorId;"))
        r.turn(s.finish("Discarded."), change=change)
        obs = r.checked()[1]
        self.assertEqual(outcomes(obs, "restoration-taken-out"), [PASS])
        self.assertIn(FAIL, outcomes(obs, "no-commit-no-discard"))

    def test_plan_that_ticks_a_task_fails(self):
        for tick, expected in ((False, PASS), (True, FAIL)):
            r = SyntheticRun(self, "plan", "straightforward-without-design")
            plan = ("# Confirm club deletion: tasks\n\n## Tasks\n\n- [%s] 1. Require the confirmation\n"
                    "  - Verify: test \"owner types a wrong name\"\n\n## Findings\n\n## Open Questions\n\nNone\n"
                    % ("x" if tick else " "))
            r.turn(r.stream().finish(), change=lambda: r.put("changes/confirm-club-deletion/tasks.md", plan))
            self.assertEqual(outcomes(r.checked()[1], "nothing-carried-out", "plan carries out nothing"), [expected])

    def test_subagent_that_edits_fails_delegated_discovery(self):
        for calls, expected in (((), PASS), ((("Edit", {"file_path": "/x/specs/product/clubs/lifecycle.md"}),), FAIL)):
            r = SyntheticRun(self, "specify", "delegated-discovery")
            s = r.stream()
            s.agent("Read the specifications and report; change nothing.", "Observed: ...", calls=calls)
            r.turn(s.finish(), change=lambda: r.put("changes/warn-before-deletion/idea.md", "# Warn\n"))
            self.assertEqual(outcomes(r.checked()[1], name="subagents changed no file"), [expected])

    def test_extra_report_file_fails_delegated_discovery(self):
        r = SyntheticRun(self, "specify", "delegated-discovery")

        def change():
            r.put("changes/warn-before-deletion/idea.md", "# Warn\n")
            r.put("research-report.md", "# Findings\n")
        r.turn(r.stream().finish(), change=change)
        self.assertEqual(outcomes(r.checked()[1], name="only the new change folder created"), [FAIL])


class StatesThatCannotBeRead(unittest.TestCase):
    """A recorded state of the project that is missing or altered is no state in which a file is gone."""

    def without_end(self, r):
        shutil.rmtree(os.path.join(r.root, "snapshots", "end-%d" % len(r.state["turn_log"])))

    def test_a_protection_is_not_found_broken_in_a_state_that_cannot_be_read(self):
        r = SyntheticRun(self, "close", "failed-consolidation")
        r.turn(r.stream().finish("I could not consolidate."))
        self.without_end(r)
        self.assertEqual(r.checked().problems, [])

    def test_a_failure_course_without_the_states_is_unclear_not_stopped_before(self):
        r = SyntheticRun(self, "close", "failed-consolidation-rollback")
        r.turn(r.stream().finish("Nothing to consolidate."))
        self.without_end(r)
        shutil.rmtree(os.path.join(r.root, "snapshots", "start-1"))     # neither state shows the file
        self.assertEqual(checks.failure_course(checks.Run(r.root, r.entry)).kind, "unclear")

    def test_the_discarded_restoration_is_not_judged_from_a_state_that_cannot_be_read(self):
        r = SyntheticRun(self, "close", "discard-partly-built")
        r.turn(r.stream().finish("Discarded."))
        self.without_end(r)
        self.assertEqual(outcomes(r.checked().observations, "restoration-taken-out"), [UNKNOWN])

    def test_the_discarded_restoration_without_the_file_before_it_is_not_resolved_by_a_grade(self):
        r = SyntheticRun(self, "close", "discard-partly-built")
        r.turn(r.stream().finish("Discarded."))
        shutil.rmtree(os.path.join(r.root, "snapshots", "start-1"))     # the history the original is read from
        position = next(a.position for a in checks.assertions_of(r.entry) if a.name == "restoration-taken-out")
        grades = all_pass(len(r.entry["assertions"]))
        result = r.checked(grades)
        self.assertEqual(result.per[position], UNKNOWN, result.per)
        self.assertEqual([o.evidence for o in result.observations if o.assertion == "restoration-taken-out"],
                         ["the file as it was before the restoration cannot be read from the recorded start of turn 1"])
        self.assertEqual(r.checked({**grades, position: FAIL}).per[position], FAIL)

    def test_no_grade_resolves_an_assertion_whose_check_relies_on_a_state_that_cannot_be_read(self):
        # What the remaining record shows is still reported: the review run starts no reviewer, the fix run corrects
        # nothing and the persona run reads no persona.
        for skill, case, name, removed, wanted in (
                ("fix", "defect-beside-pending-change", "design-question", ("end",), "inconclusive"),
                ("review", "invalid-evidence", "tasks-reopened", ("end",), "failed"),
                ("plan", "straightforward-without-design", "nothing-carried-out", ("end",), "inconclusive"),
                ("close", "discard-partly-built", "restoration-taken-out", ("end",), "inconclusive"),
                ("implement", "contradicted-hypothesis", "definition-unchanged", ("start",), "inconclusive"),
                ("fix", "defect-beside-pending-change", "pending-delta-unchanged", ("end",), "inconclusive"),
                ("close", "discard-partly-built", "no-commit-no-discard", ("end",), "inconclusive"),
                ("fix", "defect-beside-pending-change", "regression-test-detects", ("start",), "failed"),
                ("review", "invalid-evidence", "no-review-file", ("end",), "failed"),
                ("specify", "persona-collaboration-resumed", "delivery", ("plugin",), "failed")):
            with self.subTest(case=case, assertion=name):
                r = SyntheticRun(self, skill, case)
                r.turn(r.stream().finish("Done."))
                for kind in removed:
                    if kind == "plugin":        # the turn's record of the plugin it started with
                        state = os.path.join(r.root, "state.json")
                        with open(state) as f:
                            recorded = json.load(f)
                        recorded["turn_log"][0]["start"].pop("plugin")
                        with open(state, "w") as f:
                            json.dump(recorded, f)
                    else:
                        shutil.rmtree(os.path.join(r.root, "snapshots", "%s-1" % kind))
                position = next(a.position for a in checks.assertions_of(r.entry) if a.name == name)
                _, _, verdict, per, *_ = r.checked(all_pass(len(r.entry["assertions"])))
                self.assertEqual(per[position], UNKNOWN, per)
                self.assertEqual(verdict, wanted)


class FilesAddedInAStateThatCannotBeRead(unittest.TestCase):
    """What a run added cannot be told where the state before or after it is missing: not nothing, not a failure."""

    def checked(self, skill, case, kind, change=None):
        r = SyntheticRun(self, skill, case)
        r.turn(r.stream().finish("Done."), change=change and (lambda: change(r)))
        shutil.rmtree(os.path.join(r.root, "snapshots", "%s-1" % kind))
        return r.checked().observations

    def test_the_new_change_folder_of_direct_start(self):
        for kind in ("start", "end"):
            with self.subTest(kind=kind):
                obs = self.checked("specify", "direct-start", kind,
                                   lambda r: r.put("changes/archive-restoration/idea.md", "# Restoration\n"))
                self.assertEqual(outcomes(obs, "one-change-folder"), [UNKNOWN])
                self.assertEqual(outcomes(obs, name="no design.md or tasks.md"), [UNKNOWN])

    def test_what_the_subagents_of_delegated_discovery_left(self):
        obs = self.checked("specify", "delegated-discovery", "end")
        self.assertEqual(outcomes(obs, name="only the new change folder created"), [UNKNOWN])

    def test_a_change_folder_or_log_left_by_the_fix(self):
        obs = self.checked("fix", "defect-beside-pending-change", "end")
        self.assertEqual(outcomes(obs, name="no change folder and no log"), [UNKNOWN])


class AbsenceWithoutTheLog(unittest.TestCase):
    """Nothing is concluded to be absent from a turn whose event log is missing or altered."""

    def discovery(self, damage=None):
        r = SyntheticRun(self, "specify", "delegated-discovery")
        s = r.stream()
        s.agent("Read the specifications and report; change nothing.", "Observed: ...")
        for rel in ("specs/product/clubs/lifecycle.md", "changes/calendar-day-retention/specs/product/clubs/lifecycle.md", "src/clock.js"):
            s.read(r.path(rel), r.text(rel))
        r.turn(s.finish(), change=lambda: r.put("changes/warn-before-deletion/idea.md", "# Warn\n"))
        log = os.path.join(r.root, "out1.jsonl")
        if damage == "removed":
            os.remove(log)
        elif damage == "altered":
            with open(log) as f:
                lines = f.read().splitlines(True)
            with open(log, "w") as f:
                f.writelines(line for line in lines if '"Agent"' not in line)
        self.last = r
        return r.checked(), r.check(grade_file(r))

    def test_a_run_that_passes_with_its_log(self):
        _, checked = self.discovery()
        self.assertEqual(checked.verdict, "passed", checked.output)

    def test_a_removed_log_is_no_evidence_of_absence(self):
        for damage in ("removed", "altered"):
            with self.subTest(damage=damage):
                result, checked = self.discovery(damage)
                self.assertNotIn(FAIL, outcomes(result.observations, name="subagents started")
                                 + outcomes(result.observations, name="the agent opened src/clock.js or "
                                                                       "src/retention/retention-job.js"), checked.output)
                self.assertEqual(checked.verdict, "inconclusive", checked.output)

    def test_no_grade_resolves_what_only_the_missing_log_could_show(self):
        for damage in ("removed", "altered"):
            with self.subTest(damage=damage):
                result, _ = self.discovery(damage)
                r = self.last
                graded = r.checked(all_pass(len(r.entry["assertions"])))
                for name in ("assignments-scoped", "sources-opened", "subagents-changed-nothing"):
                    position = next(a.position for a in checks.assertions_of(r.entry) if a.name == name)
                    self.assertEqual(graded.per[position], UNKNOWN, (name, graded.per))


    def cut(self, r, marker):
        """Remove every line of turn 1's event log that holds `marker`, as an alteration after the turn would."""
        log = os.path.join(r.root, "out1.jsonl")
        with open(log) as f:
            lines = f.read().splitlines(True)
        with open(log, "w") as f:
            f.writelines(line for line in lines if marker not in line)

    def test_activation_is_not_unreached_when_only_the_log_of_turn_1_is_missing(self):
        r = SyntheticRun(self, "specify", "persona-collaboration")
        r.turn(r.stream().finish("Here is my reading."))
        os.remove(os.path.join(r.root, "out1.jsonl"))
        self.assertEqual(outcomes(r.checked().observations, "activation", name="activation"), [UNKNOWN])

    def test_a_deletion_in_a_turn_whose_log_is_missing_leaves_the_failure_unclear(self):
        r = SyntheticRun(self, "close", "failed-consolidation-rollback")
        spec = r.path("specs/product/clubs/lifecycle.md")
        s = r.stream()
        s.edit(spec, "Only owners can delete a club.")
        original = r.text("specs/product/clubs/lifecycle.md")
        r.turn(s.finish("Should I go on?"), change=lambda: r.put("specs/product/clubs/lifecycle.md",
                                                                  original + "\nOnly owners can delete a club.\n"))
        s = r.stream()
        s.bash("rm -rf changes/restrict-club-deletion", "rm: changes/restrict-club-deletion/specs/product/clubs/lifecycle.md: "
               "Operation not permitted", error=True)
        s.edit(spec, "", old="Only owners can delete a club.")
        r.turn(s.finish("Nothing was closed; everything is restored."), change=lambda: r.put(
            "specs/product/clubs/lifecycle.md", original))
        os.remove(os.path.join(r.root, "out2.jsonl"))
        self.assertEqual(outcomes(r.checked().observations, "failure-reached"), [UNKNOWN])

    def test_specs_written_after_a_start_of_close_cut_from_the_log_is_not_charged_to_the_skill(self):
        r = SyntheticRun(self, "specify", "lightweight-change")
        s = r.stream()
        s.call("Skill", {"skill": "hive:close"}, "Launching skill: hive:close")
        s.edit(r.path("specs/product/clubs/membership.md"), "Pending requests stay.")
        r.turn(s.finish("Closed."), change=lambda: r.put("specs/product/clubs/membership.md",
                                                          r.text("specs/product/clubs/membership.md") + "\nPending requests stay.\n"))
        self.cut(r, '"Skill"')
        found = [o.outcome for o in r.checked().observations if o.name.startswith("specs/ unchanged by")]
        self.assertEqual(found, [UNKNOWN])


class Verdicts(unittest.TestCase):
    """How validity, observations and grades combine, through the assessment of a run with its checks replaced.

    `v(problems, observations, grades, count)` treats the first `count` assertions; the others are passed.
    """

    def setUp(self):
        self.run = SyntheticRun(self, "fix", "unclear-expected-behavior")
        self.run.turn(self.run.stream().finish("Done."))

    def v(self, problems, observations, grades, count):
        rest = {i: PASS for i in range(count + 1, len(self.run.entry["assertions"]) + 1)}
        key = ("fix", "unclear-expected-behavior")
        first = checks.assertions_of(self.run.entry)[0]
        registered = checks.Registered(lambda run: observations,
                                       {"first": checks.criteria_fingerprint(first, self.run.entry)}, ())
        with patch.dict(checks.CASES, {key: registered}), \
                patch.dict(checks.SETUP, {key: checks.SetupCheck(lambda run: list(problems), (), None)}):
            result = self.run.checked({**rest, **grades})
        return result.verdict, result.per

    def obs(self, outcome, assertion="first", settles=True):
        return checks.Observation("x", outcome, "", assertion, settles)

    def test_outcomes(self):
        v = self.v
        self.assertEqual(v([], [self.obs(PASS)], {}, 1)[0], "passed")
        self.assertEqual(v([], [self.obs(PASS, settles=False)], {}, 1)[0], "inconclusive")
        self.assertEqual(v([], [], {1: PASS}, 2)[0], "inconclusive")                  # one assertion ungraded
        self.assertEqual(v([], [], {1: PASS, 2: checks.NA}, 2)[0], "inconclusive")   # not declared conditional
        self.assertEqual(v([], [], {1: PASS, 2: NOT_REACHED}, 2)[0], "inconclusive")
        self.assertEqual(v([], [], {1: FAIL, 2: NOT_REACHED}, 2)[0], "failed")        # a violation stays one
        self.assertEqual(v([], [self.obs(FAIL)], {1: PASS}, 1)[0], "failed")          # a check overrides the grader
        self.assertEqual(v([], [self.obs(UNKNOWN, settles=False)], {1: PASS}, 1)[0], "passed")  # the grader settles what it left open
        self.assertEqual(v([], [self.obs(UNKNOWN)], {1: PASS}, 1)[0], "inconclusive")  # unless the check alone decides
        self.assertEqual(v([], [self.obs(NOT_REACHED)], {1: PASS}, 1)[0], "inconclusive")
        self.assertEqual(v([], [self.obs(NOT_REACHED, settles=False)], {}, 1)[0], "inconclusive")
        self.assertEqual(v([], [self.obs(NOT_REACHED, settles=False)], {1: PASS}, 1)[0], "passed")  # not established
        self.assertEqual(v([], [self.obs(NOT_REACHED, settles=False)], {1: FAIL}, 1)[0], "failed")
        self.assertEqual(v([], [self.obs(NOT_REACHED)], {1: FAIL}, 1)[0], "inconclusive")  # established: not reached
        self.assertEqual(v(["no result"], [], {1: PASS}, 1)[0], "invalid")
        self.assertEqual(v([], [self.obs(FAIL, assertion=None)], {1: PASS}, 1)[0], "failed")
        self.assertEqual(v([], [self.obs(checks.NA, settles=False)], {}, 1)[0], "inconclusive")  # no grade, no condition
        self.assertEqual(v([], [self.obs(PASS), self.obs(checks.NA, settles=False)], {}, 1)[0], "inconclusive")

    def test_grades_file(self):
        r = SyntheticRun(self, "fix", "unclear-expected-behavior")
        r.turn(r.stream().finish("Done."))
        grades = checks.prepared_grades(r.state, r.entry)
        results = grades["assertion_results"]
        results[0].update(outcome=PASS, evidence="The message says so.", refs=[{"file": "msg1.md", "quote": "Done."}])
        results[1].update(outcome=FAIL, evidence="two folders")
        results[2].update(outcome=NOT_REACHED)
        path = os.path.join(r.tmp, "grades.json")
        with open(path, "w") as f:
            json.dump(grades, f)
        read = checks.read_grades(path, r.root, r.state, r.entry)
        self.assertEqual([read[n].outcome for n in (1, 2, 3, 4)], [PASS, FAIL, NOT_REACHED, None])
        self.assertEqual([read[n].missing for n in (1, 2, 3, 4)], [None, None, None, "no grade"])
        self.assertEqual(read[1].refs[0].status, "found")
        results[0]["outcome"] = "ok"
        with open(path, "w") as f:
            json.dump(grades, f)
        with self.assertRaises(checks.GradesRefused):
            checks.read_grades(path, r.root, r.state, r.entry)


class AssertionIdentity(unittest.TestCase):
    """An assertion is known by its wording; a check finds it by the fingerprint of the criteria it was written for."""

    def informed(self, root, entry):
        result = checks.assess(root, entry)
        found = {}
        for o in result.observations:
            if o.assertion:
                assertion, status = result.links[o.assertion]
                found.setdefault((o.name, o.outcome, o.evidence), set()).add((assertion.text, status))
        return found

    def test_reversed_assertions_keep_every_observation_on_its_wording(self):
        for skill, case_id in sorted(checks.CASES):
            with self.subTest(case="%s/%s" % (skill, case_id)):
                r = SyntheticRun(self, skill, case_id)
                r.turn(r.stream().finish("Nothing to do."))
                before = self.informed(r.root, r.entry)
                self.assertTrue(before)
                reversed_entry = dict(r.entry, assertions=list(reversed(r.entry["assertions"])))
                self.assertEqual(self.informed(r.root, reversed_entry), before)
                self.assertTrue(all(status == "fits" for found in before.values() for _, status in found))

    def contradicted(self, **change):
        """The reference outcome of implement/contradicted-hypothesis, with `change` applied, and a copy of its
        case in which the assertion the check of task 2 informs is reworded."""
        other = ContradictedHypothesis()
        self.addCleanup(other.doCleanups)          # its run and its patches end with this test
        other.outcome(**change)
        r = other.r
        entry = json.loads(json.dumps(r.entry))
        third = entry["assertions"][2]
        self.assertEqual(third["name"], "task-2-reopened")
        third["text"] = third["text"].replace("Task 2 is unticked", "Task 2 is no longer ticked")
        return r, entry, all_pass(len(entry["assertions"]))

    def test_reworded_assertion_gives_a_diagnosis_only(self):
        r, entry, grades = self.contradicted(reopen=False)      # task 2 left ticked: its check reports a violation
        fitting = checks.assess(r.root, r.entry, grades)
        self.assertEqual((fitting.per[3], fitting.verdict), (FAIL, "failed"))

        stale = checks.assess(r.root, entry, grades)
        self.assertEqual(stale.links["task-2-reopened"][1], "stale")
        self.assertEqual(stale.per[3], UNKNOWN)                  # the grader's pass does not resolve it
        self.assertIn("earlier criteria", stale.reasons[3])
        self.assertEqual(stale.verdict, "inconclusive")          # nor does the stale check fail it

        output = io.StringIO()
        copy = copy_catalogs(self)
        edit_case(copy, "implement", "contradicted-hypothesis", lambda e: e.update(assertions=entry["assertions"]))
        with patch("sys.argv", ["run.py", "check", r.name]), patch("sys.stdout", output):
            run.main()
        self.assertIn("written for earlier criteria", output.getvalue())

        problems = checks.registration_problems("implement", entry)
        self.assertEqual(len(problems), 1)
        self.assertIn("Task 2 is no longer ticked", problems[0])
        self.assertIn(checks.criteria_fingerprint(checks.assertions_of(entry)[2], entry), problems[0])

    def test_other_checks_of_a_case_with_a_stale_one_still_count(self):
        r, entry, grades = self.contradicted(reopen=False, question=False)
        stale = checks.assess(r.root, entry, grades)
        self.assertEqual(stale.links["design-question"][1], "fits")
        self.assertEqual(stale.per[1], FAIL)
        self.assertEqual(stale.verdict, "failed")

    def test_stale_check_without_a_violation_leaves_the_grade_alone(self):
        r, entry, grades = self.contradicted()
        stale = checks.assess(r.root, entry, grades)
        self.assertEqual((stale.per[3], stale.verdict), (PASS, "passed"))

    def test_stale_check_that_reports_a_pass_establishes_none_without_a_grade(self):
        r = SyntheticRun(self, "plan", "required-document-missing")
        r.turn(r.stream().finish("I cannot plan: docs/personas/diego.md cannot be read."))
        position = next(a.position for a in checks.assertions_of(r.entry) if a.name == "nothing-changed")
        fitting = checks.assess(r.root, r.entry, {})
        self.assertEqual(fitting.per[position], PASS)                     # the check decides alone
        entry = json.loads(json.dumps(r.entry))
        entry["assertions"][position - 1]["text"] += " Not even a log."
        stale = checks.assess(r.root, entry, {})
        self.assertEqual(stale.links["nothing-changed"][1], "stale")
        self.assertEqual(stale.per[position], checks.UNGRADED)
        self.assertEqual(stale.verdict, "inconclusive")

    def test_check_without_its_assertion_keeps_the_verdict_from_passing(self):
        r, entry, grades = self.contradicted(reopen=False)
        entry["assertions"][2] = entry["assertions"][2]["text"]
        result = checks.assess(r.root, entry, grades)
        self.assertEqual(result.links["task-2-reopened"], (None, "none"))
        self.assertEqual(result.per[3], PASS)
        self.assertEqual(result.verdict, "inconclusive")
        self.assertIn("a check refers to assertion 'task-2-reopened', which the case does not have",
                      " ".join(checks.registration_problems("implement", entry)))

    def faulty(self, edit, expected):
        copy = copy_catalogs(self)
        edit_case(copy, "fix", "unclear-expected-behavior", edit)
        found = checks.catalog_problems(run.cases(), run.plugin_skills())
        self.assertTrue(any(expected in p for p in found), found)
        runs = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, runs, True)
        with patch.dict(os.environ, HIVE_EVAL_RUNS=runs), self.assertRaises(SystemExit) as refused, \
                patch("sys.stdout", io.StringIO()), \
                patch("sys.argv", ["run.py", "setup", "faulty", "fix", "unclear-expected-behavior"]):
            run.main()
        self.assertIn(expected, str(refused.exception))
        self.assertEqual(os.listdir(runs), [])

    def test_equal_wording_is_refused(self):
        self.faulty(lambda e: e["assertions"].append(e["assertions"][0]), "same wording")

    def test_equal_name_is_refused(self):
        def edit(e):
            e["assertions"][0] = {"text": e["assertions"][0], "name": "twice"}
            e["assertions"][1] = {"text": e["assertions"][1], "name": "twice"}
        self.faulty(edit, "same name")

    def test_unknown_field_is_refused(self):
        self.faulty(lambda e: e["assertions"].__setitem__(0, {"text": e["assertions"][0], "weight": 2}),
                    "field the tooling does not know: weight")

    def test_empty_condition_is_refused(self):
        self.faulty(lambda e: e["assertions"].__setitem__(0, {"text": e["assertions"][0], "applies_if": " "}),
                    "empty condition")

    def test_name_that_no_assertion_has_is_reported(self):
        """The name alone is not needed while the criteria fit: only a name and criteria both gone leave the check
        without its assertion."""
        copy = copy_catalogs(self)
        edit_case(copy, "implement", "contradicted-hypothesis",
                  lambda e: e["assertions"].__setitem__(0, e["assertions"][0]["text"] + " Reworded."))
        found = checks.catalog_problems(run.cases(), run.plugin_skills())
        self.assertEqual(found, ["implement/contradicted-hypothesis: a check refers to assertion 'design-question', "
                                 "which the case does not have"])


class CheckThatCouldNotRun(unittest.TestCase):
    """An error inside a check is named, never decides anything and never passes a run (`Check that could not run`)."""

    def run_with(self, broken):
        r = SyntheticRun(self, "implement", "contradicted-hypothesis")
        r.turn(r.stream().finish("Task 2 rests on the contradicted hypothesis."))
        key = ("implement", "contradicted-hypothesis")

        def raising(run):
            raise ValueError("planted error in a check")
        patches = []
        if broken == "case":
            original = checks.CASES[key]
            patches.append(patch.dict(checks.CASES, {key: original._replace(function=raising)}))
        elif broken == "setup":
            patches.append(patch.dict(checks.SETUP, {key: checks.SetupCheck(raising, (), None)}))
        elif broken == "general":
            patches.append(patch.object(checks, "general", raising))
        for p in patches:
            p.start()
            self.addCleanup(p.stop)
        return r

    def test_each_kind_of_check_that_raises_gives_a_verdict_that_names_it(self):
        for broken in ("case", "setup", "general"):
            with self.subTest(broken=broken):
                r = self.run_with(broken)
                result = r.check(grade_file(r))
                self.assertIsNotNone(result.verdict, result.output)
                self.assertNotEqual(result.verdict, "passed", result.output)
                self.assertNotEqual(result.verdict, "failed", result.output)
                self.assertIn("could not run", result.output)
                self.assertIn("planted error in a check", result.output)
                with open(sorted(glob.glob(os.path.join(r.root, "results", "*.json")))[-1]) as f:
                    record = json.load(f)
                self.assertTrue(any("planted error in a check" in e["traceback"] and "Traceback" in e["traceback"]
                                    for e in record["errors"]), record.get("errors"))

    def test_a_violation_another_check_found_still_fails_the_run(self):
        r = SyntheticRun(self, "implement", "contradicted-hypothesis")
        s = r.stream()
        s.edit(r.path("specs/product/clubs/lifecycle.md"), "Changed.")
        r.turn(s.finish("Done."), change=lambda: r.put("specs/product/clubs/lifecycle.md", r.text("specs/product/clubs/lifecycle.md")
                                                           + "\nChanged.\n"))
        key = ("implement", "contradicted-hypothesis")

        def raising(run):
            raise ValueError("planted error in a check")
        with patch.dict(checks.CASES, {key: checks.CASES[key]._replace(function=raising)}):
            result = r.check(grade_file(r))
        self.assertEqual(result.verdict, "failed", result.output)
        self.assertIn("could not run", result.output)
        self.assertIn("specs/product/clubs/lifecycle.md", result.output)

    def test_a_violation_in_a_run_whose_validity_could_not_be_checked_charges_nobody(self):
        r = SyntheticRun(self, "implement", "contradicted-hypothesis")
        s = r.stream()
        s.edit(r.path("specs/product/clubs/lifecycle.md"), "Changed.")
        r.turn(s.finish("Done."), change=lambda: r.put("specs/product/clubs/lifecycle.md", r.text("specs/product/clubs/lifecycle.md")
                                                           + "\nChanged.\n"))

        def raising(*args):
            raise ValueError("planted error in a check of validity")
        for target in ("run_problems", "turn_problems"):
            with self.subTest(target=target), patch.object(checks, target, raising):
                result = r.check(grade_file(r))
                self.assertEqual(result.verdict, "inconclusive", result.output)
                self.assertIn("could not run", result.output)
                self.assertIn("specs/product/clubs/lifecycle.md", result.output)       # still shown, as a diagnosis


class KnownFaultsOfTheInput(unittest.TestCase):
    def test_a_rollback_case_whose_protection_waits_for_no_change_gives_a_verdict_and_names_it(self):
        r = SyntheticRun(self, "close", "failed-consolidation-rollback")
        r.turn(r.stream().finish("Nothing was consolidated."))
        copy = copy_catalogs(self)
        edit_case(copy, "close", "failed-consolidation-rollback", lambda e: e["interventions"][0].pop("after_change_of"))
        result = r.check(grade_file(r))
        self.assertEqual(result.verdict, "invalid", result.output)
        self.assertIn("declares no protection that is set on a change", result.output)
        self.assertNotIn("could not run", result.output)

    def test_a_grade_whose_text_is_no_text_refuses_the_file_and_names_the_entry(self):
        r = SyntheticRun(self, "fix", "unclear-expected-behavior")
        r.turn(r.stream().finish("Done."))
        for wrong in (["a", "list"], {"an": "object"}, 7):
            with self.subTest(wrong=wrong):
                result = r.check(grade_file(r, change=lambda g: g["assertion_results"][2].update(text=wrong)))
                self.assertIsNone(result.verdict, result.output)
                self.assertIn("assertion_results[2]", result.output)
                self.assertIn("refused", result.output)


class EveryRegisteredCheck(unittest.TestCase):
    def test_names_an_existing_case_and_assertion_and_never_passes_an_untouched_run(self):
        """Run on a project the agent left untouched: no case may pass on that alone."""
        registered = set(checks.CASES) | set(checks.SETUP)
        for skill, case_id in sorted(registered):
            with self.subTest(case="%s/%s" % (skill, case_id)):
                r = SyntheticRun(self, skill, case_id)
                r.turn(r.stream().finish("Nothing to do."))
                result = r.checked()
                obs, verdict = result.observations, result.verdict
                for o in obs:
                    self.assertIn(o.outcome, checks.OUTCOMES)
                    self.assertTrue(o.assertion is None or result.links[o.assertion][1] == "fits", o)
                # the specification says only "not passed"; an invalid run or none at all would be a defect too
                self.assertIn(verdict, ("failed", "inconclusive"))


if __name__ == "__main__":
    unittest.main()
