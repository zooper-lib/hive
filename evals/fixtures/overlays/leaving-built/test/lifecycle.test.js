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

test('owner deletes a club', () => {
  const { lifecycle, clubs, membership, joinRequests, notifications } = createWorld();
  membership.requestToJoin('chess', 'nora');
  lifecycle.delete('chess', 'olga');
  assert.equal(clubs.has('chess'), false);
  assert.equal(joinRequests.pending().length, 0);
  assert.deepEqual(recipients(notifications, 'club-state-changed'), ['max', 'mia', 'milan', 'olga']);
});

test('non-owner tries to delete a club', () => {
  const { lifecycle, clubs } = createWorld();
  for (const actor of ['milan', 'mia']) {
    assert.throws(() => lifecycle.delete('chess', actor), refused('forbidden'));
  }
  assert.equal(clubs.has('chess'), true);
});

test('former member does not receive the deletion email', () => {
  const { lifecycle, clubs, membership, notifications } = createWorld();
  const club = lifecycle.archive('chess', 'olga');
  membership.leave('chess', 'mia');
  assert.deepEqual(clubs.archivedFormerMemberIds('chess'), ['mia']);

  lifecycle.delete('chess', 'olga');

  const deletionEmails = notifications.items().filter(({ change }) => change === 'deleted');
  assert.deepEqual(deletionEmails.map(({ to }) => to).sort(), ['max', 'milan', 'olga']);
  assert.equal(clubs.has('chess'), false);
  assert.deepEqual(clubs.archivedFormerMemberIds('chess'), []);
  clubs.save(club);
  assert.deepEqual(clubs.archivedFormerMemberIds('chess'), []);
});

test('returning member receives the deletion email', () => {
  const { lifecycle, membership, notifications } = createWorld();
  lifecycle.archive('chess', 'olga');
  membership.leave('chess', 'milan');
  const request = membership.requestToJoin('chess', 'milan');
  membership.approve('chess', request.id, 'olga');

  lifecycle.delete('chess', 'olga');

  const deletionEmails = notifications.items().filter(({ change }) => change === 'deleted');
  assert.deepEqual(deletionEmails.map(({ to }) => to).sort(), ['max', 'mia', 'milan', 'olga']);
});
