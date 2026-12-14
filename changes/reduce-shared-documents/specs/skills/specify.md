## MODIFIED Purpose
What Hive's `specify` skill reliably achieves for one change beyond what `specs/skills/activities.md` requires of every activity: the scope of the change and exactly how the software is expected to behave, as `idea.md` and delta specifications.

## ADDED Requirements

### Requirement: Formats in the skill
The skill SHALL hold the format of what it writes on its usual path.

#### Scenario: Change started from a description
- **WHEN** the user describes a change that has no folder and that touches no other pending change
- **THEN** the format of `idea.md` and of a delta is taken from the templates in the skill, and no other document is read for it

## MODIFIED Requirements

### Requirement: Where a product definition starts

#### REMOVED Scenario: Existing change continued
**Reason**: `specs/skills/activities.md` requires it of every activity: "Work that is continued".

### Requirement: Behavior is decided by the user

#### REMOVED Scenario: Proposals confirmed together
**Reason**: `specs/skills/activities.md` requires it of every activity: "Straightforward points together".

#### MODIFIED Scenario: Decision that is discussed alone
- **WHEN** a point is significant or complex, has consequences the user has to weigh, or other points depend on it, and the agent sees no alternative to its own proposal
- **THEN** it is still put as a question of its own and not into a list with other points

#### REMOVED Scenario: Agreement that is unclear
**Reason**: `specs/skills/activities.md` requires it of every activity: "Agreement that is unclear".

#### REMOVED Scenario: Delegation
**Reason**: `specs/skills/activities.md` requires it of every activity: "Delegation".

#### REMOVED Scenario: Investigation before a question
**Reason**: `specs/skills/activities.md` requires it of every activity: "Investigation before a question".

### Requirement: Professional perspectives
The skill SHALL be conducted by Priya, the product owner, with Cora and Tilda as her usual colleagues, and SHALL examine what the change is worth and where it ends, whether the behavior works for the people who use it, and the cases beyond the expected path throughout the work.

#### REMOVED Scenario: Persona whose expertise is needed
**Reason**: `specs/skills/activities.md` requires it of every activity: "Persona needed for a point".

#### REMOVED Scenario: No participation for its own sake
**Reason**: `specs/skills/activities.md` requires it of every activity: "Nothing to add".

#### MODIFIED Scenario: Priya leads
- **WHEN** the activity starts
- **THEN** it is conducted by Priya, and Cora and Tilda are the colleagues whose definitions are read with hers

#### REMOVED Scenario: Persona described once
**Reason**: `specs/skills/activities.md` requires it of every activity: "Lead and colleagues read at the start".

#### REMOVED Scenario: Another persona has something to add
**Reason**: `specs/skills/activities.md` requires it of every activity: "Worked on before it is put", and the requirement that any persona contributes on its own initiative.

#### REMOVED Scenario: The lead is challenged
**Reason**: `specs/skills/activities.md` requires it of every activity: "The lead is challenged".

#### REMOVED Scenario: Judgments differ
**Reason**: `specs/skills/activities.md` requires it of every activity: "Judgments differ".

#### REMOVED Scenario: User steers who takes part
**Reason**: `specs/skills/activities.md` requires it of every activity: "User steers who takes part".

#### REMOVED Scenario: Question found in the files
**Reason**: `specs/skills/activities.md` requires it of every activity: "Recorded question or recommendation".

#### REMOVED Scenario: Nothing changed the question
**Reason**: `specs/skills/activities.md` requires it of every activity: "Nothing to add".

### Requirement: Completion

#### REMOVED Scenario: Next activity in the same session
**Reason**: `specs/skills/activities.md` requires it of every activity: "Another activity in the same session".

## REMOVED Requirements

### Requirement: Carried out from the skill
**Reason**: `specs/skills/activities.md` requires it of every activity: the requirement of the same name. What is distinct, that the formats are in the skill, is the new requirement "Formats in the skill".

### Requirement: The files hold the state
**Reason**: `specs/skills/activities.md` requires it of every activity: the requirement of the same name, with all five scenarios. The name of the log, `hive-specify.log.md`, follows the pattern every activity uses.
