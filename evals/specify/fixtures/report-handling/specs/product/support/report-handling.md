# Handling of reports [SPEC-6MZGC2MK3ATQ]

## Purpose
What somebody who reports a club can rely on, and what the owners of that club can. Reports are handled by our support staff and by the support assistant, both by the guide `docs/support/reports.md`.

## Requirements

### Requirement: Acknowledging a report [REQ-SYQ9ZTDC86S4]
Support SHALL acknowledge a report to whoever made it within one working day.

#### Scenario: Report made in the app [SCN-7GF7KDRC5GJY]
- **WHEN** somebody reports a club in the app
- **THEN** support confirms in the app within one working day that the report has arrived

#### Scenario: Report that arrives by email [SCN-KRSE2XQ2J08H]
- **WHEN** somebody reports a club by email
- **THEN** support answers by email within one working day that the report has arrived

### Requirement: Hearing the owners [REQ-45B22MXK15JD]
Support SHALL ask the owners of the reported club for their side before it decides a report.

#### Scenario: Owners answer [SCN-CK5GF1Z04QDS]
- **GIVEN** a report about a club
- **WHEN** an owner of the club tells their side within five days
- **THEN** support takes it into account in its decision

#### Scenario: Owners do not answer [SCN-DR3Q71AKNTDW]
- **GIVEN** a report about a club
- **WHEN** no owner of the club has answered after five days
- **THEN** support decides without their side
