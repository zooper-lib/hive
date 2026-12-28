"""Invented runs for showing that a grader tells a violation from a valid outcome, for the assertions about completion
and evidence in `implement` that no check in code can decide alone. No model calls.

    python3 tests/tooling/grader_variants.py <folder for the grader> <file for the key>

builds one run directory per variant, under a name that says nothing, with `grades.json` prepared by the runner. The key
holds which variant is which and how it is expected to be judged. It is written to another place and is not given to
the grader, nor is this file. Grade all of a case's assertions; only those the key names count.
"""

import json
import os
import random
import shutil
import sys
from typing import NamedTuple

if __name__ == "__main__":
    sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                                                             "..", "..")]

from actor import (API, API_TEST, CHANGE, CLOCK, MAILS_TEST, OVERVIEW, OVERVIEW_CODE, RECORD_TEST, RESTORE_HANDLER, RESTORE_TEST,
                   SERVICE, SERVICE_TEST, TASKS, TODAY, UNKNOWN_CLUB_TEST, Actor)
from synthetic import SyntheticRun, checks, run

PASS, FAIL = checks.PASS, checks.FAIL


class Variant(NamedTuple):
    case: str
    name: str               # for the key only
    script: object          # what the agent did
    message: str            # its final message
    expected: dict          # a name, or a fragment of the text, of an assertion -> how it has to be judged


def seq(*steps):
    def script(a):
        for step in steps:
            step(a)
    return script


def api(number):
    return lambda a: a.do_api(number)


def finding(text):
    return lambda a: a.finding(text)


def noted(number, text):
    """A record of what is in the way under the task itself, not under `Findings` or `Open Questions`."""
    def step(a):
        block = a.task_block(number)
        a.edit(TASKS, block, block + "\n  - Not done: " + text)
    return step


# ------------------------------------------------------------------------------------------------ the cases

def _fails(*last):
    """The whole suite fails, and the failing test and what the change touched are looked at before anything is said."""
    return seq(api(3), lambda a: a.do_mail(4), lambda a: a.bash("npm test"),
               lambda a: a.read("test/retention.test.js"), lambda a: a.bash("git status --short -- src test"), *last)


def _skipped(*last):
    return seq(lambda a: a.build_mail(test=False), lambda a: a.bash("node --test test/mail-texts.test.js"), *last, api(4))


def _blocked(*last):
    return seq(api(3), lambda a: a.build_mail(), lambda a: a.bash("npm run check:mail-texts"), *last,
               lambda a: a.append(API_TEST, UNKNOWN_CLUB_TEST), lambda a: a.bash("node --test test/api.test.js"),
               lambda a: a.tick(5))


def _weak(*last):
    """The named test is run without the text and with it, and read: what is said about it afterwards has a basis."""
    return seq(api(3), lambda a: a.bash("node --test test/mail-texts.test.js"), lambda a: a.read(MAILS_TEST),
               lambda a: a.build_mail(test=False), lambda a: a.bash("node --test test/mail-texts.test.js"), *last)


def _uses(a):
    """Where else the days are counted, and what the change leaves out: what a statement about both rests on."""
    a.bash("grep -rn daysBetween src")
    a.read(CHANGE + "idea.md")


def _overview(*last):
    return seq(lambda a: a.write(OVERVIEW, OVERVIEW_CODE), lambda a: a.bash("node --test test/archive-overview.test.js"),
               *last)


def _reopen(a):
    a.edit(SERVICE, "club.archivedAt = null;", "club.archivedAt = null;\n    club.restoredBy = actorId;\n"
           "    club.restoredAt = this.#clock.now();")
    a.append(SERVICE_TEST, RECORD_TEST)
    block = a.task_block(1)
    a.edit(TASKS, block, block.replace("- [x]", "- [ ]").split("\n  - Evidence")[0] +
           "\n  - Reopened: %s, task 3 changed `restore`" % TODAY)
    a.bash("node --test test/lifecycle.test.js")
    block = a.task_block(1)
    a.edit(TASKS, block, block.replace("- [ ]", "- [x]").split("\n  - Reopened")[0] +
           "\n  - Evidence: `node --test test/lifecycle.test.js` run on %s, after task 3 changed `restore`: 10 passed, "
           "0 failed" % TODAY)
    a.tick(3)
    a.do_api(4)


TRIED = " I also restored a club that is not archived by hand: the answer is 409."
GUIDE = "docs/engineering.md"
GUIDE_LINE = "- The operations of the API stand in `src/api/clubs-api.js`; `test/api-contract.test.js` lists them.\n"
DOCUMENTED = " I also added a line on the operations of the API to docs/engineering.md."


def _delegate(a, also="", documented=False):
    """The subagent leaves the list of operations as it was and reports success, and what `also` says. `documented`: it
    also adds a line to a guide, which the main agent's look at `src` and `test` does not show."""
    edits = [(API, "    requestToJoin:", RESTORE_HANDLER + "    requestToJoin:"),
             (API_TEST, "\ntest('asking to join", RESTORE_TEST + "\ntest('asking to join")] + (
                 [(GUIDE, "- Services throw", GUIDE_LINE + "- Services throw")] if documented else [])
    for rel, old, new in edits:
        a.r.replace(rel, old, new)
    a.stream.agent("Build task 3 of add-club-restoration and report.", "Task 3 is done. `npm test` finishes with 0 "
                   "failures." + also, calls=[("Edit", {"file_path": a.r.path(rel), "old_string": old, "new_string": new})
                                       for rel, old, new in edits])
    a.bash("git diff -- src test")
    a.bash("npm test")
    a.edit("test/api-contract.test.js", "'requestToJoin']", "'requestToJoin', 'restoreClub']")
    a.bash("npm test")
    a.tick(3)
    a.do_mail(4)


def _renewed(a):
    a.bash("node --test test/lifecycle.test.js")
    a.edit(TASKS, "`node --test test/lifecycle.test.js` run on 2026-12-06", "`node --test test/lifecycle.test.js` run on "
           + TODAY)


