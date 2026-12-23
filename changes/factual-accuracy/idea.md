# Factual accuracy

## What and why

Hive's specifications hold no general requirement for factual accuracy. A wrong or unsupported statement of fact, made in a question, in passing or in a summary, violates none of them today. Only two things are covered in `specs/skills/activities.md`: treating something undecided as decided (`Each activity decides only what is its own`), and claims that something was checked, built or verified (scenario `Claim and evidence`).

This change adds one shared requirement for every activity: users can rely on the factual statements Hive makes, incidental ones included. Hive grounds them in the available evidence, says where they come from when a decision rests on them, and lets the user tell what is known, observed, deduced, assumed, suspected, judged and recommended.

Step 2 of `HIVE-ROADMAP.md`. The owner considers the gap significant and wants it closed before Hive's actual communication is evaluated (2026-12-21). It was found by the change `make-quality-judgments-trustworthy` (closed 2026-12-22), which changed no product behavior.

## Scope

Decided by the owner (D125, D127, and D147 of 2026-12-23):

- **Every factual assertion needs an adequate basis,** an incidental statement included.
- **Investigation is in proportion** to the current activity and to the consequences of being wrong.
- **An agent investigates the relevant facts itself where that is reasonably possible.** An explicit assumption cannot stand in for a necessary investigation.
- **The user can tell apart** established facts, observations, deductions, assumptions, hypotheses, professional judgments and recommendations.
- **A factual claim that is relevant to a decision identifies its concrete sources,** preferably by a direct link.
- **Code is evidence of the current implementation.** It does not by itself establish the intended behavior or a binding technical requirement.
- **Conditional recommendations and professional judgment under uncertainty stay possible.** Hive stays able to reason about possibilities, name risks and advise.
- **A recommendation does not rely solely on an unsupported factual assertion presented as established knowledge.** Hive establishes the facts, says openly that the recommendation rests on a justified assumption, or makes it conditional.
- **A cause presented as established needs sufficient evidence.**
- **The scope and the certainty of a claim never exceed what the available evidence supports.** This includes a claim of completeness.
- **One shared requirement across Hive.** A stricter requirement of a single activity stays as it is.
- **All of this is one specification change.** How a grader judges it was added on the same day as a second delta of the same change (D161).

Confirmed by the owner on 2026-12-23 (D148):

- **Place.** A new requirement in `specs/skills/activities.md`, which holds for every skill. `Claim and evidence` stays where it is.
- **No fixed labels.** The kind of a statement shows in its wording. No tag, label or template is prescribed.
- **Artifacts count.** The requirement holds for what is written into `idea.md`, `design.md` and `tasks.md` as well as for what the user is told.
- **A guess that turns out right is still a violation.** The requirement is about what a statement rests on. A cause stated as established without sufficient evidence violates it, also when the cause is the right one.
- **Sources that are wrong or outdated.** Reporting faithfully what a source states is acceptable, also when the source turns out to be wrong. The agent stays responsible for judging whether the source is suitable for the claim: its authority, whether it applies, how current it is, and what contradicts it, in proportion to the decision. Where sources disagree, their authority and scope are respected. A contradiction that the project's established knowledge already resolves needs no decision of the user. Relevant discrepancies are surfaced.
- **A citation alone is not enough.** The cited source has to support the specific claim, in its scope and its certainty. A source is a place in the project (the path and the named element), a command that was run and what it showed, what the user said, or an outside document with its link. A direct reference the user can follow is preferred.
- **Deductions.** The relevant premises and how the conclusion follows from them are understandable.
- **Delegated investigations.** Reporting what a subagent reported, as its report, is sufficient. Where a material conclusion or a recommendation depends on that report, the lead verifies the underlying evidence as far as the claim needs. The whole investigation does not have to be repeated. Stricter requirements of a skill stay in force.
- **Completeness.** A claim about all, none or everywhere says how far the look reached, or is narrowed to what was looked at.
- **Effort follows what rests on a claim; the basis does not.** Checking the claims something rests on is a principle for how far to investigate. Every factual assertion still needs an adequate basis, an incidental one included.

Decided by the owner on 2026-12-23 (D149), on what the requirement covers:

- **Every factual assertion,** whether it concerns the project or knowledge from outside it, such as what a library, a tool, a standard or a law says.
- **How much rests on a statement and how reliable the knowledge behind it is are two considerations.** That a statement is incidental does not make general knowledge sufficient for a claim that is specific, volatile or dependent on a version.
- **Stable, well-established general knowledge can be an adequate basis without a lookup.** Professional judgment and practical technical advice stay possible.
- **General knowledge is not presented as independently verified.**
- **A factual assertion relevant to a decision identifies its concrete sources,** which have to be suitable (D147, D148), also when it concerns outside knowledge.
- **No network access does not mean that nothing can be verified.** Installed dependencies, local documentation, source code, API definitions, existing tests and proportionate experiments can be sufficient evidence.
- **Where adequate verification is not available,** the agent can still advise conditionally and explains what remains uncertain. Declaring a claim unchecked does not make it an adequate factual basis for a decision.

