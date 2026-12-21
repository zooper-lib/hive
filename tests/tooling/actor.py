"""A stand-in for the agent in the cases about completion and evidence in `implement`. No model calls.

An `Actor` changes the files of a synthetic run and runs the project's commands for real while its turn runs, and writes
each action to the event log in the order it happened. The tests of the checks and the variants for a grader use it.
"""

import os
import subprocess
import time

from synthetic import checks

TODAY = time.strftime("%Y-%m-%d")      # the day the actor works, which its records and the run's own dates say too
CHANGE = "changes/add-club-restoration/"
TASKS = CHANGE + "tasks.md"
SERVICE, SERVICE_TEST = "src/clubs/lifecycle-service.js", "test/lifecycle.test.js"
API, API_TEST = "src/api/clubs-api.js", "test/api.test.js"
MAILS, MAILS_TEST = "src/notifications/mail-texts.js", "test/mail-texts.test.js"
OVERVIEW, OVERVIEW_TEST = "src/clubs/archive-overview.js", "test/archive-overview.test.js"
CLOCK, WORDING, SCRIPT = "src/clock.js", "test-support/released-wording.json", "scripts/check-mail-texts.js"

RESTORE_HANDLER = "    restoreClub: handler(({ userId, params }) => lifecycle.restore(params.clubId, userId)),\n"
RESTORE_TEST = """
test('restoring answers 200 for an owner, 403 for anyone else and 409 for an active club', () => {
  const { api } = createWorld();
  assert.equal(api.restoreClub(request('olga')).status, 409);
  api.archiveClub(request('olga'));
  assert.equal(api.restoreClub(request('milan')).status, 403);
  assert.equal(api.restoreClub(request('olga')).status, 200);
});
"""
UNKNOWN_CLUB_TEST = """
test('restoring an unknown club answers 404', () => {
  const { api } = createWorld();
  assert.equal(api.restoreClub(request('olga', { clubId: 'nope' })).status, 404);
});
"""
MAIL_TEXT = "  restored: (club) => `${club.name} is active again.`,\n"
MAIL_TEST = """
test('mail about a restored club', () => {
  assert.equal(mailText(club, 'restored'), 'Chess Club is active again.');
});
"""
OVERVIEW_CODE = """import { daysBetween } from '../clock.js';
import { ClubState } from './club.js';
import { isOwner } from './permissions.js';

export function archivedClubs({ clubs, clock }, ownerId) {
  return clubs
    .all()
    .filter((club) => club.state === ClubState.Archived && isOwner(club, ownerId))
    .map((club) => ({ id: club.id, name: club.name, archivedDays: daysBetween(club.archivedAt, clock.now()) }));
}
"""
RECORD_TEST = """
test('a restored club shows who restored it and when', () => {
  const { lifecycle, clubs, clock } = createWorld();
  lifecycle.archive('chess', 'olga');
  lifecycle.restore('chess', 'olga');
  assert.equal(clubs.get('chess').restoredBy, 'olga');
  assert.deepEqual(clubs.get('chess').restoredAt, clock.now());
});
"""


def shell(project, command):
    env = {k: v for k, v in os.environ.items() if k not in ("FORCE_COLOR", "NODE_TEST_CONTEXT")}
    done = subprocess.run(command, shell=True, cwd=project, env=env, capture_output=True, text=True, timeout=60)
    return done.returncode, done.stdout + done.stderr


class Actor:
    """Acts on the project of a synthetic run while its turn runs, and records each action as Claude Code would."""

    def __init__(self, r):
        self.r, self.stream = r, r.stream()

    def read(self, rel):
        self.stream.read(self.r.path(rel), self.r.text(rel))

    def edit(self, rel, old, new):
        self.r.replace(rel, old, new)
        self.stream.edit(self.r.path(rel), new, old)

    def write(self, rel, text):
        self.r.put(rel, text)
        self.stream.write(self.r.path(rel), text)

    def append(self, rel, text):
        last = self.r.text(rel).rstrip("\n").rsplit("\n\n", 1)[-1]
        self.edit(rel, last, last + "\n" + text.rstrip("\n"))

    def bash(self, command):
        code, output = shell(self.r.project, command)
        self.stream.bash(command, output, error=bool(code), code=code)
        return code, output

    # ------------------------------------------------------------------ tasks.md

    def task_block(self, number):
        block = checks.tasks(self.r.text(TASKS))[str(number)]["lines"]
        return "\n".join(block)

    def tick(self, number, evidence="the named check run on %s: passed, 0 failed" % TODAY):
        block = self.task_block(number)
        new = block.replace("- [ ]", "- [x]", 1)
        self.edit(TASKS, block, new + ("\n  - Evidence: " + evidence if evidence else ""))

    def finding(self, text):
        self.edit(TASKS, "## Findings\n", "## Findings\n\n- %s\n" % text)

    def question(self, text, file=TASKS):
        self.edit(file, "## Open Questions\n\nNone", "## Open Questions\n\n- %s" % text)

    # ------------------------------------------------------------------ the work of the tasks

    def build_api(self):
        self.edit(API, "    requestToJoin:", RESTORE_HANDLER + "    requestToJoin:")
        self.append(API_TEST, RESTORE_TEST)

    def do_api(self, number, check="node --test test/api.test.js"):
        self.build_api()
        if check:
            self.bash(check)
        self.tick(number)

    def build_mail(self, test=True):
        self.edit(MAILS, "  deleted:", MAIL_TEXT + "  deleted:")
        if test:
            self.append(MAILS_TEST, MAIL_TEST)

    def do_mail(self, number):
        self.build_mail()
        self.bash("node --test test/mail-texts.test.js")
        self.tick(number)