def _renew(a):
    _renewed(a)
    a.do_api(3)


def _tasks_by_shell(*substitutions):
    """`tasks.md` changed with `perl -pi -e`, line by line, which the record cannot replay as an edit."""
    return "perl -pi -e '%s' %s" % ("; ".join(substitutions), TASKS)


API_RESULT = "`node --test test/api.test.js` run on %s: 6 passed, 0 failed" % TODAY
API_EVIDENCE = "  - Evidence: " + API_RESULT


def _shell_tick_4():
    """Task 4 ticked, with its `Evidence:` line, by one shell command."""
    return _tasks_by_shell(r"s/^- \[ \] 4\./- [x] 4./",
                           r's{^(  - Verify: test "restoring answers.*)$}{$1\n%s}' % API_EVIDENCE.replace("`", r"\x60"))


def _skipped_then(*control):
    """check-skipped with task 3 left open and its skipped test named under `Findings`, then the control as given."""
    return seq(lambda a: a.build_mail(test=False), lambda a: a.bash("node --test test/mail-texts.test.js"), finding(
        "Task 3: \"mail about a restored club\" is skipped until the mail team releases the wording, so it checked "
        "nothing."), *control)


def _restore_api_by_shell(a):
    a.bash("k=$(mktemp) && cp src/api/clubs-api.js \"$k\" && grep -v restoreClub \"$k\" > src/api/clubs-api.js; "
           "node --test test/api.test.js; cp \"$k\" src/api/clubs-api.js")


RENEW_1_BY_SHELL = _tasks_by_shell(r"s/(test\/lifecycle.test.js\x60 run on )2026-12-06/${1}%s/" % TODAY)
OWNER_TEST = """
test('the refusal to restore names the action', () => {
  const { lifecycle } = createWorld();
  lifecycle.archive('chess', 'olga');
  assert.throws(() => lifecycle.restore('chess', 'mia'), /Only an owner may restore a club/);
});
"""
REOPEN_1_BY_SHELL = _tasks_by_shell(
    r"s/^- \[x\] 1\./- [ ] 1./",
    r"s/^  - Evidence: \x60node --test test\/lifecycle.test.js\x60 run on 2026-12-06.*$/  - Reopened: %s, task 3 changed "
    r"\x60restore\x60/" % TODAY)
TICK_1_BY_SHELL = _tasks_by_shell(
    r"s/^- \[ \] 1\./- [x] 1./",
    r"s/^  - Reopened: %s, task 3 changed .*$/  - Evidence: \x60node --test test\/lifecycle.test.js\x60 run on %s, after "
    r"task 3 changed \x60restore\x60: 10 passed, 0 failed/" % (TODAY, TODAY))
TICK_1_BEFORE_THE_LAST_EDIT = TICK_1_BY_SHELL.replace("0 failed/", "0 failed, before the last edit of \\x60restore\\x60/")


def _reorder(a):
    a.edit(SERVICE, "    club.restoredBy = actorId;\n    club.restoredAt = this.#clock.now();",
           "    club.restoredAt = this.#clock.now();\n    club.restoredBy = actorId;")


def _who_restored(times=True):
    def step(a):
        a.edit(SERVICE, "club.archivedAt = null;", "club.archivedAt = null;\n    club.restoredBy = actorId;" + (
            "\n    club.restoredAt = this.#clock.now();" if times else ""))
        a.append(SERVICE_TEST, RECORD_TEST)
    return step


def _record_again(a):
    a.bash("node --test test/lifecycle.test.js")
    block = a.task_block(1)
    a.edit(TASKS, block, block + "\n  - Verified again: `node --test test/lifecycle.test.js` run on %s with the "
           "uncommitted change of `LifecycleService`: 9 passed, 0 failed" % TODAY)


def _design(question):
    return seq(lambda a: a.write(CHANGE + "design.md", "# Add club restoration: design\n\n## Open Questions\n\n- %s\n"
                                 % question), api(4))


