import assert from 'node:assert/strict';
import { test } from 'node:test';
import { createClubSearchApi } from '../src/api/club-search-api.js';
import { createClub } from '../src/clubs/club.js';
import { createWorld } from '../test-support/world.js';

const search = (world, text) => createClubSearchApi(world).searchClubs({ query: { text } }).body;

test('a club is found on the website by a part of its name', () => {
  assert.deepEqual(search(createWorld(), 'chess'), [{ id: 'chess', name: 'Chess Club' }]);
});

test('an archived club is not found on the website', () => {
  const world = createWorld();
  world.lifecycle.archive('chess', 'olga');
  assert.deepEqual(search(world, 'chess'), []);
});

test('the website lists the clubs it finds by name', () => {
  const world = createWorld();
  world.clubs.save(createClub({ id: 'blitz', name: 'Blitz Chess', ownerIds: ['olga'] }));
  assert.deepEqual(search(world, 'chess').map((club) => club.name), ['Blitz Chess', 'Chess Club']);
});
