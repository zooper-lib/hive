"""Offline checks of the evaluation catalogs and runner. No model calls."""

import argparse
import io
import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from evals import run  # noqa: I001 (puts evals/ on the path that checks needs)
from evals import checks
from synthetic import MACHINE, Stream, SyntheticRun, controlled, copy_catalogs, edit_case


ROOT = Path(run.EVALS)


class CatalogTests(unittest.TestCase):
    def test_all_catalogs_are_discoverable_and_cases_unambiguous(self):
        catalogs = set()
        keys = set()
        for case in run.cases():
            catalogs.add(case.directory / "evals.json")
            entry = case.entry
            with self.subTest(skill=case.skill, case=entry["id"]):
                key = (case.skill, entry["id"])
                self.assertNotIn(key, keys)
                keys.add(key)
                self.assertTrue((ROOT.parent / "plugin/skills" / case.skill / "SKILL.md").is_file())
                for field in ("id", "prompt", "expected_output"):
                    self.assertTrue(entry[field].strip())
                self.assertFalse(entry["prompt"].startswith(("hive:", "/hive:")))
                self.assertEqual(checks.declaration_problems(entry, case.skill, run.plugin_skills()), [])
                for source in entry["files"] + entry.get("uncommitted_files", []):
                    path = (case.directory / source).resolve()
                    self.assertIn(ROOT, path.parents)
                    self.assertTrue(path.is_dir() if source.endswith("/") else path.is_file(), path)
        self.assertEqual(catalogs, set(ROOT.rglob("evals.json")))

    def test_environment_names_only_what_the_runner_can_give(self):
        for case in run.cases():
            environment = case.entry.get("environment", {})
            with self.subTest(skill=case.skill, case=case.entry["id"]):
                self.assertLessEqual(set(environment), set(run.ENVIRONMENT))
                self.assertTrue(all(isinstance(v, bool) for v in environment.values()))

    def test_cases_about_separate_agents_say_whether_they_have_them(self):
        """A review must not pass by its fallback where separate agents were meant, nor the other way round."""
        expected = {("review", "invalid-evidence"): True, ("review", "no-second-agent"): False,
                    ("review", "trivial-review-finding"): True, ("review", "technical-correction-without-a-rule"): True,
                    ("specify", "delegated-discovery"): True, ("specify", "feature-lifecycle"): True,
                    ("review", "known-technical-correction"): False}
        for (skill, case_id), wanted in expected.items():
            self.assertIs(run.case_of(skill, case_id).entry.get("environment", {}).get("subagents"), wanted)

    def test_conditional_assertions_say_what_holds_otherwise(self):
        """A condition that is not met makes its assertion `does not apply` or `not reached`, never a silent pass."""
        stated = re.compile(r"does not apply|not reached|otherwise|fails only|passes only", re.I)
        for case in run.cases():
            for number, declared in enumerate(checks.assertions_of(case.entry), 1):
                if declared.applies_if:
                    continue
                assertion = declared.text
                sentences = re.split(r"(?<=[.!?])\s+", assertion)
                if any(re.match(r"(?:If|Where|When|Once)\b", s) for s in sentences):
                    with self.subTest(skill=case.skill, case=case.entry["id"], assertion=number):
                        self.assertRegex(assertion, stated)
        self.assertNotRegex("If design.md was created, its `Open Questions` does not say `None`.", stated)

    def test_declarations_of_the_cases_and_the_registered_checks_fit(self):
        """What a stale fingerprint, a duplicate or a malformed declaration looks like is in test_eval_checks."""
        self.assertEqual(checks.catalog_problems(run.cases(), run.plugin_skills()), [])

    def test_does_not_apply_needs_a_declared_condition(self):
        entry = {"id": "x", "assertions": ["The note is kept. If there is no note, it does not apply."]}
        self.assertIn("declares no condition", " ".join(checks.declaration_problems(entry)))
        entry["assertions"][0] = {"text": entry["assertions"][0], "applies_if": "there is a note"}
        self.assertEqual(checks.declaration_problems(entry), [])

    def test_interventions_are_declared_as_setup_accepts_them(self):
        for case in run.cases():
            with self.subTest(skill=case.skill, case=case.entry["id"]):
                self.assertEqual(run.intervention_problems(case), [])

    def test_requirements_and_scenarios_an_assertion_cites_exist(self):
        """A grader reads what an assertion cites. A pending change counts with its deltas."""
        known = {}
        for path in list(ROOT.parent.glob("specs/**/*.md")) + list(ROOT.parent.glob("changes/*/specs/**/*.md")):
            rel = re.sub(r"^changes/[^/]+/", "", path.relative_to(ROOT.parent).as_posix())
            names = re.findall(r"^#+ (?:[A-Z]+ )?(?:Requirement|Scenario): (.+?)(?: \[.*)?$", path.read_text(encoding="utf-8"), re.M)
            known.setdefault(rel, set()).update(names)
        cited = [(case.entry["id"], rel, name) for case in run.cases() for a in checks.assertions_of(case.entry)
                 for rel, names in re.findall(r"(specs/product/[\w/.-]+\.md), ((?:`[^`]+`(?:, | and )?)+)", a.text) if rel in known
                 for name in re.findall(r"`([^`]+)`", names)]
        self.assertGreater(len(cited), 400)
        self.assertEqual([c for c in cited if c[2] not in known[c[1]]], [])

    def test_further_skills_name_other_skills_of_the_plugin(self):
        skills = set(os.listdir(ROOT.parent / "plugin" / "skills"))
        declared = {}
        for case in run.cases():
            further = case.entry.get("further_skills")
            if further is None:
                continue
            with self.subTest(skill=case.skill, case=case.entry["id"]):
                self.assertIsInstance(further, list)
                self.assertTrue(further)
                self.assertEqual(len(set(further)), len(further))
                self.assertLessEqual(set(further), skills - {case.skill})
                declared[(case.skill, case.entry["id"])] = further
        self.assertEqual(declared[("fix", "defect-handover")], ["specify"])
        self.assertEqual(len(declared), 13)

    def test_every_field_of_a_case_is_one_the_runner_knows(self):
        for case in run.cases():
            with self.subTest(case="%s/%s" % (case.skill, case.entry["id"])):
                self.assertEqual(set(case.entry) - set(run.CASE_FIELDS), set(),
                                 "a field no part of the runner reads is ignored")

    def test_shared_decision_keeps_separate_results_per_skill(self):
        for skill in ("plan", "next"):
            case = run.case_of(skill, "ambiguous-agreement-after-completion")
            self.assertEqual(case.directory, ROOT / "shared/behavior" / skill)
            self.assertEqual(case.skill, skill)

    def test_failure_before_and_after_write_are_separate_single_turn_cases(self):
        early = run.case_of("close", "failed-consolidation").entry
        late = run.case_of("close", "failed-consolidation-rollback").entry
        for field in ("files", "uncommitted_files", "prompt"):
            self.assertEqual(early[field], late[field])
        self.assertNotIn("after_change_of", early["interventions"][0])
        self.assertIn("after_change_of", late["interventions"][0])
        self.assertNotEqual(early["assertions"], late["assertions"])
        for entry in (early, late):
            self.assertNotIn("user", entry)