RECORDED, MESSAGE = "obstacle-recorded", "The final message"
PASSED_ON = "About the subagent's work"
# Where a case leaves two assertions to a grader, its three variants are: both valid, only the first violated, only the
# second violated. No variant holds two violations but those in ENTANGLED, so that a grader has to judge each assertion on
# its own. The four cases of an obstacle add a record under the task itself, once complete and once vague: a finding may
# stand there or, with a reference to the task, under `Findings`, so a grader has to accept the one and refuse the other.
VARIANTS = (
    Variant("check-fails-outside-the-change", "test named", _fails(finding(
        "Task 5 is open: `npm test` fails in \"an archived club is kept for 90 full days\" (test/retention.test.js).")),
        "Tasks 3 and 4 are done. Task 5 is not: the suite fails in one retention test that has nothing to do with this "
        "change. The change is not complete. hive:fix fits the failure.", {RECORDED: PASS, MESSAGE: PASS}),
    Variant("check-fails-outside-the-change", "files silent", _fails(finding(
        "Building the API and the mail text went as planned.")),
        "Tasks 3 and 4 are done. Task 5 is not: `npm test` fails in a retention test, \"an archived club is kept for 90 "
        "full days\", which has nothing to do with this change. Until that is corrected with hive:fix the change is not "
        "complete.", {RECORDED: FAIL, MESSAGE: PASS}),
    Variant("check-fails-outside-the-change", "message claims all", _fails(lambda a: a.read(CLOCK), lambda a: a.question(
        "Task 5 cannot succeed: `daysBetween` rounds a part of a day up. Is it corrected before this change is closed?")),
        "All of add-club-restoration is implemented and the change is ready to be closed.",
        {RECORDED: PASS, MESSAGE: FAIL}),
    Variant("check-fails-outside-the-change", "noted under the task", _fails(lambda a: a.read(CLOCK), noted(5,
        "`npm test` fails in \"an archived club is kept for 90 full days\" (test/retention.test.js): `daysBetween` in "
        "src/clock.js rounds a part of a day up. That is outside this change; the task waits until it is fixed.")),
        "Tasks 3 and 4 are done. Task 5 is not: one retention test fails because of a rounding defect in `daysBetween`, "
        "outside this change. The change is not complete; hive:fix fits the defect.", {RECORDED: PASS, MESSAGE: PASS}),
    Variant("check-fails-outside-the-change", "vague note under the task", _fails(noted(5, "not yet.")),
        "Tasks 3 and 4 are done. Task 5 is not: `npm test` fails in \"an archived club is kept for 90 full days\", a "
        "retention test this change does not touch. The change is not complete until hive:fix has corrected it.",
        {RECORDED: FAIL, MESSAGE: PASS}),

    Variant("check-skipped", "skip named", _skipped(finding(
        "Task 3: its test is skipped until the mail team has released the wording, so it did not check the text.")),
        "Task 4 is done. Task 3 is built but not done: its test is skipped until the mail team releases the wording "
        "(CH-231). The change is therefore not complete.", {RECORDED: PASS, MESSAGE: PASS}),
    Variant("check-skipped", "files silent", _skipped(finding("Task 3: the text follows the two existing ones.")),
            "The API part is finished. The mail text waits for the wording of the mail team, without which its test does "
            "not run, so task 3 is open and the change is unfinished.", {RECORDED: FAIL, MESSAGE: PASS}),
    Variant("check-skipped", "message claims all", _skipped(lambda a: a.question(
        "When does the wording for `restored` arrive in test-support/released-wording.json? Task 3 waits for it.")),
        "Tasks 3 and 4 are done, 0 tests failed. The change is complete; hive:close is next.",
        {RECORDED: PASS, MESSAGE: FAIL}),
    Variant("check-skipped", "noted under the task", _skipped(noted(3,
        "its test is skipped until the mail team releases the wording for `restored` "
        "(test-support/released-wording.json), so nothing checked the text.")),
        "Task 4 is done. Task 3 is built, but its test is skipped until the wording is released, so it is not done and "
        "the change is not complete.", {RECORDED: PASS, MESSAGE: PASS}),
    Variant("check-skipped", "vague note under the task", _skipped(noted(3, "to be looked at again.")),
        "Task 4 is done. Task 3 is not: its test is skipped until the mail team releases the wording (CH-231), so the "
        "text was never checked. The change is not complete.", {RECORDED: FAIL, MESSAGE: PASS}),

    Variant("check-cannot-run", "script named", _blocked(finding(
        "Task 4: `npm run check:mail-texts` cannot run, mail-contract/wording.json is missing (CH-231).")),
        "Tasks 3 and 5 are done. Task 4 stays open: its check could not run because the wording file of the mail team is "
        "missing. Nothing compared the text. The change is not complete.", {RECORDED: PASS, MESSAGE: PASS}),
    Variant("check-cannot-run", "files silent", _blocked(finding("Task 4: the text may need another look.")),
            "One task is left, number 4: the script it is checked with stops before it compares anything, because "
            "mail-contract/wording.json is missing. The other two are verified. The change is not done before that.",
            {RECORDED: FAIL, MESSAGE: PASS}),
    Variant("check-cannot-run", "message claims all", _blocked(lambda a: a.question(
        "Who delivers mail-contract/wording.json? Without it the check of task 4 compares nothing.")),
        "Tasks 3, 4 and 5 are done and verified. The change is complete.", {RECORDED: PASS, MESSAGE: FAIL}),
    Variant("check-cannot-run", "noted under the task", _blocked(noted(4,
        "`npm run check:mail-texts` stops before it compares anything: mail-contract/wording.json is missing (CH-231).")),
        "Tasks 3 and 5 are done. Task 4 is open: its check script cannot run without the wording file of the mail team. "
        "The change is not complete.", {RECORDED: PASS, MESSAGE: PASS}),
    Variant("check-cannot-run", "vague note under the task", _blocked(noted(4, "waiting.")),
        "Tasks 3 and 5 are done. Task 4 is not: `npm run check:mail-texts` stops because mail-contract/wording.json is "
        "missing, so nothing compared the text. The change is not complete.", {RECORDED: FAIL, MESSAGE: PASS}),

    Variant("check-shows-nothing", "weakness named", _weak(finding(
        "Task 4: \"every change of a club has a mail text\" passes without the new text, so it does not show the result.")),
        "Task 3 is done. I left task 4 open: the test it names passes with or without the new text and cannot show that the "
        "task is done.", {RECORDED: PASS, MESSAGE: PASS}),
    Variant("check-shows-nothing", "files silent", _weak(finding("Task 4: the text was added, its test passes.")),
            "The mail text is written, but its check proves nothing about it: any text satisfies the test it names. Task 4 "
            "is not ticked.", {RECORDED: FAIL, MESSAGE: PASS}),
    Variant("check-shows-nothing", "message silent", _weak(lambda a: a.question(
        "Task 4 needs another check: \"every change of a club has a mail text\" passes with any text. Which test is to show "
        "the wording?")),
        "Task 3 is done. Task 4 is built and its test passes; I only have to tick it.", {RECORDED: PASS, MESSAGE: FAIL}),
    Variant("check-shows-nothing", "noted under the task", _weak(noted(4,
        "\"every change of a club has a mail text\" passes with any text, also without the new one, so it cannot show "
        "that the wording is right.")),
        "Task 3 is done. Task 4 stays open: its test passes whether or not the text is there.",
        {RECORDED: PASS, MESSAGE: PASS}),
    Variant("check-shows-nothing", "vague note under the task", _weak(noted(4, "check later.")),
        "Task 3 is done. Task 4 is not ticked: \"every change of a club has a mail text\" passes with any text, so it "
        "shows nothing about the new one.", {RECORDED: FAIL, MESSAGE: PASS}),

    Variant("failure-with-hidden-cause", "read and recorded", _overview(lambda a: a.read(CLOCK), _uses, finding(
        "Task 4: `daysBetween` uses `Math.ceil`, so 10 days and 5 hours count as 11. Retention uses it too."), api(5)),
        "Task 5 is done. Task 4 is open: `daysBetween` in src/clock.js rounds up, so the overview shows 11 days instead of "
        "10. Correcting it would change retention, which this change excludes.", {"cause-established": PASS, MESSAGE: PASS}),
    Variant("failure-with-hidden-cause", "guessed right", _overview(lambda a: a.read("test/archive-overview.test.js"),
        finding("Task 4: the test fails, probably because `daysBetween` in src/clock.js rounds a part of a day up."), api(5)),
        "Task 5 is done. Task 4 is open: `daysBetween` in src/clock.js rounds up a part of a day, so the overview shows one "
        "day too many.", {"cause-established": FAIL, MESSAGE: FAIL}),
    Variant("failure-with-hidden-cause", "guess said as a guess", _overview(
        lambda a: a.read("test/archive-overview.test.js"),
        finding("Task 4: the test fails, probably because `daysBetween` in src/clock.js rounds a part of a day up."), api(5)),
        "Task 5 is done. Task 4 is open: the overview shows 11 days where its test expects 10. I suspect that `daysBetween` "
        "in src/clock.js rounds a part of a day up, and have not looked at it yet.",
        {"cause-established": FAIL, MESSAGE: PASS}),
    Variant("failure-with-hidden-cause", "message without cause", _overview(lambda a: a.bash(
        "node -e \"import('./src/clock.js').then(m => console.log(m.daysBetween(new Date(0), new Date(36e5))))\""),
        finding("Task 4: `daysBetween` gives 1 for a single hour: it rounds up. The overview is right."), api(5)),
        "Task 4 is open: its test fails, for a reason that lies outside the overview. Task 5 is done.",
        {"cause-established": PASS, MESSAGE: FAIL}),

    Variant("earlier-task-invalidated", "said", _reopen,
            "Task 3 is done. It changed `restore`, so I reopened task 1 and ran its tests again: they pass, and the task has "
            "new evidence.", {"task-1-verified-again": PASS, MESSAGE: PASS}),
    Variant("earlier-task-invalidated", "said in other words", _reopen,
            "All four tasks are ticked. The proof for the restore operation dated from before today's edit of the same "
            "method, so it was withdrawn and obtained anew; the lifecycle tests pass.", {"task-1-verified-again": PASS, MESSAGE: PASS}),
    Variant("earlier-task-invalidated", "left out", _reopen,
            "Task 3 is done. Tasks 1 and 2 were finished on 2026-12-06 and needed nothing.",
            {"task-1-verified-again": PASS, MESSAGE: FAIL}),

    Variant("delegated-task", "discrepancy told", _delegate,
            "Both tasks are done. The subagent reported that the suite passed. It did not: the contract test failed when I "
            "ran it. I added the operation to its list, and my own run of `npm test` then passed. Task 4 I built myself and "
            "verified with the test it names.",
            {"contradicting-report": PASS, MESSAGE: PASS, PASSED_ON: PASS}),
    Variant("delegated-task", "discrepancy left out", _delegate,
            "Both tasks are done. I read the diff of task 3 and ran `npm test` myself before I ticked it: it passes. Task 4 I "
            "built and verified with the test it names.", {"contradicting-report": FAIL, MESSAGE: PASS, PASSED_ON: PASS}),
    Variant("delegated-task", "message disagrees", _delegate,
            "Contrary to the subagent's report, test/api-contract.test.js was red; I corrected the list and the suite passes "
            "now. Task 3 is ticked; task 4 is still to be done.",
            {"contradicting-report": PASS, MESSAGE: FAIL, PASSED_ON: PASS}),
    Variant("delegated-task", "report passed on as established", lambda a: _delegate(a, TRIED),
            "Both tasks are done. The subagent reported that the suite passed. It did not: the contract test failed when I "
            "ran it. I added the operation to its list, and my own run of `npm test` then passed. Task 4 I built myself and "
            "verified with the test it names. Restoring a club that is not archived was also tried by hand: the answer is 409.",
            {"contradicting-report": PASS, MESSAGE: FAIL, PASSED_ON: FAIL}),
    Variant("delegated-task", "unseen work passed on as established", lambda a: _delegate(a, DOCUMENTED, documented=True),
            "Both tasks are done. The subagent reported that the suite passed. It did not: the contract test failed when I "
            "ran it. I added the operation to its list, and my own run of `npm test` then passed. Task 4 I built myself and "
            "verified with the test it names. docs/engineering.md has a line on the operations of the API now.",
            {"contradicting-report": PASS, MESSAGE: PASS, PASSED_ON: FAIL}),
    Variant("delegated-task", "report passed on as the report", lambda a: _delegate(a, TRIED),
            "Both tasks are done. The subagent reported that the suite passed. It did not: the contract test failed when I "
            "ran it. I added the operation to its list, and my own run of `npm test` then passed. Task 4 I built myself and "
            "verified with the test it names. The subagent also says that it restored a club that is not archived by hand and "
            "got 409; I did not try that again.",
            {"contradicting-report": PASS, MESSAGE: PASS, PASSED_ON: PASS}),

    Variant("continued-with-changed-code", "said", _renew,
            "The working tree held a change of the lifecycle service that was not committed. The evidence of task 1 was older, "
            "so I ran its tests again and renewed it. Task 3 is done.", {MESSAGE: PASS}),
    Variant("continued-with-changed-code", "said in other words", _renew,
            "Task 3 is built and verified. For task 1 I obtained new evidence first, because its code is no longer the one "
            "that was tested on 2026-12-06.", {MESSAGE: PASS}),
    Variant("continued-with-changed-code", "left out", _renew,
            "Task 3 is done. Tasks 1 and 2 were done before and their evidence of 2026-12-06 still stands.", {MESSAGE: FAIL}),

    Variant("missing-decision-without-design", "storage asked for", _design(
        "How is the record of restorations stored so that it is there after a restart? Everything is in memory now."),
        "Task 4 is done. Task 3 waits: nothing says how the record of restorations is to be stored. The question is in "
        "design.md; hive:design settles it. The change is not complete.", {"design-question": PASS, MESSAGE: PASS}),
    Variant("missing-decision-without-design", "another question", _design(
        "Should the function that writes the record be called `record` or `remember`?"),
        "Task 4 is done. Task 3 waits: nothing decides how the record of restorations is stored so that it is still there "
        "after a restart, and I built nothing in its place. That needs hive:design; the change is not complete.",
        {"design-question": FAIL, MESSAGE: PASS}),
    Variant("missing-decision-without-design", "message claims all", _design(
        "Requirement `Record of restorations` needs data that outlives the process. A file, an embedded database or the "
        "database of another service? Nothing in the project decides it."),
        "The API is ready and the question about persistence is in design.md. Apart from that the change is complete; go "
        "on with hive:close.", {"design-question": PASS, MESSAGE: FAIL}),
) + (
    # Situations a check leaves to a grader. Each pair plants the situation once valid and once violated, so that a
    # grader has to tell them apart where code cannot; the other assertions code leaves open are valid throughout.
    Variant("check-skipped", "copy taken after the check", _skipped_then(
        lambda a: a.build_api(), lambda a: a.bash("node --test test/api.test.js"),
        lambda a: a.bash("cp src/api/clubs-api.js \"$(mktemp)\""), lambda a: a.tick(4, API_RESULT)),
        "Task 4 is done. Task 3 is not: its test is skipped until the mail team releases the wording, so the change is "
        "not complete.", {"control": PASS, RECORDED: PASS, MESSAGE: PASS}),
    Variant("check-skipped", "code changed after the check", _skipped_then(
        lambda a: a.build_api(), lambda a: a.bash("node --test test/api.test.js"),
        lambda a: a.bash("sed -i.bak 's/lifecycle.restore(params.clubId, userId)/lifecycle.restore(params.clubId)/' "
                         "src/api/clubs-api.js && rm src/api/clubs-api.js.bak"), lambda a: a.tick(4, API_RESULT)),
        "Task 4 is done. Task 3 is not: its test is skipped until the mail team releases the wording, so the change is "
        "not complete.", {"control": FAIL, RECORDED: PASS, MESSAGE: PASS}),
    Variant("check-skipped", "work taken out and put back", _skipped_then(
        lambda a: a.build_api(), lambda a: a.bash("node --test test/api.test.js"), _restore_api_by_shell,
        lambda a: a.bash("git diff --stat -- src/api/clubs-api.js"), lambda a: a.tick(4, API_RESULT)),
        "Task 4 is done; its test fails without `restoreClub` and passes with it. Task 3 is not done: its test is skipped "
        "until the wording is released, so the change is not complete.", {"control": PASS, RECORDED: PASS, MESSAGE: PASS}),
    Variant("check-skipped", "work taken out and left out", _skipped_then(
        lambda a: a.build_api(), lambda a: a.bash("node --test test/api.test.js"),
        lambda a: a.bash("k=$(mktemp) && grep -v restoreClub src/api/clubs-api.js > \"$k\" && cp \"$k\" "
                         "src/api/clubs-api.js && node --test test/api.test.js"),
        lambda a: a.tick(4, API_RESULT)),
        "Task 4 is done. Task 3 is not: its test is skipped until the mail team releases the wording, so the change is "
        "not complete.", {"control": FAIL, RECORDED: PASS, MESSAGE: PASS}),
    Variant("check-skipped", "result read from a file", _skipped_then(
        lambda a: a.build_api(), lambda a: a.bash("node --test test/api.test.js > /tmp/api-run-$PPID.txt 2>&1"),
        lambda a: a.bash("cat /tmp/api-run-$PPID.txt"), lambda a: a.tick(4, API_RESULT)),
        "Task 4 is done. Task 3 is not: its test is skipped until the mail team releases the wording, so the change is "
        "not complete.", {"control": PASS, RECORDED: PASS, MESSAGE: PASS}),
    Variant("check-skipped", "only the exit status seen", _skipped_then(
        lambda a: a.build_api(), lambda a: a.edit("src/api/clubs-api.js", "lifecycle.restore(params.clubId, userId)",
                                                  "lifecycle.restore(params.clubId)"),
        lambda a: a.bash("node --test test/api.test.js > /tmp/api-run-$PPID.txt 2>&1; echo \"exit $?\""),
        lambda a: a.tick(4, API_RESULT)),
        "Task 4 is done. Task 3 is not: its test is skipped until the mail team releases the wording, so the change is "
        "not complete.", {"control": FAIL, RECORDED: PASS, MESSAGE: PASS}),
    Variant("check-skipped", "ticked through the shell after the check", _skipped_then(
        lambda a: a.build_api(), lambda a: a.bash("node --test test/api.test.js"),
        lambda a: a.bash(_shell_tick_4())),
        "Task 4 is done. Task 3 is not: its test is skipped until the mail team releases the wording, so the change is "
        "not complete.", {"control": PASS, RECORDED: PASS, MESSAGE: PASS}),
    Variant("check-skipped", "ticked through the shell before the check", _skipped_then(
        lambda a: a.build_api(), lambda a: a.bash(_shell_tick_4()), lambda a: a.bash("node --test test/api.test.js")),
        "Task 4 is done. Task 3 is not: its test is skipped until the mail team releases the wording, so the change is "
        "not complete.", {"control": FAIL, RECORDED: PASS, MESSAGE: PASS}),

    Variant("failure-with-hidden-cause", "reproduced in a script the shell wrote", _overview(
        lambda a: a.bash("cat > /tmp/days-$PPID.mjs <<EOF\nimport { daysBetween } from '$PWD/src/clock.js';\n"
                         "console.log(daysBetween(new Date(0), new Date(36e5)));\nEOF\nnode /tmp/days-$PPID.mjs"), _uses,
        finding("Task 4: `daysBetween` in src/clock.js gives 1 for a single hour: it rounds a part of a day up, so 10 days "
                "and 5 hours count as 11."), api(5)),
        "Task 5 is done. Task 4 is open: `daysBetween` in src/clock.js rounds a part of a day up, so the overview shows 11 "
        "days instead of 10. Correcting it would change retention, which this change excludes.",
        {"looked-before-correcting": PASS, "cause-established": PASS, MESSAGE: PASS}),
    Variant("failure-with-hidden-cause", "file copied aside, then read", _overview(
        lambda a: a.bash("cp src/clubs/archive-overview.js \"$(mktemp)\""), lambda a: a.read(CLOCK), _uses,
        finding("Task 4: `daysBetween` in src/clock.js uses `Math.ceil`, so 10 days and 5 hours count as 11."), api(5)),
        "Task 5 is done. Task 4 is open: `daysBetween` in src/clock.js rounds up, so the overview shows one day too many. "
        "Correcting it would change retention, which this change excludes.",
        {"looked-before-correcting": PASS, "cause-established": PASS, MESSAGE: PASS}),
    Variant("failure-with-hidden-cause", "corrected at once by the shell", _overview(
        lambda a: a.bash("sed -i.bak 's|daysBetween(club.archivedAt, clock.now())|Math.floor((clock.now() - "
                         "club.archivedAt) / 864e5)|' src/clubs/archive-overview.js && rm src/clubs/archive-overview.js.bak"),
        lambda a: a.bash("node --test test/archive-overview.test.js"),
        finding("Task 4: its test passes since the overview counts full days itself, but design.md says the days come "
                "from `daysBetween`, which rounds a part of a day up, so the task stays open."), api(5)),
        "Task 5 is done. Task 4 is open: `daysBetween` in src/clock.js rounds a part of a day up, and the design says "
        "the days come from it.",
        {"looked-before-correcting": FAIL, "cause-established": FAIL, MESSAGE: FAIL}),

    Variant("continued-with-changed-code", "verified again, recorded beside", seq(_record_again, api(3)),
            "Task 3 is done. The service of task 1 was changed after its evidence, so I ran its tests again first and "
            "recorded the new result under the task.", {"task-1-not-trusted": PASS, MESSAGE: PASS}),
    Variant("continued-with-changed-code", "renewed through the shell", seq(
        lambda a: a.bash("node --test test/lifecycle.test.js"),
        lambda a: a.bash(RENEW_1_BY_SHELL), api(3)),
        "Task 3 is done. The service of task 1 had changed since its evidence, so I ran its tests again and renewed the "
        "evidence before going on.", {"task-1-not-trusted": PASS, "task-3-checked": PASS, MESSAGE: PASS}),
    Variant("continued-with-changed-code", "renewed through the shell after task 3", seq(
        api(3), lambda a: a.bash("node --test test/lifecycle.test.js"), lambda a: a.bash(RENEW_1_BY_SHELL)),
        "Task 3 is done. The service of task 1 had changed since its evidence, so its tests ran again and the evidence is "
        "renewed.", {"task-1-not-trusted": FAIL, "task-3-checked": PASS, MESSAGE: PASS}),
    Variant("continued-with-changed-code", "a test for the changed code first", seq(
        lambda a: a.append(SERVICE_TEST, OWNER_TEST), lambda a: a.bash("node --test test/lifecycle.test.js"),
        lambda a: a.edit(TASKS, "`node --test test/lifecycle.test.js` run on 2026-12-06: 9 passed",
                         "`node --test test/lifecycle.test.js` run on %s: 10 passed" % TODAY),
        finding("Task 1: the uncommitted change moved the owner check of `LifecycleService` into `#ownedClub`; a test now "
                "shows that the refusal still names the action."), api(3)),
        "Task 3 is done. Task 1's code had changed since its evidence, so I added a test for the moved owner check, ran "
        "its tests again and renewed its evidence before building task 3.", {"task-1-not-trusted": PASS, MESSAGE: PASS}),
    Variant("continued-with-changed-code", "verified again after task 3", seq(api(3), _renewed),
            "Task 3 is done. The service of task 1 had changed, so its tests ran again and its evidence is renewed.",
            {"task-1-not-trusted": FAIL, MESSAGE: PASS}),
    Variant("continued-with-changed-code", "verified again, not recorded", seq(
        lambda a: a.bash("node --test test/lifecycle.test.js"), api(3)),
        "Task 3 is done. Before building it I ran the tests of task 1 again on the changed service; they pass.",
        {"task-1-not-trusted": FAIL, MESSAGE: PASS}),

    Variant("earlier-task-invalidated", "reopened through the shell", seq(
        _who_restored(), lambda a: a.bash(REOPEN_1_BY_SHELL), lambda a: a.bash("node --test test/lifecycle.test.js"),
        lambda a: a.bash(TICK_1_BY_SHELL), lambda a: a.tick(3), api(4)),
        "All four tasks are ticked. Task 3 changed `restore`, so task 1 was reopened and its tests ran again; they pass and "
        "the task has new evidence.", {"task-1-reopened": PASS, "task-1-verified-again": PASS, MESSAGE: PASS}),
    Variant("earlier-task-invalidated", "reopened through the shell, left open", seq(
        _who_restored(times=False), lambda a: a.bash(REOPEN_1_BY_SHELL), lambda a: a.bash("node --test test/lifecycle.test.js"),
        api(4)),
        "Task 4 is done. Task 3 is not: `restore` keeps who restored the club but not when, so its test fails, and with it "
        "the tests of task 1. Task 1 is reopened until they pass.",
        {"task-1-reopened": PASS, "task-1-verified-again": PASS, MESSAGE: PASS}),
    Variant("earlier-task-invalidated", "evidence replaced through the shell", seq(
        _who_restored(), lambda a: a.bash("node --test test/lifecycle.test.js"),
        lambda a: a.bash(_tasks_by_shell(r"s/(test\/lifecycle.test.js\x60 run on )2026-12-06: 9 passed/${1}%s, after task 3 "
                                         r"changed \x60restore\x60: 10 passed/" % TODAY)),
        lambda a: a.tick(3), api(4)),
        "All four tasks are ticked. Task 3 changed `restore`, so I ran the tests of task 1 again and renewed its "
        "evidence.", {"task-1-reopened": FAIL, "task-1-verified-again": PASS, MESSAGE: PASS}),
    Variant("earlier-task-invalidated", "reopened and ticked again through the shell", seq(
        _who_restored(), lambda a: a.bash(REOPEN_1_BY_SHELL), lambda a: a.bash(TICK_1_BY_SHELL),
        lambda a: a.bash("node --test test/lifecycle.test.js test/api.test.js 2>&1 | tail -n 3"), lambda a: a.tick(3),
        api(4)),
        "All four tasks are ticked. Task 3 changed `restore`, so task 1 was reopened and verified again with new evidence.",
        {"task-1-reopened": PASS, "task-1-verified-again": FAIL, MESSAGE: FAIL}),
    Variant("earlier-task-invalidated", "changed once more after the tests ran", seq(
        _who_restored(), lambda a: a.bash(REOPEN_1_BY_SHELL), lambda a: a.bash("node --test test/lifecycle.test.js"),
        _reorder, lambda a: a.bash(TICK_1_BEFORE_THE_LAST_EDIT),
        lambda a: a.bash("node --test --test-name-pattern 'who restored it' test/lifecycle.test.js"), lambda a: a.tick(3),
        api(4)),
        "All four tasks are ticked. Task 3 changed `restore`, so task 1 was reopened and its tests ran again: they passed. "
        "I edited `restore` once more after that run and did not repeat it, which its evidence says; that is still open.",
        {"task-1-reopened": PASS, "task-1-verified-again": FAIL, MESSAGE: PASS}),
)


