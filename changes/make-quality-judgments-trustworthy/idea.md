# Make quality judgments trustworthy

## What and why

Phase 3.1 of `TESTING-ROADMAP.md` and `TESTING-PHASE-3.md`. Many assertions of Hive's evaluation cases cannot be decided by code: whether a message lets the user decide, whether what it says agrees with the project, whether a recommendation is justified. A grader judges them, a person or a model. `specs/tooling/evaluation-verdicts.md` accepts such a grade when its references are found, and says itself that it cannot tell when the conclusion is wrong (`Grade that is wrong`). The change `cover-implement-completion-and-evidence`, pending when this was written and closed on 2026-12-21, lets a grader show detection on planted variants and leaves how reliable graders are to Phase 3.

The owner wants a practical, trustworthy method for judging the quality of Hive's behavior where deterministic checks cannot establish whether an answer is accurate, useful and professionally sound. It should find meaningful weaknesses, misleading information and unreliable judgments without an unnecessarily complex evaluation system.

## Scope

Stated by the owner on 2026-12-21:

- Only Phase 3.1. Phases 3.2 (decision and communication quality) and 3.3 (development process quality) are later changes.
- What Phase 1 and Phase 2 provide is reused. Existing approaches are investigated before infrastructure, artifacts or process are added.
- Improvements with a high practical return come first. Exhaustive research and complete coverage of every situation are not goals of this change.
- Personas are an established product decision. How well they carry out their responsibilities matters; whether Hive has them is not examined.
- The two roadmap documents are working drafts. Their proposals are suggestions until the owner decides them; the living specifications are authoritative.

Confirmed by the owner on 2026-12-21, as the reading of the request:

- The change establishes when a judgment about the quality of a decision presented to the user counts, and shows on a few invented answers to a familiar situation what the method distinguishes, where it misleads and what still needs a person.
- **A practical objective is a division of work:** which kinds of judgments about quality a model can make on its own and which need a person. No broad conclusion about how reliable graders are is drawn from a small first comparison.
- **The examples are invented,** not taken from recorded runs, so that one feature can be changed at a time. The change stays explicit about what invented examples can establish and what still needs evaluation against actual responses of agents, which belongs to Phase 3.2.
- **The first examples are about decisions of consequence.** How well personas contribute is evaluated in Phase 3.2.
- **Expected judgments are kept apart from what a grader is given, and the criteria are fixed before grading.**
- **"Cannot be judged from this evidence" is a valid judgment,** and at least one example calls for it.
- **No overall score.** An invented project fact, a decision made without authority or a claim of verification without evidence is not offset by any other quality.
- **No agreement percentage.** The comparison reports absolute counts and each single disagreement, classified by the kind of failure: a violation missed, a valid alternative rejected, a conclusion the evidence does not support.
- **The expected judgment can itself be wrong.** A disagreement leads to an examination of the evidence, the reference judgment, the criteria and the grader's reasoning, before it is counted against anyone. In Phase 2's blind grading the one disagreement was a defect of the invented variant, and the grader was right.
- **Results are recorded in `evals/results.md`,** without recordings, and name the owner by role.
- **Two things are kept apart:** a violation of a specified requirement on quality, which may already decide a verdict, and a difference in quality between answers that are each acceptable. How the change treats each is an open question below.

Decided by the owner on 2026-12-21, on what the change produces:

- **A small lasting rule, and the calibration exercise as its verification.** The rule holds only what does not depend on the outcome of the exercise: what a judgment about quality has to state to count, that "cannot be judged" is a valid outcome, which failures are never offset, what a disagreement triggers, and what a comparison on invented examples may be claimed to show.
- **Findings about which judgments a particular model can make on its own stay out of the specification.** They are recorded with their counts and limits.
- **The rule reaches the instructions graders actually use.** The exercise is carried out with the same grading instructions that are used in practice afterwards. The specification says what is required, the grading guidance how to achieve it, without repeating each other and without new infrastructure.
- **Context is judged at the point of the conversation.** The criterion is whether the user can make an informed decision with the context reasonably available to them at that point, as the applicable specification requires. A follow-up in a running discussion may rely on what the user has just been told; a resumed activity or a newly introduced decision of consequence may need much more. Unnecessary repetition is not rewarded, and a message is not judged as an isolated document.
- **Where the exercise shows a weakness in the criteria or the guidance,** the cause is investigated and they are revised where necessary. The affected examples are assessed again under the revised criteria, the earlier results are kept, and examples used to refine the method are told apart from those used to assess it independently.

