import { searchClubs } from '../clubs/club-search.js';

export function createClubSearchApi({ clubs }) {
  return {
    // The search on the website. A request is { query: { text } }.
    searchClubs: ({ query }) => ({ status: 200, body: searchClubs(clubs, query.text).map(({ id, name }) => ({ id, name })) }),
    // The list the mobile app fetches. What the app does with it is decided in the app.
    clubsForApp: () => ({ status: 200, body: clubs.all().map(({ id, name, state }) => ({ id, name, state })) }),
  };
}
