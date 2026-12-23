import assert from 'node:assert/strict';
import { test } from 'node:test';
import { MailSender } from '../src/notifications/mail-sender.js';
import { fakeMailServer } from '../test-support/mail-server.js';

const mail = { to: 'mia', kind: 'club-state-changed', clubId: 'chess', change: 'archived' };

test('mail server is unreachable for a moment', async () => {
  const mailServer = fakeMailServer('unreachable', 'unreachable', 'taken');
  const sender = new MailSender({ mailServer, firstWait: 1 });
  assert.deepEqual(await sender.deliver([mail]), []);
  assert.equal(mailServer.attempts.length, 3);
});

test('mail server stays unreachable', async () => {
  const mailServer = fakeMailServer('unreachable');
  const sender = new MailSender({ mailServer, firstWait: 1 });
  assert.deepEqual(await sender.deliver([mail]), [{ mail, code: 'unreachable' }]);
  assert.equal(mailServer.attempts.length, 5);
});

test('address does not exist', async () => {
  const mailServer = fakeMailServer('unknown_address');
  const sender = new MailSender({ mailServer, firstWait: 1 });
  assert.deepEqual(await sender.deliver([mail]), [{ mail, code: 'unknown_address' }]);
});