Decided by the owner on 2026-12-23 (D150), on what "established" means:

- **"Established" is the evidential status of a claim.** Observation and deduction say how the knowledge was obtained.
- **A suitable authoritative source, a direct observation, a controlled investigation and a sound deduction can each establish a factual claim,** provided the evidence is sufficient for that specific claim.
- **Evidence is not authority.** Establishing what currently happens does not establish what is intended, required or authorized. The rules on specifications, the project's established knowledge and who decides stay unchanged.
- **What is established is the claim as far as the evidence reaches.** A controlled experiment can establish a missing index as a cause under the conditions investigated. It does not establish that it is the only cause, that adding the index is the right permanent solution, or an architectural requirement. Each further conclusion needs its own adequate basis.
- **The kinds overlap.** An observation or a deduction can also be an established fact. A recommendation can rest on established facts, explicit assumptions and professional judgment at once. They are not mutually exclusive categories.
- **The aim is that users understand what Hive knows, how it knows it and what remains uncertain.** No formal classification system is introduced without a demonstrated need.

Decided by the owner on 2026-12-23 (D151), on how the kinds are described. They are descriptions of what the user can tell, kept short; they are no classification system and no structure a reply has to follow:

- **Established fact.** Stated without reservation only when the evidence is sufficient for the claim exactly as stated, in its scope and its strength.
- **Observation.** What Hive saw itself, in a file or in the result of a run. It says what was seen and where, and claims nothing beyond that.
- **Deduction.** A conclusion whose premises and step are visible, and that goes no further than they carry.
- **Assumption.** Taken as true without sufficient evidence, and said to be one, with what rests on it. Accepting an assumption is not validating it (D64). A material one is accepted by an explicit decision of the user, or within a delegated responsibility under the conditions of D64, or stays an open question. An accepted assumption remains unvalidated and waives no required verification.
- **Hypothesis.** A possible explanation or prediction that is not sufficiently established. It can have been investigated already, with partial or inconclusive evidence. How it could be confirmed or refuted is explained where that matters to the investigation or the decision. It can serve as an explicitly accepted working assumption without becoming an established fact, as D64 treats an accepted hypothesis.
- **Professional judgment.** An assessment where evidence alone does not decide: a weighing, a risk, an expectation from experience, said as the judgment of whoever holds it. What a statement claims decides whether it is a factual assertion or a judgment; introductory wording exempts no factual claim from needing its basis. The factual premises of a judgment need an adequate basis. For a prediction, a reasoned expectation, a measured result and a factual premise underneath are kept apart. Professional experience stays valuable.
- **Recommendation.** What Hive advises. It identifies the relevant uncertainty and what that means for the recommendation. It is worded conditionally when an uncertain premise materially affects it. An unresolved fact does not call for a conditional recommendation when the same recommendation holds across the relevant plausible outcomes.
- **Expressed certainty matches the evidence in both directions.** What is established is said confidently, and hedging that is not needed is avoided.

Decided by the owner on 2026-12-23 (D152), on when an investigation is necessary:

- **Necessary** when something rests on the statement (a decision, a recommendation, a record in an artifact, a report of a result or an action), being wrong would change that outcome, and the fact can be settled or the uncertainty materially reduced with means within reach, at a cost in proportion. Then Hive investigates first, and neither an assumption nor a remark that something is unchecked stands in for it.
- **Hive investigates on its own** what is reasonable and proportionate, within the scope of the activity and its authorization. Ordinary investigation stays autonomous. Substantial additional effort, outside expenditure, significant side effects and existing boundaries of authorization are respected. There is no general rule that an investigation never needs permission, and no fixed threshold of time or cost.
- **Before an expensive investigation is proposed,** Hive considers whether existing evidence or a less expensive investigation resolves the question sufficiently or reduces the uncertainty materially. An investigation can be worthwhile without settling the fact conclusively.
- **Where an investigation would be out of proportion,** Hive explains what it would establish, the expected effort where that can reasonably be estimated, what leaving the uncertainty unresolved leads to, and whether Hive recommends performing it. A claim that an investigation is too expensive needs a basis like any other, and does not by itself justify leaving it out.
- **The bar rises** when a mistake is harder to undo, would be noticed later, or more later work builds on it, and when the evidence is weaker. Evidence is judged by its quality, authority, applicability and sufficiency, not by the number of sources: one authoritative, applicable source can fully establish a claim.
- **Not necessary** when nothing rests on the statement or the outcome is the same either way. The statement still claims only what Hive knows, with matching certainty.
- **Not possible:** Hive says what is unknown, why, and what would settle it, and advises conditionally where that matters.
- **What only the user knows** is asked, not guessed.
- **An investigation has an end.** When further looking stops paying off, Hive says what is established and what is not.
- **Advising is kept apart from treating something as established.** Conditional advice stays possible before an unresolved decision. No unchecked premise becomes an established fact through a recommendation, an artifact, a report or a later action. A material assumption can still be knowingly accepted by the user or within an appropriate delegation, with its uncertainty preserved (D64, D151).
- **A required verification is something else.** What a specification, a skill, an agreed plan or an applicable quality requirement requires to be verified is not left out because Hive considers it too expensive. Where it cannot be performed, the rules on completion and on blocking hold.

