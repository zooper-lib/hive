# Club invite links [DELTA-HTV09HGD4VTS]
**Creates:** SPEC-BYDFXBD82C0X

## Purpose
How people join a club through a link that its members pass on.

## ADDED Requirements

### Requirement: Joining through an invite link [DELTA-ENPMDBVZAXXT]
**Creates:** REQ-6ZT4VE3V0SFP

The system SHALL make a person who opens a valid invite link of a club a member of that club at once, without a join request and without approval.

#### Scenario: Person opens a valid link [SCN-4KVY6CNSHF4W]
- **GIVEN** a valid invite link of a club
- **WHEN** a person who is not a member of the club opens it
- **THEN** the person becomes a member of the club

#### Scenario: Member opens a link [SCN-W2MX9W11JNV8]
- **GIVEN** a valid invite link of a club
- **WHEN** a member of the club opens it
- **THEN** nothing changes

### Requirement: Withdrawing an invite link [DELTA-E3QERZ01FEYP]
**Creates:** REQ-V2PKECQKZC35

The system SHALL refuse to let anybody join through an invite link that was withdrawn.

#### Scenario: Person opens a withdrawn link [SCN-EYTV65CCTETC]
- **GIVEN** an invite link that was withdrawn
- **WHEN** a person who is not a member of the club opens it
- **THEN** the person does not become a member
