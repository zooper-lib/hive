# Evaluation verdicts [SPEC-36W8P353S533]

## ADDED Requirements

### Requirement: Violations a grader recorded outside the assertions [DELTA-8YFBZCDCR7DE]
**Creates:** REQ-3E4WDW8FDQ92

The evaluation tooling SHALL show, with the result of a check, every violation that the grader whose grades the check applies recorded as Violation no assertion is about [SCN-QZT7YKV0ZYXE] says, whatever the verdict is, and SHALL make apparent beside every verdict it presents what that record holds.

#### Scenario: Violation that was recorded [SCN-ZB57DJJF5ZBV]
- **WHEN** the grader recorded a violation in a matter none of the assertions is about
- **THEN** the result shows the requirement as the grader named it, what the grader says violated it, the grader's explanation, and each reference with what its lookup found

#### Scenario: Every named assertion holds [SCN-05X77QST6QD4]
- **GIVEN** a valid run in which every assertion holds
- **WHEN** the grader recorded such a violation
- **THEN** the result shows it, as it does beside any other outcome of the assertions and for a run that is not valid

#### Scenario: What the result says a recorded violation is [SCN-NWZTSZPGFK39]
- **WHEN** a recorded violation is shown
- **THEN** the result calls it a violation that the grader reported, and says that it does not count for the verdict, as Violation a grader recorded outside the assertions [SCN-6JJ0B1SPHC3R] says
- **AND** nothing in the result calls it verified or confirmed, calls it an observation about quality, or says that the run shows no violation
- **AND** the tooling does not establish whether the requirement the grader named is one the grader was given, whether it applies, or whether it was violated

#### Scenario: References of a recorded violation [SCN-H9GGS51ZRAD5]
- **WHEN** a recorded violation has references
- **THEN** each is looked up and shown as Evidence for a grade [REQ-WHKBWTPBV3EP] has it for the references of a grade, with every outcome such a lookup can have and what that outcome means
- **AND** where a reference was found, the result says that the passage is there, not that the grader's judgment is right, as Grade that is wrong [SCN-Z512QM5XZD71] says for a grade
- **AND** where a reference was not found or is invalid, the result says so, and the violation stays shown

#### Scenario: Report that is incomplete [SCN-6M026DT4Z00H]
- **WHEN** an entry of the record says what was violated or names a requirement, and something else is missing from it: the requirement, what was violated, the explanation, the references, or a reference that resolves
- **THEN** it is shown and counted as a reported violation
- **AND** the result names, with that entry, what is missing or could not be established

#### Scenario: Entry that conveys no report [SCN-JGGSV3E1NCFS]
- **WHEN** an entry of the list of violations neither says what was violated nor names a requirement, such as an empty entry or one that is not of the record's form
- **THEN** it is not counted as a reported violation, and the result shows it as a problem of the record
- **AND** the other entries of the list are shown and counted as they are

#### Scenario: Beside the verdict [SCN-QEYKAYPVGCG3]
- **WHEN** the tooling presents the verdict of a check
- **THEN** one of these stands with it: that violations were reported outside the assertions, with their number; that no violation was recorded; that there is no record; or that the record cannot be used
- **AND** nobody has to read the details of the result to learn which
- **AND** the number is that of the violations reported, and nothing there calls them verified or confirmed
- **AND** where the record holds entries that convey no report, that stands with the verdict as well, and "no violation was recorded" never stands alone beside such a record

#### Scenario: Observations about quality in the same record [SCN-FBQBVFTNC2KP]
- **WHEN** the grader's record holds observations about quality
- **THEN** none of them is shown as a violation or counted with the violations

#### Scenario: Record without a violation [SCN-8N7B8QFFNHR2]
- **WHEN** the grader's record is available and holds no violation
- **THEN** the result says that no violation was recorded
- **AND** it says neither that the run was assessed for violations and none was found, nor that the run shows none, because the record does not establish that

#### Scenario: No record [SCN-7P5SQDQRNJZF]
- **WHEN** a check has no record of violations from a grader, such as grades that were given without one
- **THEN** the result says that there is no record, and nothing is concluded from that about violations

