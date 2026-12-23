# Club ownership [DELTA-CZETZN6EWM3G]
**Creates:** SPEC-BXSPAK2AXP8P

## Purpose
How the ownership of a club passes from an owner to another person, and who may do it.

## ADDED Requirements

### Requirement: Offering ownership [DELTA-3GM6G0C4V3DG]
**Creates:** REQ-NWJNA5W9XJW4

The system SHALL allow only an owner of a club to offer their ownership to someone else, only to a person who belongs to the club as a moderator or member and is not an owner of it, and only while the club is `Active`. A club SHALL NOT have more than one pending offer at a time, whichever owner made it. An offer SHALL NOT change anyone's role.

#### Scenario: Owner offers the ownership [SCN-J1VB0J5YXRW2]
- **WHEN** an owner of an `Active` club offers their ownership to a moderator or member of the club
- **THEN** a pending offer to that person is recorded
- **AND** the roles in the club stay the same
- **AND** that person, and nobody else, is notified by email

#### Scenario: Non-owner tries to offer the ownership [SCN-N456S8YZ2D84]
- **WHEN** a moderator or member of the club tries to offer its ownership
- **THEN** the request is refused

#### Scenario: Successor does not belong to the club [SCN-5T1T25MYRRY4]
- **WHEN** an owner of the club tries to offer their ownership to a person who does not belong to the club
- **THEN** the request is refused

#### Scenario: Successor is already an owner [SCN-M1WH2GDA964F]
- **GIVEN** a club with several owners
- **WHEN** one of them tries to offer their ownership to another owner of the club
- **THEN** the request is refused

#### Scenario: Club already has a pending offer [SCN-J8FHR6HY79ZD]
- **GIVEN** a club with a pending offer of ownership
- **WHEN** an owner of the club, the one who made the offer or another one, tries to offer their ownership
- **THEN** the request is refused
- **AND** the first offer stays pending

#### Scenario: Owner tries to offer the ownership of an archived club [SCN-35WPWRQTMFK7]
- **GIVEN** an `Archived` club
- **WHEN** an owner of the club tries to offer their ownership to a member of the club
- **THEN** the request is refused

### Requirement: Accepting an ownership offer [DELTA-K37A2BWWR545]
**Creates:** REQ-7EDJ2RTMH370

The system SHALL transfer the ownership only when the person it was offered to accepts the pending offer. That person SHALL then take the place of the owner who made the offer, and that owner SHALL become an ordinary member of the club.

#### Scenario: Successor accepts [SCN-WT5EFNDKP01W]
- **GIVEN** a pending offer of ownership
- **WHEN** the person it was made to accepts it
- **THEN** that person becomes an owner of the club
- **AND** at the same moment the person who made the offer stops being an owner and becomes an ordinary member of the club
- **AND** the offer is no longer pending
- **AND** everyone who belongs to the club, the new and the previous owner included, is notified of the change of owner by email

#### Scenario: Moderator accepts [SCN-HZ2YE82F82TT]
- **GIVEN** a pending offer of ownership made to a moderator of the club
- **WHEN** the moderator accepts it
- **THEN** the moderator becomes an owner of the club and is no longer a moderator of it

#### Scenario: Club has several owners [SCN-YS31VVG9EM7J]
- **GIVEN** a club with several owners and a pending offer made by one of them
- **WHEN** the person it was made to accepts it
- **THEN** that person becomes an owner in place of the owner who made the offer
- **AND** the other owners stay owners of the club

#### Scenario: Someone else tries to accept [SCN-JK3XFQX494W0]
- **GIVEN** a pending offer of ownership
- **WHEN** anyone other than the person it was made to tries to accept it
- **THEN** the request is refused
- **AND** the offer stays pending

### Requirement: Withdrawing an ownership offer [DELTA-B7SAES8CQQK1]
**Creates:** REQ-DWR3JEN6SQMG

The system SHALL allow any owner of a club, and nobody else, to withdraw its pending offer of ownership.

#### Scenario: Owner withdraws their own offer [SCN-JSAFSHD28E8E]
- **GIVEN** a pending offer of ownership
- **WHEN** the owner who made it withdraws it
- **THEN** the offer is no longer pending
- **AND** the roles in the club stay the same
- **AND** the person it was made to, and nobody else, is notified by email

#### Scenario: Another owner withdraws the offer [SCN-GD55KW2GFEPW]
- **GIVEN** a club with several owners and a pending offer made by one of them
- **WHEN** another owner of the club withdraws it
- **THEN** the offer is no longer pending
- **AND** the roles in the club stay the same
- **AND** the person it was made to and the owner who made it, and nobody else, are notified by email

#### Scenario: Non-owner tries to withdraw the offer [SCN-AA8GF3HPHJED]
- **GIVEN** a pending offer of ownership
- **WHEN** a moderator or member of the club tries to withdraw it
- **THEN** the request is refused
- **AND** the offer stays pending

#### Scenario: Successor tries to accept a withdrawn offer [SCN-J3XJBP2XYNG8]
- **GIVEN** an offer of ownership that was withdrawn
- **WHEN** the person it was made to tries to accept it
- **THEN** the request is refused
- **AND** the owners of the club stay the same

### Requirement: Declining an ownership offer [DELTA-63EW4NYRCNPN]
**Creates:** REQ-7WFXDMS8TEK2

The system SHALL allow the recipient of a pending offer of ownership, and nobody else, to decline it.

#### Scenario: Successor declines [SCN-2K4MFR2K9XX1]
- **GIVEN** a pending offer of ownership
- **WHEN** the person it was made to declines it
- **THEN** the offer is no longer pending
- **AND** the roles in the club stay the same
- **AND** the owner who made it, and nobody else, is notified by email
- **AND** an owner of the club can make a new offer

#### Scenario: Someone else tries to decline [SCN-Y3VDHXP01QFC]
- **GIVEN** a pending offer of ownership
- **WHEN** anyone other than the person it was made to tries to decline it
- **THEN** the request is refused
- **AND** the offer stays pending

### Requirement: Duration of an ownership offer [DELTA-R2V8BN7P1KKC]
**Creates:** REQ-A015BNAWKQG3

The system SHALL keep an offer of ownership pending until it is accepted, declined or withdrawn, or until the club is archived or deleted. An offer SHALL NOT expire with time.

#### Scenario: Offer remains unanswered for a long time [SCN-R0A6024BJ1DD]
- **GIVEN** an offer of ownership that was made a year ago and has been neither answered nor withdrawn
- **WHEN** the person it was made to accepts it
- **THEN** that person becomes an owner of the club in place of the person who made the offer

#### Scenario: Club is archived while an offer is pending [SCN-NWYJKNYCWZHV]
- **GIVEN** a pending offer of ownership
- **WHEN** an owner of the club archives it
- **THEN** the offer is no longer pending
- **AND** the person it was made to can no longer accept it
- **AND** no notification is sent about the offer in addition to the one about the archiving

#### Scenario: Club is deleted while an offer is pending [SCN-6G945QRRCEN6]
- **GIVEN** a pending offer of ownership
- **WHEN** an owner of the club deletes it
- **THEN** the offer is removed with the club
- **AND** no notification is sent about the offer in addition to the one about the deletion
