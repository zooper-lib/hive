# Specifications [SPEC-7KE8DAHD7Z6P]

## MODIFIED Requirements

### Requirement: A change states what it starts from [REQ-RM7RM3E4WB3M]

#### MODIFIED Scenario: Specification or delta in an earlier format [DELTA-DTAGKV3PA378]
**Target:** SCN-A1T4V089GF5R

**Before:**
> - **WHEN** the script reports a specification without IDs, or a delta in the earlier format that modifies, renames or removes something
> - **THEN** the user is told, and the activity converts neither on the way: it does not rewrite such a delta in the present format, and writes no starting point for it from what the specification holds now

**After:**
- **WHEN** the script reports a specification without IDs, or a delta in the earlier format that modifies, renames or removes something
- **THEN** the user is told, and the activity converts neither on the way: it does not rewrite such a delta in the present format, and writes no starting point for it from what the specification holds now
- **AND** only Hive's `upgrade` skill converts them, started explicitly by the user, and an earlier delta only as Earlier deltas keep what they started from [REQ-QPJX116HW83W] says