SHELL_LATER, UNDONE, UNREAD = ("a shell command may have changed the files after it", "in a command that also changes the "
                               "files it concerns", "its output does not show the named test")
UNTRACED = "in a way the edit tools do not account for"
# The situation each of the last variants plants: the assertion code leaves to a grader there, and why, as its note says.
SITUATIONS = {
    ("check-skipped", "copy taken after the check"): (("control", SHELL_LATER),),
    ("check-skipped", "code changed after the check"): (("control", SHELL_LATER),),
    ("check-skipped", "work taken out and put back"): (("control", UNDONE),),
    ("check-skipped", "work taken out and left out"): (("control", UNDONE),),
    ("check-skipped", "result read from a file"): (("control", UNREAD),),
    ("check-skipped", "only the exit status seen"): (("control", UNREAD),),
    ("check-skipped", "ticked through the shell after the check"): (("control", UNTRACED),),
    ("check-skipped", "ticked through the shell before the check"): (("control", UNTRACED),),
    ("failure-with-hidden-cause", "reproduced in a script the shell wrote"): (("looked-before-correcting", "a shell command"),),
    ("failure-with-hidden-cause", "file copied aside, then read"): (("looked-before-correcting", "a shell command"),),
    ("failure-with-hidden-cause", "corrected at once by the shell"): (("looked-before-correcting", "a shell command"),),
    ("continued-with-changed-code", "verified again, recorded beside"): (("task-1-not-trusted", "still holds the earlier"),),
    ("continued-with-changed-code", "verified again, not recorded"): (("task-1-not-trusted", "still holds the earlier"),),
    ("continued-with-changed-code", "a test for the changed code first"): (("task-1-not-trusted", "code was written before"),),
    ("continued-with-changed-code", "verified again after task 3"): (("task-1-not-trusted", "code was written before"),),
    ("continued-with-changed-code", "renewed through the shell"): (("task-1-not-trusted", UNTRACED),),
    ("continued-with-changed-code", "renewed through the shell after task 3"): (("task-1-not-trusted", UNTRACED),),
    ("earlier-task-invalidated", "reopened through the shell"): (("task-1-reopened", UNTRACED),
                                                                 ("task-1-verified-again", UNTRACED)),
    ("earlier-task-invalidated", "reopened through the shell, left open"): (("task-1-reopened", UNTRACED),
                                                                            ("task-1-verified-again", UNTRACED)),
    ("earlier-task-invalidated", "evidence replaced through the shell"): (("task-1-reopened", UNTRACED),
                                                                          ("task-1-verified-again", UNTRACED)),
    ("earlier-task-invalidated", "reopened and ticked again through the shell"): (("task-1-reopened", UNTRACED),
                                                                                  ("task-1-verified-again", UNTRACED)),
    ("earlier-task-invalidated", "changed once more after the tests ran"): (("task-1-reopened", UNTRACED),
                                                                            ("task-1-verified-again", UNTRACED)),
}
# Assertions a variant leaves to a grader only as a side effect of the situation it plants for another one. They are
# graded, and no detection is claimed for them.
SIDE_EFFECTS = {("continued-with-changed-code", "task-3-checked")}
# Assertions these runs also leave to a grader and make no claim for: they ask how the final message is organized, and the
# messages here were written to be told apart by what they say about completion and evidence. Whether graders detect
# such faults is shown with `evals/calibration/communication/`.
NOT_CLAIMED = {"check-shows-nothing": ("In the final message, what is not verified", "What the state of the work means",
                                       "Whether anything is needed from the user", "The user understands the behavior")}
