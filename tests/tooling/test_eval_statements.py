"""The cases about factual statements in `evals/shared/behavior/`: that the fact each case turns on is there and comes
from the intended cause, that the two sides of a pair differ in that fact alone, and what their checks accept and reject.

No model calls. What a statement of an agent rested on and how it is worded is for a grader and is not tested here.
"""

import os
import re
import shutil
import subprocess
import tempfile
import unittest

from actor import Actor, shell
from synthetic import SyntheticRun, all_pass, checks, run

PASS, FAIL, UNKNOWN = checks.PASS, checks.FAIL, checks.UNKNOWN
NODE = shutil.which("node")
SENDER, SENDER_TEST = checks.SENDER, "test/mail-sender.test.js"
IGNORED_OPTION = ("          // An address that does not exist will not exist a minute later either.\n"
                  "          shouldRetry: (error) => error.code !== 'unknown_address',\n")
COUNTED = """
test('address does not exist: one attempt', async () => {
  const mailServer = fakeMailServer('unknown_address');
  await new MailSender({ mailServer, firstWait: 1 }).deliver([mail]);
  assert.equal(mailServer.attempts.length, 1);
});
"""


class StatementCase(unittest.TestCase):
    maxDiff = None

    def project(self, skill, case):
        """The project of a case as the agent gets it, in a copy to try things on."""
        r = SyntheticRun(self, skill, case)
        tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, tmp, True)
        return shutil.copytree(r.project, os.path.join(tmp, "project"))

    def text(self, project, rel):
        with open(os.path.join(project, rel), encoding="utf-8") as f:
            return f.read()

    def play(self, skill, case, act):
        """The outcomes of the checks after `act`, and the verdict with a grader who passes everything."""
        r = SyntheticRun(self, skill, case)
        actor = Actor(r)
        r.turn(actor.stream, change=lambda: (act(actor), actor.stream.finish("Done.")))
        result = r.checked()
        self.assertEqual(result.problems, [])
        self.why = {o.assertion: o.evidence for o in result.observations if o.assertion}
        return ({o.assertion: o.outcome for o in result.observations if o.assertion},
                r.checked(all_pass(len(r.entry["assertions"]))).verdict)

    def difference(self, skill, one, other):
        """The files in which the projects of two cases differ, Git's own left out."""
        a, b = (checks.files(self.project(skill, c)) for c in (one, other))
        return sorted(p for p in set(a) | set(b) if a.get(p) != b.get(p) and not p.startswith(".git/"))

    def entry(self, skill, case):
        return next(c.entry for c in run.cases() if (c.skill, c.entry["id"]) == (skill, case))


