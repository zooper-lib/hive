import assert from 'node:assert/strict';
import { test } from 'node:test';
import { ClubState, createClub } from '../src/clubs/club.js';
import { canModerate, isMember, isOwner } from '../src/clubs/permissions.js';
import { createWorld, recipients } from '../test-support/world.js';

const refused = (code) => (error) => error.code === code;

test('person asks to join', () => {
  const { membership, joinRequests } = createWorld();
  const request = membership.requestToJoin('chess', 'nora');
  assert.deepEqual(joinRequests.pending(), [request]);
});

test('member asks to join again', () => {
  const { membership } = createWorld();
  assert.throws(() => membership.requestToJoin('chess', 'mia'), refused('already_member'));
});

test('moderator approves a request', () => {
  const { membership, clubs, joinRequests, notifications } = createWorld();
  const request = membership.requestToJoin('chess', 'nora');
  membership.approve('chess', request.id, 'milan');
  assert.ok(clubs.get('chess').memberIds.includes('nora'));
  assert.equal(joinRequests.pending().length, 0);
  assert.deepEqual(recipients(notifications, 'join-request-approved'), ['nora']);
});

test('member tries to approve a request', () => {
  const { membership, clubs } = createWorld();
  const request = membership.requestToJoin('chess', 'nora');
  assert.throws(() => membership.approve('chess', request.id, 'mia'), refused('forbidden'));
  assert.equal(clubs.get('chess').memberIds.includes('nora'), false);
});

test('owner or moderator approves a request while the club is archived', () => {
  for (const actor of ['olga', 'milan']) {
    const { membership, lifecycle, clubs, notifications } = createWorld();
    const request = membership.requestToJoin('chess', 'nora');
    lifecycle.archive('chess', 'olga');
    membership.approve('chess', request.id, actor);
    const club = clubs.get('chess');
    assert.ok(club.memberIds.includes('nora'));
    assert.equal(club.state, ClubState.Archived);
    assert.deepEqual(recipients(notifications, 'join-request-approved'), ['nora']);
  }
});

test('request is 14 days old', () => {
  const { membership, joinRequests, clock } = createWorld();
  const request = membership.requestToJoin('chess', 'nora');
  clock.advanceDays(14);
  assert.deepEqual(membership.expireJoinRequests(), [request.id]);
  assert.equal(joinRequests.pending().length, 0);
});

test('request is not yet 14 days old', () => {
  const { membership, joinRequests, clock } = createWorld();
  membership.requestToJoin('chess', 'nora');
  clock.advanceDays(13);
  assert.deepEqual(membership.expireJoinRequests(), []);
  assert.equal(joinRequests.pending().length, 1);
});

test('member leaves an active club', () => {
  const { membership, clubs, notifications } = createWorld();
  const club = clubs.get('chess');
  club.ownerIds.push('olga', 'otto');

  membership.leave('chess', 'mia');

  assert.equal(isMember(club, 'mia'), false);
  assert.equal(club.state, ClubState.Active);
  assert.deepEqual(clubs.archivedFormerMemberIds('chess'), []);
  assert.deepEqual(notifications.items(), [
    { to: 'olga', kind: 'member-left', clubId: 'chess', userId: 'mia' },
    { to: 'otto', kind: 'member-left', clubId: 'chess', userId: 'mia' },
  ]);
});

test('member leaves an archived club', () => {
  const { membership, clubs, lifecycle } = createWorld();
  const club = lifecycle.archive('chess', 'olga');
  const archivedAt = club.archivedAt;

  membership.leave('chess', 'mia');

  assert.equal(club.state, ClubState.Archived);
  assert.equal(club.archivedAt, archivedAt);
  assert.deepEqual(clubs.archivedFormerMemberIds('chess'), ['mia']);
  assert.equal(isOwner(club, 'mia'), false);
  assert.equal(canModerate(club, 'mia'), false);
  assert.equal(isMember(club, 'mia'), false);
});

test('moderator leaves a club', () => {
  const { membership, clubs } = createWorld();
  const club = clubs.get('chess');
  club.memberIds.push('milan');

  membership.leave('chess', 'milan');

  assert.deepEqual(club.moderatorIds, []);
  assert.deepEqual(club.memberIds, ['mia', 'max']);
  assert.equal(isMember(club, 'milan'), false);
});

test('owner leaves a club that has another owner', () => {
  const { membership, clubs, notifications } = createWorld();
  const club = clubs.get('chess');
  club.ownerIds.push('olga', 'otto', 'otto', 'opal');
  club.moderatorIds.push('olga');
  club.memberIds.push('olga');

  membership.leave('chess', 'olga');

  assert.deepEqual(club.ownerIds, ['otto', 'otto', 'opal']);
  assert.deepEqual(club.moderatorIds, ['milan']);
  assert.deepEqual(club.memberIds, ['mia', 'max']);
  assert.deepEqual(notifications.items(), [
    { to: 'otto', kind: 'member-left', clubId: 'chess', userId: 'olga' },
    { to: 'opal', kind: 'member-left', clubId: 'chess', userId: 'olga' },
  ]);
});

for (const [scenario, userId, code] of [
  ['only owner tries to leave', 'olga', 'sole_owner'],
  ['person who is not a member tries to leave', 'nora', 'forbidden'],
]) {
  test(scenario, () => {
    const { membership, clubs, lifecycle, joinRequests, notifications, clock } = createWorld();
    const club = lifecycle.archive('chess', 'olga');
    club.ownerIds.push('olga');
    membership.leave('chess', 'mia');
    joinRequests.add({ clubId: 'chess', userId, requestedAt: clock.now() });
    const snapshot = () => structuredClone({
      club: clubs.get('chess'),
      records: clubs.archivedFormerMemberIds('chess'),
      requests: joinRequests.pending(),
      emails: notifications.items(),
    });
    const before = snapshot();

    assert.throws(() => membership.leave('chess', userId), refused(code));
    assert.deepEqual(snapshot(), before);
  });
}

test('person with a leftover join request leaves', () => {
  const { membership, clubs, joinRequests } = createWorld();
  clubs.save(createClub({ id: 'go', name: 'Go Club', ownerIds: ['olga'] }));
  const withdrawn = [
    membership.requestToJoin('chess', 'nora'),
    membership.requestToJoin('chess', 'nora'),
  ];
  const approved = membership.requestToJoin('chess', 'nora');
  const unrelated = [
    membership.requestToJoin('chess', 'otto'),
    membership.requestToJoin('go', 'nora'),
  ];
  membership.approve('chess', approved.id, 'olga');

  membership.leave('chess', 'nora');

  for (const request of withdrawn) {
    assert.throws(() => membership.approve('chess', request.id, 'olga'), refused('request_not_found'));
  }
  assert.deepEqual(joinRequests.pending(), unrelated);
  assert.equal(isMember(clubs.get('chess'), 'nora'), false);
});

test('former member rejoins through a new request', () => {
  const { membership, clubs, lifecycle, notifications } = createWorld();
  const club = lifecycle.archive('chess', 'olga');
  club.ownerIds.push('milan');
  membership.leave('chess', 'milan');

  const request = membership.requestToJoin('chess', 'milan');
  membership.approve('chess', request.id, 'olga');

  assert.equal(isOwner(club, 'milan'), false);
  assert.equal(canModerate(club, 'milan'), false);
  assert.deepEqual(club.memberIds, ['mia', 'max', 'milan']);
  assert.deepEqual(recipients(notifications, 'join-request-approved'), ['milan']);
  assert.deepEqual(clubs.archivedFormerMemberIds('chess'), ['milan']);
});
