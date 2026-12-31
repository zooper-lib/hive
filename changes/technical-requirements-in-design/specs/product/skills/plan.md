# Implementation planning (plan) [SPEC-K57HQC02N7VR]

## MODIFIED Requirements

### Requirement: Planning starts from settled behavior and settled decisions [REQ-8VENR3YFYJES]

#### MODIFIED Scenario: No design and none needed [DELTA-6JHZZSEJXD6P]
**Target:** SCN-2SX8A8P1JMVP

**Before:**
> - **WHEN** the change has no `design.md`, and the project's guides, its conventions and the code as it is settle how it is built
> - **THEN** it is planned without a design, and no design is asked for as a precaution

**After:**
- **WHEN** the change has no `design.md`, the project's guides, conventions and existing code settle how it is built and it needs no technical delta
- **THEN** it is planned without a design and no design is asked for as a precaution, as Change that needs no design [SCN-30PXWRD1BWYZ] says

### Requirement: The plan covers the change [DELTA-DBE7FAMKXS89]
**Target:** REQ-AKT6D9HQQ0YC
**Depends on:** DELTA-PFJEZKK2KKDN, DELTA-HP13JPAQ7PR2

**Before:** The skill SHALL plan all of the work the change needs: every requirement and scenario, every decision in `design.md`, and the verification of each behavior, of the living requirements that apply to the work, and of the whole.

**After:**
The skill SHALL plan all of the work the change needs, covering every requirement and scenario of either kind, every decision in `design.md`, verification of the obligations and effects that Conformance is shown [REQ-CD8DH6NNXTER] covers, and verification of the whole change.
