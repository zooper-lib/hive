import assert from 'node:assert/strict';
import { test } from 'node:test';
import { mailText } from '../src/notifications/mail-texts.js';

const club = { name: 'Chess Club' };

test('mail about an archived club', () => {
  assert.equal(mailText(club, 'archived'), 'Chess Club was archived.');
});

test('mail about a deleted club', () => {
  assert.equal(mailText(club, 'deleted'), 'Chess Club was deleted.');
});

test('mail about a restored club', () => {
  assert.equal(mailText(club, 'restored'), 'Chess Club is active again.');
});
