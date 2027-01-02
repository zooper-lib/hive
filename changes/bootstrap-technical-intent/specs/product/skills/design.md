# Technical design (design) [SPEC-1RF7XKGEG36R]

## MODIFIED Requirements

### Requirement: The decisions are found in the code as it is [REQ-6GNZ519VKGX9]

#### ADDED Scenario: Departure from plausible existing technical intent [DELTA-GVWD0ZZ4AYW4]
**Creates:** SCN-RD20EHCCHWHX

- **WHEN** building the change as considered would depart from something in the existing software that is examined for it, which the architect assesses as a meaningful candidate for existing technical intent as What is put to the user [SCN-BRG039SGZ0H9] describes, and nothing settles the point
- **THEN** the departure is a significant decision and no ordinary detail, also where it is easily changed where it is made, because of the wider technical commitment it may undermine
- **AND** that a code pattern is consistent does not alone make it such a candidate
- **AND** keeping the existing approach for this change is among the alternatives, and the user is told that Hive's `bootstrap` skill can establish the existing intent so that it lasts, as an option and never as a condition for going on
- **AND** a delegation covers the decision as Decision under a delegation [SCN-JA2DFVXXNSE4] says of any significant one
- **AND** nothing is searched for such candidates beyond what the work examines anyway
