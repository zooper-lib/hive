# Mail delivery [SPEC-2FTWEACXQSPX]

## MODIFIED Requirements

### Requirement: Attempts to deliver a mail [DELTA-7KJ2ZGY7VQ62]
**Target:** REQ-TPGYP0ZTQHR2

**Before:** The system SHALL try to deliver a mail up to five times before it gives up.

**After:**
The system SHALL try to deliver a mail up to five times before it gives up, and SHALL NOT try a mail again whose address does not exist.

#### ADDED Scenario: Address does not exist [DELTA-F3P1WT5QVZFC]
**Creates:** SCN-DXGZJE31F609

- **GIVEN** a mail to an address that does not exist
- **WHEN** the mail server refuses it for that reason
- **THEN** the mail is not tried again
- **AND** it is reported as not delivered
