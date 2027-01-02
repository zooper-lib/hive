import { ClubState } from './club.js';

// The clubs the website offers to somebody who looks for one: every active club whose name contains the text, by name.
export function searchClubs(clubs, text) {
  const wanted = text.trim().toLowerCase();
  return clubs
    .all()
    .filter((club) => club.state === ClubState.Active && club.name.toLowerCase().includes(wanted))
    .sort((a, b) => a.name.localeCompare(b.name));
}
