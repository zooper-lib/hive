# Specification tooling [SPEC-PN8TC3SQHW79]

## MODIFIED Requirements

### Requirement: Validation of a delta [REQ-XJQ6HMXGN59K]

#### ADDED Scenario: Delta outside both collections [DELTA-J0CNA0D5952C]
**Creates:** SCN-9X0EN2XTJS6F

- **WHEN** a delta stands in its change at a path that lies neither below `specs/product/` nor below `specs/technical/`, whether it introduces a specification or targets one
- **THEN** the delta does not fit, this is reported with the path, and nothing is moved

#### MODIFIED Scenario: Specification that was moved [DELTA-N75WTDD3V7R1]
**Target:** SCN-AZ0NJW2S5B4M

**Before:**
> - **WHEN** the specification a delta targets stands at another path than the delta
> - **THEN** the delta is validated against it, and the different path is mentioned and is no problem

**After:**
- **WHEN** the specification a delta targets stands at another path than the delta, within the same collection
- **THEN** the delta is validated against it, and the different path is mentioned and is no problem

#### ADDED Scenario: Delta and target in different collections [DELTA-BW1ND18VQ1ZM]
**Creates:** SCN-WVYWRY621BAV

- **WHEN** the specification a delta targets stands in the other collection than the delta
- **THEN** the delta does not fit, and the report names both paths and the kind each of them says
- **AND** the delta does not take the kind of its target, nothing is moved and no ID is changed: settling it is left to the user

#### ADDED Scenario: Target outside both collections [DELTA-ZCHQ5NQ0ZT75]
**Creates:** SCN-QMTK0VHNZM1M

- **WHEN** a delta targets a specification that stands neither below `specs/product/` nor below `specs/technical/`
- **THEN** the delta does not fit, the specification is reported with its path as one without a kind, and nothing is moved

#### ADDED Scenario: Reference from a product specification to a technical one [DELTA-DJSQFJQT5378]
**Creates:** SCN-S57T0K6G6B93

- **WHEN** what a delta adds or rewrites in a product specification refers to an element of a technical specification, in the specifications as they stand with the change carried out
- **THEN** the delta does not fit, and the reference is reported with the operation and the element it leads to
- **AND** a reference in the `Reason` of a removal is not judged by this, and is checked as Reference in the reason of a removal [SCN-M1SSMGE74CHM] says, with nothing left out
- **AND** such a reference that was there before, in text the delta does not rewrite, does not keep it from fitting and is reported when the whole collection is checked

### Requirement: Running a command [REQ-7VEV8KH66DS9]

#### MODIFIED Scenario: What identifies things [DELTA-4X3QK5MV5YPX]
**Target:** SCN-8S0B9R5ZX02G

**Before:**
> - **WHEN** the tooling reads a project
> - **THEN** a specification, a requirement, a scenario and an operation are identified by their IDs, and the path of a file says only where it stands
> - **AND** a delta for an existing specification stands at the path that specification had when the delta was written
> - **AND** a declared prerequisite is the text of a bullet under `## Depends on` in `idea.md` up to the first colon

**After:**
- **WHEN** the tooling reads a project
- **THEN** a specification, a requirement, a scenario and an operation are identified by their IDs
- **AND** the path of a file says where it stands, and the first part of that path below `specs/`, in the project and in a change alike, says the kind, `product` or `technical`: nothing else in a path has a meaning, a directory of one of these names further down included
- **AND** a delta for an existing specification stands at the path that specification had when the delta was written, and the ID it targets and the kind its path says have to agree: neither is taken from the other
- **AND** a declared prerequisite is the text of a bullet under `## Depends on` in `idea.md` up to the first colon

### Requirement: Checking the whole collection [DELTA-RFTV76P2GE6K]
**Target:** REQ-K94YCZV09RPV

**Before:** The tooling SHALL check the living specifications and all pending changes together when no change is named, SHALL report every fault in their identities and references, names that exist twice and headings that are out of place, and SHALL change no file.

**After:**
The tooling SHALL check the living specifications and all pending changes together when no change is named, SHALL report every fault in their identities and references, specifications that stand outside the two collections, names that exist twice and headings that are out of place, and SHALL change no file.

#### ADDED Scenario: Specification without a kind [DELTA-HPCP4DQJ6TRE]
**Creates:** SCN-RXRPXQKBQC6S

- **WHEN** a living specification stands neither below `specs/product/` nor below `specs/technical/`
- **THEN** it is reported with its path as a specification without a kind, and nothing is moved
- **AND** it holds up no change that does not concern it

#### ADDED Scenario: Reference from a product specification to a technical one [DELTA-5TCT6AS8RNJC]
**Creates:** SCN-9534AVN4D79R

- **WHEN** a living specification below `specs/product/` refers to an element that stands below `specs/technical/`
- **THEN** the reference is reported with the file, the place and the element it leads to
