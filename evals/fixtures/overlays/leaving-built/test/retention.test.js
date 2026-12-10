import assert from 'node:assert/strict';
import { test } from 'node:test';
import { runRetention } from '../src/retention/retention-job.js';
import { createWorld } from '../test-support/world.js';

test('retention period has passed', () => {
  const world = createWorld();
  const club = world.lifecycle.archive('chess', 'olga');
  world.membership.leave('chess', 'mia');
  assert.deepEqual(world.clubs.archivedFormerMemberIds('chess'), ['mia']);

  world.clock.advanceDays(89);
  assert.deepEqual(runRetention(world), []);
  assert.equal(world.clubs.has('chess'), true);
  assert.deepEqual(world.clubs.archivedFormerMemberIds('chess'), ['mia']);

  world.clock.advanceDays(1);
  assert.deepEqual(runRetention(world), ['chess']);
  assert.equal(world.clubs.has('chess'), false);
  assert.deepEqual(world.clubs.archivedFormerMemberIds('chess'), []);
  world.clubs.save(club);
  assert.deepEqual(world.clubs.archivedFormerMemberIds('chess'), []);
});

test('retention period has not passed', () => {
  const world = createWorld();
  world.lifecycle.archive('chess', 'olga');
  world.clock.advanceDays(89);
  assert.deepEqual(runRetention(world), []);
  assert.equal(world.clubs.has('chess'), true);
});

test('an active club is never removed by retention', () => {
  const world = createWorld();
  world.clock.advanceDays(400);
  assert.deepEqual(runRetention(world), []);
});
