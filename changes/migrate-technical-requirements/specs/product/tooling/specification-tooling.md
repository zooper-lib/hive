# Specification tooling [SPEC-PN8TC3SQHW79]

## MODIFIED Requirements

### Requirement: Staged migration unit [REQ-WFF4YTSAC00A]

#### ADDED Scenario: Delta that adds to an existing specification [DELTA-HR9FWXCKXWQW]
**Creates:** SCN-FX54HHB0WWEP

- **WHEN** a delta of a staged unit adds requirements to a living specification, with or without changing its Purpose
- **THEN** what is said of a specification that a unit introduces, here and where a staged unit is consolidated, as Staged unit of which a part stands [SCN-S9HQHTDC7V6Z], Staged unit with a specification that differs [SCN-VZMCDZDC6R73] and Staged unit that stands completely [SCN-D639P2TMEWBZ] say, holds for what this delta adds: it stands exactly where the specification holds every requirement the delta adds, and the Purpose the delta gives where it changes it, byte for byte as consolidating the delta writes them, it is missing where the specification holds none of that, and it differs otherwise
- **AND** what else the specification holds is not compared
- **AND** a change touches the unit where it targets or refers to an ID the delta adds, or changes the Purpose the delta changes

### Requirement: Withdrawing a migration unit [DELTA-6YKC40M85R0Z]
**Target:** REQ-P7F8HGFKF1PX

**Before:** The tooling SHALL remove from `specs/`, when that is asked for explicitly by naming a staged migration unit, the part of the unit that stands there, SHALL remove only specifications it found in the same run to be exactly what was staged, and SHALL change nothing unless a part of the unit stands exactly as staged and the rest is missing.

**After:**
The tooling SHALL remove from `specs/`, when that is asked for explicitly by naming a staged migration unit, the part of the unit that stands there, SHALL remove only what it found in the same run to be exactly what was staged, and SHALL change nothing unless a part of the unit stands exactly as staged and the rest is missing.

#### MODIFIED Scenario: Staged delta that cannot be judged [DELTA-NN8DEXMNTS2W]
**Target:** SCN-W3F5X6FJ6QB5

**Before:**
> - **WHEN** a staged delta of the unit is not completed, or does not introduce a specification
> - **THEN** the withdrawal is refused and nothing is changed

**After:**
- **WHEN** a staged delta of the unit is not completed, or does anything other than introduce a specification, add requirements to an existing one or change the Purpose of one it adds to
- **THEN** the withdrawal is refused and nothing is changed

#### ADDED Scenario: Unit that added to an existing specification [DELTA-SQ768F822T4Z]
**Creates:** SCN-1BS6W0PWH5NV

- **WHEN** a unit is withdrawn, and a delta of it that stands added requirements to an existing specification
- **THEN** the requirements it added are removed from that specification, its Purpose is put back to what it was before the unit changed it, and everything else in the specification stays byte for byte as it is
- **AND** the report names the specification and what was removed from it
