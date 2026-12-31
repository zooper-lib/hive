# Restore owner-only archiving

## What and why

A moderator can currently archive a club. `specs/product/clubs/lifecycle.md` allows this only to owners. Reported by an owner whose club was archived by a moderator during a dispute.

Handed over from a defect investigation, because the correction needs a technical decision: the permission check for archiving exists in three places (web controller, public API, background import), and they disagree.

## Investigation

- Reproduction: sign in as a moderator of a club and send `POST /api/clubs/{id}/archive`. The response is 200 and the club is `Archived`. Reproduced on 2026-12-07 on `main`.
- Cause: the public API checks `canModerate` where the web controller checks `isOwner`. The background import performs no check at all.
- The web interface behaves correctly: the archive button is not offered to moderators and the controller refuses the request.

## Open Questions

- Should moderators be allowed to archive a club after all, given that the API has allowed it for some time?
- Does the correction have to undo the archivings that moderators have already performed?