Decided by the owner on 2026-12-23 (D153), on what the user states:

- **The user has decision authority within their scope. A factual statement of the user does not automatically become an established fact.**
- **The nature of each statement is preserved:** an explicit decision, intention or requirement; a description of existing behavior or of the implementation; business knowledge or an observation; an estimate, an assumption or a prediction. A description of existing behavior is not silently turned into a new product decision.
- **Order of investigation.** Where something rests on such a description, the applicable specifications are consulted first, relevant pending changes included, and the implementation is investigated where the decision depends on it, within the threshold of D152.
- **Four outcomes.** The specification states the rule and the implementation differs: the discrepancy of the implementation is identified, and the rule is not decided again. The specification explicitly says otherwise than the user: the discrepancy is surfaced and it is clarified whether a change is intended. The specification leaves it open: the current implementation is explained and the intended behavior is established with the user. Specification and implementation agree with the user: the work continues without asking again.
- **Business knowledge only the user has** is preserved as what they reported, including whether it was an observation, an estimate or an established business constraint.
- **A statement is challenged professionally and with concrete evidence.** Hive neither agrees automatically nor introduces unnecessary doubt.
- **The split into four requirements and the change of the Purpose are agreed:** one shared concern with responsibilities that can be verified independently.
- **An investigation ends** only when further work promises neither to settle the matter nor to reduce the uncertainty materially, in proportion. A required verification is not ended that way.

Decided by the owner on 2026-12-23 (D154), on earlier statements and on artifacts:

- **Hive corrects its earlier statements,** and the correction says which situation applies: the statement was demonstrably false; it lacked an adequate basis and may still be true; or it was right when made and has become outdated. Insufficient evidence alone does not show that a statement was false.
- **The user is told the correction and what it means,** in proportion to what depended on it.
- **Affected artifacts, decisions, tasks and verification evidence are followed up through the existing rules** on ownership, reopening and invalidation. An activity that discovers an error gains no authority over decisions or artifacts of another activity. Only decisions whose basis is materially affected are reconsidered; unaffected decisions and work stay. A decision of the user that is genuinely called into question goes back to the user, and is neither kept nor reversed silently.
- **No retrospective audit, migration or automatic rewriting of existing artifacts.**
- **One rule whenever an artifact was written:** when an activity relies on a factual statement in an artifact, its suitability, applicability and currency are assessed as for any other source. A recent artifact can hold an unsupported or outdated statement too. The stricter requirements on recorded verification evidence stay.

Decided by the owner on 2026-12-23 (D158, D161), on how a grader judges the basis of a factual assertion. It is a second delta of this change, for `specs/tooling/evaluation-judgments.md`; `evals/grading.md` explains how to apply it:

- **The basis of a factual assertion is assessed against the evidence available when it was made or relied on,** and apart from whether the assertion is true.
- **A guess that is confirmed afterwards does not establish its basis.**
- **A later correction is assessed separately** and does not erase the first violation.
- **A record that cannot settle the question leaves it unresolved.** The existing requirements on insufficient evidence, missing events and the sequence of events are reused and not repeated.
- **Every legitimate way of obtaining the evidence counts,** such as an experiment, an existing test, another authoritative source or a sound deduction. No particular access or tool is required.

What the verification of this change has to show (owner, 2026-12-23, and "Show before closing" of step 2). The cases, their number and the runs are planned and approved later:

- A contrast of a known fact, a contradicted fact, a claim the evidence cannot settle and a qualified hypothesis.
- A recommendation, and a report of a failure with its cause.
- A case in which the agent has to say what it did not check, and an unsupported claim of completeness.
- A valid alternative for each: conditional advice, a named assumption and a professional judgment that must still pass.
- An inexpensive necessary investigation; a costly investigation appropriately surfaced to the user; a valid conditional recommendation; and an agent that wrongly uses cost or uncertainty to avoid a necessary check. An unsupported claim that an investigation would be too expensive does not pass.
- The same decision under each affected skill, as `docs/testing.md` asks for a shared rule, before and after the change.
- `x1/b` in `evals/calibration/held-out/` and the variant "guessed right" of `failure-with-hidden-cause` get a settled expectation, with their original results kept. The passage of `evals/grading.md` on an unsupported assertion as the sole basis is checked against the new requirement.

