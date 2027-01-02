# Design

## Decisions
- The check sits in `LifecycleService.delete`, next to the owner check, and uses the existing error code `invalid_state`.
- From this change on, a service under `src/clubs/` throws a `DomainError` only with a code that `src/api/clubs-api.js` maps to a status. This holds for all later work on these services. Why: an unmapped code is answered with 400, and the caller cannot tell a refusal from a malformed request.

## Open Questions
None. Reviewed by Jana and Tom on 2026-11-27.
