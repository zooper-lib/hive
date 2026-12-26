# club-profile Specification

## Purpose
What a club says about itself.

## Requirements
### Requirement: Name of a club
The name of a club SHALL be at least 3 and at most 60 characters long.

#### Scenario: The name is too short
- **WHEN** a club is given a name of 2 characters
- **THEN** the name is rejected

#### Scenario: The name is too long
- **WHEN** a club is given a name of 61 characters
- **THEN** the name is rejected

### Requirement: Description of a club
The system SHALL let a club have a description of at most 500 characters.

#### Scenario: A description is given
- **WHEN** a club is given a description of 500 characters
- **THEN** the description is stored

#### Scenario: The description is too long
- **WHEN** a club is given a description of 501 characters
- **THEN** the description is rejected

### Requirement: Show name and description
The system SHALL show the name and the description of a club to everyone who looks at it, members or not.

#### Scenario: Someone who is not a member looks at a club
- **WHEN** a person who is not a member of the club looks at it
- **THEN** the person sees its name and its description
