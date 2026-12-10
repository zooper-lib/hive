# Design

## Decisions
- The check sits in `LifecycleService.delete`, next to the owner check, and uses the existing error code `invalid_state`. The API already maps that code to 409, so nothing changes there.

## Open Questions
None. Reviewed by Jana and Tom on 2026-11-27.
