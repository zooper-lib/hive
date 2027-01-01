# Mail to all members [DELTA-CGNJ5CE459XN]
**Creates:** SPEC-5R19KSWNDR6G

## Purpose
How an owner tells everybody in a club something by email.

## ADDED Requirements

### Requirement: Mail to all members of a club [DELTA-7AC5WTFJDYPE]
**Creates:** REQ-GEKS9CVCAH6W

The system SHALL let only an owner of a club send a mail to all its members, also when the club is archived. Its recipients are all who are an owner, moderator or member of the club when the owner sends it, the sender included. The system SHALL send it to each of them once, within 24 hours, unless the club is removed before.

#### Scenario: Owner writes to all members [SCN-6A3FRP2TRZ6P]
- **WHEN** an owner of the club sends a mail to all members
- **THEN** every owner, moderator and member of the club is sent the mail within 24 hours

#### Scenario: Non-owner tries to write to all members [SCN-AHVXXYRFJV0J]
- **WHEN** a moderator or member of the club tries to send a mail to all members
- **THEN** the request is refused
- **AND** nobody gets a mail

#### Scenario: Membership changes before the mail is sent to everyone [SCN-8BWHQY8KRS53]
- **GIVEN** a mail to all members that has not been sent to every recipient yet
- **WHEN** one person joins the club and another one leaves it
- **THEN** the person who joined is not sent the mail
- **AND** the person who left is sent it

### Requirement: Refused mail to all members [DELTA-AJX2MV2R2D9R]
**Creates:** REQ-7QAHEZ992S5V

The system SHALL refuse a mail to all members when its text is empty or blank, and when it could not be sent to every recipient within 24 hours. The owner SHALL be told the reason, and nobody is sent the mail. The system SHALL accept a text of any length.

#### Scenario: Text is blank [SCN-ZYVY76EXJK4A]
- **WHEN** an owner sends a mail to all members whose text holds nothing but spaces
- **THEN** the mail is refused
- **AND** the owner is told that the text is missing

#### Scenario: Too many mails are waiting [SCN-Y41QWN71NVRC]
- **GIVEN** so many mails to all members waiting that another one could not be sent to every recipient within 24 hours
- **WHEN** an owner sends a mail to all members
- **THEN** the mail is refused and nobody is sent it
- **AND** the owner is told to try again later

### Requirement: Mail of a removed club [DELTA-WRRZME0XYVXZ]
**Creates:** REQ-A76GW57NB69A

When a club is removed, by an owner or by the retention job, the system SHALL no longer send what has not been sent yet of its mails to all members.

#### Scenario: Owner deletes the club while a mail is being sent [SCN-HRF6B1P2CXQE]
- **GIVEN** a mail to all members that has been sent to some of its recipients
- **WHEN** an owner deletes the club
- **THEN** the other recipients are not sent the mail
