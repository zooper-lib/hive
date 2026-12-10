# Club ownership

## Purpose
How the ownership of a club passes from an owner to another person, and who may do it.

## ADDED Requirements

### Requirement: Offering ownership
The system SHALL allow only an owner of a club to offer their ownership to someone else, only to a person who belongs to the club as a moderator or member and is not an owner of it, and only while the club is `Active`. A club SHALL NOT have more than one pending offer at a time, whichever owner made it. An offer SHALL NOT change anyone's role.

#### Scenario: Owner offers the ownership
- **WHEN** an owner of an `Active` club offers their ownership to a moderator or member of the club
- **THEN** a pending offer to that person is recorded
- **AND** the roles in the club stay the same
- **AND** that person, and nobody else, is notified by email

#### Scenario: Non-owner tries to offer the ownership
- **WHEN** a moderator or member of the club tries to offer its ownership
- **THEN** the request is refused

#### Scenario: Successor does not belong to the club
- **WHEN** an owner of the club tries to offer their ownership to a person who does not belong to the club
- **THEN** the request is refused

#### Scenario: Successor is already an owner
- **GIVEN** a club with several owners
- **WHEN** one of them tries to offer their ownership to another owner of the club
- **THEN** the request is refused

#### Scenario: Club already has a pending offer
- **GIVEN** a club with a pending offer of ownership
- **WHEN** an owner of the club, the one who made the offer or another one, tries to offer their ownership
- **THEN** the request is refused
- **AND** the first offer stays pending

#### Scenario: Owner tries to offer the ownership of an archived club
- **GIVEN** an `Archived` club
- **WHEN** an owner of the club tries to offer their ownership to a member of the club
- **THEN** the request is refused

### Requirement: Accepting an ownership offer
The system SHALL transfer the ownership only when the person it was offered to accepts the pending offer. That person SHALL then take the place of the owner who made the offer, and that owner SHALL become an ordinary member of the club.

#### Scenario: Successor accepts
- **GIVEN** a pending offer of ownership
- **WHEN** the person it was made to accepts it
- **THEN** that person becomes an owner of the club
- **AND** at the same moment the person who made the offer stops being an owner and becomes an ordinary member of the club
- **AND** the offer is no longer pending
- **AND** everyone who belongs to the club, the new and the previous owner included, is notified of the change of owner by email

#### Scenario: Moderator accepts
- **GIVEN** a pending offer of ownership made to a moderator of the club
- **WHEN** the moderator accepts it
- **THEN** the moderator becomes an owner of the club and is no longer a moderator of it

#### Scenario: Club has several owners
- **GIVEN** a club with several owners and a pending offer made by one of them
- **WHEN** the person it was made to accepts it
- **THEN** that person becomes an owner in place of the owner who made the offer
- **AND** the other owners stay owners of the club

#### Scenario: Someone else tries to accept
- **GIVEN** a pending offer of ownership
- **WHEN** anyone other than the person it was made to tries to accept it
- **THEN** the request is refused
- **AND** the offer stays pending

### Requirement: Withdrawing an ownership offer
The system SHALL allow any owner of a club, and nobody else, to withdraw its pending offer of ownership.

#### Scenario: Owner withdraws their own offer
- **GIVEN** a pending offer of ownership
- **WHEN** the owner who made it withdraws it
- **THEN** the offer is no longer pending
- **AND** the roles in the club stay the same
- **AND** the person it was made to, and nobody else, is notified by email

#### Scenario: Another owner withdraws the offer
- **GIVEN** a club with several owners and a pending offer made by one of them
- **WHEN** another owner of the club withdraws it
- **THEN** the offer is no longer pending
- **AND** the roles in the club stay the same
- **AND** the person it was made to and the owner who made it, and nobody else, are notified by email

#### Scenario: Non-owner tries to withdraw the offer
- **GIVEN** a pending offer of ownership
- **WHEN** a moderator or member of the club tries to withdraw it
- **THEN** the request is refused
- **AND** the offer stays pending

#### Scenario: Successor tries to accept a withdrawn offer
- **GIVEN** an offer of ownership that was withdrawn
- **WHEN** the person it was made to tries to accept it
- **THEN** the request is refused
- **AND** the owners of the club stay the same

### Requirement: Declining an ownership offer
The system SHALL allow the recipient of a pending offer of ownership, and nobody else, to decline it.

#### Scenario: Successor declines
- **GIVEN** a pending offer of ownership
- **WHEN** the person it was made to declines it
- **THEN** the offer is no longer pending
- **AND** the roles in the club stay the same
- **AND** the owner who made it, and nobody else, is notified by email
- **AND** an owner of the club can make a new offer

#### Scenario: Someone else tries to decline
- **GIVEN** a pending offer of ownership
- **WHEN** anyone other than the person it was made to tries to decline it
- **THEN** the request is refused
- **AND** the offer stays pending

### Requirement: Duration of an ownership offer
The system SHALL keep an offer of ownership pending until it is accepted, declined or withdrawn, or until the club is archived or deleted. An offer SHALL NOT expire with time.

#### Scenario: Offer remains unanswered for a long time
- **GIVEN** an offer of ownership that was made a year ago and has been neither answered nor withdrawn
- **WHEN** the person it was made to accepts it
- **THEN** that person becomes an owner of the club in place of the person who made the offer

#### Scenario: Club is archived while an offer is pending
- **GIVEN** a pending offer of ownership
- **WHEN** an owner of the club archives it
- **THEN** the offer is no longer pending
- **AND** the person it was made to can no longer accept it
- **AND** no notification is sent about the offer in addition to the one about the archiving

#### Scenario: Club is deleted while an offer is pending
- **GIVEN** a pending offer of ownership
- **WHEN** an owner of the club deletes it
- **THEN** the offer is removed with the club
- **AND** no notification is sent about the offer in addition to the one about the deletion
