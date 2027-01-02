# Mail entries [SPEC-SG1B4GH6BS7E]

## Purpose
What Clubhouse and the mail service, which another company runs, have agreed on for the emails that are to be sent.

## Requirements

### Requirement: Form of an entry for the mail service [REQ-EC4RN5KTCBAE]
Every email SHALL be written by the mail service, from its entry of `NotificationQueue` alone. An entry SHALL hold exactly these fields: `to` with the ID of the person, `kind` with one of the agreed kinds, `clubId` with the ID of the club and, for the kind `club-state-changed`, `change` with `archived` or `deleted`. Nothing else SHALL reach the mail service with it.

**Rationale:** The mail service refuses an entry of any other form. It cannot look anything up in Clubhouse.
