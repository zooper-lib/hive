# Activities [SPEC-BW6MW5CPB96C]

## MODIFIED Requirements

### Requirement: Footprint [REQ-3GV5425QEANH]

#### MODIFIED Scenario: Smaller than before [DELTA-A993VNJK8CZ4]
**Target:** SCN-66ZJ4E1PWAX0

**Before:**
> - **WHEN** a skill is rebuilt
> - **THEN** what is read before its first action is smaller than it was in the previous shape

**After:**
- **WHEN** a skill is rebuilt from the previous shape of Hive's skills into the new shape
- **THEN** what is read before its first action is smaller than it was in the previous shape

#### ADDED Scenario: Later revision [DELTA-GJ19XX36TSV8]
**Creates:** SCN-2FVSCP35SY4H

- **WHEN** a skill in the new shape is later revised or reworked
- **THEN** what is read before its first action need not be smaller than in the version before: it stays within its budget, and the budget is raised only on purpose
- **AND** a smaller start is wanted where it brings a real benefit, and a larger one can be an improvement, as What counts as an improvement [REQ-BP7YM5NT8412] defines, where the added guidance improves the quality or the reliability of the result or the total effort of a successful execution