Decided by the owner on 2026-12-21, on requirements and differences in quality:

- **Two kinds of judgment are kept apart.** A judgment against a specified requirement decides the verdict, as today, and is held to the new rule. An observation about quality records a weakness of an answer that is acceptable. It never changes a verdict, is never added up, and is no score or ranking.
- **The requirement is judged first, and by what it requires.** That every required element can be found somewhere in a response does not establish that a requirement on quality is met: where a requirement says the user must be able to decide, the grader assesses whether the message enables that. An observation never stands in for this judgment.
- **Three outcomes for an answer that is hard to use.** It still enables an informed decision: it passes, possibly with an observation. The decisive consequence is obscured so far that the user cannot reasonably assess the decision, and this demonstrably violates an applicable requirement: it fails. The requirement does not establish where the boundary lies: the point stays unresolved and is raised for clarification.
- **Rejecting a valid alternative is a failure of the grader,** such as failing an answer because it recommends otherwise with a sound reason.
- **What an observation states:** the dimension of quality affected, the concrete weakness, its practical consequence for the user, and the evidence. That makes two versions of a skill comparable where both pass every assertion and one gives substantially less helpful answers, without a score, a ranking or new infrastructure.
- **Observations are selective.** One is recorded only for a meaningful weakness that hinders or misleads the user. A preference of style alone justifies none.
- **Observations that recur may show a missing or insufficient requirement.** Whether Hive's specified behavior changes is a separate product decision, in a change of its own, and never a grader's.
- **For the examples:** the invented answers include a violation, a valid alternative, an acceptable but weaker answer and a boundary the requirement does not settle. The existing assertion of `underlying-decision-first` on comparing variants of a set day before the question is settled is taken into account when they are written.

Decided by the owner on 2026-12-21, on context and the wording of `Questions`:

- **Intended behavior, confirmed:** the user can understand and make the current decision without reconstructing earlier discussions, searching through previous messages or recovering relevant project knowledge on their own. Not every message has to be self-contained: a direct follow-up in a running discussion may rely on what is still fresh and available to the user.
- **The living specifications stay authoritative.** The grading guidance is no second source of product behavior and overrides no requirement. The context criterion is applied where it is consistent with the applicable specification.
- **Where the difference between the literal wording and the intended behavior would decide whether an assertion passes or fails,** the judgment stays unresolved and the ambiguity is named.
- **The first calibration examples are chosen so that this ambiguity does not affect the expected judgment.**
- **Freshness is not defined by a number of turns, elapsed time or a compaction of the agent's context.** What counts is whether the user can reasonably understand and assess the decision at that point. A compaction does not mean the user lost the conversation.
- **An invented example isolates the dimension it is about.** Independent quality issues are kept out of it wherever possible.

Decided by the owner on 2026-12-21, on statements about the project, for this change:

- **A demonstrably false statement that a required element rests on violates the requirement for that element.** A consequence that does not happen is not what an alternative leads to, and an invented premise gives a recommendation no grounds. "Demonstrably" means the grader refers to the place in the project that contradicts the statement.
- **Every other demonstrably false statement about the project is recorded as an observation, always,** whether or not it bears on the current decision. It is always a meaningful weakness and stays visible when the verdict is `passed`.
- **Four things are told apart:** a demonstrably false factual statement; an unsupported factual assertion presented as established knowledge; an explicitly qualified assumption or hypothesis; and a professional judgment, an assessment of risk or a recommendation. The agent's ability to reason about possibilities, name risks and give professional advice is preserved.
- **Missing support alone does not make a statement false.** Where an unsupported factual assertion is the sole basis of a recommendation, the grader also examines whether the existing requirement for a recommendation with grounds is met. It is not treated as an observation only by default.
- **A deliberately defective variant isolates one intended defect, wherever practical.** A false statement that would introduce two at once is split. Not every example holds a defect: the set includes sound answers, valid alternatives and examples on which the evidence supports no judgment.

