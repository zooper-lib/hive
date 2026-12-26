# Technical design (design) [SPEC-1RF7XKGEG36R]

## MODIFIED Requirements

### Requirement: Decisions are made openly [REQ-EZDWT0WQP7GM]

#### MODIFIED Scenario: Decision put to the user [DELTA-G1BDNR0S3RTZ]
**Target:** SCN-G5KJGHH5FZBX

**Before:**
> - **WHEN** a significant decision is put to the user
> - **THEN** the alternatives that are really available stand side by side with what each costs and makes possible, with the architect's recommendation and what it gives up
> - **AND** what the developer's look at the existing code and the tester's look at how it fails and is verified changed is told as theirs

**After:**
- **WHEN** a significant decision is put to the user
- **THEN** the alternatives that are really available are presented as Substantial alternatives [SCN-MB06F6HXB462] asks, with what each costs and makes possible, and with the architect's recommendation and what it gives up
- **AND** what the developer's look at the existing code and the tester's look at how it fails and is verified changed is told as theirs
