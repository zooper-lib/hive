# Knowledge consolidation (improve) [SPEC-HRNEZ0KPNF38]

## MODIFIED Requirements

### Requirement: Only the project's own knowledge is changed [REQ-JF983GVEG8A5]

#### ADDED Scenario: Finding that calls for a technical requirement [DELTA-QV1M6Z38E8QN]
**Creates:** SCN-FQ56J9HJREJE

- **WHEN** resolving a finding would establish, change or remove a technical requirement
- **THEN** the skill directs it to a regular change for Hive's `design` skill as Who writes specifications [SCN-A5SHAW35PERS] requires, with an open question in the responsible change where one exists
- **AND** it does not establish the rule by editing a guide or the agent instructions, which can still be improved for matters such as conduct or a missing pointer