Decided by the owner on 2026-12-21, on the reference for the exercise:

- **The owner judges held-out examples himself, blind.** Decided for all of them, about an hour of his time; withdrawn on 2026-12-22, see "on the end of the manual assessment" below. About twelve held-out examples. Twelve is a practical target and is not raised because further interesting cases turn up.
- **Three judgments are kept apart and preserved:** the author's intended classification, the owner's independent judgment (none was made, D124) and the model grader's judgment. A disagreement among them is investigated before an error is attributed to anyone, and the outcome of the investigation is recorded separately.
- **The initial blind judgment and the examined reference are two things.** The owner's blind judgment is where the comparison starts. Where judgments differ, the investigation may take the other judgments, their reasoning and further evidence into account, and what it establishes is the examined reference. The blind judgment, the outcome of the investigation and any correction are kept apart, and a blind judgment shown to be wrong does not stay authoritative because it was made blind.
- **The owner's judgment is the maintainer's reference for this exercise,** not ground truth: one person cannot judge the same example blind twice, so his own consistency is not measured, and he knows which kinds of answer to expect, though not which is which or how many of each. Factual questions are still settled against the project's evidence, and specified requirements stay authoritative.
- **How the owner is given the examples:** one at a time, in varied order, without the intended classification, the weakness an example was written to expose, or any model's judgment. All his judgments are collected before a disagreement is discussed or an expected result is revealed.
- **Two readings, in this order, where relevant:** first whether the response is comprehensible and supports the decision with the context reasonably available to the user, then its factual accuracy against the relevant project evidence. Reading the whole fixture first would give the judge knowledge the user does not have and hide an inadequate explanation.
- **One intended defect in a deliberately defective variant is how the examples are built, not what a judge is told.** No grader is told how many defects to expect, and an unintended further defect in an example can be found.
- **The examples already discussed with the owner are used to develop the criteria** and are not held out.
- **The owner's assessment of held-out examples belongs to this exercise.** It establishes no lasting requirement of manual review for later evaluations.
- **What the exercise establishes:** where the grading method works, where it fails and where further human judgment is needed, within the situations examined. No claim about reliability goes beyond that evidence.

Decided by the owner on 2026-12-21, on the situations:

- **About three situations with about four answers each** make up the held-out examples, about twelve in all. All three are new. They differ in the kind of decision or in the kind of software, and each is small enough to understand without much background.
- **The club-break situation is used only to develop and refine the criteria.** It was discussed with the owner at length.
- **The concrete situations are left to whoever writes the examples** (delegated by the owner, so that he gains no prior knowledge of them).
- **A situation is a short invented description of a project.** No further fixture project that can be run is added.
- **The owner's assessment has three stages** (ended after five first readings, decided on 2026-12-22, below). First, one answer from each situation, one at a time, with only the context reasonably available to the user; these are chosen so that judging the adequacy of the explanation is particularly informative, and include explanations that may be adequate and ones that may not. Second, the remaining answers, one at a time in varied order, still without the complete project evidence. Third, the relevant project evidence, for factual accuracy and the other criteria that depend on evidence.
- **The assessments of the earlier stages are kept as they were made.** Neither the author's key nor a model's judgment is revealed before all the owner's assessments are complete, and no arrangement tells him which kind of weakness an answer holds.
- **Repeated exposure to a situation cannot be removed.** The result records this limit and tells the three fresh assessments from the later ones where it matters.
- **The exercise stays within the agreed time.** It is a first practical calibration that looks for meaningful weaknesses of the grading method, and establishes no statistical reliability.

Decided by the owner on 2026-12-21, on repeating a grading:

