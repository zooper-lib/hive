# Club profile [SPEC-N5MZV6431AJ2]

## Purpose
What a club says about itself.

## Requirements

### Requirement: Name of a club [REQ-N99JNH8Q591J]
The name of a club SHALL be at least 3 and at most 60 characters long.

#### Scenario: The name is too short [SCN-PXTCRJKPESF3]
- **WHEN** a club is given a name of 2 characters
- **THEN** the name is refused

#### Scenario: The name is too long [SCN-YN4CSS0ETYK1]
- **WHEN** a club is given a name of 61 characters
- **THEN** the name is refused

### Requirement: Description of a club [REQ-SKBAXXVW4EKC]
The system SHALL let a club have a description of at most 500 characters.

#### Scenario: A description is given [SCN-ZTCYWGFN0318]
- **WHEN** a club is given a description of 500 characters
- **THEN** the description is stored

#### Scenario: The description is too long [SCN-29ZRCKRKJSGE]
- **WHEN** a club is given a description of 501 characters
- **THEN** the description is refused

### Requirement: Show name and description [REQ-7CDWJ4SAJY1R]
The system SHALL show the name and the description of a club to everyone who looks at it, whether they are members of the club or not.

#### Scenario: Someone who is not a member looks at a club [SCN-S6G0ESAR8YSD]
- **WHEN** a person who is not a member of the club looks at it
- **THEN** the person sees its name and its description