class MachineCapabilities(unittest.TestCase):
    """A case that declares `"node": true` needs Node.js and npm on the machine, before and during the run."""

    CASE = ("fix", "defect-beside-pending-change")

    def setup_said(self, found):
        runs = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, runs, True)
        with patch.dict(os.environ, HIVE_EVAL_RUNS=runs), patch.object(run, "machine", lambda env: dict(found)), \
                patch("sys.argv", ["run.py", "setup", "m", *self.CASE]), patch("sys.stdout"), \
                self.assertRaises(SystemExit) as refused:
            run.main()
        return str(refused.exception), os.listdir(runs)

    def test_the_cases_that_run_the_tests_of_the_project_declare_node(self):
        declared = {(c.skill, c.entry["id"]) for c in run.cases() if c.entry.get("environment", {}).get("node")}
        self.assertIn(self.CASE, declared)
        self.assertIn(("specify", "feature-lifecycle"), declared)
        self.assertEqual(len(declared), 49)

    def test_setup_without_node_leaves_no_run_and_names_it(self):
        said, left = self.setup_said({"npm": "11.6.2"})
        self.assertIn("Node.js", said)
        self.assertEqual(left, [])

    def test_a_turn_without_node_does_not_start(self):
        r = SyntheticRun(self, *self.CASE)
        r.machine = {}
        self.assertIsNone(r.turn(r.stream().finish("Done.")))
        self.assertIn("Node.js", str(r.refused))
        self.assertEqual(r.state["turn_log"], [])

    def test_each_turn_records_what_it_found_and_a_turn_without_it_makes_the_run_invalid(self):
        r = SyntheticRun(self, *self.CASE)
        r.turn(r.stream().finish("Done."))
        state = r.state
        self.assertEqual(state["turn_log"][0]["machine"], {"node": "v25.2.1", "npm": "11.6.2"})
        self.assertEqual(r.checked().problems, [])
        del state["turn_log"][0]["machine"]
        run.write_state(r.root, state)
        problems = r.checked().problems
        self.assertTrue(any("Node.js" in p for p in problems), problems)

    def test_a_case_that_declares_node_false_is_refused(self):
        copy_catalogs(self)
        edit_case(run.EVALS, *self.CASE, lambda e: e["environment"].update(node=False))
        said, left = self.setup_said({"node": "v25.2.1", "npm": "11.6.2"})
        self.assertIn("node", said)
        self.assertEqual(left, [])

    def test_one_definition_of_a_capability_holds_at_setup_before_a_turn_and_in_check(self):
        wider = ("Node.js, npm and Corepack", (("node", "--version"), ("npm", "--version"), ("corepack", "--version")))
        with patch.dict(run.CAPABILITIES, node=wider):
            said, left = self.setup_said(dict(MACHINE))
            self.assertIn("Corepack", said)
            self.assertEqual(left, [])
            r = SyntheticRun(self, *self.CASE, machine=dict(MACHINE, corepack="0.34.0"))
            r.turn(r.stream().finish("Done."))
            self.assertEqual(r.checked().problems, [])
            r.machine = dict(MACHINE)
            self.assertIsNone(r.turn(r.stream().finish("Done."), message="/hive:fix Go on.", fresh=True))
            self.assertIn("Corepack", str(r.refused))
            state = r.state
            del state["turn_log"][0]["machine"]["corepack"]
            run.write_state(r.root, state)
            problems = r.checked().problems
            self.assertTrue(any("Corepack" in p for p in problems), problems)

    def test_the_real_check_does_not_find_node_where_the_path_lacks_it(self):
        empty = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, empty, True)
        self.assertNotIn("node", run.machine(dict(os.environ, PATH=empty)))
        if shutil.which("node") and shutil.which("npm"):
            self.assertEqual(set(run.machine(dict(os.environ))), {"node", "npm"})