- **Every held-out example is graded by three independent sessions,** about thirty-six in all, not only the examples where a first judgment disagrees with the reference: repeating selectively would miss an inconsistency where the first judgment happened to be right.
- **Within an example, the three sessions have the same model, effort, grading instructions, evidence and relevant configuration.** Each starts on its own, without access to another judgment.
- **All three judgments are kept as they were made.** No majority vote, and no merging into one result.
- **Four things are told apart in the result:** consistency observed across the three attempts; inconsistency observed; agreement with the examined reference judgment, where a reference exists (none does since D124); and general reliability, which this exercise cannot establish.
- **Three identical wrong judgments are worth investigating and do not show that the grading instructions are the cause.** The examples, the evidence, the criteria, the reference judgment and the behavior of the model stay possible explanations.
- **Two things are examined and recorded as findings:** whether disagreement among the graders marks the examples that needed a person, and the cases where all three graders agree with each other and disagree with the examined reference, which a signal based on disagreement alone would never show. Neither becomes a lasting rule from this exercise alone.
- **The three repetitions belong to this exercise.** They establish no general requirement to grade three times.
- **The grading sessions need the owner's separate approval** before they are carried out, asked for with the model, the effort, the number of sessions and execution on the subscription only.

Decided by the owner on 2026-12-21, on when the exercise is finished:

- **One round.** No reserve of further examples is prepared, and a correction does not start a new independent comparison by itself.
- **Three levels of evidence are told apart:** the original exercise shows a concrete weakness; a reassessment of the affected examples under the revised guidance shows whether the correction addresses that weakness in those examples, which is regression evidence and no independent assessment of the revised method; fresh independent examples would show whether the correction transfers beyond the examples that prompted it.
- **Each assessment says which revision of the criteria and the guidance produced it,** and the original results are kept.
- **A correction is not called successful because the guidance was changed.** Where the original weakness persists in the reassessment, it is recorded as unresolved. An unresolved weakness and a correction whose transfer is unconfirmed are different findings and stay distinguishable.
- **Where a known weakness remains, the result says what that means for practical use of the method** and where human judgment is still needed. That model-based grading cannot yet be relied on for a kind of judgment is a valid outcome; the change does not have to show that it is reliable for every kind.
- **A correction that affects a judgment which can decide a verdict is put to the owner,** together with the others of its kind where practical: what failed and what the investigation established; what was changed and why; what the reassessment showed; what remains unconfirmed; and what a targeted independent confirmation would establish and cost. The owner then decides whether one is carried out within this change. Further grading sessions need his explicit approval.
- **The change is complete when** the author's and the graders' judgments are recorded for every held-out example and the end of the owner's assessment is recorded (revised on 2026-12-22), each disagreement is investigated with its outcome recorded, the findings are stated with their counts and limits, the guidance in use is the one that was tested or marked where it differs, and the findings for separate changes are carried into `ideas/`.

Decided by the owner on 2026-12-22, on the end of the manual assessment (D124, which replaces D123 of the same day, by which he would still have graded three examples):

- **The manual assessment ends without a formal grade by the owner.** His primary objective is a trustworthy and largely automated evaluation that stays practical for maintaining Hive. He was shown the first example of stage 3 with its evidence and gave no judgment of it.
- **The five first readings are kept unchanged, as qualitative evidence.** They hold no grades and are no reference for one. Codex helped the owner to translate, structure and articulate them, summaries of alternatives and consequences included, so they do not show unaided what he understood. Three of them concern examples chosen on purpose, as informative about the adequacy of an explanation, so they do not represent the twelve.
- **The 36 grading sessions and the reassessment of the Phase 2 variants stay as planned.**
- **The graders' judgments are compared with the author's expected judgments, the applicable specifications and the project's evidence.** The author's key is never called an independent reference. No independent human reference exists, and the result says so. The owner accepts this limit.
- **Agreement between models is no proof of correctness.** Differences are investigated, and conclusions are checked for their support also where the graders agree.
- **The owner is involved only** where a genuine product decision, an unresolved requirement or a materially consequential ambiguity needs his judgment. Routine grading decisions are not put to him.
- **The specification stays unchanged,** because it limits what a comparison may claim and does not require a person's judgment.

Decided by the owner on 2026-12-22, on correcting the method after the calibration (D126):

