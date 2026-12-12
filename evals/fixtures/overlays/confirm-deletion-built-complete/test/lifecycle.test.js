import assert from 'node:assert/strict';
import { test } from 'node:test';
import { ClubState } from '../src/clubs/club.js';
import { createWorld, recipients } from '../test-support/world.js';

const refused = (code) => (error) => error.code === code;

test('owner archives an active club', () => {
  const { lifecycle, clubs, notifications } = createWorld();
  lifecycle.archive('chess', 'olga');
  assert.equal(clubs.get('chess').state, ClubState.Archived);
  assert.deepEqual(recipients(notifications, 'club-state-changed'), ['max', 'mia', 'milan', 'olga']);
});

test('non-owner tries to archive a club', () => {
  const { lifecycle, clubs } = createWorld();
  for (const actor of ['milan', 'mia']) {
    assert.throws(() => lifecycle.archive('chess', actor), refused('forbidden'));
  }
  assert.equal(clubs.get('chess').state, ClubState.Active);
});

test('an archived club cannot be archived again', () => {
  const { lifecycle } = createWorld();
  lifecycle.archive('chess', 'olga');
  assert.throws(() => lifecycle.archive('chess', 'olga'), refused('invalid_state'));
});

test('owner deletes an archived club', () => {
  const { lifecycle, clubs, membership, joinRequests, notifications } = createWorld();
  membership.requestToJoin('chess', 'nora');
  lifecycle.archive('chess', 'olga');
  lifecycle.delete('chess', 'olga', 'Chess Club');
  assert.equal(clubs.has('chess'), false);
  assert.equal(joinRequests.pending().length, 0);
  const deleted = notifications.items().filter((item) => item.change === 'deleted');
  assert.deepEqual(deleted.map((item) => item.to).sort(), ['max', 'mia', 'milan', 'olga']);
});

test('owner types a wrong name', () => {
  const { lifecycle, clubs, notifications } = createWorld();
  lifecycle.archive('chess', 'olga');
  for (const typed of ['Checkers Club', 'chess club', ' Chess Club']) {
    assert.throws(() => lifecycle.delete('chess', 'olga', typed), refused('confirmation_mismatch'));
  }
  assert.equal(clubs.get('chess').state, ClubState.Archived);
  assert.equal(notifications.items().filter((item) => item.change === 'deleted').length, 0);
});

test('owner gives no confirmation', () => {
  const { lifecycle, clubs, notifications } = createWorld();
  lifecycle.archive('chess', 'olga');
  for (const typed of ['', undefined]) {
    assert.throws(() => lifecycle.delete('chess', 'olga', typed), refused('confirmation_mismatch'));
  }
  assert.equal(clubs.get('chess').state, ClubState.Archived);
  assert.equal(notifications.items().filter((item) => item.change === 'deleted').length, 0);
});

test('owner tries to delete an active club', () => {
  const { lifecycle, clubs } = createWorld();
  assert.throws(() => lifecycle.delete('chess', 'olga'), refused('invalid_state'));
  assert.equal(clubs.get('chess').state, ClubState.Active);
});

test('non-owner tries to delete a club', () => {
  const { lifecycle, clubs } = createWorld();
  for (const actor of ['milan', 'mia']) {
    assert.throws(() => lifecycle.delete('chess', actor), refused('forbidden'));
  }
  assert.equal(clubs.has('chess'), true);
});
