# Design

## Decisions
- The waiting list is part of the event record, not a repository of its own. It never exists without its event and is always read together with it.
