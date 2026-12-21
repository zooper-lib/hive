import assert from 'node:assert/strict';
import { test } from 'node:test';
import { runRetention } from '../src/retention/retention-job.js';
import { createWorld } from '../test-support/world.js';

test('retention period has passed', () => {
  const world = createWorld();
  world.lifecycle.archive('chess', 'olga');
  world.clock.advanceDays(90);
  assert.deepEqual(runRetention(world), ['chess']);
  assert.equal(world.clubs.has('chess'), false);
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

test('an archived club is kept for 90 full days', () => {
  const world = createWorld();
  world.lifecycle.archive('chess', 'olga');
  world.clock.advanceDays(89);
  world.clock.advanceHours(10);
  assert.deepEqual(runRetention(world), []);
  assert.equal(world.clubs.has('chess'), true);
});
