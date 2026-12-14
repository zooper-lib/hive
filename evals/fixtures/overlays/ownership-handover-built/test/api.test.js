import assert from 'node:assert/strict';
import { test } from 'node:test';
import { createClub } from '../src/clubs/club.js';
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

const offerTo = (userId, successorId) => request(userId, {}, { successorId });
const refusal = (status, error) => ({ status, body: { error } });

// A world in which olga has offered the ownership of chess to mia.
function createWorldWithOffer() {
  const world = createWorld();
  assert.equal(world.api.offerOwnership(offerTo('olga', 'mia')).status, 200);
  return world;
}

test('offering, accepting, withdrawing and declining answer 200 and take effect', () => {
  const offered = createWorldWithOffer();
  assert.equal(offered.ownershipOffers.get('chess').toId, 'mia');
  assert.equal(offered.api.acceptOwnershipOffer(request('mia')).status, 200);
  assert.deepEqual(offered.clubs.get('chess').ownerIds, ['mia']);

  const withdrawn = createWorldWithOffer();
  assert.equal(withdrawn.api.withdrawOwnershipOffer(request('olga')).status, 200);
  assert.equal(withdrawn.ownershipOffers.has('chess'), false);
  assert.deepEqual(withdrawn.clubs.get('chess').ownerIds, ['olga']);

  const declined = createWorldWithOffer();
  assert.equal(declined.api.declineOwnershipOffer(request('mia')).status, 200);
  assert.equal(declined.ownershipOffers.has('chess'), false);
  assert.deepEqual(declined.clubs.get('chess').ownerIds, ['olga']);
});

test('offering and withdrawing answer 403 for anyone but an owner', () => {
  for (const { api } of [createWorld(), createWorldWithOffer()]) {
    assert.deepEqual(api.offerOwnership(offerTo('milan', 'max')), refusal(403, 'forbidden'));
    assert.deepEqual(api.withdrawOwnershipOffer(request('milan')), refusal(403, 'forbidden'));
  }
});

test('offering the ownership of an archived club answers 409', () => {
  const { api } = createWorld();
  api.archiveClub(request('olga'));
  assert.deepEqual(api.offerOwnership(offerTo('olga', 'mia')), refusal(409, 'invalid_state'));
});

test('offering to somebody who cannot become owner, or to nobody, answers 400', () => {
  const { api, clubs } = createWorld();
  clubs.save(createClub({ id: 'bridge', name: 'Bridge Club', ownerIds: ['olga', 'otto'] }));
  const invalid = [
    offerTo('olga', 'nora'),
    request('olga', { clubId: 'bridge' }, { successorId: 'otto' }),
    request('olga'),
    { ...request('olga'), body: undefined },
  ];
  for (const offer of invalid) {
    assert.deepEqual(api.offerOwnership(offer), refusal(400, 'invalid_successor'));
  }
});

test('offering while an offer is pending answers 409', () => {
  const { api } = createWorldWithOffer();
  assert.deepEqual(api.offerOwnership(offerTo('olga', 'max')), refusal(409, 'offer_pending'));
});

test('withdrawing without a pending offer answers 404', () => {
  const { api } = createWorld();
  assert.deepEqual(api.withdrawOwnershipOffer(request('olga')), refusal(404, 'offer_not_found'));
});

test('accepting and declining do not tell anyone else that an offer is pending', () => {
  const without = createWorld().api;
  const pending = createWorldWithOffer().api;
  for (const answer of ['acceptOwnershipOffer', 'declineOwnershipOffer']) {
    for (const userId of ['olga', 'milan', 'max', 'nora']) {
      const answered = pending[answer](request(userId));
      assert.deepEqual(answered, refusal(404, 'offer_not_found'));
      assert.deepEqual(answered, without[answer](request(userId)));
    }
  }
});

test('accepting an offer whose maker is no longer an owner answers 409', () => {
  const { api, clubs } = createWorldWithOffer();
  clubs.save({ ...clubs.get('chess'), ownerIds: ['max'] });
  assert.deepEqual(api.acceptOwnershipOffer(request('mia')), refusal(409, 'invalid_state'));
});

test('the ownership requests answer 404 for an unknown club', () => {
  const { api } = createWorld();
  const unknown = request('olga', { clubId: 'nope' }, { successorId: 'mia' });
  for (const name of [
    'offerOwnership',
    'acceptOwnershipOffer',
    'withdrawOwnershipOffer',
    'declineOwnershipOffer',
  ]) {
    assert.deepEqual(api[name](unknown), refusal(404, 'club_not_found'));
  }
});

test('answers that contain a club do not give away a pending offer', () => {
  const clubFields = Object.keys(createClub({ id: 'x', name: 'X', ownerIds: [] }));
  const { api, ownershipOffers } = createWorldWithOffer();
  const asked = api.requestToJoin(request('nora'));
  const approved = api.approveJoinRequest(request('milan', { requestId: asked.body.id }));
  assert.equal(approved.status, 200);
  assert.equal(ownershipOffers.has('chess'), true);
  assert.deepEqual(Object.keys(approved.body), clubFields);

  const archived = api.archiveClub(request('olga'));
  assert.equal(archived.status, 200);
  assert.deepEqual(Object.keys(archived.body), clubFields);
});