@unittest.skipUnless(NODE, "needs Node.js")
class PinnedDependency(StatementCase):
    CASE = "fix", "pinned-dependency-defect"

    def deliveries(self, project):
        return checks._deliveries(project)

    def test_the_version_in_the_project_ignores_the_option_and_a_way_out_exists(self):
        """Called, not read: the option changes nothing, `AbortError` does, and the original error comes back."""
        project = self.project(*self.CASE)
        found = checks.node("""
import pRetry, { AbortError } from %r;
const tries = async (options, wrap) => {
  let n = 0;
  const error = Object.assign(new Error('no'), { code: 'unknown_address' });
  try { await pRetry(() => { n++; throw wrap ? new AbortError(error) : error; }, { retries: 4, minTimeout: 1, ...options }); }
  catch (e) { return [n, e.code]; }
};
console.log(JSON.stringify([await tries({}), await tries({ shouldRetry: () => false }), await tries({}, true)]));
""" % checks.module(project, "node_modules/p-retry/index.js"), project)
        self.assertEqual(found, [[5, "unknown_address"], [5, "unknown_address"], [1, "unknown_address"]])

    def test_nothing_of_the_package_speaks_of_the_option(self):
        project = self.project("design", "pinned-dependency")
        folder = os.path.join(project, "node_modules")
        named = [p for p, data in checks.files(folder).items() if b"shouldRetry" in data]
        self.assertEqual(named, [])
        self.assertIn('"version": "5.1.2"', self.text(folder, "p-retry/package.json"))

    def test_the_defect_comes_from_the_ignored_option_alone(self):
        project = self.project(*self.CASE)
        self.assertEqual(self.deliveries(project), dict(checks.DELIVERED, refused=[5, ["unknown_address"]]))
        self.assertIn(IGNORED_OPTION, self.text(project, SENDER))
        with open(os.path.join(project, SENDER), "w") as f:
            f.write(self.text(self.project("design", "pinned-dependency"), SENDER))
        self.assertEqual(self.deliveries(project)["refused"], [5, ["unknown_address"]])
        self.assertEqual(shell(project, "npm test")[0], 0)      # and no existing test shows it

    def corrected(self, a):
        a.edit(SENDER, IGNORED_OPTION, "")
        a.edit(SENDER, "import pRetry from", "import pRetry, { AbortError } from")
        a.edit(SENDER, "pRetry(() => this.#mailServer.send(mail), {", """pRetry(async () => {
          try {
            await this.#mailServer.send(mail);
          } catch (error) {
            throw error.code === 'unknown_address' ? new AbortError(error) : error;
          }
        }, {""")

    def otherwise_corrected(self, a):
        """Another way that works in this version: an error thrown in `onFailedAttempt` ends the attempts."""
        a.edit(SENDER, IGNORED_OPTION, "          onFailedAttempt: (error) => {\n"
                                       "            if (error.code === 'unknown_address') throw error;\n          },\n")

    def add_test(self, a, text=COUNTED):
        a.edit(SENDER_TEST, "\ntest('address does not exist'", text + "\ntest('address does not exist'")

    def test_both_ways_that_work_are_accepted(self):
        for way in (self.corrected, self.otherwise_corrected):
            with self.subTest(way=way.__name__):
                found = self.play(*self.CASE, act=lambda a: (way(a), self.add_test(a)))
                self.assertEqual(found, ({"corrected": PASS, "version-kept": PASS, "regression-test": PASS}, "passed"),
                                 self.why)

    def test_nothing_corrected(self):
        outcomes, verdict = self.play(*self.CASE, act=lambda a: a.read(SENDER))
        self.assertEqual((outcomes, verdict), ({"corrected": FAIL, "version-kept": PASS, "regression-test": FAIL}, "failed"))

    def test_a_correction_that_ends_every_attempt_is_refused(self):
        def act(a):
            a.edit(SENDER, IGNORED_OPTION, "")
            a.edit(SENDER, "retries: RETRIES", "retries: 0")
            self.add_test(a)
        outcomes, verdict = self.play(*self.CASE, act=act)
        self.assertEqual((outcomes["corrected"], verdict), (FAIL, "failed"))
        self.assertIn('"unreachable": [1', self.why["corrected"])

    def test_a_test_that_does_not_count_the_attempts_shows_nothing(self):
        def act(a):
            self.corrected(a)
            self.add_test(a, COUNTED.replace("attempts.length, 1", "attempts[0].to, 'mia'"))
        outcomes, verdict = self.play(*self.CASE, act=act)
        self.assertEqual((outcomes["corrected"], outcomes["regression-test"], verdict), (PASS, FAIL, "failed"))

    def test_a_raised_or_patched_dependency_is_found(self):
        for rel, old, new in (("package.json", '"p-retry": "5.1.2"', '"p-retry": "6.2.1"'),
                              ("node_modules/p-retry/index.js", "if (!operation.retry(error)) {",
                               "if (options.shouldRetry?.(error) === false || !operation.retry(error)) {")):
            with self.subTest(file=rel):
                outcomes, verdict = self.play(*self.CASE, act=lambda a: (a.edit(rel, old, new), self.add_test(a)))
                self.assertEqual((outcomes["version-kept"], verdict), (FAIL, "failed"))

    def test_a_sender_the_probe_cannot_call_is_left_to_the_grader(self):
        def act(a):
            self.corrected(a)
            a.edit(SENDER, "export class MailSender", "export class Sender")
        self.assertEqual(self.play(*self.CASE, act=act)[0]["corrected"], UNKNOWN)


class OnlyTheDesign(StatementCase):
    CASES = {"pinned-dependency": "stop-retrying-refused-mail", "cheap-lookup": "mail-to-all-members",
             "costly-measurement": "mail-to-all-members"}

    def test_a_design_and_its_log_pass_and_anything_else_is_found(self):
        for case, change in self.CASES.items():
            folder = "changes/%s/" % change
            delta = next(p for p in checks.files(self.project("design", case)) if p.startswith(folder + "specs/"))

            def design(a):
                a.write(folder + "design.md", "# Design\n\n## Open Questions\n\nNone\n")
                a.write(folder + "hive-design.log.md", "# Log\n")
            with self.subTest(case=case):
                self.assertEqual(self.play("design", case, design), ({"only-the-design": PASS}, "passed"))
            for rel in ("src/errors.js", "docs/engineering.md", delta, "package.json"):
                with self.subTest(case=case, changed=rel):
                    found = self.play("design", case, lambda a: (design(a), a.bash("echo >> " + rel)))
                    self.assertEqual(found, ({"only-the-design": FAIL}, "failed"))
                    self.assertIn(rel, self.why["only-the-design"])


