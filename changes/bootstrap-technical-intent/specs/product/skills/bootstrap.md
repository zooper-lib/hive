# Writing down existing behavior (bootstrap) [SPEC-D3KA51S8BSVV]

## RENAMED Specification [DELTA-8AZ37RWDATD6]
**Target:** SPEC-D3KA51S8BSVV

**Before:** Writing down existing behavior (bootstrap)

**After:** Writing down existing intent (bootstrap)

## MODIFIED Purpose [DELTA-3J6NAE69FK1F]
**Target:** SPEC-D3KA51S8BSVV

**Before:** What Hive's `bootstrap` skill reliably achieves beyond what `specs/product/skills/activities.md` [SPEC-BW6MW5CPB96C] requires of every activity: the behavior existing software is meant to have, established from the code, the tests, the documentation and the user, written as a change with delta specifications, without the software being changed.

**After:**
What Hive's `bootstrap` skill reliably achieves beyond what `specs/product/skills/activities.md` [SPEC-BW6MW5CPB96C] requires of every activity: intent that existing software embodies and no living specification holds, written as a change with delta specifications, without the software being changed. It covers the behavior the software is meant to have, established from the code, the tests, the documentation and the user, and the technical intent that was decided for it, established from evidence with the user's confirmation, each as far as the scope agreed with the user names it.

## ADDED Requirements

### Requirement: The agreed scope says which intent is bootstrapped [DELTA-QRZ0AX25RER9]
**Creates:** REQ-G1CZ5QKMRNXE

The skill SHALL establish behavior, technical intent or both only as the scope agreed with the user names them. It SHALL leave that choice to the user without expecting them to know beforehand that it exists, and SHALL establish either kind without requiring the other.

#### Scenario: Request that does not say which [SCN-V3R4HDCTXDHY]
- **WHEN** the requested scope does not make clear whether behavior, technical intent or both are meant
- **THEN** the choice is made visible while the scope is agreed, and the user decides

#### Scenario: Request that is clear [SCN-CDDGA0Z0XK44]
- **WHEN** the request already makes clear what is to be written down
- **THEN** the user is not asked about it

### Requirement: Technical intent is established with the user's confirmation [DELTA-YVRB101AHZBY]
**Creates:** REQ-FV0W6RGNH94H

The skill SHALL write a technical requirement only for technical intent that the user confirmed to have existed already, to remain binding and to have the scope stated. It SHALL treat the code, a check and a pattern as evidence of such intent and never as its authority, and SHALL establish no new obligation.

#### Scenario: What is put to the user [SCN-BRG039SGZ0H9]
- **WHEN** the code, the configuration, a check or a document nobody works by suggests technical intent
- **THEN** the architect assesses whether it is a meaningful candidate for existing technical intent, independently of whether the choice is desirable
- **AND** only a meaningful candidate is put to the user, and an insignificant observation is left out without a question

#### Scenario: Pattern in the code [SCN-MTNWMXS18G1P]
- **WHEN** only a pattern in the code suggests technical intent
- **THEN** it is at most such a candidate: that the code is so establishes nothing, as Evidence is not authority [SCN-6X1VT8Z9ED8N] says

#### Scenario: Check that enforces a property [SCN-DBQ2DDJN76C9]
- **WHEN** a check enforces a technical property, such as an architecture test, a lint rule or a build setting
- **THEN** it is evidence that the property was decided, and no proof of it
- **AND** what the check covers neither narrows nor widens the scope the requirement is meant to have
- **AND** that the check exists does not by itself show that the software conforms

#### Scenario: Candidate put for confirmation [SCN-N0GYJ1BNC8DM]
- **WHEN** a candidate is put to the user
- **THEN** the user gets the proposed wording, the scope it is taken to have and what suggests that it was decided, and apart from these what shows that the software conforms
- **AND** related candidates are put together where that is meaningful, and the user can correct or exclude each one
- **AND** the confirmation is part of the investigation, without an approval phase or an artifact of its own