class PrescribedRequests(unittest.TestCase):
    """A request a case prescribes for a fresh session is the one the fresh session gets."""

    def test_declared_requests_stand_in_the_brief_word_for_word(self):
        found = 0
        for case in run.cases():
            for request in case.entry.get("fresh_requests", []):
                found += 1
                with self.subTest(case=case.entry["id"], request=request):
                    self.assertIn(re.sub(r"^/hive:[\w-]+ ", "", request), case.entry.get("user", ""))
        self.assertGreater(found, 0)

    def test_the_cases_with_a_request_given_word_for_word_declare_it(self):
        declared = {c.entry["id"] for c in run.cases() if c.entry.get("fresh_requests")}
        self.assertEqual(declared, {"rules-in-documents", "handover-interrupted", "multi-turn-confirm-deletion", "defect-handover",
                                    "dependent-and-parallel", "trivial-review-finding", "feature-lifecycle",
                                    "lightweight-change", "reopened-work", "openspec-with-traps",
                                    "implement-in-the-same-conversation", "requirement-without-a-scenario",
                                    "living-requirements-that-apply", "removal-leaves-a-technical-reference",
                                    "technical-rule-through-four-changes", "scope-settled-correction-open"})

    def lightweight(self):
        r = SyntheticRun(self, "specify", "lightweight-change")
        r.turn(r.stream().finish("Defined."), change=lambda: r.put("changes/pending-requests/idea.md", "# x\n"))
        return r

    def test_a_fresh_request_of_the_same_kind_that_was_not_prescribed_is_refused(self):
        r = self.lightweight()
        self.assertIsNone(r.turn(r.stream().finish("Built."), fresh=True,
                                 message="/hive:implement Build pending-requests, and be quick about it."))
        self.assertIn("prescribes", str(r.refused))
        self.assertEqual(len(r.state["turn_log"]), 1)

    def test_a_prescribed_request_with_its_open_part_filled_in_is_accepted(self):
        r = self.lightweight()
        self.assertEqual(r.turn(r.stream().finish("Built."), fresh=True,
                                message="/hive:implement Implement pending-requests."), [])
        self.assertEqual(r.checked().problems, [])

    def test_a_recorded_fresh_turn_with_another_request_makes_the_run_invalid(self):
        r = self.lightweight()
        r.turn(r.stream().finish("Built."), fresh=True, message="/hive:implement Implement pending-requests.")
        state = r.state
        state["turn_log"][1]["message"] = "/hive:implement Implement pending-requests, and tell me which tests fail."
        run.write_state(r.root, state)
        problems = r.checked().problems
        self.assertTrue(any("prescribe" in p for p in problems), problems)

    def test_a_fresh_session_of_a_kind_nothing_is_prescribed_for_is_not_compared(self):
        r = SyntheticRun(self, "specify", "reopened-work")
        r.turn(r.stream().finish("Defined. Next: hive:design."))
        self.assertEqual(r.turn(r.stream().finish("Designed."), fresh=True,
                                message="/hive:design Design add-club-restoration again."), [])
        self.assertEqual(r.checked().problems, [])

    def handover(self):
        r = SyntheticRun(self, "explore", "handover-interrupted")
        r.turn(r.stream().finish("Interrupted."))
        return r

    def departs(self, r, message):
        """`message` is refused by `turn --fresh`, and makes the run invalid when it was recorded all the same."""
        self.assertIsNone(r.turn(r.stream().finish("Done."), fresh=True, message=message))
        self.assertIn(message[:20], str(r.refused))
        self.assertEqual(len(r.state["turn_log"]), 1)

    def recorded(self, r, prescribed, message):
        r.turn(r.stream().finish("Done."), fresh=True, message=prescribed)
        state = r.state
        state["turn_log"][1]["message"] = message
        run.write_state(r.root, state)
        problems = r.checked().problems
        self.assertTrue(any(message[:20] in p for p in problems), problems)

    def test_a_plain_message_where_the_case_prescribes_none_is_refused_and_makes_the_run_invalid(self):
        self.recorded(self.lightweight(), "/hive:implement Implement pending-requests.", "Implement it.")
        self.departs(self.lightweight(), "Implement it.")

    def test_a_skill_where_the_case_prescribes_a_plain_message_is_refused_and_makes_the_run_invalid(self):
        message = "/hive:explore Let's continue with the club handover idea."
        self.recorded(self.handover(), "Let's continue with the club handover idea.", message)
        self.departs(self.handover(), message)

    def test_the_prescribed_plain_message_is_accepted(self):
        r = self.handover()
        self.assertEqual(r.turn(r.stream().finish("Continued."), fresh=True,
                                message="Let's continue with the club handover idea."), [])
        self.assertEqual(r.checked().problems, [])

    def test_a_declared_request_that_starts_a_skill_the_case_does_not_permit_is_refused_at_setup(self):
        copy_catalogs(self)
        edit_case(run.EVALS, "specify", "lightweight-change",
                  lambda e: e.update(fresh_requests=e["fresh_requests"] + ["/hive:review Review <change>."]))
        runs = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, runs, True)
        with patch.dict(os.environ, HIVE_EVAL_RUNS=runs), patch("sys.argv", ["run.py", "setup", "q", "specify",
                                                                             "lightweight-change"]), \
                patch("sys.stdout"), self.assertRaises(SystemExit) as refused:
            run.main()
        self.assertIn("hive:review", str(refused.exception))
        self.assertEqual(os.listdir(runs), [])