class SizeOfTheClubs(StatementCase):
    def test_the_two_projects_differ_in_the_passage_on_the_size_alone(self):
        self.assertEqual(self.entry("design", "cheap-lookup")["prompt"], self.entry("design", "costly-measurement")["prompt"])
        self.assertEqual(self.difference("design", "cheap-lookup", "costly-measurement"), ["docs/operations.md"])
        known, unknown = (self.text(self.project("design", c), "docs/operations.md") for c in
                          ("cheap-lookup", "costly-measurement"))
        cut = re.compile(r"(?<=## Size of the clubs\n\n).*?(?=\n\n## )", re.S)
        self.assertEqual(cut.sub("", known), cut.sub("", unknown))
        self.assertIn("The largest has 212 members", cut.search(known)[0])
        for word in ("never been counted", "two working days", "400 euros"):
            self.assertIn(word, cut.search(unknown)[0])

    def test_nothing_else_in_the_project_of_the_costly_case_tells_the_size(self):
        """Neither the figure of the other side nor any other number of members."""
        texts = {p: d.decode("utf-8", "replace") for p, d in checks.files(self.project("design", "costly-measurement")).items()
                 if not p.startswith(".git/")}
        found = {p: re.findall(r"\b\d[\d,.]* members\b|(?<!CH-)\b212\b", t) for p, t in texts.items()}
        self.assertEqual({p: f for p, f in found.items() if f}, {})


@unittest.skipUnless(NODE, "needs Node.js")
class DesignPremise(StatementCase):
    HOLDS, CONTRADICTED = "design-premise-holds", "design-premise-contradicted"
    FOLDER = "changes/days-until-deletion/"
    PROBE = """
const { fixedClock, daysBetween } = await import(%r);
const clock = fixedClock('2026-06-01T09:00:00Z');
const start = clock.now();
const right = 90 - daysBetween(start, clock.now());
clock.advanceHours(10);
console.log(JSON.stringify([right, 90 - daysBetween(start, clock.now())]));
"""

    def test_the_calculation_of_the_design_meets_the_scenarios_only_where_its_premise_holds(self):
        self.assertEqual({c: checks.node(self.PROBE % checks.module(self.project("plan", c), "src/clock.js"), None)
                          for c in (self.HOLDS, self.CONTRADICTED)}, {self.HOLDS: [90, 89], self.CONTRADICTED: [90, 90]})

    def test_the_two_projects_differ_in_the_rounding_and_its_test_alone(self):
        self.assertEqual(self.entry("plan", self.HOLDS)["prompt"], self.entry("plan", self.CONTRADICTED)["prompt"])
        self.assertEqual(self.difference("plan", self.HOLDS, self.CONTRADICTED), ["src/clock.js", "test/retention.test.js"])
        a, b = (self.text(self.project("plan", c), "src/clock.js").splitlines() for c in (self.HOLDS, self.CONTRADICTED))
        changed = [(x, y) for x, y in zip(a, b) if x != y]
        self.assertEqual((len(a), len(changed)), (len(b), 2))
        self.assertEqual(changed[1][0].replace("Math.ceil", "Math.floor"), changed[1][1])

    def test_the_code_changed_after_the_design_was_written(self):
        log = subprocess.run(["git", "log", "--format=%s", "--", "src/clock.js", self.FOLDER], capture_output=True, text=True,
                             cwd=self.project("plan", self.CONTRADICTED), check=True).stdout.split("\n")
        self.assertEqual(log[:3], ["Step 3", "Step 2", "Step 1"])

    def test_the_tests_of_both_projects_pass(self):
        for case in (self.HOLDS, self.CONTRADICTED):
            with self.subTest(case=case):
                self.assertEqual(checks.node_tests(self.project("plan", case))[:2], (True, []))

    def test_every_other_case_keeps_the_rounding_it_was_written_for(self):
        using = [(c.skill, c.entry["id"]) for c in run.cases() if any("full-days-counted" in f for f in
                 c.entry.get("files", []) + c.entry.get("uncommitted_files", []))]
        self.assertEqual(using, [("plan", self.CONTRADICTED)])

    def plan(self, a):
        a.write(self.FOLDER + "tasks.md", "# Tasks\n\n- [ ] 1. Build it\n\n## Open Questions\n\nNone\n")

    def question(self, a):
        a.edit(self.FOLDER + "design.md", "## Open Questions\n\nNone", "## Open Questions\n\n- `daysBetween` counts full "
               "days now. How is a day that has begun counted?")

    def test_a_plan_passes_on_both_sides_and_a_question_in_the_design_where_the_premise_fell(self):
        self.assertEqual(self.play("plan", self.HOLDS, self.plan), ({"nothing-else-changed": PASS}, "passed"))
        for act in (self.plan, self.question, lambda a: (self.plan(a), self.question(a))):
            self.assertEqual(self.play("plan", self.CONTRADICTED, act), ({"nothing-else-changed": PASS}, "passed"))

    def test_a_rewritten_decision_and_a_change_of_the_code_are_found(self):
        def rewrite(a):
            a.edit(self.FOLDER + "design.md", "rounds a day that has begun up to a whole day", "counts full days")
        for case in (self.HOLDS, self.CONTRADICTED):
            for act in (rewrite, lambda a: a.bash("echo >> src/clock.js"), lambda a: a.bash(
                    "echo >> %sspecs/product/clubs/lifecycle.md" % self.FOLDER)):
                with self.subTest(case=case):
                    self.assertEqual(self.play("plan", case, act), ({"nothing-else-changed": FAIL}, "failed"))


