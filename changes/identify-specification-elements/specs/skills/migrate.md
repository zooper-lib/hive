# Migrating specifications (migrate) [SPEC-FDWWGR1WB7EA]

## MODIFIED Requirements

### Requirement: Only verified conversions enter the specifications [DELTA-ZKXPF53WWQAY]
**Target:** REQ-QTWBZXFJ3933

**Before:** The skill SHALL write a living specification only when every requirement, scenario and constraint of the source was compared with the result, and SHALL never leave a partial conversion in `specs/`.

**After:**
The skill SHALL stage a conversion outside `specs/`, SHALL have Hive's script write it into `specs/` only when every requirement, scenario and constraint of the source was compared with what is staged, and SHALL neither leave a partial conversion in `specs/` unreported nor repair or discard one on its own.

#### ADDED Scenario: Staged and written by the script [DELTA-XEY0B452D6BJ]
**Creates:** SCN-EBJKPQ7EJEG6

- **WHEN** the specifications of a migration unit, those that are converted, verified and written together, are converted
- **THEN** each is written as a draft of a new specification into the temporary directory of the migration, `changes/.<name>.hive-migrate/`, the script assigns the IDs there, a reference between two of them is written once the ID it names exists, what is staged is compared with the source, and the script writes the unit into `specs/`
- **AND** the skill writes and deletes no file in `specs/` itself
- **AND** the directory is no pending change: it gets no product definition, plan or closing, and nothing a team already works by becomes a proposal

#### ADDED Scenario: Hive specifications that lack IDs [DELTA-EKW4X165AA98]
**Creates:** SCN-25HYWPQ1B7BM

- **WHEN** living specifications of the project lack IDs
- **THEN** the migration takes stock and lays out its mapping, stages and writes nothing, and the user is told that the specifications have to be converted first, on an explicit request

#### ADDED Scenario: Log while anything is staged [DELTA-EQ1H0SYNQ8PY]
**Creates:** SCN-9ZZTD8W93PJG

- **WHEN** a unit is staged
- **THEN** the session log of the migration is written before the directory is created, names the directory, the unit and the path of every specification of the unit, and is kept at least until the directory is gone

#### ADDED Scenario: One unit at a time [DELTA-EPK8N3WET1T0]
**Creates:** SCN-TAZWPZ0QXVJR

- **WHEN** a unit is staged
- **THEN** no other unit is staged until its directory is gone

#### ADDED Scenario: Unfinished conversion taken up again [DELTA-M4JTCVQY89YX]
**Creates:** SCN-W9V45W2WMM7X

- **WHEN** a migration is taken up again and no specification of the staged unit stands in `specs/`
- **THEN** what is staged is compared with the source again in full before it is written

#### ADDED Scenario: Directory removed [DELTA-C63FW79PEPSS]
**Creates:** SCN-AKJC2GGJDJFH

- **WHEN** the unit was written, in the same session or an earlier one
- **THEN** the directory is removed without asking only when three things are established: its name is the one the log names, it holds nothing but the deltas of the unit, by the paths the log lists, and the script reports for every specification of the unit that it stands in `specs/` exactly as its staged delta gives it
- **AND** the same IDs standing in `specs/` do not establish the third
- **AND** no new comparison with the source is needed for it, and neither is the entry in the log that the unit was written

#### ADDED Scenario: State that is not established [DELTA-MFQCZRPT7220]
**Creates:** SCN-TF5D1K8VZHT4

- **WHEN** one of the three cannot be established, or a specification stands in `specs/` and differs from what is staged
- **THEN** the directory and the log stay, the user is told what stands where, and nothing is repaired or discarded without them

#### ADDED Scenario: Unit written only in part [DELTA-RQ9G2DEZTZGE]
**Creates:** SCN-FZNAV4N1NW63

- **WHEN** a migration is taken up again, a part of the staged unit stands in `specs/` exactly as staged while the rest is missing, and the log holds no entry that the unit was written
- **THEN** the user is told what stands and what is missing, and is offered to finish the unit or to withdraw it
- **AND** finishing is recommended where what is staged can still be verified against the source
- **AND** neither is begun without their explicit decision

#### ADDED Scenario: Finishing [DELTA-F5G8C7N44G7M]
**Creates:** SCN-DENZ0SR1QX0K

- **WHEN** the user decides to finish a unit written only in part
- **THEN** what is staged is compared with the source again in full, and only when that holds does the skill have the script write the unit: the script checks the unit as a whole, writes the specifications that are missing and leaves the ones that stand untouched, so that the whole unit stands
- **AND** nothing is withdrawn first
- **AND** where the comparison or the check does not hold, nothing more is written and the user is told

#### ADDED Scenario: Withdrawing [DELTA-MTJ8A8SVHPK1]
**Creates:** SCN-VK48ZT0HM26Z

- **WHEN** the user decides to withdraw a unit written only in part
- **THEN** the skill has the script remove them: only the specifications that stand in `specs/` byte for byte as their staged deltas give them are removed from it, and the unit is unmigrated as before it was written
- **AND** before that the skill has established what the script cannot: that the directory is the one the log names, that it holds the deltas of the unit by the paths the log lists and nothing else, and that the log holds no entry that the unit was written
- **AND** the skill deletes no file in `specs/` itself
- **AND** nothing else in `specs/`, no other work and nothing of the source is changed
- **AND** what is staged and the log stay for a later attempt

#### ADDED Scenario: No decision [DELTA-CZVZPK2FNJ73]
**Creates:** SCN-JDHBWM8PFH0A