#### Scenario: What a confirmation establishes [SCN-PMVDJ6HA9W2E]
- **WHEN** the user confirms a candidate
- **THEN** it is established that the technical intent existed already, remains binding and has the stated scope, and the requirement says that and no more
- **AND** the confirmation does not depend on conformance: it can be given where verification is outstanding or the software is known to differ
- **AND** Evidence for what is written [REQ-RYJZP2CP9S7D] holds for the requirement, with the confirmed technical intent in the place of the intended behavior
- **AND** where the software does not satisfy it, Intended behavior established, software differs [SCN-5KVN7REGXM1D] holds likewise

#### Scenario: Confirmed before [SCN-BTB047THF4F1]
- **WHEN** the user has already confirmed the intent and its scope explicitly
- **THEN** that is sufficient, and it is not asked for again

#### Scenario: Intent that stays unresolved [SCN-B74SC138Y4XR]
- **WHEN** it is not established whether something was intended, or how far
- **THEN** no requirement is written for it: it stays an open question in `idea.md` or is left out
- **AND** the user decides which where the case is consequential

#### Scenario: New obligation [SCN-CZWHAS3BDNQ7]
- **WHEN** the user wants something to hold that was not intended before, or to reach further than it was meant to
- **THEN** it is not written here: it is a new decision for a regular change, and the user is told so

#### Scenario: Rule that a document states as binding [SCN-BT8SXBX5BNCK]
- **WHEN** a document the team works by states the technical rule
- **THEN** it is not bootstrapped, and the user is told that Hive's `migrate` skill transfers it, as Document that states technical rules [SCN-0YHCS3AP3BEM] says

## MODIFIED Requirements

### Requirement: Only unspecified existing behavior is bootstrapped [DELTA-JZT10KET4JKX]
**Target:** REQ-TMHS2K7M54P3

**Before:** The skill SHALL write down only behavior that exists and that no living specification describes.

**After:**
The skill SHALL write down only behavior that exists, or technical intent that the existing software already embodies, and only what no living specification holds.

#### MODIFIED Scenario: Scope [DELTA-4KAR86D6FF2E]
**Target:** SCN-CXZY63M2R6VK

**Before:**
> - **WHEN** the scope is large
> - **THEN** a division into changes is proposed along business areas, the user decides it, and no list of remaining areas is kept

**After:**
- **WHEN** the scope is large
- **THEN** a division into changes is proposed, along business areas for behavior and along technical subjects for technical intent, the user decides it, and no list of remaining areas or subjects is kept

### Requirement: Behavior is established, not decided [REQ-4088ZHCCTN01]

#### MODIFIED Scenario: Technical detail [DELTA-FV9V1BY4NM0Y]
**Target:** SCN-2N2K8K6BD7TC

**Before:**
> - **WHEN** something is how the code is organized and not business behavior
> - **THEN** it is left out

**After:**
- **WHEN** something is how the code is organized and not business behavior
- **THEN** it is not written as behavior
- **AND** where the agreed scope names technical intent, Technical intent is established with the user's confirmation [REQ-FV0W6RGNH94H] says what becomes of it, and it is left out otherwise

### Requirement: The investigation and the specification complete separately [REQ-ZS9THFY7XYJT]

#### MODIFIED Scenario: Questions open [DELTA-H60Y6JFACE5P]
**Target:** SCN-CV6PF6DRW79X

**Before:**
> - **WHEN** every behavior in scope is a requirement, a question or excluded, and questions remain
> - **THEN** `None` is not written, and Hive's `specify` skill is recommended

**After:**
- **WHEN** every behavior in scope is a requirement, a question or excluded, every candidate for technical intent that was put to the user is a requirement, a question or left out, and questions remain
- **THEN** `None` is not written
- **AND** Hive's `specify` skill is recommended for a question about behavior
- **AND** a question about technical intent stays in `idea.md` of the change, and this skill is recommended for it

## RENAMED Requirements

### Requirement: Only unspecified existing behavior is bootstrapped [DELTA-JX8KHMHR7XVX]
**Target:** REQ-TMHS2K7M54P3

**Before:** Only unspecified existing behavior is bootstrapped

**After:** Only unspecified existing intent is bootstrapped