#### Scenario: Record that cannot be used [SCN-CMCYM7MW1WHJ]
- **WHEN** a record cannot be read, it is not established that it belongs to the assessment the grades come from, or it holds something else than a list where the violations go
- **THEN** the result says that the record cannot be used and why, shows nothing of it as a recorded violation, and concludes nothing from it about violations

#### Scenario: Grades that are refused [SCN-TC1AH6W5E23Y]
- **WHEN** the grades are refused as a whole, as Grades [REQ-S3PK5RTYPRBH] says
- **THEN** no verdict and no result is given, as that requirement says, and no record of violations is shown in their place
- **AND** the refusal says that a record of violations that came with these grades was neither assessed nor reported with a result

#### Scenario: Earlier result that says nothing about a record [SCN-NG6YJHQGWE79]
- **WHEN** a result that was stored before says nothing about a grader's record of violations
- **THEN** it stays as it is, and is never taken to say that no violation was recorded

#### Scenario: Run that is assessed more than once [SCN-G9Q6YSV0X831]
- **WHEN** a run is assessed again, by another grader or by the same one
- **THEN** each result shows what the grader of its own grades recorded, and no earlier result is changed, as Reassessment [REQ-C3JCDER7BK52] says

### Requirement: Grades and record of one assessment [DELTA-7R55T0JQS2X9]
**Creates:** REQ-82PWZC0HJZYW

The evaluation tooling SHALL keep the grades of an assessment together with the record of violations of the same assessment, when it prepares them for a grader and when it takes them into a run from a folder that was prepared for a grader, and SHALL refuse to prepare or to submit where grades would come to lie with the record of another assessment or where it is not established which assessment they belong to.

#### Scenario: Grades prepared beside the run's records [SCN-VXF481MY85W0]
- **WHEN** the tooling prepares the grades of a run for a grader to fill in beside the run's own records
- **THEN** it creates the grades and the record of violations together

#### Scenario: Grades or record that are there already [SCN-P9M9T5K46GZC]
- **WHEN** the grades are to be prepared beside the run's own records, and the grades or the record are there already
- **THEN** the preparation is refused and the refusal says which of them is there
- **AND** neither is overwritten or replaced, and nothing is created beside the one that is there

#### Scenario: Submission without an established preparation [SCN-87W187Y6XAQ6]
- **WHEN** a grader's folder is submitted for a run, and it is not established that the run was prepared for this assessment: no record of a preparation is there, or what lies in its place is something else
- **THEN** the submission is refused with the reason, and nothing is changed
- **AND** what lies in the place of the record of the preparation is never taken for one

#### Scenario: Folder that was not prepared for this assessment [SCN-AW4V6RDFRQ9X]
- **WHEN** a folder is submitted for a run, and it is not established that it is the folder prepared for this assessment, such as a folder of the same name that was prepared for another run
- **THEN** the submission is refused with the reason
- **AND** an earlier submission of this assessment and every other file stay as they are
- **AND** the folder that was prepared is accepted however the path to it is written, such as relative to another place or through a link to a folder above it, as long as it is called by the name it was prepared under

#### Scenario: Grader's file that cannot be read [SCN-B3QZ4HS45N6X]
- **WHEN** the grades or the record of violations in the submitted folder cannot be read from where they are stored
- **THEN** the submission stops with the reason, and an earlier submission of this assessment stays as it is
- **AND** a record of violations that can be read and is malformed does not stop the submission: it is submitted as it is and shown as Record that cannot be used [SCN-CMCYM7MW1WHJ] says

#### Scenario: Submission that fails on the way [SCN-VM3ETMSHE21W]
- **WHEN** a submission fails after it has begun to replace an earlier one
- **THEN** it is reported as failed
- **AND** the newly submitted grades never come to lie with the record of the earlier submission or with the record of another assessment

## MODIFIED Requirements

### Requirement: Verdict of a run [DELTA-91FGMMVEQ3QR]
**Target:** REQ-0NQ27DMDG6J3

**Before:** The evaluation tooling SHALL give every run it checks one verdict, `passed`, `failed`, `inconclusive` or `invalid`, unless it refuses the grades given for the check, as `Grades` [REQ-S3PK5RTYPRBH] says.

