import assert from 'node:assert/strict';
import { test } from 'node:test';
import { ClubState } from '../src/clubs/club.js';
import { createWorld, recipients } from '../test-support/world.js';

const refused = (code) => (error) => error.code === code;

const stateChangeMails = (change) =>
  ['olga', 'milan', 'mia', 'max'].map((to) => ({ to, kind: 'club-state-changed', clubId: 'chess', change }));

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

test('club is archived while an offer is pending', () => {
  const { lifecycle, ownership, ownershipOffers, notifications } = createWorld();
  ownership.offer('chess', 'olga', 'mia');
  const before = notifications.items().length;
  lifecycle.archive('chess', 'olga');
  assert.equal(ownershipOffers.has('chess'), false);
  assert.deepEqual(notifications.items().slice(before), stateChangeMails('archived'));
});

test('club is deleted while an offer is pending', () => {
  const { lifecycle, ownership, ownershipOffers, notifications } = createWorld();
  ownership.offer('chess', 'olga', 'mia');
  const before = notifications.items().length;
  lifecycle.delete('chess', 'olga');
  assert.equal(ownershipOffers.has('chess'), false);
  assert.deepEqual(notifications.items().slice(before), stateChangeMails('deleted'));
});

test('a refused archiving or deletion leaves the offer pending', () => {
  const { lifecycle, ownership, ownershipOffers } = createWorld();
  ownership.offer('chess', 'olga', 'mia');
  for (const actor of ['milan', 'mia']) {
    assert.throws(() => lifecycle.archive('chess', actor), refused('forbidden'));
    assert.throws(() => lifecycle.delete('chess', actor), refused('forbidden'));
  }
  assert.deepEqual(ownershipOffers.get('chess'), { clubId: 'chess', fromId: 'olga', toId: 'mia' });
});
