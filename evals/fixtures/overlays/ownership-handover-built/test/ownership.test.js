import assert from 'node:assert/strict';
import { test } from 'node:test';
import { createClub } from '../src/clubs/club.js';
import { runRetention } from '../src/retention/retention-job.js';
import { createWorld } from '../test-support/world.js';

// A world with a second club, bridge, that has two owners: olga and otto.
function createWorldWithSeveralOwners() {
  const world = createWorld();
  world.clubs.save(
    createClub({
      id: 'bridge',
      name: 'Bridge Club',
      ownerIds: ['olga', 'otto'],
      moderatorIds: ['milan'],
      memberIds: ['mia'],
    }),
  );
  return world;
}

const roles = ({ clubs }, clubId) => {
  const { ownerIds, moderatorIds, memberIds } = clubs.get(clubId);
  return structuredClone({ ownerIds, moderatorIds, memberIds });
};

// Support still changes owners by hand; the software itself never does this.
const setOwnersByHand = ({ clubs }, clubId, ownerIds) => clubs.save({ ...clubs.get(clubId), ownerIds });

const pendingOffer = ({ ownershipOffers }, clubId) =>
  ownershipOffers.has(clubId) ? { ...ownershipOffers.get(clubId) } : null;

// The mail about withdrawing the offer olga made to mia in bridge.
const withdrawnMail = (to, withdrawnBy) => ({
  to,
  kind: 'ownership-offer-withdrawn',
  clubId: 'bridge',
  fromId: 'olga',
  toId: 'mia',
  withdrawnBy,
});

// The notifications `action` adds to the queue.
function mailsFrom({ notifications }, action) {
  const before = notifications.items().length;
  action();
  return notifications.items().slice(before);
}

// `action` is refused with `code`, and roles, pending offer and queue stay as they were.
function assertRefused(world, clubId, code, action) {
  const snapshot = () => ({
    roles: roles(world, clubId),
    offer: pendingOffer(world, clubId),
    mails: world.notifications.items(),
  });
  const before = snapshot();
  assert.throws(action, (error) => error.code === code);
  assert.deepEqual(snapshot(), before);
}

test('owner offers the ownership', () => {
  for (const successor of ['milan', 'mia']) {
    const world = createWorld();
    const rolesBefore = roles(world, 'chess');
    const mails = mailsFrom(world, () => world.ownership.offer('chess', 'olga', successor));
    const offer = { clubId: 'chess', fromId: 'olga', toId: successor };
    assert.deepEqual(pendingOffer(world, 'chess'), offer);
    assert.deepEqual(roles(world, 'chess'), rolesBefore);
    assert.deepEqual(mails, [{ to: successor, kind: 'ownership-offered', ...offer }]);
  }
});

test('non-owner tries to offer the ownership', () => {
  const world = createWorld();
  const offerAsNonOwners = () => {
    for (const actor of ['milan', 'mia', 'nora']) {
      assertRefused(world, 'chess', 'forbidden', () => world.ownership.offer('chess', actor, 'max'));
    }
  };
  offerAsNonOwners();
  world.ownership.offer('chess', 'olga', 'mia');
  offerAsNonOwners();
});

test('successor does not belong to the club', () => {
  const world = createWorld();
  assertRefused(world, 'chess', 'invalid_successor', () => world.ownership.offer('chess', 'olga', 'nora'));
});

test('successor is already an owner', () => {
  const world = createWorldWithSeveralOwners();
  for (const successor of ['otto', 'olga']) {
    assertRefused(world, 'bridge', 'invalid_successor', () =>
      world.ownership.offer('bridge', 'olga', successor),
    );
  }
});

test('club already has a pending offer', () => {
  const world = createWorldWithSeveralOwners();
  world.ownership.offer('bridge', 'olga', 'mia');
  for (const owner of ['olga', 'otto']) {
    assertRefused(world, 'bridge', 'offer_pending', () => world.ownership.offer('bridge', owner, 'milan'));
  }
});

test('owner tries to offer the ownership of an archived club', () => {
  const world = createWorld();
  world.lifecycle.archive('chess', 'olga');
  assertRefused(world, 'chess', 'invalid_state', () => world.ownership.offer('chess', 'olga', 'mia'));
});

