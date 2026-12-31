# Defect resolution (fix) [SPEC-Y1JVG56W3KD7]

## MODIFIED Requirements

### Requirement: A defect is corrected only against established behavior [DELTA-FMYPREGKPEF4]
**Target:** REQ-Y70DC8QB0C3H

**Before:** The skill SHALL establish what the software is expected to do before it corrects anything, and SHALL hand the defect over as a regular change as soon as the correction needs a decision.

**After:**
The skill SHALL establish what is expected of the software, its behavior or a technical property that a living requirement states, before it corrects anything, and SHALL hand the defect over as a regular change as soon as the correction needs a decision.

#### MODIFIED Scenario: Expected behavior unclear, or the correction changes specified behavior [DELTA-GKDDHQFXKE30]
**Target:** SCN-NWR2V3FBP488

**Before:**
> - **WHEN** the expected business behavior needs clarification or a decision, the correction would change specified behavior, a significant technical decision is needed, or the complexity, risks or dependencies call for design or planning of their own
> - **THEN** nothing is corrected, and the defect is handed over as a change as soon as that is clear, also before the cause is established

**After:**
- **WHEN** the expected business behavior needs clarification or a decision, the correction would change specified behavior or a living technical requirement, a significant technical decision is needed, or the complexity, risks or dependencies call for design or planning of their own
- **THEN** nothing is corrected, and the defect is handed over as a change as soon as that is clear, also before the cause is established

#### ADDED Scenario: Departure from a living technical requirement [DELTA-MS03W651AJ03]
**Creates:** SCN-AFZ747W4GP3C

- **WHEN** the software departs from a living technical requirement
- **THEN** that is a defect as a departure from established behavior is: the requirement establishes what is expected, and the departure is corrected here under the same conditions
- **AND** what reproduces it is a check that shows the departure, one that can be run or, where none can, an inspection, as Verification by inspection [SCN-6JXZQGEVSZGE] says
