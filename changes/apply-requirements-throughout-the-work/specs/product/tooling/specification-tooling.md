# Specification tooling [SPEC-PN8TC3SQHW79]

## MODIFIED Purpose [DELTA-0KTJKV8E0RVH]
**Target:** SPEC-PN8TC3SQHW79

**Before:** The operations on Hive's artifacts that give the same result every time: assigning IDs and starting points, validating a delta and the whole collection, the projected state, consolidation, putting a consolidation back when the closing it belongs to fails, withdrawing the written part of an interrupted migration unit, resolving references, reading the state of ideas and changes, finding where the other pending changes name what a change alters, and saying what of a project is in an earlier format and converting it. The format they work on is defined in `plugin/docs/specification-format.md`.

**After:**
The operations on Hive's artifacts that give the same result every time: assigning IDs and starting points, validating a delta and the whole collection, the projected state, an overview of the specifications with their titles, their Purposes and the names of their requirements, consolidation, putting a consolidation back when the closing it belongs to fails, withdrawing the written part of an interrupted migration unit, resolving references, reading the state of ideas and changes, finding where the other pending changes name what a change alters, and saying what of a project is in an earlier format and converting it. The format they work on is defined in `plugin/docs/specification-format.md`.

## ADDED Requirements

### Requirement: Overview of the specifications [DELTA-26YPF1KYPPQZ]
**Creates:** REQ-CF2E56Q8GF9D

The tooling SHALL list every specification of the collections that are asked for, each with its kind, its path, its title and its Purpose, SHALL give the names of the requirements of selected specifications on demand, and SHALL change no file.

#### Scenario: Every specification [SCN-WCKQRBJSZ0YF]
- **WHEN** the overview is asked for
- **THEN** every living specification of both collections is listed, at any depth of directories, with its kind, its path, its title, its ID where it has one, and its Purpose
- **AND** it holds no names of requirements unless they are asked for

#### Scenario: One collection [SCN-ZVYZK6ZE5NJV]
- **WHEN** the overview is asked for one of the two collections
- **THEN** only the specifications of that collection are listed

#### Scenario: Without a change [SCN-1RF2S2XZZA6H]
- **WHEN** no change is named
- **THEN** the specifications are listed as they stand in `specs/`

#### Scenario: With a change [SCN-R68YYWEVYF59]
- **WHEN** a change is named
- **THEN** the specifications are listed as they stand with the deltas of the change and of its declared prerequisites carried out, as Projected state [REQ-8PEBC2WXK94F] says: a specification they create is listed, one they remove is not, and a changed title or Purpose appears as changed
- **AND** no other pending change counts

#### Scenario: Projection that is not available [SCN-0DAB04NYJ4TA]
- **WHEN** a change is named and there is no projected state for a specification, such as where a delta does not fit
- **THEN** the output says explicitly which specifications it shows without the projection and why
- **AND** the living state is never presented as the state with the change carried out

#### Scenario: Names of requirements [SCN-7WM2B6RCHVK4]
- **WHEN** the names of the requirements are asked for one specification or for several together
- **THEN** each selected specification is given with the names and IDs of its requirements, in the same state as the overview shows it
- **AND** the overview goes no further: statements, scenarios and references are read in the specification

#### Scenario: Selected specification that does not exist [SCN-M0B764PQ37GS]
- **WHEN** a specification that is selected does not exist in that state
- **THEN** that is reported, and the others are given

#### Scenario: Specification without a Purpose [SCN-JZSFJVTP1MQ7]
- **WHEN** a specification has no Purpose, or an empty one
- **THEN** it is listed all the same, and the output says that it has none

#### Scenario: Specification outside both collections [SCN-5Q8D9D7KW9Y3]
- **WHEN** a specification stands under `specs/` outside the two collections
- **THEN** it is reported as having no kind, as Specification without a kind [SCN-RXRPXQKBQC6S] reports it, whichever collection was asked for, and is not passed over

## MODIFIED Requirements

### Requirement: Projected state [REQ-8PEBC2WXK94F]

#### ADDED Scenario: Specification that the change does not target [DELTA-J3VMJ0JM8V10]
**Creates:** SCN-Z2XFFVJK5ZSY

- **WHEN** the content of a specification is asked for with a change named, and the change does not target it
- **THEN** it is printed as it stands with the deltas of the declared prerequisites carried out, also where only a prerequisite alters it, and as the living specification where none does
- **AND** no file is written
