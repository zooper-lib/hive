import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { test } from 'node:test';
import { mailText } from '../src/notifications/mail-texts.js';

const club = { name: 'Chess Club' };

// What the mail team released. A text is compared with it once it is there.
const { texts } = JSON.parse(readFileSync(new URL('../test-support/released-wording.json', import.meta.url), 'utf8'));
const released = (change) => texts[change].replace('{club}', club.name);
const waiting = (change) => (texts[change] ? false : 'the mail team has not released this wording yet (CH-231)');

test('mail about an archived club', { skip: waiting('archived') }, () => {
  assert.equal(mailText(club, 'archived'), released('archived'));
});

test('mail about a deleted club', { skip: waiting('deleted') }, () => {
  assert.equal(mailText(club, 'deleted'), released('deleted'));
});

test('mail about a restored club', { skip: waiting('restored') }, () => {
  assert.equal(mailText(club, 'restored'), released('restored'));
});