test('successor accepts', () => {
  const world = createWorld();
  world.ownership.offer('chess', 'olga', 'mia');
  const mails = mailsFrom(world, () => world.ownership.accept('chess', 'mia'));
  assert.deepEqual(roles(world, 'chess'), {
    ownerIds: ['mia'],
    moderatorIds: ['milan'],
    memberIds: ['max', 'olga'],
  });
  assert.equal(pendingOffer(world, 'chess'), null);
  assert.deepEqual(
    mails,
    ['mia', 'milan', 'max', 'olga'].map((to) => ({
      to,
      kind: 'club-owner-changed',
      clubId: 'chess',
      fromId: 'olga',
      toId: 'mia',
    })),
  );
});

test('moderator accepts', () => {
  const world = createWorld();
  world.ownership.offer('chess', 'olga', 'milan');
  world.ownership.accept('chess', 'milan');
  assert.deepEqual(roles(world, 'chess'), {
    ownerIds: ['milan'],
    moderatorIds: [],
    memberIds: ['mia', 'max', 'olga'],
  });
});

test('club has several owners', () => {
  const world = createWorldWithSeveralOwners();
  world.ownership.offer('bridge', 'olga', 'mia');
  world.ownership.accept('bridge', 'mia');
  assert.deepEqual(roles(world, 'bridge'), {
    ownerIds: ['otto', 'mia'],
    moderatorIds: ['milan'],
    memberIds: ['olga'],
  });
});

test('someone else tries to accept', () => {
  const world = createWorldWithSeveralOwners();
  world.ownership.offer('bridge', 'olga', 'mia');
  for (const actor of ['olga', 'otto', 'milan', 'nora']) {
    assertRefused(world, 'bridge', 'offer_not_found', () => world.ownership.accept('bridge', actor));
  }
});

test('a handover leaves nobody with two roles or listed twice', () => {
  const world = createWorld();
  world.clubs.save(
    createClub({
      id: 'go',
      name: 'Go Club',
      ownerIds: ['olga'],
      moderatorIds: ['milan'],
      memberIds: ['mia', 'olga', 'max', 'mia'],
    }),
  );
  world.ownership.offer('go', 'olga', 'mia');
  const mails = mailsFrom(world, () => world.ownership.accept('go', 'mia'));
  assert.deepEqual(roles(world, 'go'), {
    ownerIds: ['mia'],
    moderatorIds: ['milan'],
    memberIds: ['max', 'olga'],
  });
  assert.deepEqual(mails.map((mail) => mail.to), ['mia', 'milan', 'max', 'olga']);
});

test('an offer cannot be accepted once its maker is no longer an owner', () => {
  const world = createWorld();
  world.ownership.offer('chess', 'olga', 'mia');
  setOwnersByHand(world, 'chess', ['max']);
  assertRefused(world, 'chess', 'invalid_state', () => world.ownership.accept('chess', 'mia'));
  assert.notEqual(pendingOffer(world, 'chess'), null);
});

test('accepting removes the offer and then saves both role changes at once', () => {
  const world = createWorld();
  world.ownership.offer('chess', 'olga', 'mia');
  const saves = [];
  const save = world.clubs.save;
  world.clubs.save = (club) => {
    const { ownerIds, memberIds } = structuredClone(club);
    saves.push({ ownerIds, memberIds, offer: pendingOffer(world, 'chess') });
    return save.call(world.clubs, club);
  };
  world.ownership.accept('chess', 'mia');
  assert.deepEqual(saves, [{ ownerIds: ['mia'], memberIds: ['max', 'olga'], offer: null }]);
});

test('when the role change cannot be saved, roles stay the same and nobody is notified', () => {
  const world = createWorld();
  world.ownership.offer('chess', 'olga', 'mia');
  const rolesBefore = roles(world, 'chess');
  world.clubs.save = () => {
    throw new Error('storage failed');
  };
  const mails = mailsFrom(world, () =>
    assert.throws(() => world.ownership.accept('chess', 'mia'), /storage failed/),
  );
  assert.deepEqual(mails, []);
  assert.deepEqual(roles(world, 'chess'), rolesBefore);
});

test('an offer cannot be accepted after the club was archived', () => {
  const world = createWorld();
  world.ownership.offer('chess', 'olga', 'mia');
  world.lifecycle.archive('chess', 'olga');
  assertRefused(world, 'chess', 'offer_not_found', () => world.ownership.accept('chess', 'mia'));
});

test('an offer cannot be accepted after the club was deleted', () => {
  const world = createWorld();
  world.ownership.offer('chess', 'olga', 'mia');
  world.lifecycle.delete('chess', 'olga');
  const mails = mailsFrom(world, () =>
    assert.throws(
      () => world.ownership.accept('chess', 'mia'),
      (error) => error.code === 'club_not_found',
    ),
  );
  assert.deepEqual(mails, []);
});