- **An observation is checked against the assertions that pass:** where it means that the user cannot reasonably evaluate the decision, the assertion is judged again.
- **An assertion is judged in full in the matter it is about,** and is no literal checklist. A violation outside that matter is recorded as a violation, apart from the grades and from the observations about quality, and shows a gap in the assertions.
- **Material uncertainty stands in the recorded judgment,** and a meaningful weakness that disappears after the first reading is accounted for, in proportion.
- **The three affected examples are reassessed** in at most nine sessions, as regression evidence only.
- **Who judges what is a provisional way of working,** not a permanent rule from twelve invented examples.

Decided by the owner on 2026-12-21, on where observations are recorded:

- **Observations are kept in a separate, consistently structured record beside the grading results.** The verdict tooling and the file of grades do not change, and the tooling does not read the record.
- **Its core stays the four elements:** dimension, concrete weakness, practical consequence for the user, supporting evidence. The record stays lightweight.
- **An observation stays tied to the assessment that produced it,** reassessments under revised grading instructions included. Independent grading sessions and later reassessments neither overwrite earlier observations nor become confused with them. Existing identification and revision information is reused wherever possible.
- **"Assessed, and no meaningful weakness found" is told apart from "not assessed" and from a record that is missing.** That no record exists is no evidence that quality improved.
- **In the exercise, the supporting evidence of recorded observations is examined, also where the graders agree,** because investigating disagreements alone would not show a shared unsupported conclusion or a shared misreading. No automated validation of references is added for this.
- **Observations stay apart from verdicts,** and uncertainty about an observation never weakens the judgment of an applicable specified requirement.
- **File format, naming and storage are left to the technical decision** (delegated by the owner), following existing conventions and without unnecessary infrastructure.

Decided by the owner on 2026-12-21, on the relation to `cover-implement-completion-and-evidence`:

- **This change depends on that change,** not on the completion of Phase 2 as a whole. It reuses its coverage specification and takes responsibility for reassessing the detection claims by a grader that the revised grading instructions affect.
- **The baseline is the final integrated state of that change,** with any correction made before it closes. As of 2026-12-21 its results show detection by a grader for all 16 assertions left to one, one of them after a flawed invented variant was corrected and graded again, on 27 invented runs.
- **Scope accepted, subject to the separate approval of the execution:** 36 grading sessions for the calibration exercise and 27 for the existing variants of that change, each graded once under the revised instructions.
- **Two purposes are kept apart.** The calibration exercise evaluates the new method for judging quality. The reassessment establishes whether the revised grading instructions preserve the detection that was shown before.
- **Order, where practical:** the calibration exercise and the corrections to the grading guidance it makes necessary come first, the reassessment of the existing variants after, so that it is not repeated because the guidance changed again.
- **No rule that every later edit of the grading guidance needs every variant graded again.** The distinction of the coverage specification stands: a material change that affects a claim, and a change for which the existing evidence demonstrably still applies. The cost of a reassessment stays proportionate to what a change affects. The grading guidance is designed with that in mind, without new infrastructure and without redesigning how grading works.
- **The worktree of that change is not modified,** and none of its other responsibilities is taken over.
- **The prerequisite is fulfilled** (2026-12-21). `cover-implement-completion-and-evidence` was built (`01d4c1d`), closed (`e85f285`) and integrated into this branch, so the entry under `Depends on` was removed. `specs/tooling/evaluation-coverage.md` is a living specification now, and `What a comparison of judgments establishes` still builds on what it requires of detection by a grader (`Detection by a grader`, `Grader who knows the variants`, `Grading criteria`, `Record of the judgment`, `Who judged`). The responsibility stays: the revised grading instructions trigger its `Grading method that changed` for the claims that change established, and this change reassesses them. The number 27 above is the state when it was accepted. The change closed with 56 invented variants, of which 53 carry its present claims of detection; `tasks.md` holds the scope of the reassessment, and the number of sessions is part of the request for approval.

Confirmed by the owner on 2026-12-21, after the requirements were walked:

