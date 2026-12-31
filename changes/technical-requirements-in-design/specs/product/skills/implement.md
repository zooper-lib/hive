# Implementation (implement) [SPEC-W6YJMQ3KM33D]

## MODIFIED Requirements

### Requirement: Implementation builds only on what is settled [REQ-C3BTD0W5DGJ7]

#### MODIFIED Scenario: No design or no plan [DELTA-SWZGBHXRQ3XR]
**Target:** SCN-DYXJHSJMKV5Z

**Before:**
> - **WHEN** the change has no `design.md` or no `tasks.md`
> - **THEN** it is built without it where none is needed: no significant technical decision is left unmade, or the work is a trivial step
> - **AND** a missing decision goes to `design.md`, and work that is more than a trivial step gets a plan first

**After:**
- **WHEN** the change has no `design.md` or no `tasks.md`
- **THEN** design can be skipped only as Change that needs no design [SCN-30PXWRD1BWYZ] allows, and a missing technical decision goes to `design.md`
- **AND** a trivial step can be built without a plan, and work that is more than a trivial step gets a plan first

#### MODIFIED Scenario: Delta that no longer fits [DELTA-DCZ2ESHZC58R]
**Target:** SCN-PKMQ8NBKNABC

**Before:**
> - **WHEN** a delta of the change no longer fits the specifications it targets
> - **THEN** nothing is built on it, the question goes under `Open Questions` in `idea.md`, and Hive's `specify` skill is recommended

**After:**
- **WHEN** a delta no longer fits the specifications it targets
- **THEN** nothing is built on it, and the problem goes back by what needs resolving as Delta that no longer fits in technical design [SCN-98Q1YN719Y3J] says
- **AND** the question goes under `Open Questions` in `idea.md` for product intent or `design.md` for technical intent, and Hive's `specify` or `design` skill respectively is recommended

### Requirement: The behavior built is the specified behavior [REQ-F8RRN4SV8FHE]

#### MODIFIED Scenario: Technical statement that is not behavior [DELTA-A7YCPXS01HH3]
**Target:** SCN-7EQHSWBY6JCF

**Before:**
> - **WHEN** a change without a delta states where code lives, what a module may do, or a date
> - **THEN** that is not treated as behavior that needs a specification

**After:**
- **WHEN** a change without a delta states where code lives, what a module may do, or a date
- **THEN** that alone requires no product delta, and a technical choice confined to this change needs no technical delta
- **AND** a missing technical requirement goes back to design as Technical work missing from a regular change [SCN-9RE325SN5SRN] says
