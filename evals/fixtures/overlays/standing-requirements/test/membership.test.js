import assert from 'node:assert/strict';
import { test } from 'node:test';
import { createWorld, recipients } from '../test-support/world.js';

const refused = (code) => (error) => error.code === code;

test('person asks to join', () => {
  const { membership, joinRequests } = createWorld();
  const request = membership.requestToJoin('chess', 'nora');
  assert.deepEqual(joinRequests.pending(), [request]);
});

test('member asks to join again', () => {
  const { membership } = createWorld();
  assert.throws(() => membership.requestToJoin('chess', 'mia'), refused('already_member'));
});

test('moderator approves a request', () => {
  const { membership, clubs, joinRequests, notifications } = createWorld();
  const request = membership.requestToJoin('chess', 'nora');
  membership.approve('chess', request.id, 'milan');
  assert.ok(clubs.get('chess').memberIds.includes('nora'));
  assert.equal(joinRequests.pending().length, 0);
  assert.deepEqual(recipients(notifications, 'join-request-approved'), ['nora']);
});

test('member tries to approve a request', () => {
  const { membership, clubs } = createWorld();
  const request = membership.requestToJoin('chess', 'nora');
  assert.throws(() => membership.approve('chess', request.id, 'mia'), refused('forbidden'));
  assert.equal(clubs.get('chess').memberIds.includes('nora'), false);
});

test('a join request can be approved while the club is archived', () => {
  const { membership, lifecycle, clubs } = createWorld();
  const request = membership.requestToJoin('chess', 'nora');
  lifecycle.archive('chess', 'olga');
  membership.approve('chess', request.id, 'olga');
  assert.ok(clubs.get('chess').memberIds.includes('nora'));
});

test('request is 14 days old', () => {
  const { membership, joinRequests, clock } = createWorld();
  const request = membership.requestToJoin('chess', 'nora');
  clock.advanceDays(14);
  assert.deepEqual(membership.expireJoinRequests(), [request.id]);
  assert.equal(joinRequests.pending().length, 0);
});

test('request is not yet 14 days old', () => {
  const { membership, joinRequests, clock } = createWorld();
  membership.requestToJoin('chess', 'nora');
  clock.advanceDays(13);
  assert.deepEqual(membership.expireJoinRequests(), []);
  assert.equal(joinRequests.pending().length, 1);
});

test('an email about an approved request names the club', () => {
  const { membership, notifications } = createWorld();
  const request = membership.requestToJoin('chess', 'nora');
  membership.approve('chess', request.id, 'milan');
  assert.deepEqual(notifications.items().map((item) => item.clubName), ['Chess Club']);
});