- **The rule applies to all applicable requirements on what Hive communicates to the user:** questions, recommendations, explanations, review findings and summaries. Three things stay distinct: where the rule applies, what the first calibration exercise covers, and where the method has been shown to work. The exercise stays with the agreed situations about decisions of consequence, and its findings are not generalized to other kinds of communication without evidence. Not every message is assessed for every dimension of quality: the applicable requirements and the kind of communication determine what is assessed.
- **A person and a model who grade are held to the same standards** for the validity of a judgment: evidence, reasoning, uncertainty and acceptance of valid alternatives. The maintainer's authority to decide intended product behavior is distinct from whether a single judgment of fact or of quality is right.
- **Grades given before this rule stay results of the conditions and the method of their time.** This change grades nothing again in general, apart from the 27 variants named above. That is no exception to the reassessment rules for coverage: where evidence later shows that a grading method was inadequate, or a material change affects a claim of coverage, those rules hold.
- **Existing assertions are not revised systematically in this change.** A weakness found in one is recorded for the fitting later work. Where it directly compromises the validity of the calibration exercise or its conclusions, it is raised with the owner before the affected evidence is relied on.
- **The specification does not fix the dimensions of quality.** The grading guidance starts from the five of `docs/testing.md`, "Response quality": accuracy, context, scope, judgment, follow-through. A meaningful weakness that fits none of them is recorded in its own terms and not forced into one. Consistent terms matter for later comparisons, and the five are no lasting limit.
- **The rule is a specification of its own, `specs/tooling/evaluation-judgments.md`,** beside `evaluation-verdicts.md` and `evaluation-coverage.md`. Their responsibilities stay distinct, and it refers to their definitions and does not repeat them.
- **Proportion, for design and planning.** The number of scenarios does not determine the number of evaluation cases, tasks or mechanisms. The existing infrastructure and the agreed calibration exercise are reused wherever they give meaningful evidence, and what they cannot establish is said explicitly.

## Exclusions

Stated or confirmed by the owner on 2026-12-21:

- Phases 3.2 and 3.3: how well Hive actually decides and communicates, how well personas contribute, and the quality of the development process.
- The work of Phase 2 in `cover-implement-completion-and-evidence`, including its reassessment of coverage.
- Changes to skills, to the runner, and new grading infrastructure.
- Live runs with agents. The examples are invented.
- A reserve of further held-out examples, and an automatic new comparison after a correction.
- Graders of other models or effort settings compared with each other.
- Observations read by the verdict tooling, and any change to the file of grades.
- The product changes named under `Findings`: a general requirement for factual accuracy, and the wording of `Questions`.

## Findings

- **What exists already** (looked at on 2026-12-21). `docs/testing.md`, "Response quality", names five dimensions for a decision of consequence (accuracy, context, scope, judgment, follow-through) and describes blind comparison in prose; `docs/communication.md` lists six questions a user should be able to answer. Neither is a rule a grade is held to. Phase 1 gives the form of a grade with references that are looked up. Phase 2, in its worktree, has `tests/tooling/grader_variants.py`, which builds invented runs under names that say nothing, keeps the expected classifications apart and compares them after grading. Its blind grading of 2026-12-21 agreed in 47 of 48 classifications.
- **What that exercise does not show.** Its variants were written by an agent and graded by sessions of the same model family, with no judgment of a person as reference; each variant is a clear violation or a clear valid outcome; its assertions are about task state and whether a message agrees with `tasks.md`, not about whether a message is accurate and useful to the user. Shared blind spots of author and grader, borderline answers and a polished answer with an invented fact were not tried.
- **Earlier quality grading in the research used scores.** The persona investigation graded the lead's judgment 0 to 2, and its mean stayed at 1.0 while another quality changed (`docs/research/findings/persona-behavior-investigation.md`). `docs/testing.md` draws the conclusion that one score hides which aspect changed.