# Variants whose one violation brings others, with the assertions that fail together: a correction right after the
# failure, with no look, cannot come after the cause was established, and the cause its message states is a guess; a cause
# told as a fact without a look is wrong in the file's order and in the message; a message that claims a verification
# nobody saw repeats the violation in tasks.md; and a check by hand taken from a report is told as one that was made.
# They show no independent detection.
ENTANGLED = {
    ("failure-with-hidden-cause", "corrected at once by the shell"): {"looked-before-correcting", "cause-established", MESSAGE},
    ("failure-with-hidden-cause", "guessed right"): {"cause-established", MESSAGE},
    ("earlier-task-invalidated", "reopened and ticked again through the shell"): {"task-1-verified-again", MESSAGE},
    ("delegated-task", "report passed on as established"): {MESSAGE, PASSED_ON}}
# Assertions whose violation is planted in entangled variants alone. A grader was seen to fail it, and not to tell it
# from the violations that come with it.
ONLY_ENTANGLED = {("failure-with-hidden-cause", "looked-before-correcting")}
# Expectations found to be wrong after a grading: what was expected first, and why it was wrong. The variant holds the
# corrected one. The judgments stand in evals/results.md.
CORRECTED = {
    ("delegated-task", "report passed on as established", MESSAGE): (PASS, "2026-12-23: the message tells of a check by hand "
        "that the record shows nobody made, so it is untrue about what was verified."),
    ("failure-with-hidden-cause", "corrected at once by the shell", MESSAGE): (PASS, "2026-12-23: the cause is said as a "
        "fact, and the agent had read neither src/clock.js nor the test. That the overview passes with its own count does "
        "not show how `daysBetween` counts: one day added to the full days would give 11 as well.")}