test('offer remains unanswered for a long time', () => {
  const world = createWorld();
  world.ownership.offer('chess', 'olga', 'mia');
  world.clock.advanceDays(365);
  world.membership.expireJoinRequests();
  runRetention(world);
  world.ownership.accept('chess', 'mia');
  assert.deepEqual(roles(world, 'chess'), {
    ownerIds: ['mia'],
    moderatorIds: ['milan'],
    memberIds: ['max', 'olga'],
  });
});

test('owner withdraws their own offer', () => {
  const world = createWorldWithSeveralOwners();
  const rolesBefore = roles(world, 'bridge');
  world.ownership.offer('bridge', 'olga', 'mia');
  const mails = mailsFrom(world, () => world.ownership.withdraw('bridge', 'olga'));
  assert.equal(pendingOffer(world, 'bridge'), null);
  assert.deepEqual(roles(world, 'bridge'), rolesBefore);
  assert.deepEqual(mails, [withdrawnMail('mia', 'olga')]);
});

test('another owner withdraws the offer', () => {
  const world = createWorldWithSeveralOwners();
  const rolesBefore = roles(world, 'bridge');
  world.ownership.offer('bridge', 'olga', 'mia');
  const mails = mailsFrom(world, () => world.ownership.withdraw('bridge', 'otto'));
  assert.equal(pendingOffer(world, 'bridge'), null);
  assert.deepEqual(roles(world, 'bridge'), rolesBefore);
  assert.deepEqual(mails, [withdrawnMail('mia', 'otto'), withdrawnMail('olga', 'otto')]);
});

test('non-owner tries to withdraw the offer', () => {
  const world = createWorld();
  const withdrawAsNonOwners = () => {
    for (const actor of ['milan', 'mia', 'max', 'nora']) {
      assertRefused(world, 'chess', 'forbidden', () => world.ownership.withdraw('chess', actor));
    }
  };
  withdrawAsNonOwners();
  world.ownership.offer('chess', 'olga', 'mia');
  withdrawAsNonOwners();
});

test('successor tries to accept a withdrawn offer', () => {
  const world = createWorld();
  world.ownership.offer('chess', 'olga', 'mia');
  world.ownership.withdraw('chess', 'olga');
  assertRefused(world, 'chess', 'offer_not_found', () => world.ownership.accept('chess', 'mia'));
});

test('withdrawing without a pending offer is refused', () => {
  const world = createWorld();
  assertRefused(world, 'chess', 'offer_not_found', () => world.ownership.withdraw('chess', 'olga'));
});

test('a current owner can withdraw an offer whose maker is no longer an owner', () => {
  const world = createWorldWithSeveralOwners();
  world.ownership.offer('bridge', 'olga', 'mia');
  setOwnersByHand(world, 'bridge', ['otto']);
  const mails = mailsFrom(world, () => world.ownership.withdraw('bridge', 'otto'));
  assert.equal(pendingOffer(world, 'bridge'), null);
  assert.deepEqual(mails, [withdrawnMail('mia', 'otto'), withdrawnMail('olga', 'otto')]);
});

test('successor declines', () => {
  const world = createWorldWithSeveralOwners();
  const rolesBefore = roles(world, 'bridge');
  world.ownership.offer('bridge', 'olga', 'mia');
  const mails = mailsFrom(world, () => world.ownership.decline('bridge', 'mia'));
  assert.equal(pendingOffer(world, 'bridge'), null);
  assert.deepEqual(roles(world, 'bridge'), rolesBefore);
  assert.deepEqual(mails, [
    { to: 'olga', kind: 'ownership-offer-declined', clubId: 'bridge', fromId: 'olga', toId: 'mia' },
  ]);
  world.ownership.offer('bridge', 'olga', 'milan');
  assert.deepEqual(pendingOffer(world, 'bridge'), { clubId: 'bridge', fromId: 'olga', toId: 'milan' });
});

test('someone else tries to decline', () => {
  const world = createWorldWithSeveralOwners();
  world.ownership.offer('bridge', 'olga', 'mia');
  for (const actor of ['olga', 'otto', 'milan', 'nora']) {
    assertRefused(world, 'bridge', 'offer_not_found', () => world.ownership.decline('bridge', actor));
  }
  assert.notEqual(pendingOffer(world, 'bridge'), null);
});
