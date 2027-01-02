# Independent review (review) [SPEC-E44SHWB0REEH]

## Purpose
What Hive's `review` skill reliably achieves beyond what `specs/product/skills/activities.md` [SPEC-BW6MW5CPB96C] requires of every activity: findings on a work product of a change from reviewers who took no part in producing it, each finding dismissed or recorded where it belongs.

## Requirements

### Requirement: Reviewers are independent [REQ-34VWJCWN1KRA]
The skill SHALL have each reviewer work in a fresh context that received the persona's full definition, the work and what it must agree with, and nothing of the discussion behind it.

#### Scenario: Reviewer started [SCN-SZDJG09DCRJ1]
- **WHEN** a reviewer is started
- **THEN** it receives its persona definition as text, the subject and files, which code belongs to the change, what the work must agree with, and the reviewer's instructions, and no summary, reason, opinion, expected result or session log

#### Scenario: What a reviewer reads of Hive [SCN-GH6V86PPTJGE]
- **WHEN** a reviewer is started
- **THEN** its instructions state what it needs to know about Hive's artifacts, the project's knowledge and evidence, and it reads the specification format only when specifications are involved

#### Scenario: No second agent [SCN-XNYTS89GHAFV]
- **WHEN** a separate agent cannot be started, or this session produced the work
- **THEN** the user is told plainly in what way the review is not independent

#### Scenario: Announcement [SCN-H5ZNTQ974E46]
- **WHEN** a review is about to run
- **THEN** the user is told in a message what is reviewed, what is left out and who reviews, before the first reviewer starts

#### Scenario: What the work must agree with [SCN-3GWV5HEFZC5V]
- **WHEN** it is established what a work product must agree with
- **THEN** that includes the living requirements that apply to it, established as Requirements that apply to the work [REQ-2ASGVPZZM1TV] says: product requirements for a product definition, technical requirements and the product intent of the change for a design, and both kinds for an implementation

### Requirement: The review covers what belongs to the change [REQ-QZTXRAPQF2VA]
The skill SHALL establish which work is under review and SHALL say what could not be attributed.

#### Scenario: Unfinished work product [SCN-58MCBA5DGM55]
- **WHEN** the work product to be reviewed still has open questions
- **THEN** it is not reviewed as if it were finished, and the user is told that it is unfinished

#### Scenario: Other work in the tree [SCN-FS3DGCG07A6E]
- **WHEN** the working tree holds modifications that cannot be attributed to the change
- **THEN** they are not reviewed as part of it, and the review is not presented as covering the whole implementation

#### Scenario: Deltas of a regular change [SCN-Y0NGTM7R68KC]
- **WHEN** the product definition or design of a regular change is reviewed
- **THEN** the product definition includes the product deltas and the design includes the technical deltas and the examination recorded in `design.md` as Technical delta with the choices settled [SCN-PEPCHF20JKTV] requires
- **AND** a review of either work product covers what belongs to it, including what is missing, without treating outstanding technical work alone as a gap in a product definition that meets Deltas fit [SCN-H2YJM03N4BSK]

### Requirement: Findings are presented as the reviewers made them [REQ-F4P85TJ6YFR1]
The skill SHALL confirm, merge and order the findings without adding or dropping any.

#### Scenario: Bringing together [SCN-FW7XQXY9JKW6]
- **WHEN** the reviewers have reported
- **THEN** each finding is checked against the place it names, findings that say the same are merged and presented once with who raised them, differing judgments are both presented within the finding they concern, and the findings are ordered by their consequences with suggestions last
- **AND** each finding stands with what shows it and what it means in practice, as Finding with what shows it [SCN-DJ8PG732FEVS] asks
- **AND** each finding that is presented by itself names every reviewer who raised it by name and role, all of them where findings were merged, as Contribution presented by itself [SCN-YGDJP52EJ9RV] asks of a contribution

### Requirement: Every finding ends dismissed or recorded [REQ-8QKF1H3Y2601]
The skill SHALL settle each finding with the user for itself, and SHALL keep the artifacts true to what the review established.

#### Scenario: Confirmed finding [SCN-3QWFXD7PWRE2]
- **WHEN** a defect, contradiction or gap is confirmed
- **THEN** it is recorded where it belongs, whether or not the user wants it addressed now: an open question, a task, a reopened task or a finding

#### Scenario: Evidence that does not hold [SCN-WXEBHK382GTQ]
- **WHEN** recorded evidence is shown not to hold
- **THEN** the task or the entry under `Verification` is reopened, also when the correction is postponed

#### Scenario: Reason that is not established [SCN-KR5VVG426Q2Z]
- **WHEN** work is recorded
- **THEN** the reason written with it is one that is established, and a rule about behavior that is not established is kept out of the task and becomes an open question only when the change depends on it

#### Scenario: Nothing is repaired [SCN-8DGVBB32RX4E]
- **WHEN** findings are settled
- **THEN** no code is changed, nothing is redesigned or replanned, and no second round runs unless the user decides so