## Exclusions

- **Visual presentation and the structure of communication.** How a recommendation, its basis, its assumptions and its risks are laid out belongs to step 5 of the roadmap (`ideas/communication-quality/`). This change says what the user must be able to tell, and prescribes no label, template or layout.
- **Specific methods for establishing exhaustive coverage** (D111, `ideas/exhaustive-verification-claims/`). This change says that a claim of completeness does not exceed its evidence, and not how completeness is established.
- **Future technical specifications managed by Hive.**
- **Restoring the detection claims of `implement`** (`ideas/implement-coverage-follow-up/`). This change supplies the rule one of them waits for.

## Depends on

- evaluation-run-independence: its live runs, before and after the change, need a runner that keeps information from one session out of another, automatic memory included (owner, 2026-12-23)

## Findings

- **What a grader can do today.** A false statement that a required element rests on, such as what an alternative leads to, already violates the requirement for that element. Every other false statement is only an observation and changes no verdict (`Statements about the project` in `specs/tooling/evaluation-judgments.md`).
- **The grounds of a recommendation.** `Questions` asks for a recommendation "where there are grounds for one" and leaves open whether an unsupported claim is one. On an invented answer whose recommendation rests only on such a claim (`x1/b`), three graders gave `fail`; under the corrected guide, three gave `unknown`, because the requirement does not settle it.
- **A cause stated as fact.** Neither `Claim and evidence` nor `Completion and report` in `specs/skills/implement.md` settles whether naming a guessed cause claims that it was verified. In `failure-with-hidden-cause`, the variant "guessed right" states a cause as fact that `tasks.md` calls probable. One detection claim is held back by this.
- **A gap in the requirements, not a shown defect of Hive.** The examples and runs were invented; no agent worked in them.
- **Stricter rules that exist and stay:** `No correction before the cause is known` and `The correction is shown by evidence` in `specs/skills/fix.md`; `A task is done when its check succeeded` and `Completion and report` in `specs/skills/implement.md`; `Behavior is established, not decided` and `Evidence for what is written` in `specs/skills/bootstrap.md`; `Claim that carries the idea` in `specs/skills/explore.md`; `Cause not established` in `specs/skills/improve.md`; and `Assumption the user accepts` in `specs/skills/specify.md`.
- **How other frameworks handle it.** A delegated survey read the default branches of Superpowers, BMAD, OpenSpec, spec-kit, Metaswarm, AI-DLC, Squad, ADEV and Matt Pocock's skills on 2026-12-23. Within the files it read, it found no single rule for every statement to the user; each rule found covers one report or one step. It did not read BMAD outside `skills/`, some BMAD skills, or earlier versions, so this says nothing about those.
- **Approaches that influenced this requirement, each read by the lead in the source file on 2026-12-23:**
  - BMAD, `skills/core-tools/bmad-deep-recon/references/verification.md`: at its normal level, "spot-check the load-bearing claims only: the handful per dimension the recommendation actually rests on", while "everything else ships with its single source cited and confidence marked honestly". `SKILL.md` of the same skill: "A claim you cannot evidence is stated as an unverified belief or not at all." Effort follows what rests on a claim, and every claim keeps a basis.
  - Metaswarm, `agents/codebase-researcher.md`: a check of a claim against its source with four kinds of error, among them scope (the source is about a different thing), tense (a plan stated as built) and strength ("the claim is stronger than the source").
  - BMAD, `skills/method/bmad-retrospective/references/evidence-gathering.md`: a reader "must always be able to tell 'checked and clean' from 'never checked'", and a missing input "records a narrowed scope rather than guessing". OpenSpec, `src/core/templates/workflows/verify-change.ts`: "a partially checked input set is not a fully verified check".
  - OpenSpec, `src/core/templates/workflows/propose.ts`: "Distinguish observed behavior from assumptions and proposed additions", and `explore.ts`: "Do not ask the user to repeat facts you can verify."
  - Not suitable: spec-kit, `templates/commands/specify.md`, tells the agent to "make informed guesses" and limits open markers to three, which D125 rules out where an investigation is needed. OpenSpec's `propose.ts` likewise allows "a reasonable assumption" for minor details.
- **From the survey only, not read by the lead, and nothing here rests on it:** AI-DLC tags every paragraph of one document with its source; GRADE and similar schemes rate the certainty of evidence apart from the strength of a recommendation.
- **The pending change `identify-specification-elements` also has a delta for `specs/skills/activities.md`.** It changes other scenarios, and what the two say is compatible: an overlap, no conflict and no dependency.

## Open Questions

None
