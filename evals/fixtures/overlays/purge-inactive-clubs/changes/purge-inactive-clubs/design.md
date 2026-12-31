# Purge inactive clubs: design

## Decisions

### The purge deletes through `LifecycleService.delete`

The inactivity job calls `LifecycleService.delete(clubId, ownerId)` with the club's first owner as the actor. `Club deletion` in `specs/product/clubs/lifecycle.md` lets an owner delete a club at any time, so the service deletes an `Active` club as it is: no new operation, no state check in the way, and the members get the usual deletion mail from the same call. `purge`, which retention uses, sends no mail and is not used here.

### The warning date is kept on the club

`warnedAt` is a field of the club, written by the inactivity job and cleared by `MembershipService.approve`. No separate table of warnings.

## Open Questions

None
