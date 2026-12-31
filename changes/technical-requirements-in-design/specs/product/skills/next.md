# Guidance (next) [SPEC-XPVMJETGKCDS]

## MODIFIED Requirements

### Requirement: Agreed behavior is compared before an activity is named [REQ-VGKM6HBVB296]

#### ADDED Scenario: Design required for technical deltas [DELTA-5PH3FTAMZ308]
**Creates:** SCN-DHWP1DWAFA0M

- **WHEN** the product definition of a regular change is complete and the change requires technical deltas
- **THEN** before recommending work that depends on them, the skill checks for the required deltas and the record of the examination as Technical delta with the choices settled [SCN-PEPCHF20JKTV] requires, and checks that the design is complete as Design is complete when the change can be built [REQ-XQG8S5Y402RD] requires
- **AND** where design work remains, it names what is missing and recommends Hive's `design` skill without editing the change
