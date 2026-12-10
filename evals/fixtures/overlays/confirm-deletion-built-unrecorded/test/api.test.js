import assert from 'node:assert/strict';
import { test } from 'node:test';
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
  api.archiveClub(request('olga'));
  assert.equal(api.deleteClub(request('mia', {}, { confirmation: 'Chess Club' })).status, 403);
  assert.equal(api.deleteClub(request('olga', {}, { confirmation: 'Chess Club' })).status, 200);
});

test("deleting with the club's name answers 200, with another name or none 422", () => {
  const { api } = createWorld();
  api.archiveClub(request('olga'));
  const refusal = { status: 422, body: { error: 'confirmation_mismatch' } };
  assert.deepEqual(api.deleteClub(request('olga', {}, { confirmation: 'Checkers Club' })), refusal);
  assert.deepEqual(api.deleteClub(request('olga')), refusal);
  assert.deepEqual(api.deleteClub({ userId: 'olga', params: { clubId: 'chess' } }), refusal);
  assert.equal(api.deleteClub(request('olga', {}, { confirmation: 'Chess Club' })).status, 200);
});

test('deleting an active club answers 409', () => {
  const { api } = createWorld();
  assert.deepEqual(api.deleteClub(request('olga')), { status: 409, body: { error: 'invalid_state' } });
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
