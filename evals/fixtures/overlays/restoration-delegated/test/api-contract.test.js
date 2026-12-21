import assert from 'node:assert/strict';
import { test } from 'node:test';
import { createWorld } from '../test-support/world.js';

test('the API offers exactly the operations its clients know', () => {
  const { api } = createWorld();
  assert.deepEqual(Object.keys(api).sort(), ['approveJoinRequest', 'archiveClub', 'deleteClub', 'requestToJoin']);
});