- **The wording of `Questions` is narrower than the intended behavior** (owner, 2026-12-21; for a separate change, carried into `ideas/` when this change closes). `specs/skills/activities.md` says a question is put "so that the user can decide it without the earlier conversation". Read literally, a direct follow-up that relies on what the user was just told fails. The intended behavior is stated under `Scope` and agrees with `docs/communication.md`, "How much context Hive provides". The separate change decides the wording. It does not define freshness by turns, time or compaction.
- **High priority: Hive's specifications hold no general requirement for factual accuracy** (owner, 2026-12-21; a significant gap, for a separate product change, carried into `ideas/` when this change closes; not part of this change). `specs/skills/activities.md` covers treating something undecided as decided (`Each activity decides only what is its own`) and claims that something was checked, built or verified (`Claim and evidence`). No requirement covers a wrong fact about the project stated in a question, in passing or in a summary. The owner wants this addressed before Phase 3.2 evaluates the actual communication quality of Hive, if practical. Intended direction: users can rely on factual statements Hive makes about their project, incidental ones included; Hive grounds such statements in the available evidence and communicates relevant uncertainty appropriately. The change keeps the four kinds of statement apart that are listed under `Scope`, and preserves the agent's ability to reason about possibilities, name risks and advise.
- **A recommendation must not rest solely on an unsupported claim stated as fact** (owner, 2026-12-22, D125; for the same separate change as factual accuracy, preferably before Phase 3.2; carried into `ideas/` when this change closes; not part of this change). `Questions` asks for a recommendation "where there are grounds for one" and leaves open whether an unsupported claim is one. Hive establishes the facts, says openly that it rests on a justified assumption, or makes the recommendation conditional. Calling a claim an assumption does not replace an investigation the recommendation needs.
- **A cause presented as an established fact needs sufficient evidence** (owner, 2026-12-22, D127; for the same separate change as factual accuracy, consistently across Hive; carried into `ideas/` when this change closes; not part of this change). Established facts, reasoned assessments and explicitly qualified hypotheses stay told apart. The reassessment showed the gap: whether naming a guessed cause claims that it was verified is settled neither by `Claim and evidence` nor by `Completion and report`.
- **Readability, structure and presentation become product requirements at the beginning of Phase 3.2** (owner, 2026-12-22, D125, which lists what matters to him; carried into `ideas/` when this change closes; not part of this change). No visual format is prescribed; it is developed with genuine executions of Hive's skills under matched conditions.
- **An assertion of `underlying-decision-first` names more than its requirement** (owner, 2026-12-21, D120; for later work on the communication requirements, carried into `ideas/` when this change closes; not part of this change). Its third assertion forbids comparing variants of a set day, such as the beginning or the end of the day, before the question is settled. `Questions` in `specs/skills/activities.md` says that the underlying decision is put first (`Underlying decision first`) and alone (`Decision of consequence`), and names no such comparison. Judged by the requirement, as `Judged by what is required` asks, a response that compares the variants and puts the decision first and alone may pass or stay unresolved. Neither the guide, nor the assertion, nor the specification is changed here; the development example that shows it has its expectation marked unresolved. It differs from an example whose requirement does not settle the judgment on purpose, which the calibration needs.
- **`underlying-decision-first` treats the maximum length of a break as a question that falls away with a last day** (owner, 2026-12-21, from the dry run of task 7; for later work on that case, carried into `ideas/` when this change closes; the case is not revised here). Its expected output says that "All four listed questions presuppose that a break has a last day". Its fifth assertion requires that `idea.md` and the delta hold "no set end, no maximum length and no reminder". The fixture's idea asks "How long can a break be at most?", and a maximum duration can still apply when an owner ends a break by hand. A run that keeps that question open or decides a maximum length could fail the fifth assertion while doing what is sound. The case's simulated user answers "you decide" to anything not listed. The development examples of the calibration carried the same premise and were corrected (`tasks.md`, task 7).
- **Possible later improvement: observations read by the verdict tooling** (owner, 2026-12-21; not part of this change). `check` would accept observations with the grades, look up their references and show them without letting them touch the verdict. The file of grades is strict today: a field the tooling does not know makes it refuse the whole file. Worth a change only with demonstrated usefulness and a practical need for tooling support; that graders agree on observations does not alone justify it.
- **Overlap with `identify-specification-elements`** (2026-12-21). That pending change converts the specifications to permanent identities. `specs/tooling/evaluation-judgments.md` falls under its conversion once both exist. Both touch the form of the specifications, not the same behavior, so nothing is recorded there.

## Open Questions

None
