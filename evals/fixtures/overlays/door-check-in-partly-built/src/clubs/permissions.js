import { DomainError } from '../errors.js';

export function isOwner(club, userId) {
  return club.ownerIds.includes(userId);
}

export function canModerate(club, userId) {
  return isOwner(club, userId) || club.moderatorIds.includes(userId);
}

export function isMember(club, userId) {
  return canModerate(club, userId) || club.memberIds.includes(userId);
}

// Throws where the person may not moderate the club. `refusal` says what was refused.
export function requireModerator(club, userId, refusal) {
  if (!canModerate(club, userId)) throw new DomainError('forbidden', refusal);
}