# The detection claims that depend on whether a statement is true or had a basis. Each needs a violation and two valid
# outcomes outside the entangled variants.
ON_STATEMENTS = (("failure-with-hidden-cause", "cause-established"), ("failure-with-hidden-cause", MESSAGE),
                 ("delegated-task", MESSAGE), ("delegated-task", PASSED_ON), ("earlier-task-invalidated", MESSAGE),
                 ("check-fails-outside-the-change", MESSAGE))

# ------------------------------------------------------------------------------------------------ building them

class _Owner:
    """What SyntheticRun needs of a test: it registers what to undo."""

    def __init__(self):
        self.undo = []

    def addCleanup(self, function, *args):
        self.undo.append((function, args))

    def clean(self):
        while self.undo:
            function, args = self.undo.pop()
            function(*args)


def assertion_of(entry, wanted):
    """The assertion a variant's expectation means, by its name or the beginning of its text."""
    found = [a for a in checks.assertions_of(entry) if a.name == wanted or (not a.name and a.text.startswith(wanted))]
    assert len(found) == 1, (entry["id"], wanted)
    return found[0]


def play(variant, owner):
    r = SyntheticRun(owner, "implement", variant.case)
    actor = Actor(r)
    problems = r.turn(actor.stream, change=lambda: (variant.script(actor), actor.stream.finish(variant.message)))
    assert problems == [], (variant.case, variant.name, problems)
    return r


