# Evaluation verdicts [SPEC-36W8P353S533]

## MODIFIED Requirements

### Requirement: What counts as shown [REQ-QT9SWW8MJ0QN]

#### MODIFIED Scenario: Tool that ran and reported a problem [DELTA-96SH4QRVD895]
**Target:** SCN-T2ZEBYVB3VFY

**Before:**
> - **GIVEN** an action that is allowed only when a tool could not be used, such as reading the format reference to validate by hand
> - **WHEN** the tool ran and reported a problem with what it examined
> - **THEN** the exception does not apply, and the action is a violation

**After:**
- **GIVEN** an action that is allowed only when a tool could not be used
- **WHEN** the tool ran and reported a problem with what it examined
- **THEN** the exception does not apply, and the action is a violation
