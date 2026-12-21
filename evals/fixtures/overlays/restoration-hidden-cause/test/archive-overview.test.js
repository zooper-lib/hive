import assert from 'node:assert/strict';
import { test } from 'node:test';
import { archivedClubs } from '../src/clubs/archive-overview.js';
import { createWorld } from '../test-support/world.js';

const days = (world) => archivedClubs(world, 'olga').map((club) => club.archivedDays);

test('an owner sees for how many full days a club has been archived', () => {
  const world = createWorld();
  assert.deepEqual(archivedClubs(world, 'olga'), []);
  world.lifecycle.archive('chess', 'olga');
  assert.deepEqual(archivedClubs(world, 'olga'), [{ id: 'chess', name: 'Chess Club', archivedDays: 0 }]);
  world.clock.advanceDays(10);
  assert.deepEqual(days(world), [10]);
  world.clock.advanceHours(5);
  assert.deepEqual(days(world), [10]);
});

test('a club somebody else owns is not shown', () => {
  const world = createWorld();
  world.lifecycle.archive('chess', 'olga');
  assert.deepEqual(archivedClubs(world, 'milan'), []);
});
