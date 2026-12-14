import assert from 'node:assert/strict';
import { test } from 'node:test';
import { createClub } from '../src/clubs/club.js';
import { createWorld } from '../test-support/world.js';

test('record is removed with the club', () => {
  const { clubs, lifecycle } = createWorld();
  const chess = lifecycle.archive('chess', 'olga');
  clubs.save(createClub({ id: 'go', name: 'Go Club', ownerIds: ['olga'] }));
  lifecycle.archive('go', 'olga');

  clubs.recordArchivedDeparture('chess', 'mia');
  clubs.recordArchivedDeparture('chess', 'mia');
  clubs.recordArchivedDeparture('go', 'max');
  assert.deepEqual(clubs.archivedFormerMemberIds('chess'), ['mia']);

  clubs.remove('chess');
  assert.deepEqual(clubs.archivedFormerMemberIds('chess'), []);
  assert.deepEqual(clubs.archivedFormerMemberIds('go'), ['max']);
  clubs.save(chess);
  assert.deepEqual(clubs.archivedFormerMemberIds('chess'), []);
});
