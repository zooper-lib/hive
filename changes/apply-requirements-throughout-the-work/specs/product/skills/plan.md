# Implementation planning (plan) [SPEC-K57HQC02N7VR]

## MODIFIED Purpose [DELTA-86TEV4CXPW4A]
**Target:** SPEC-K57HQC02N7VR

**Before:** What Hive's `plan` skill reliably achieves for one change beyond what `specs/product/skills/activities.md` [SPEC-BW6MW5CPB96C] requires of every activity: tasks that a fresh session can carry out, in order, each with a check that could fail, covering every requirement and every technical decision of the change, as `tasks.md`.

**After:**
What Hive's `plan` skill reliably achieves for one change beyond what `specs/product/skills/activities.md` [SPEC-BW6MW5CPB96C] requires of every activity: tasks that a fresh session can carry out, in order, each with a check that could fail, covering every requirement and every technical decision of the change and the living requirements that apply to its work, as `tasks.md`.

## MODIFIED Requirements

### Requirement: The plan covers the change [DELTA-PFJEZKK2KKDN]
**Target:** REQ-AKT6D9HQQ0YC

**Before:** The skill SHALL plan all of the work the change needs: every requirement and scenario, every decision in `design.md`, and the verification of each behavior and of the whole.

**After:**
The skill SHALL plan all of the work the change needs: every requirement and scenario, every decision in `design.md`, and the verification of each behavior, of the living requirements that apply to the work, and of the whole.

#### ADDED Scenario: Requirement that applies and that the change did not write [DELTA-XZT6ZS8T2M7Z]
**Creates:** SCN-DC7A7P7A002B

- **WHEN** a living requirement of either kind applies to the work of the change, and the change did not write it
- **THEN** the tasks keep to it, as Work within the requirements that apply [REQ-2P20VMBN8240] requires, and the plan holds a check that would fail if the work, or what it affects in components it does not change, departed from it, as Conformance is shown [REQ-CD8DH6NNXTER] requires
- **AND** that check is examined as every other, as Check examined before it is written [SCN-PAWC84KTH8TY] says
