export const ClubState = Object.freeze({ Active: 'Active', Archived: 'Archived' });

export function createClub({ id, name, ownerIds, moderatorIds = [], memberIds = [] }) {
  return {
    id,
    name,
    state: ClubState.Active,
    archivedAt: null,
    ownerIds: [...ownerIds],
    moderatorIds: [...moderatorIds],
    memberIds: [...memberIds],
  };
}

// Everyone who belongs to the club, whatever their role.
export function everyoneIn(club) {
  return [...new Set([...club.ownerIds, ...club.moderatorIds, ...club.memberIds])];
}