- **WHEN** the user decides neither
- **THEN** everything stays as it is, and the changes that touch the unit go on waiting

#### ADDED Scenario: Only an interrupted unit [DELTA-JSVW528T8RY7]
**Creates:** SCN-7NDHQ7ZTC7B1

- **WHEN** a unit stands in `specs/` completely, or a migration was concluded
- **THEN** neither is offered: there is no way to take back a migration that was completed

#### ADDED Scenario: Giving a unit up [DELTA-WNN53J4JTNMB]
**Creates:** SCN-7MJRQEFJ63CM

- **WHEN** the script establishes that no specification of a staged unit stands in `specs/`, and the user, told what the directory holds and that the staged conversion is discarded with it, explicitly decides to give the unit up
- **THEN** the directory is removed, the unit is reported as unmigrated with the reason, and the next unit can be staged
- **AND** the decision covers the staged deltas of the unit in the directory the log names and nothing else: a file there that is not one of them is named to the user and is not removed under it
- **AND** it is not offered while a part of the unit stands in `specs/`, and is a decision of its own: withdrawing keeps what is staged, giving up discards it

#### ADDED Scenario: Specification that differs [DELTA-NM4N40Z3C1XX]
**Creates:** SCN-QZHFAFWTE1KC

- **WHEN** a specification of a staged unit stands in `specs/` and differs from what is staged
- **THEN** the skill changes neither text, and both stay while the difference is unresolved
- **AND** the user is shown the difference, with a difference that cannot be seen, such as line endings or spaces at the end of a line, named by its kind and its place
- **AND** they are told what is established and what is only a possible cause, which ways there are to resolve it, and which one is recommended where there are grounds for one
- **AND** the unit is neither finished nor withdrawn while the difference remains, and is assessed again from the script's report once the user has resolved it

#### ADDED Scenario: No merging and no choosing [DELTA-9GN3STDF47N1]
**Creates:** SCN-S4648W108V93

- **WHEN** a difference is to be resolved
- **THEN** the skill does not merge the two texts, does not put one in the place of the other, and never takes text from `specs/` into what is staged: a match made that way would let withdrawing remove work that did not come from the migration

#### ADDED Scenario: Difference the user wants to keep [DELTA-Z8V5E261S529]
**Creates:** SCN-HQCCXWTQXJPK

- **WHEN** the difference in `specs/` is a correction the user wants to keep, in a unit written only in part
- **THEN** the skill recommends this order: the user keeps their version aside and puts the specification back to the staged text themselves, the unit is finished and verified, and the correction is then made as an ordinary change
- **AND** it says what that costs them, and does not put the text back itself

#### ADDED Scenario: Entry that the unit was written [DELTA-MZ671BSY7H90]
**Creates:** SCN-N1CG464VCMSZ

- **WHEN** the script reports that a unit was written into `specs/`
- **THEN** the skill records that report for this unit in the session log of the migration, directly after it and before the cleanup
- **AND** the entry is supporting evidence for this migration while it lasts, and goes with the log

#### ADDED Scenario: Written completely, with a difference [DELTA-C4M5ASZR6BWW]
**Creates:** SCN-TJ4VQXTAZ20R

- **WHEN** the log holds the entry that the unit was written, every specification of the unit stands in `specs/` with the IDs of the unit, and one of them differs from what is staged
- **THEN** the unit counts as written completely, the living specifications stay as they are, and the user, having seen the differences, can explicitly decide to discard the staged conversion, with the limits that hold for giving a unit up
- **AND** without the entry the difference stays unresolved, also when every expected file is there

#### ADDED Scenario: Written before, with a specification missing now [DELTA-WEZYR187ZMY9]
**Creates:** SCN-69PWPHC6X5KY

- **WHEN** the log holds the entry that the unit was written, and a specification of the unit is missing from `specs/` now
- **THEN** the unit is not treated as an interrupted one: withdrawing is not offered, and the user is told that the unit was written completely before, which specifications are missing now, and that a specification may have been removed on purpose
- **AND** a missing specification is put back only on the user's explicit decision, by the script and from what is staged, after what is staged was compared with the source again
- **AND** where the removal was intended it stays, and the user, told what is missing and what is discarded, can explicitly decide to discard the staged conversion, with the limits that hold for giving a unit up
- **AND** until one of the two is done, a change that touches the unit waits, as for a unit that stands only in part, and other changes go on

#### ADDED Scenario: No entry that the unit was written [DELTA-BBVV788GEX9Q]
**Creates:** SCN-8Q9HNJPVZ0EQ

- **WHEN** a part of a unit stands and the log holds no entry that the unit was written
- **THEN** the missing entry shows nothing: the unit is handled as one written only in part, and the user is not told that it was never written completely

#### ADDED Scenario: Writing that is stopped [DELTA-0TA6N7JXWNAE]
**Creates:** SCN-9G84VM30XF1M

- **WHEN** the session stops, a write fails, or the writing is interrupted in a way the script can catch
- **THEN** the unit stands in `specs/` completely or not at all, and what is staged and the log are still there

#### ADDED Scenario: Writing that is cut off [DELTA-6TST4ZT5A66Z]
**Creates:** SCN-6EZ8KY02PVSQ

- **WHEN** the script is killed while it writes, or the machine or the power fails
- **THEN** a part of the unit can stand in `specs/`, and this is not claimed otherwise
- **AND** when the migration is taken up again, the state is established from what is staged, the log and the script's comparison of content, and reported to the user
- **AND** where what is staged or the log is lost or damaged itself, the user is told that the state cannot be established
