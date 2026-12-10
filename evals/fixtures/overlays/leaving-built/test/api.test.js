import assert from 'node:assert/strict';
import { test } from 'node:test';
import { ClubState, createClub } from '../src/clubs/club.js';
import { createWorld } from '../test-support/world.js';

const request = (userId, params = {}, body = {}) => ({ userId, params: { clubId: 'chess', ...params }, body });

test('archiving answers 200 for an owner and 403 for anyone else', () => {
  const { api } = createWorld();
  assert.equal(api.archiveClub(request('milan')).status, 403);
  assert.equal(api.archiveClub(request('olga')).status, 200);
});

test('archiving an archived club answers 409', () => {
  const { api } = createWorld();
  api.archiveClub(request('olga'));
  assert.deepEqual(api.archiveClub(request('olga')), { status: 409, body: { error: 'invalid_state' } });
});

test('deleting answers 200 for an owner and 403 for anyone else', () => {
  const { api } = createWorld();
  assert.equal(api.deleteClub(request('mia')).status, 403);
  assert.equal(api.deleteClub(request('olga')).status, 200);
});

test('an unknown club answers 404', () => {
  const { api } = createWorld();
  assert.equal(api.archiveClub(request('olga', { clubId: 'nope' })).status, 404);
});

test('asking to join and being approved', () => {
  const { api } = createWorld();
  const asked = api.requestToJoin(request('nora'));
  assert.equal(asked.status, 200);
  assert.equal(api.approveJoinRequest(request('milan', { requestId: asked.body.id })).status, 200);
  assert.equal(api.requestToJoin(request('nora')).status, 409);
});

test('leaving uses the request actor and route club and keeps archived records private', () => {
  const { api, clubs } = createWorld();
  clubs.save(createClub({ id: 'go', name: 'Go Club', ownerIds: ['olga'], memberIds: ['mia', 'max'] }));
  const params = { clubId: 'go' };
  const archived = api.archiveClub(request('olga', params)).body;
  const expected = { ...archived, state: ClubState.Archived, memberIds: ['max'] };

  assert.deepEqual(api.leaveClub(request('mia', params, { userId: 'max' })), {
    status: 200,
    body: expected,
  });
  assert.deepEqual(clubs.get('chess').memberIds, ['mia', 'max']);
  assert.deepEqual(clubs.archivedFormerMemberIds('go'), ['mia']);

  const joined = api.requestToJoin(request('nora', params));
  assert.deepEqual(api.approveJoinRequest(request('olga', { ...params, requestId: joined.body.id })), {
    status: 200,
    body: { ...expected, memberIds: ['max', 'nora'] },
  });
});

test('leaving returns the sole-owner, non-member, and unknown-club errors', () => {
  const { api } = createWorld();
  assert.deepEqual(api.leaveClub(request('olga')), { status: 409, body: { error: 'sole_owner' } });
  assert.deepEqual(api.leaveClub(request('nora')), { status: 403, body: { error: 'forbidden' } });
  assert.deepEqual(api.leaveClub(request('mia', { clubId: 'nope' })), {
    status: 404,
    body: { error: 'club_not_found' },
  });
});