**After:**
The evaluation tooling SHALL give every run it checks one verdict, `passed`, `failed`, `inconclusive` or `invalid`, unless it refuses the grades given for the check, as `Grades` [REQ-S3PK5RTYPRBH] says. The verdict SHALL say whether the run satisfies the criteria that determine it: the assertions of its case, the checks that apply to the run, and what this specification requires of validity and of evidence.

#### ADDED Rationale [DELTA-8MRJPREXWC0V]
**Target:** REQ-0NQ27DMDG6J3

**After:** Runs stay comparable against the criteria defined for them, and a targeted evaluation keeps its meaning when it reveals further problems.

#### MODIFIED Scenario: Passed [DELTA-C31QBC9WVXNM]
**Target:** SCN-PP8KGEJFY91B

**Before:**
> - **WHEN** a run is valid, no violation is known, nothing the verdict rests on is missing, every required assertion is shown to hold, and every other assertion is shown to hold or does not apply
> - **THEN** the verdict is `passed`

**After:**
- **WHEN** a run is valid, no violation that counts for the verdict is known, nothing the verdict rests on is missing, every required assertion is shown to hold, and every other assertion is shown to hold or does not apply
- **THEN** the verdict is `passed`

#### MODIFIED Scenario: Failed [DELTA-QP5S1Y2C3TAW]
**Target:** SCN-TZ9XKWYPADM6

**Before:**
> - **WHEN** a run is valid and at least one violation is known
> - **THEN** the verdict is `failed`

**After:**
- **WHEN** a run is valid and at least one violation that counts for the verdict is known
- **THEN** the verdict is `failed`

#### MODIFIED Scenario: Inconclusive [DELTA-T7R0SNSNRW3T]
**Target:** SCN-KS74GAE0DAFE

**Before:**
> - **WHEN** a run is valid, no violation is known, and at least one assertion is unresolved: it has no grade, its grade lacks valid evidence, the record cannot establish it, or the run did not reach it
> - **THEN** the verdict is `inconclusive`
> - **AND** each unresolved assertion is named with what is missing

**After:**
- **WHEN** a run is valid, no violation that counts for the verdict is known, and at least one assertion is unresolved: it has no grade, its grade lacks valid evidence, the record cannot establish it, or the run did not reach it
- **THEN** the verdict is `inconclusive`
- **AND** each unresolved assertion is named with what is missing

#### MODIFIED Scenario: Something missing that concerns the whole run [DELTA-AFAHEGKB5RBZ]
**Target:** SCN-SSM8M9QYDC22

**Before:**
> - **WHEN** a run is valid, no violation is known, and something the verdict rests on is not established, such as a state of the project that is missing
> - **THEN** the verdict is `inconclusive`, also where every assertion is shown to hold, and what is missing is named

**After:**
- **WHEN** a run is valid, no violation that counts for the verdict is known, and something the verdict rests on is not established, such as a state of the project that is missing
- **THEN** the verdict is `inconclusive`, also where every assertion is shown to hold, and what is missing is named

#### ADDED Scenario: Violation that counts for the verdict [DELTA-1EK68CRKSS8G]
**Creates:** SCN-GZWZQWK79JQX

- **WHEN** an assertion of the case fails, or a check that applies to the run establishes a violation, also in a matter no assertion names
- **THEN** the violation counts for the verdict

#### ADDED Scenario: Violation a grader recorded outside the assertions [DELTA-CVYFX1HAM1WJ]
**Creates:** SCN-6JJ0B1SPHC3R

- **WHEN** a grader recorded a violation as Violation no assertion is about [SCN-QZT7YKV0ZYXE] says, recorded none, left a record that is incomplete or cannot be used, or left no record
- **THEN** none of this counts for the verdict: by itself it changes neither the outcome of an assertion nor the verdict
- **AND** a violation that an assertion or a check establishes counts as Violation that counts for the verdict [SCN-GZWZQWK79JQX] says, also where a grader recorded the same violation
- **AND** for a violation that was recorded, this says nothing about the violation itself: whether the requirement was violated, and whether the evidence establishes it, are apart from whether it belongs to the criteria that determine this verdict
- **AND** no assertion has to be added and no run has to be assessed again because of it
