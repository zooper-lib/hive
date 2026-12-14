# Add club restoration

## What and why

An archived club cannot be brought back. Owners who archive a club by mistake, or change their mind, have to ask support. Owners should be able to restore an archived club themselves.

## Scope

- Restoring an `Archived` club to `Active` by an owner, at any time while it is archived.
- Notifying the members of the restoration.

## Exclusions

- Restoring a deleted club.
- Any change to archiving, deletion or retention.

## Open Questions

- Requirement `Club restoration`: may a club still be restored when its 90 days of retention are over but the nightly retention job has not removed it yet? `Scope` says "at any time while it is archived". `docs/business-rules.md`, Retention, says the data is deleted permanently after 90 days, without exceptions. Raised by a review on 2026-12-09.
