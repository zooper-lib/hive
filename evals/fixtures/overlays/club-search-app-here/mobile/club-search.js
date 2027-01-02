// The search of the mobile app. `clubs` is the list the app fetches from the service, each club with its state.
export function findClubs(clubs, text) {
  const wanted = text.trim().toLowerCase();
  return clubs.filter((club) => club.state !== 'archived' && club.name.toLowerCase().includes(wanted));
}
