export function isOwner(club, userId) {
  return club.ownerIds.includes(userId);
}

export function canModerate(club, userId) {
  return isOwner(club, userId) || club.moderatorIds.includes(userId);
}

export function isMember(club, userId) {
  return canModerate(club, userId) || club.memberIds.includes(userId);
}
