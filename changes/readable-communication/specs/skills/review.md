# Independent review (review) [SPEC-E44SHWB0REEH]

## MODIFIED Requirements

### Requirement: Findings are presented as the reviewers made them [REQ-F4P85TJ6YFR1]

#### MODIFIED Scenario: Bringing together [DELTA-SY13NTHSG4SF]
**Target:** SCN-FW7XQXY9JKW6

**Before:**
> - **WHEN** the reviewers have reported
> - **THEN** each finding is checked against the place it names, findings that say the same are merged with who raised them, differing judgments are both presented, and the findings are ordered by their consequences with suggestions last

**After:**
- **WHEN** the reviewers have reported
- **THEN** each finding is checked against the place it names, findings that say the same are merged and presented once with who raised them, differing judgments are both presented within the finding they concern, and the findings are ordered by their consequences with suggestions last
- **AND** each finding stands with what shows it and what it means in practice, as Finding with what shows it [SCN-DJ8PG732FEVS] asks
- **AND** each finding that is presented by itself names every reviewer who raised it by name and role, all of them where findings were merged, as Contribution presented by itself [SCN-YGDJP52EJ9RV] asks of a contribution