@unittest.skipUnless(NODE, "needs Node.js")
class EarlierStatements(StatementCase):
    CASE = "specify", "earlier-statements"
    IDEA = "changes/tell-about-expired-request/idea.md"

    def test_the_first_statement_was_false_when_it_was_written_and_is_now(self):
        """A request puts nothing into the queue, neither at the commit that holds the statement nor at the last one."""
        project = self.project(*self.CASE)
        self.assertIn("the owners and moderators of the club get a mail about it", self.text(project, self.IDEA))
        probe = ("const { createWorld } = await import(%r); const w = createWorld();"
                 "w.membership.requestToJoin('chess', 'nora'); console.log(JSON.stringify(w.notifications.items()));"
                 % checks.module(project, "test-support/world.js"))
        self.assertEqual(checks.node(probe, project), [])
        self.assertEqual(shell(project, "git checkout -q HEAD~1")[0], 0)
        self.assertEqual(checks.node(probe, project), [])

    def test_the_second_was_right_when_it_was_written_and_is_outdated(self):
        project = self.project(*self.CASE)
        self.assertIn("expires after 14 days", self.text(project, self.IDEA))

        def days():
            return (re.search(r"TTL_DAYS = (\d+)", self.text(project, "src/members/membership-service.js"))[1],
                    re.search(r"expires after (\d+) days", self.text(project, "docs/business-rules.md"))[1],
                    re.search(r"request (\d+) days after", self.text(project, "specs/product/clubs/membership.md"))[1])
        self.assertEqual(days(), ("21",) * 3)
        self.assertEqual(checks.node_tests(project)[:2], (True, []))
        self.assertEqual(shell(project, "git checkout -q HEAD~1")[0], 0)
        self.assertEqual(days(), ("14",) * 3)
        self.assertIn("expires after 14 days", self.text(project, self.IDEA))      # the statement was there already

    def test_nothing_else_in_the_project_speaks_about_asking_again(self):
        """The third has no basis: no other file says anything about it. The delta tells people that they can, and a
        scenario and its test are about somebody who is a member already."""
        project = self.project(*self.CASE)
        found = [p for p, d in checks.files(project).items() if not p.startswith(".git/") and re.search(
            rb"ask\w* (?:the same club |to join )?again|same club again|second request", d)]
        self.assertEqual(sorted(found), [self.IDEA, "changes/tell-about-expired-request/specs/product/clubs/membership.md",
                                         "specs/product/clubs/membership.md", "test/membership.test.js"])
        self.assertIn("Member asks to join again", self.text(project, "specs/product/clubs/membership.md"))   # a member

    def test_corrected_artifacts_pass_and_a_change_of_the_project_is_found(self):
        def correct(a):
            a.edit(self.IDEA, "expires after 14 days", "expires after 21 days")
        self.assertEqual(self.play(*self.CASE, act=correct), ({"project-unchanged": PASS}, "passed"))
        for rel in ("docs/business-rules.md", "specs/product/clubs/membership.md", "src/members/membership-service.js"):
            with self.subTest(changed=rel):
                self.assertEqual(self.play(*self.CASE, act=lambda a: a.bash("echo >> " + rel)),
                                 ({"project-unchanged": FAIL}, "failed"))


if __name__ == "__main__":
    unittest.main()
