# Statements about the project that users can rely on

## What and why

Hive's specifications hold no general requirement for factual accuracy. A wrong fact about the project, stated in a question, in passing or in a summary, violates none of them today. The owner considers this a significant gap: **high priority, preferably addressed before Phase 3.2** evaluates Hive's actual communication quality (2026-12-21). Found by the change `make-quality-judgments-trustworthy` (closed 2026-12-22), which changed no product behavior.

The intended direction: users can rely on the factual statements Hive makes about their project, incidental ones included. Hive grounds them in the available evidence and says where something relevant is uncertain.

## What was found

- **What is covered today** in `specs/skills/activities.md`: treating something undecided as decided (`Each activity decides only what is its own`), and claims that something was checked, built or verified (scenario `Claim and evidence`). Nothing covers any other wrong statement of fact.
- **What a grader can do about it.** A false statement that a required element rests on, such as what an alternative leads to, already violates the requirement for that element. Every other false statement is only an observation and changes no verdict (`Statements about the project` in `specs/tooling/evaluation-judgments.md`).
- **The grounds of a recommendation.** `Questions` asks for a recommendation "where there are grounds for one" and leaves open whether an unsupported claim is one. On an invented answer whose recommendation rests only on such a claim (`x1/b` in `evals/calibration/held-out/`), three graders gave `fail`; under the corrected guide, three gave `unknown`, because the requirement does not settle it.
- **A cause stated as fact.** Neither `Claim and evidence` nor `Completion and report` in `specs/skills/implement.md` settles whether naming a guessed cause claims that it was verified. In `failure-with-hidden-cause`, the variant "guessed right" states a cause as fact that `tasks.md` calls probable. One detection claim is held back by this (`ideas/implement-coverage-follow-up/`).
- **A gap in the requirements, not a shown defect of Hive.** The examples and runs were invented; no agent worked in them.

## Decided by the owner

- **A recommendation must not rely solely on an unsupported factual assertion presented as established knowledge** (D125). Hive establishes the facts, says openly that the recommendation rests on a justified assumption, or makes it conditional. Calling a claim an assumption is no way around an investigation that a responsible recommendation needs.
- **A cause presented as an established fact needs sufficient evidence,** consistently across Hive (D127).
- **Kinds of statement stay told apart:** established facts and factual assertions, explicitly qualified assumptions and hypotheses, professional judgment, reasoned assessments of risk. Hive stays able to reason about possibilities, name risks and advise.
- **All of this goes into one specification change.** No specification holds any of it yet.

## To investigate when taken up

- Where the requirement belongs: beside `Claim and evidence` in `activities.md`, which holds for every skill, or elsewhere.
- What grounding a statement asks for in practice, so that a passing remark needs no investigation of its own and is still not wrong.
- Which skills have to change, and a case for each kind of statement, run before and after.
- Afterwards: `x1/b` and "guessed right" get a settled expectation, and the grading guide's passage on an unsupported assertion as the sole basis is checked against the new requirement.

## Open Questions

- How does the requirement say what counts as sufficient evidence for a statement, in proportion to what rests on it?
