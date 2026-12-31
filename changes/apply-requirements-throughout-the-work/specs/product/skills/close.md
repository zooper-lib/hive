# Closing a change (close) [SPEC-4NBB725AHHW9]

## MODIFIED Requirements

### Requirement: A change is consolidated only when every check holds [DELTA-XXNHGZQP8DW8]
**Target:** REQ-MSVCTB3SX66Z

**Before:** The skill SHALL consolidate only a change that is built and verified, whose evidence still holds, whose specifications hold the behavior it agrees on, whose prerequisites are consolidated and whose deltas fit the living specifications.

**After:**
The skill SHALL consolidate only a change that is built and verified, whose evidence still holds and adequately covers the living requirements that apply to its work, whose specifications hold the behavior it agrees on, whose prerequisites are consolidated and whose deltas fit the living specifications.

#### ADDED Scenario: Evidence and the requirements that apply [DELTA-AF6PV9F0DGS3]
**Creates:** SCN-BK3S58D7JCRR

- **WHEN** a change is about to be consolidated
- **THEN** the skill establishes which living requirements apply to the work of the change, also those the change did not write, as Requirements that apply to the work [REQ-2ASGVPZZM1TV] says, and that the evidence of the change adequately covers them, as Conformance is shown [REQ-CD8DH6NNXTER] requires, and still holds
- **AND** it does not repeat the entire verification of the implementation for that
- **AND** where the evidence does not cover a requirement that applies, the check fails, as Check that fails [SCN-5V9S377QFWGW] says
