# Technical design (design) [SPEC-1RF7XKGEG36R]

## MODIFIED Requirements

### Requirement: The decisions are found in the code as it is [REQ-6GNZ519VKGX9]

#### MODIFIED Scenario: Governed by the project [DELTA-H5FM98DRC4XM]
**Target:** SCN-24HE02Z4NAXY

**Before:**
> - **WHEN** a guide, a convention, an earlier decision or an established constraint settles a point
> - **THEN** it is followed and referred to, and it is not decided again or weighed against alternatives

**After:**
- **WHEN** a guide, a convention, an earlier decision, an established constraint or a living requirement that applies settles a point
- **THEN** it is followed and referred to, and it is not decided again or weighed against alternatives

### Requirement: Design is complete when the change can be built [REQ-XQG8S5Y402RD]

#### MODIFIED Scenario: Complete design [DELTA-4JM1JDZKG0TD]
**Target:** SCN-E20JTY8M9A1W

**Before:**
> - **WHEN** every requirement and scenario was taken through the decisions, each decision agrees with the project's guides and earlier decisions or departs from them openly, it is clear how the behavior will be verified, and no question is open in `idea.md` or `design.md`
> - **THEN** `None` is written under `Open Questions` in `design.md`

**After:**
- **WHEN** every requirement and scenario was taken through the decisions, each decision agrees with the project's guides and earlier decisions or departs from them openly, no decision departs from a living requirement that applies, as Work within the requirements that apply [REQ-2P20VMBN8240] says, it is clear how the behavior will be verified, and no question is open in `idea.md` or `design.md`
- **THEN** `None` is written under `Open Questions` in `design.md`
