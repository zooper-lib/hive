# Verification

What it takes to back a claim with evidence. This applies wherever something is claimed to be the case: a task is done, a defect is corrected, an implementation satisfies a specification, a specification describes what the software does, a conversion preserved the meaning, an improvement has the intended effect.

Where evidence is recorded, and in what form, is defined in [artifacts.md](artifacts.md). How the project writes and runs its tests is the project's own knowledge.

## A claim needs evidence

- A claim is backed by evidence that was actually obtained. Confidence, plausibility and "this should work" are not evidence.
- The evidence shows the specific thing that is claimed. A check of something else, or of only part of it, does not establish the claim.
- The claim says no more than the evidence shows.

| Claim | Backed by | Not backed by |
| --- | --- | --- |
| The tests pass | The complete output of the test run, showing no failures | A run of a different subset; a run from before the last change |
| A scenario is implemented | A check that exercises this scenario and shows its stated outcome | Other tests passing |
| The defect is corrected | The original reproduction no longer failing | The code having been changed |
| The build succeeds | The build finishing successfully | A clean linter run |
| A delegated task is done | The result itself, inspected or checked | The report of the agent that did it |
| A converted specification keeps the meaning of its source | A comparison of every requirement, scenario and constraint of the source with the result | The result being well-formed |

## Obtaining evidence

1. Decide what would show that the claim is true.
2. Carry out the check completely.
3. Read the result: the outcome, the counts, the failures, the warnings.
4. Compare it with the claim. If it does not confirm the claim, report what it does show.

## Checks that did not succeed

- A check that failed, was incomplete, was skipped or could not be run is never presented as successful.
- A check that could not be run is reported as not run, with the reason.
- A partial result is reported as partial.

## Choosing the method

The method fits what is being verified: a behavior, a property, a defect, a change. There is no single method for everything.

- For a defect, where practical, a regression test shows the defect before the correction and its absence afterwards. A test that was never seen to fail does not show that it can detect the defect.
- A test that fails before and passes after is not required for every verification. Some things are better shown by a measurement, an inspection, a comparison or a run of the system.
- Where an automated check is impractical, another suitable check is used, and what it leaves uncertain is stated.

## Evidence obtained earlier

- Evidence does not have to be obtained again in every session. A new session alone does not make earlier evidence invalid.
- Recorded evidence stays valid as long as nothing relevant has materially changed: the implementation, the specifications, the dependencies, the environment, the conditions of the check.
- When something relevant has changed, or it cannot be established that nothing has, the check is repeated.
- Say which evidence was obtained in the current activity and which was recorded earlier.

## Reporting

- Say what was verified and how.
- Say what was not verified.
- State the remaining uncertainty and the limits of the verification explicitly.