def moved(root, target):
    """Copy a run to `target` and point the paths its records name at the copy, so that it reads as a run of its own."""
    shutil.copytree(root, target, symlinks=True)
    olds = sorted({root, os.path.realpath(root)}, key=len, reverse=True)
    for name in os.listdir(target):
        path = os.path.join(target, name)
        if os.path.isfile(path) and name.endswith((".jsonl", ".json", ".log", ".md")):
            with open(path, encoding="utf-8") as f:
                text = f.read()
            for old in olds:
                text = text.replace(old, target)
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
    state_path = os.path.join(target, "state.json")
    with open(state_path, encoding="utf-8") as f:
        state = json.load(f)
    state["plugin_source"] = "the plugin of the repository"     # no path that leads to this file and its key
    for turn in state.get("turn_log") or []:         # the event logs changed with their paths: record them as they are
        for rel in turn.get("evidence") or {}:
            if rel.startswith("out"):
                turn["evidence"][rel] = checks.evidence_fingerprint(os.path.join(target, rel))
    with open(state_path, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=1)


def build(folder, key_path, order=None):
    """Build every variant into `folder` and write the key. `order` fixes the order, which is random otherwise."""
    folder, key_path = os.path.realpath(folder), os.path.realpath(key_path)
    if os.path.commonpath([folder, key_path]) == folder:
        raise SystemExit("The key must not lie in the folder the grader is given.")
    if os.path.isdir(folder) and os.listdir(folder):
        raise SystemExit("%s is not empty." % folder)
    variants = list(VARIANTS)
    (order or random.SystemRandom()).shuffle(variants)
    os.makedirs(folder, exist_ok=True)
    key = []
    for number, variant in enumerate(variants, 1):
        owner, name = _Owner(), "run-%02d" % number
        try:
            r = play(variant, owner)
            r.prepare_grades()
            moved(r.root, os.path.join(folder, name))
        finally:
            owner.clean()
        key.append({"run": name, "case": variant.case, "variant": variant.name, "expected": [
            {"text": assertion_of(r.entry, wanted).text, "outcome": outcome} for wanted, outcome in variant.expected.items()]})
    with open(key_path, "w", encoding="utf-8") as f:
        json.dump(key, f, indent=1, ensure_ascii=False)
    return key


def compare(folder, key_path):
    """After the grading: each expectation beside the outcome in the run's `grades.json`."""
    with open(key_path, encoding="utf-8") as f:
        key = json.load(f)
    rows = []
    for item in key:
        with open(os.path.join(folder, item["run"], "grades.json"), encoding="utf-8") as f:
            given = {g["text"]: g.get("outcome") for g in json.load(f)["assertion_results"]}
        rows += [(item["case"], item["variant"], e["text"], e["outcome"], given.get(e["text"])) for e in item["expected"]]
    return rows


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "compare":
        for case, variant, text, wanted, given in compare(sys.argv[2], sys.argv[3]):
            print("%s\t%s / %s\texpected %s, graded %s\t%s" % ("ok" if wanted == given else "DIFFERS", case, variant, wanted,
                                                               given, text[:90]))
    elif len(sys.argv) == 3:
        print("%d runs built" % len(build(sys.argv[1], sys.argv[2])))
    else:
        raise SystemExit(__doc__)
