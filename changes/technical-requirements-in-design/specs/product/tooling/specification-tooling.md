# Specification tooling [SPEC-PN8TC3SQHW79]

## ADDED Requirements

### Requirement: Showing a change that does not fit [DELTA-76BC30S0557X]
**Creates:** REQ-HX9JRB9T04DK

The tooling SHALL print no specification as standing with a change carried out while a delta of that change does not fit, SHALL print the resulting product specifications for inspection only where it is established that no problem of the change bears on them, and SHALL answer a request for the state before the change, or for a specification the change does not target as Specification that the change does not target [SCN-Z2XFFVJK5ZSY] says, in the same way and with the same exit status whether or not the deltas of the change fit.

#### Scenario: Problems that leave the product specifications untouched [SCN-SN4ASMXBZT1C]
- **WHEN** the projected specification of a change is asked for, a delta of the change does not fit, the declared prerequisites leave a state to build on, every operation on a product specification is carried out, and it is established that no problem alters a product specification or what a reference in a product specification leads to, such as where a technical specification still refers to a product element the change removes, or where the starting point of an operation on a technical specification no longer matches
- **THEN** each product specification the change targets is printed in full as the change leaves it, and one that the change removes is named as removed
- **AND** the output says that this is shown for inspection only and is not the projected state, every problem is reported, and the command ends with status 1
- **AND** no technical specification the change targets is printed, neither with the change carried out nor for inspection
- **AND** nothing else follows from it: the change does not fit, validation reports the same problems, consolidation is refused as One delta does not fit [SCN-AH44RT34YPF3] says, the overview stays as Projection that is not available [SCN-0DAB04NYJ4TA] says, and no file is written

#### Scenario: Product result that is not established [SCN-FKX0BNFTCEDY]
- **WHEN** a delta of the change does not fit and it is not established that every problem leaves the product specifications untouched, such as where an operation on a product specification is not carried out, a reference in a product specification leads to nothing, a delta in the technical collection targets an element of a product specification, an operation that failed or was not carried out could alter a product specification or what a reference in one leads to, or it is not known what a problem bears on
- **THEN** no specification the change targets is printed, neither with the change carried out nor for inspection, every problem is reported, and the command ends with status 1
- **AND** the same holds where the declared prerequisites leave no state to build on, as Prerequisite whose delta does not fit [SCN-7MVVA0Y2G8MT] says
- **AND** a reference that was there before and has nothing to do with the change is no problem of the change and withholds nothing: it is treated as Reference in a delta [SCN-VPKXJPAEH9Z1] and Reference from a product specification to a technical one [SCN-S57T0K6G6B93] say

#### Scenario: One specification of a change that does not fit [SCN-D0T1NS7Z89XX]
- **WHEN** one specification the change targets is asked for and a delta of the change does not fit, also where the delta for that specification has no problem
- **THEN** it gets the answer the whole change gets: a product specification is printed for inspection only where Problems that leave the product specifications untouched [SCN-SN4ASMXBZT1C] applies, nothing is printed otherwise, the problems of the change are reported, and the command ends with status 1

#### Scenario: State before the change [SCN-VJX11ZX82VDX]
- **WHEN** the specifications are asked for as they stand before the change
- **THEN** each specification the change targets, or the one asked for, is printed as it stands with the deltas of the declared prerequisites carried out and without those of the change, and one that the change creates is said not to exist yet
- **AND** the output says that it shows the state before the change, and no file is written
- **AND** the answer and its exit status are the same whether or not the deltas of the change fit, wherever the declared prerequisites leave a state to build on and it can be told which specification a delta is for, and where it cannot, that is reported

## MODIFIED Requirements

### Requirement: Projected state [REQ-8PEBC2WXK94F]

#### MODIFIED Scenario: Showing the specification with the change carried out [DELTA-2XRWXZQKEGFM]
**Target:** SCN-VAVA82VGJJ02

**Before:**
> - **WHEN** the projected specification of a change is asked for
> - **THEN** each targeted specification is printed as it will stand with the prerequisites and the change carried out
> - **AND** no file is written

**After:**
- **WHEN** the projected specification of a change is asked for and every delta of the change fits
- **THEN** each targeted specification is printed as it will stand with the prerequisites and the change carried out
- **AND** no file is written
