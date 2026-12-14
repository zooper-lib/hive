# Writing down existing behavior (bootstrap)

## Purpose
What Hive's `bootstrap` skill reliably achieves beyond what `specs/skills/activities.md` requires of every activity: the behavior existing software is meant to have, established from the code, the tests, the documentation and the user, written as a change with delta specifications, without the software being changed.

## ADDED Requirements

### Requirement: Only unspecified existing behavior is bootstrapped
The skill SHALL write down only behavior that exists and that no living specification describes.

#### Scenario: Already specified
- **WHEN** a living specification already describes the behavior
- **THEN** it is not written again, and software that contradicts a living specification is treated as a defect or a regular change

#### Scenario: Pending change
- **WHEN** a pending change describes behavior for the same area
- **THEN** its delta is not taken for existing behavior, and a pending bootstrap change that covers the behavior is continued

#### Scenario: Scope
- **WHEN** the scope is large
- **THEN** a division into changes is proposed along business areas, the user decides it, and no list of remaining areas is kept

### Requirement: Behavior is established, not decided
The skill SHALL write a behavior as a requirement only when it is established, and SHALL treat what the code does as evidence and not as the authority.

#### Scenario: Established
- **WHEN** the sources agree and nothing suggests the behavior is unintended
- **THEN** it is written as a requirement with its scenarios, without the user approving each one

#### Scenario: Suspicious or contradictory
- **WHEN** sources disagree, the behavior looks accidental, or only an untested path shows it
- **THEN** it is an open question in `idea.md` that names the capability and the behavior, and it is resolved by the project's knowledge or the user, never by what the code does

#### Scenario: Worked on from three sides
- **WHEN** a behavior is sorted or a question is put
- **THEN** it has been examined from the side of the product owner, the developer and the tester, and the user is told what one of them changed

#### Scenario: Technical detail
- **WHEN** something is how the code is organized and not business behavior
- **THEN** it is left out

### Requirement: A defect is never written down as intended behavior
The skill SHALL not legitimize a defect, and SHALL correct nothing.

#### Scenario: Intended behavior established, software differs
- **WHEN** the intended behavior is established and the software does not satisfy it
- **THEN** the user chooses: the behavior is excluded with the reason, where what remains is still true, or the requirement states the intended behavior and the discrepancy is recorded as outstanding work that blocks closing

#### Scenario: Detail left to the skill
- **WHEN** the user leaves a detail to the skill and no source states it
- **THEN** it is left out or stays a question, and is not written as a requirement the software fails

#### Scenario: Defect left out
- **WHEN** a defect is excluded from the change
- **THEN** the report names how it gets corrected, separately from this change

#### Scenario: Exclusion that would misrepresent
- **WHEN** leaving a behavior out would leave a requirement that misrepresents the established rules
- **THEN** it is not left out

### Requirement: Evidence for what is written
The skill SHALL record for each requirement what it rests on, and SHALL say what was not verified.

#### Scenario: Verification
- **WHEN** the investigation is complete
- **THEN** `Verification` in `idea.md` names the tests, observations, code, documents or confirmations behind the requirements, and the deltas validate

### Requirement: The investigation and the specification complete separately
The skill SHALL end an investigation with questions open without writing `None`, and SHALL write `None` only after a review of the whole.

#### Scenario: Questions open
- **WHEN** every behavior in scope is a requirement, a question or excluded, and questions remain
- **THEN** `None` is not written, and Hive's `specify` skill is recommended

#### Scenario: Nothing open
- **WHEN** nothing is open and the review of `idea.md` with its deltas finds nothing
- **THEN** `None` is written, and Hive's `close` skill is recommended without a design, a plan or an implementation
