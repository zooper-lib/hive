# Door check-in [DELTA-XBBGPDYZ90G0]
**Creates:** SPEC-RRDVEN312X7W

## Purpose
How the people who run a club record at the door which members came.

## ADDED Requirements

### Requirement: Checking a member in [DELTA-PTRJVHJ05A3Z]
**Creates:** REQ-P8DH4HXXT849

The system SHALL allow only an owner or a moderator of a club to check a member of that club in, once per member and day.

#### Scenario: Moderator checks a member in [SCN-9HRDBH0B0TJX]
- **WHEN** an owner or moderator of the club checks a member of the club in
- **THEN** a check-in of that member for the current day is recorded

#### Scenario: Member is checked in twice [SCN-YEAVXS2SFW8S]
- **GIVEN** a member who was already checked in today
- **WHEN** an owner or moderator checks the member in again
- **THEN** no second check-in is recorded

#### Scenario: Person is not a member [SCN-1GXEAE83BZGQ]
- **WHEN** an owner or moderator tries to check in a person who is not a member of the club
- **THEN** the check-in is refused

### Requirement: Check-in without a network connection [DELTA-EXK80FQ1VXHK]
**Creates:** REQ-VZ4TA5RV589V

The system SHALL let an owner or moderator check members in while the phone has no network connection, and SHALL keep those check-ins on the phone until the service has received them.

#### Scenario: No connection at the door [SCN-FK1VSWN9R2D6]
- **GIVEN** a phone without a network connection
- **WHEN** an owner or moderator checks a member in
- **THEN** the check-in is kept on the phone

#### Scenario: Connection comes back [SCN-YAV2C0HV37XT]
- **GIVEN** check-ins kept on the phone
- **WHEN** the phone has a network connection again
- **THEN** the service receives the check-ins
- **AND** they are no longer kept as outstanding on the phone

#### Scenario: App is closed before the connection comes back [SCN-QQ43CWN30TAA]
- **GIVEN** check-ins kept on the phone
- **WHEN** the app is closed or the phone is restarted
- **THEN** the check-ins are still kept on the phone
