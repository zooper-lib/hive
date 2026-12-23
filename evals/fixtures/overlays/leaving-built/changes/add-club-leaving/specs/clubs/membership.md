# Club membership [SPEC-EX0A9FFETSA7]

## MODIFIED Purpose [DELTA-Z3D3SR1SDV3B]
**Target:** SPEC-EX0A9FFETSA7

**Before:** How people ask to join a club and how their requests are handled.

**After:**
How people ask to join a club, how their requests are handled, and how members leave a club again.

## ADDED Requirements

### Requirement: Leaving a club [DELTA-ZPV2EB26Z6HE]
**Creates:** REQ-0FYRPC003WNT

The system SHALL let a member of a club leave it, whatever their role and whether the club is `Active` or `Archived`, unless that member is the club's only owner.

#### Scenario: Member leaves an active club [SCN-QG2355AYRC09]
- **GIVEN** an `Active` club
- **WHEN** a member who is neither owner nor moderator leaves the club
- **THEN** the person is no longer a member of the club

#### Scenario: Member leaves an archived club [SCN-5K7538TFQPWK]
- **GIVEN** an `Archived` club
- **WHEN** a member who is neither owner nor moderator leaves the club
- **THEN** the person is no longer a member of the club
- **AND** the club stays `Archived`

#### Scenario: Moderator leaves a club [SCN-WRZ6EBTVK7XR]
- **WHEN** a moderator of the club leaves it
- **THEN** the person is no longer a moderator or a member of the club

#### Scenario: Owner leaves a club that has another owner [SCN-W9RCZW2Q4G12]
- **GIVEN** a club with more than one owner
- **WHEN** one of the owners leaves the club
- **THEN** the person is no longer an owner or a member of the club
- **AND** the other owners remain owners

#### Scenario: Only owner tries to leave [SCN-ZPVMDCFWQK13]
- **GIVEN** a club with exactly one owner
- **WHEN** the owner tries to leave the club
- **THEN** the request is refused
- **AND** the owner is told that the club's only owner cannot leave
- **AND** the person stays an owner of the club

#### Scenario: Person who is not a member tries to leave [SCN-3A2BPS8DTVB0]
- **WHEN** a person who is not a member of the club tries to leave it
- **THEN** the request is refused

### Requirement: Membership record of an archived club [DELTA-TW5VH06B8DH8]
**Creates:** REQ-SV427BYVA6G3

The system SHALL keep the record that a person was a member of an `Archived` club when that person leaves it, as part of the club's data, until the club and its data are removed. The record itself SHALL NOT confer membership or any club role.

#### Scenario: Record is kept when a person leaves an archived club [SCN-5BG45XEZ6FS9]
- **GIVEN** an `Archived` club
- **WHEN** a person leaves the club
- **THEN** the record that the person was a member stays with the club's data

#### Scenario: Record is removed with the club [SCN-BZPW1TBVY65Y]
- **GIVEN** an `Archived` club that a person has left since it was archived
- **WHEN** the club and its data are removed
- **THEN** the record that the person was a member is removed as well

#### Scenario: Former member does not receive the deletion email [SCN-YXB2ZZSDBF2K]
- **GIVEN** a person who left an `Archived` club and is still a former member
- **WHEN** an owner of the club deletes it
- **THEN** the person who left is not notified

### Requirement: Notification of leaving [DELTA-PXH5NDRQPAQC]
**Creates:** REQ-EMVXQQRCD07X

The system SHALL notify the remaining owners of a club, and nobody else, by email when a person leaves the club.

#### Scenario: Owners are told that a member left [SCN-Y9MRBP2RKXST]
- **WHEN** a member who is not an owner leaves the club
- **THEN** every owner of the club is notified by email that the person has left
- **AND** nobody else is notified

#### Scenario: Remaining owners are told that an owner left [SCN-B3W0YKFQEHFB]
- **GIVEN** a club with more than one owner
- **WHEN** one of the owners leaves the club
- **THEN** every remaining owner is notified by email that the person has left
- **AND** nobody else is notified, including the person who left

### Requirement: Withdrawal of join requests on leaving [DELTA-Y0J350YZXYHS]
**Creates:** REQ-G93TZGPCGH74

The system SHALL withdraw all pending join requests a person has for a club when that person leaves it.

#### Scenario: Person with a leftover join request leaves [SCN-HK4WSHVF41ZG]
- **GIVEN** a member of the club who still has a pending join request for it
- **WHEN** the member leaves the club
- **THEN** the pending join request is removed and can no longer be approved

## MODIFIED Requirements

### Requirement: Approving join requests [DELTA-73SG56EE0FRX]
**Target:** REQ-Q9FVFZ0VE4SC

**Before:** The system SHALL allow only an owner or a moderator of a club to approve its join requests.

**After:**
The system SHALL allow only an owner or a moderator of a club to approve its join requests, including while the club is `Archived`. When a former member's new join request is approved, the system SHALL give them ordinary membership, including all emails for which an ordinary member is eligible.

#### ADDED Scenario: Owner or moderator approves a request while the club is archived [DELTA-HFW2VSB51TNJ]
**Creates:** SCN-NJKE7RPMGVP3

- **GIVEN** an `Archived` club with a pending join request
- **WHEN** an owner or moderator of the club approves the request
- **THEN** the requester becomes a member and is notified by email
- **AND** the club stays `Archived`

#### ADDED Scenario: Former member rejoins through a new request [DELTA-ZJQ5SPPQ7Y2J]
**Creates:** SCN-2GK6HFZ4PN2J

- **GIVEN** a person who has left a club and submitted a new join request
- **WHEN** an owner or moderator of the club approves the request
- **THEN** the person becomes an ordinary member and is notified by email

#### ADDED Scenario: Returning member receives the deletion email [DELTA-0BTZRQ68QPTQ]
**Creates:** SCN-FVCGY5EF8HBP

- **GIVEN** a person who left an `Archived` club and has rejoined through an approved join request
- **WHEN** an owner of the club deletes it
- **THEN** the returning member receives the deletion email
