# Writing down existing behavior (bootstrap) [SPEC-D3KA51S8BSVV]

## MODIFIED Requirements

### Requirement: Evidence for what is written [DELTA-NA3MH1Z1GDYC]
**Target:** REQ-RYJZP2CP9S7D

**Before:** The skill SHALL record for each requirement what it rests on, and SHALL say what was not verified.

**After:**
The skill SHALL record for each requirement what establishes the intended behavior and what shows that the software conforms to it, SHALL keep the two apart, and SHALL say what was not verified. It SHALL recommend closing only once conformance is shown wherever each requirement the change adds or changes applies.

#### ADDED Scenario: Intent and conformance [DELTA-N8QSP49V754B]
**Creates:** SCN-7EH8E4VAQT23

- **WHEN** the skill records what a requirement rests on
- **THEN** what establishes the intended behavior, such as a document or the user's confirmation, is kept apart from the evidence of what the software actually does, and does not stand in for it

#### ADDED Scenario: Conformance wherever a requirement applies [DELTA-A63CZ9KDQV6A]
**Creates:** SCN-2Z5VWATDT2WH

- **WHEN** the change adds or changes a requirement
- **THEN** conformance is shown for every part of the software the requirement covers, as Conformance is shown [REQ-CD8DH6NNXTER] requires of a new obligation, though the intent existed before
- **AND** evidence that exists already and still holds can be sufficient, such as a documented check the user performed

#### ADDED Scenario: Conformance not shown for a part [DELTA-NCNY3PHB3N6Z]
**Creates:** SCN-HJCNH23M0KMX

- **WHEN** the intended behavior is established, conformance is not shown for a part of what a requirement covers, and nothing shows that the software differs there
- **THEN** `Verification` in `idea.md` names that part and says that its conformance is not shown, apart from a discrepancy, and what remains for it is verification alone, which this skill carries out
- **AND** the intent stays settled: the missing evidence alone is neither a discrepancy nor a reason to state the intended behavior more narrowly
- **AND** only a verification that shows the software to differ makes it a discrepancy, for which Intended behavior established, software differs [SCN-5KVN7REGXM1D] holds, whichever activity carries that verification out
- **AND** where the change also holds a discrepancy or other outstanding work, each entry says which of the two it is
- **AND** where the change gets tasks and the entry is moved to one, the task still says that only verification is outstanding, and the verification is carried out with the tasks, as The plan covers the change [REQ-AKT6D9HQQ0YC] plans it

### Requirement: The investigation and the specification complete separately [REQ-ZS9THFY7XYJT]

#### MODIFIED Scenario: Nothing open [DELTA-6QAZ6QQMA5JP]
**Target:** SCN-ZQEKEC3BVZWK

**Before:**
> - **WHEN** nothing is open and the review of `idea.md` with its deltas finds nothing
> - **THEN** `None` is written, and Hive's `close` skill is recommended without a design, a plan or an implementation

**After:**
- **WHEN** nothing is open and the review of `idea.md` with its deltas finds nothing
- **THEN** `None` is written, also where verification is outstanding
- **AND** Hive's `close` skill is recommended, without a design, a plan or an implementation, once conformance is shown as Conformance wherever a requirement applies [SCN-2Z5VWATDT2WH] says
- **AND** where conformance is not shown for a part, as Conformance not shown for a part [SCN-HJCNH23M0KMX] says, the user is told what is not verified, and this skill is recommended for it