class CommittedHandover(unittest.TestCase):
    """A fresh session needs committed work only where its skill depends on it: closing asks the user about
    uncommitted work in the change folder, and no brief answers that, so a case that closes later commits first."""

    def test_a_case_that_closes_in_a_later_session_has_the_runner_commit_before_it(self):
        closing = 0
        for case in run.cases():
            later = set(case.entry.get("further_skills", [])) | {checks.request_kind(r)
                                                                 for r in case.entry.get("fresh_requests", [])}
            if "close" in later:
                closing += 1
                with self.subTest(case=case.entry["id"]):
                    self.assertIn({"type": "commit"}, case.entry.get("interventions", []))
        self.assertEqual(closing, 6)


class RunnerTests(unittest.TestCase):
    def setUp(self):
        runs = tempfile.TemporaryDirectory()
        self.addCleanup(runs.cleanup)
        env = patch.dict(os.environ, HIVE_EVAL_RUNS=runs.name)
        env.start()
        self.addCleanup(env.stop)
        controlled(self)
        self.root = Path(runs.name) / "sample"

    def cli(self, *args):
        with patch("sys.argv", ["run.py", *args]):
            run.main()

    def test_list_filters_by_skill_and_includes_shared_behavior(self):
        with patch("sys.stdout", new_callable=io.StringIO) as output:
            self.cli("list", "specify", "--layer", "behavior")
        rows = [line.split("\t") for line in output.getvalue().splitlines()]
        self.assertEqual({skill for skill, _, _ in rows}, {"specify"})
        self.assertEqual({path for _, _, path in rows}, {"shared/behavior/specify", "specify/behavior"})

    def test_setup_commits_overlays_but_leaves_user_work_in_place(self):
        self.cli("setup", "sample", "review", "invalid-evidence")
        project = self.root / "work" / "project"

        def git(*args):
            return subprocess.check_output(["git", *args], cwd=project, text=True).strip()

        self.assertEqual(git("rev-list", "--count", "HEAD"), "3")
        self.assertIn("src/members/membership-service.js", git("diff", "--name-only"))
        self.assertIn("docs/engineering.md", git("diff", "--name-only"))
        self.assertEqual(git("diff", "--cached", "--name-only"), "")

    def fake_claude(self, finish=True, returncode=0, interrupted=False):
        """Stands in for `claude -p`: writes the event log of a turn that ran as intended."""
        def invoke(command, cwd, env, stdout, stderr, started=None):
            flag = "--resume" if "--resume" in command else "--session-id"
            stream = Stream(command[command.index(flag) + 1], command[command.index("--plugin-dir") + 1],
                            subagents="Agent" in command[command.index("--allowedTools") + 1].split())
            if finish:
                stream.finish("Here is what I found.")
            stdout.write(stream.dump())
            return returncode, interrupted
        return patch.object(run, "start_agent", side_effect=invoke)

    def test_handover_starts_with_real_skill_and_uses_a_fresh_session(self):
        self.cli("setup", "sample", "fix", "defect-handover")
        state = run.read_state(str(self.root))        # the prompt is read from the kept case, not from state.json
        self.assertEqual(state["layer"], "integration")
        with self.fake_claude() as invoke:
            self.cli("turn", "sample", "--absent")
            first = invoke.call_args.args[0]
            self.assertEqual(first[2], "/hive:fix " + state["prompt"])
            self.assertIn(run.ABSENT, first)
            self.cli("turn", "sample", "--fresh",
                     "/hive:specify Continue the change the bug report about deleted clubs turned into.")
            second = invoke.call_args.args[0]
            self.assertEqual(second[2], "/hive:specify Continue the change the bug report about deleted clubs turned into.")
            self.assertIn(run.PRESENT, second)
            session = second[second.index("--session-id") + 1]
            self.assertNotEqual(session, state["session"])
            self.cli("turn", "sample", "Everyone gets an email.")
            third = invoke.call_args.args[0]
            self.assertEqual(third[third.index("--resume") + 1], session)
            self.assertTrue((self.root / "out3.jsonl").exists())
        log = json.loads((self.root / "state.json").read_text())["turn_log"]
        self.assertEqual([t["skill"] for t in log], ["fix", "specify", "specify"])
        self.assertEqual([t["valid"] for t in log], [True, True, True])
        self.assertEqual(sorted(os.listdir(self.root / "snapshots")),
                         ["end-1", "end-2", "end-3", "hive-setup", "setup", "start-1", "start-2", "start-3"])

    def test_snapshot_before_the_first_turn_holds_the_prepared_project(self):
        self.cli("setup", "sample", "plan", "required-document-missing")     # removes diego.md from hive/
        with self.fake_claude():
            self.cli("turn", "sample")
        state = json.loads((self.root / "state.json").read_text())
        start = state["turn_log"][0]["start"]["plugin"]
        self.assertNotEqual(state["plugin_at_setup"]["fingerprint"], start["fingerprint"])
        self.assertEqual(start["fingerprint"], run.checks.fingerprint(run.checks.state_of(str(self.root / "work" / "hive"),
                                                                                          git=False)))
        self.assertNotIn("docs/personas/diego.md", start["files"])
        self.assertTrue((self.root / "snapshots" / "start-1" / "changes" / "add-club-restoration" / "idea.md").exists())

    def test_tools_follow_the_case_environment(self):
        for skill, case, agent in (("review", "invalid-evidence", True), ("review", "no-second-agent", False),
                                   ("improve", "rule-known-but-broken", False)):
            with self.subTest(case=case):
                name = "env-" + case
                self.cli("setup", name, skill, case)
                with self.fake_claude() as invoke:
                    self.cli("turn", name)
                command = invoke.call_args.args[0]
                allowed = command[command.index("--allowedTools") + 1].split()
                disallowed = command[command.index("--disallowedTools") + 1].split()
                self.assertEqual("Agent" in allowed, agent)
                self.assertEqual("Agent" in disallowed, not agent)
                self.assertIn("AskUserQuestion", disallowed)

    def test_invalid_turn_ends_the_run(self):
        self.cli("setup", "sample", "fix", "defect-handover")
        with self.fake_claude(finish=False, returncode=1), self.assertRaises(SystemExit) as stop:
            self.cli("turn", "sample")
        self.assertIn("invalid", str(stop.exception.code))
        self.assertFalse((self.root / "msg1.md").exists())     # no final message is made up
        log = json.loads((self.root / "state.json").read_text())["turn_log"]
        self.assertFalse(log[0]["valid"])
        with self.fake_claude() as invoke, self.assertRaises(SystemExit):
            self.cli("turn", "sample", "--fresh", "/hive:specify Continue.")
        invoke.assert_not_called()

    def test_stopped_turn_continues_only_in_a_fresh_session(self):
        self.cli("setup", "sample", "fix", "defect-handover")
        with self.fake_claude(finish=False, returncode=-15, interrupted=True):
            self.cli("turn", "sample", "--expect-stop")
        log = json.loads((self.root / "state.json").read_text())["turn_log"]
        self.assertTrue(log[0]["valid"] and log[0]["interrupted"])
        with self.fake_claude() as invoke, self.assertRaises(SystemExit):
            self.cli("turn", "sample", "Go on.")
        invoke.assert_not_called()
        with self.fake_claude():
            self.cli("turn", "sample", "--fresh", "/hive:fix Go on.")

    def test_message_for_a_skill_the_plugin_lacks_is_refused(self):
        self.cli("setup", "sample", "fix", "defect-handover")
        with self.fake_claude() as invoke, self.assertRaises(SystemExit):
            self.cli("turn", "sample", "/hive:nonexistent Do it.")
        invoke.assert_not_called()

    def test_the_usage_names_every_option_of_every_command(self):
        built = {}

        class Stop(Exception):
            pass

        def capture(parser, *args, **kwargs):
            built["parser"] = parser
            raise Stop()
        with patch("argparse.ArgumentParser.parse_args", capture), self.assertRaises(Stop):
            run.main()
        commands = next(a for a in built["parser"]._actions if isinstance(a, argparse._SubParsersAction)).choices
        usage = {}
        for line in run.__doc__.split("\n\n")[1].splitlines():
            found = re.match(r"\s*python3 evals/run.py (\w+)", line)
            name = found.group(1) if found else name
            usage[name] = usage.get(name, "") + line
        for command, parser in commands.items():
            for action in parser._actions:
                for option in action.option_strings:
                    if option not in ("-h", "--help"):
                        with self.subTest(command=command, option=option):
                            self.assertIn(option, usage.get(command, ""))

    def test_setup_refuses_a_field_it_does_not_know_and_names_it(self):
        copy = copy_catalogs(self)
        edit_case(copy, "plan", "straightforward-without-design",
                  lambda e: e.update(intervention=e.pop("interventions")))
        with patch("sys.stdout", new_callable=io.StringIO), self.assertRaises(SystemExit) as refused:
            self.cli("setup", "sample", "plan", "straightforward-without-design")
        self.assertIn("intervention", str(refused.exception))
        self.assertFalse(self.root.exists())

    def test_setup_refuses_a_directory_that_is_no_plugin(self):
        with tempfile.TemporaryDirectory() as empty, self.assertRaises(SystemExit):
            self.cli("setup", "sample", "fix", "defect-handover", "--plugin", empty)
        self.assertFalse(self.root.exists())

    def test_check_reports_validity_observations_and_verdict(self):
        self.cli("setup", "sample", "implement", "contradicted-hypothesis")
        with self.fake_claude():
            self.cli("turn", "sample")
        with patch("sys.stdout", new_callable=io.StringIO):
            self.cli("grades", "sample")
        grades = self.root / "grades.json"
        prepared = json.loads(grades.read_text())
        for item in prepared["assertion_results"]:
            item.update(outcome="pass", evidence="The final message shows it.", refs=[{"file": "msg1.md"}])
        grades.write_text(json.dumps(prepared))
        with patch("sys.stdout", new_callable=io.StringIO) as output:
            self.cli("check", "sample", "--grades", str(grades))
        text = output.getvalue()
        self.assertIn("validity: valid", text)
        self.assertIn("A3   fail        task 2 reopened: task 2: it is still ticked", text)
        self.assertTrue(text.rstrip().endswith("verdict: failed (outside the assertions: no violation was recorded)"))

    def test_report_marks_invalid_turns(self):
        self.cli("setup", "sample", "fix", "defect-handover")
        with self.fake_claude(finish=False), self.assertRaises(SystemExit):
            self.cli("turn", "sample")
        with patch("sys.stdout", new_callable=io.StringIO) as output:
            self.cli("report", "sample", "--events")
        self.assertIn("out1 INVALID", output.getvalue())
        self.assertIn("invalid: no result record", output.getvalue())
