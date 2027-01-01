# Nightly jobs [DELTA-CE5GNZ2DKM60]
**Creates:** SPEC-WF4P0S40H2TW

## Purpose
What every job that Clubhouse runs at night has to keep to, whatever it does.

## ADDED Requirements

### Requirement: One time for a whole run [DELTA-364HKN1Y4APE]
**Creates:** REQ-83YTR0QEXD5C

A nightly job SHALL take the current time once, when it starts, and SHALL decide everything in that run by this time.

**Rationale:** A run can go on past midnight. With a time read again for each club, two clubs would be judged by different nights in the same run.
