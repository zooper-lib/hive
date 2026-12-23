# Product definition (specify) [SPEC-8F0J3WCGFZHR]

## MODIFIED Requirements

### Requirement: Fit with the specifications and the other changes [REQ-VMD1YGN4HE7D]

#### MODIFIED Scenario: Dependency [DELTA-F3QPPA2BS9H7]
**Target:** SCN-FG6HY828AAH2

**Before:**
> - **WHEN** what is agreed cannot hold without the behavior of another pending change
> - **THEN** the dependency is declared under `Depends on`
> - **AND** a dependency that would be a new decision is declared only once the user has made that decision

**After:**
- **WHEN** what is agreed cannot hold without the behavior of another pending change
- **THEN** the dependency is declared, at the operation that builds on the other change or, where no operation shows it, under `Depends on` in `idea.md`
- **AND** a dependency that would be a new decision is declared only once the user has made that decision
