# Independent parts [SPEC-M1670EPYCN2Z]

## Purpose
Keep the parts of Clubhouse independent of each other, so that each can change on its own.

## Requirements

### Requirement: Notification entries built in one place [REQ-WEPB1F0JE5DD]
The entries of `NotificationQueue` SHALL be built only inside `src/notifications/`.

**Rationale:** The mail service depends on the form of the entries. When the form changes, only one folder has to follow.

#### Scenario: Another part has something to tell by email [SCN-9ZA8H8RRVCPM]
- **WHEN** code outside `src/notifications/` wants an email to be sent
- **THEN** it calls a function of `src/notifications/` and hands over what the email is about, and that function builds the entry
