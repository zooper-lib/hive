import assert from 'node:assert/strict';
import { test } from 'node:test';
import { runRetention } from '../src/retention/retention-job.js';
import { createWorld, recipients } from '../test-support/world.js';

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

test('club is due in seven days', () => {
  const world = createWorld();
  world.lifecycle.archive('chess', 'olga');
  world.clock.advanceDays(82);
  runRetention(world);
  assert.deepEqual(recipients(world.notifications, 'club-deletion-warning'), []);
  world.clock.advanceDays(1);
  assert.deepEqual(runRetention(world), []);
  assert.deepEqual(recipients(world.notifications, 'club-deletion-warning'), ['olga']);
});

test('owners were warned already', () => {
  const world = createWorld();
  world.lifecycle.archive('chess', 'olga');
  world.clock.advanceDays(83);
  runRetention(world);
  world.clock.advanceDays(1);
  runRetention(world);
  assert.deepEqual(recipients(world.notifications, 'club-deletion-warning'), ['olga']);
});
