# Readable communication

## What and why

Phase 5 is about what a reader can understand and do with a Hive reply. A reader should be able to weigh an alternative, challenge a recommendation or check a finding without piecing it together from several places. The owner found that a comparison table still demanded that work when the explanations were above it and the recommendation below. A table can work well when the values themselves tell the story.

The [communication guide](../../docs/communication.md) illustrates the aim. The owner called for explicit readability requirements on 2026-12-22 (D125), then planned for Phase 3.2. The current roadmap takes them up in Phase 5. The basis of factual claims was addressed separately in `factual-accuracy`, closed on 2026-12-24. The findings below include those from `make-quality-judgments-trustworthy`, closed on 2026-12-22.

The owner took this up on 2026-12-25 as Phase 5a, one change. Until then all of it was the idea `communication-quality`. What concerns the optional emphasis in Claude Code, Phase 5b, [stays there](../../ideas/communication-quality/idea.md).

## Scope

Confirmed by the owner on 2026-12-25. Three deltas hold what is decided: for `specs/skills/activities.md`, `specs/skills/review.md` and `specs/skills/design.md`. "What the delta holds" lists it.

- **Communication quality in every supported agent and client.** It has to stand on its own, with or without visual enhancements. No output convention that exists for rendering influences this definition.
- **Requirements say what the reader must be able to do with a reply,** starting from the seven goals below. They hold for all relevant kinds of reply, among them decisions, investigations, reviews, progress reports, completion reports and resumed conversations. Whether one kind needs scenarios, evaluations or instructions of its own is a separate question, answered from evidence.
- **How persona contributions are presented:** where they stand, how they are attributed, how differing judgments are shown and how their influence on a recommendation is told. How they are set apart visually in Claude Code belongs to 5b.
- **`Questions` is brought into line with what was meant** about the context of a conversation and a direct follow-up, as the owner confirmed on 2026-12-21. See "The wording of `Questions` is narrower than what is meant".
- **Demonstrated violations become regression cases, not new requirements,** where a requirement already says what is right. That holds for a second, independent decision attached to a question: see "Two questions in one".
- **Proportion stays a confirmed goal.** It gets no requirement and no mechanism of its own without a demonstrated need. Which of its aspects other requirements cover is established first, and whether anything remains is left open until there is evidence. A part that is no measure of length: a reply that repeats what the user has just said can be weaker for it while everything decisive is still there and easy to find.
- **The order of the work:** establish the intended behavior, determine how it can be evaluated, investigate what Hive does today, identify the shortcomings that are demonstrated, and address their causes. Where today's behavior already meets an agreed requirement, nothing is changed. The solution stays as small as correctness, the quality of the communication and the verification allow.

- **The affected documentation is updated as part of this change.** See "Documentation is part of this change".

## Exclusions

Confirmed by the owner on 2026-12-25.

- **Optional emphasis in Claude Code, Phase 5b.** It stays [an idea](../../ideas/communication-quality/idea.md) until actual replies from this change exist. It remains part of Phase 5. Its feasibility and scope are assessed from the results here.
- **Persona performance:** whether a persona embodies its personality, follows its own communication style or contributes the professional perspective expected of it. Phase 5 adds no requirement, instruction or evaluation for it. The owner's preference for distinct, professional personalities is unchanged, and the subject is kept for a separate session in [its own idea](../../ideas/persona-performance/idea.md).
- **Length limits, communication profiles and other mechanisms that control detail.** Length alone is never a criterion of quality.
- **A fixed reply format.** The example below is an illustration.
- **Instructions, constraints or mechanisms against a weakness that is only supposed,** or against assumed limits of coding agents.
- **The announcement that `review` fails to make before the first reviewer.** It is a defect of its own, recorded in [the idea on how `review` presents its findings](../../ideas/review-presentation-of-findings/idea.md) for a dedicated correction.
- **The independent reader as an established method.** It is an experiment, and what it adds has to be demonstrated first.

## Documentation is part of this change

Decided by the owner on 2026-12-25, to be carried into `design` and `plan`. Nothing of it is started during the product definition.

- **`tasks.md` gets a dedicated documentation task that can be verified on its own.** It is completed and verified before the change counts as complete.
- **`docs/communication.md` is updated** to reflect the communication principles, the behavior and the examples this change agrees on.
- **All other affected Markdown documentation is investigated,** among it `README.md`, `docs/user-guide/`, `docs/testing.md`, `CHANGELOG.md` and any other document that describes behavior this change affects. What is actually affected is updated. Unrelated documentation is left alone.
- **The task verifies that:**
  - the documentation accurately reflects the agreed specifications and the implemented behavior;
  - existing examples are updated or replaced where they no longer represent the intended communication quality;
  - relevant new behavior is explained so that users can understand it;
  - outdated or contradictory descriptions are identified and corrected;
  - examples illustrate the intended outcomes without establishing a rigid reply template;
  - references and links remain valid.
- **The documentation stays consistent with the specifications** and does not become a second, competing source of requirements.
- **Nothing in `docs/design/` is created or modified.**

## What the reader should be able to do

The owner confirmed these goals on 2026-12-25. They apply across activities and clients, with or without visual enhancements. Use the questions to judge a reply without imposing a template.

- **Orientation.** Where do we stand? After a break, what did we agree, what has actually been done and checked, and what remains open?
- **Related information together.** Can I see a finding beside its evidence and impact, or a recommendation beside the option, reasons, risks and assumptions that could change it?
- **Clarity.** Can I explain in plain words what happens to the people affected?
- **Comparison.** Can I read each alternative on its own and compare the same practical consequences in a consistent order?
- **Sources.** Can I follow a link beside a claim to the relevant file, ideally to the passage itself, while understanding the point without opening it?
- **Next action.** Can I tell whether I need to act and exactly what my answer would settle?
- **Proportion.** Does the reply give enough detail for the stakes and my familiarity with the subject? A short follow-up can rely on fresh context.

Give each substantial alternative its own section. Keep the reasons, trade-offs and conditions that could change the advice together.

### A recommendation is one unit

Decided by the owner on 2026-12-25. It replaces the earlier sentence that a justified recommendation is always put with the alternative it favors. The goal behind that sentence stays: the reader can understand and evaluate a recommendation without searching back and forth through the reply. A recommendation:

- identifies the alternative it favors, by its identifier where it has one and by a meaningful description;
- keeps its reasoning and the relevant advantages, disadvantages, trade-offs, risks and material assumptions together;
- explains the relevant differences from the competing alternatives far enough that the reader understands it without reconstructing the comparison;
- makes clear which unresolved conditions could change it, and how;
- can be understood and assessed as a coherent unit.

It may stand within the favored alternative or in a part of its own after the alternatives, as long as these outcomes are achieved. Relevant information may be repeated where that makes the recommendation understandable on its own: avoiding repetition is not more important than helping the reader understand. An alternative may be marked early as the recommended one, as an optional choice of presentation, but the mark must not convey more certainty than the full recommendation warrants, in particular for a conditional recommendation. No specific Markdown structure, heading, label or rendering convention is prescribed.

Why the earlier sentence was given up: in the example below the recommendation stands inside alternative A and gives as its reason that no further copy of Maya's details reaches the support inbox. That is a consequence of alternative B, which the reader meets only two sections later.

It is drafted as the requirement `Related information stands together`, with four scenarios, in the delta for `specs/skills/activities.md`.

### Requirements on how information is organized

Clarified by the owner on 2026-12-25. The decision above concerned where a recommendation stands and that it has to be understandable on its own. It did not turn the other confirmed presentation requirements into illustrations of a broader outcome. An earlier paragraph here read it that way and was wrong. An outcome-based specification can still require how information is organized without prescribing a rigid reply template. These are requirements:

- **Substantial alternatives have sections of their own that can each be understood individually.** This answers the problem the owner experienced when information was spread over a comparison table, separate descriptions and a recommendation elsewhere.
- **Related information stays together.**
- **Straightforward questions that may be put together are individually identifiable and independently answerable.**
- **Sources are directly accessible through clickable references wherever the client supports them,** ideally pointing to the relevant passage.

What stays flexible: the concrete Markdown syntax, the heading levels, the wording and the visual styling.

A confirmed requirement is not downgraded silently to a suggestion. Where a contradiction, a limitation or a newly found consequence speaks for reconsidering one, that specific issue goes to the owner.

Make small points that can be asked together individually addressable. For example, two straightforward field limits can be listed separately so the user can reply “A yes, B up to 200 characters.” Giving a data migration its own letter in that list would still bury a consequential decision. Give it its own discussion and settle it before asking what depends on it.

In a review, put the failed check beside the defect it demonstrates. In a completion report, keep unverified work visible beside the result it qualifies.

## Orientation when work is continued

Decided by the owner on 2026-12-25. It replaces "in a sentence or two what matters now" in `Work that is continued` of `specs/skills/activities.md` by a requirement on the outcome.

**When existing work is resumed, the user can understand the current situation without reconstructing the history of the project or inspecting the files themselves.** Depending on what is relevant to the situation, that includes:

- the purpose and the current scope of the work;
- important decisions and constraints that remain relevant;
- the current state of the work and the activity being continued;
- what has actually been completed;
- what has been verified and what remains unverified;
- relevant open questions, risks, dependencies and blockers;
- what should happen next and why.

These are information needs. They are no mandatory headings and no fixed checklist repeated in every reply.

- **How much is explained** follows the state and complexity of the work and the context reasonably available to the user. No limit of sentences or words and no threshold of elapsed time or of turns is introduced. A simple continuation may need one or two sentences, a complex change a substantially more detailed explanation.
- **What was just communicated** and can reasonably be expected to be fresh is not repeated merely because another activity starts.
- **A fresh session** gives enough orientation for the user to understand the relevant state of the work from the visible conversation.
- **Earlier decisions are not limited to what the next step depends on.** A decision or constraint can matter for understanding the purpose, the scope or the current state of the change without affecting the next step.
- **No complete chronological recap,** unless the user asks for one or the circumstances specifically warrant it.
- **Verification and evidence.** The orientation stays consistent with the requirements on factual accuracy and verification. It tells apart work that was performed, work that was verified, verification recorded earlier, and verification whose continued validity is uncertain. A task is not presented as currently verified merely because it is marked as completed. This introduces no requirement to run all checks again when work is resumed: what is claimed reflects the evidence at hand and the investigation the existing specifications require.
- **Open questions and blockers.** A change with fourteen open questions does not open with an explanation of each. The remaining work is summarized where appropriate, the relevant unresolved decisions, material risks and blockers stay visible, and those that need immediate attention or materially affect the user's understanding of the situation are explained.
- **Evaluation.** The specification allows both a concise continuation that gives sufficient orientation and a detailed one that gives useful additional context. What the skills do today is evaluated before it is decided which instructions or examples change.

What was read for it on 2026-12-25: the scenario records no reason for "a sentence or two", and the phrase came with the rebuild of `specify`. `specify`, `design`, `explore`, `implement` and `plugin/docs/session-log.md` repeat it. Corrected on 2026-12-25 during `design`: `plan` and `bootstrap` hold the same limit as "in a sentence", so seven passages carry one. No evaluation case asks how useful such a message is: assertion 6 of `multi-turn-confirm-deletion` and assertion 5 of `handover-interrupted` ask that it says where things stand.

## When a decision counts as put to the user

Decided by the owner on 2026-12-25.

**A decision of consequence can be put without a question being asked.** Presenting its alternatives for consideration, recommending one of them or expressing a preference already invites the user to make it. So the line does not depend on whether the agent asks.

**The line depends on what the information is for:**

- Information that helps the user understand and evaluate the current decision belongs in the current discussion.
- Information that independently prepares another unresolved decision for selection belongs in a discussion of its own, once the decisions it depends on are settled.

**Explaining a consequence is not weighing a later decision.** Take the decision whether a club break ends automatically or by hand. When the automatic alternative is explained, it is legitimate to say that an end date brings further considerations, such as the time of day, time zones and what members in different places expect. They can matter for judging whether an automatic end is wanted at all. A concrete example that makes such a consequence understandable is legitimate too, also when it mentions different possible outcomes. Weighing on its own whether the break ends at the beginning or the end of the day, comparing those variants in order to select one, or recommending one of them would introduce a dependent decision too early.

**A preview** may identify the decisions that follow, say why they arise, describe what they depend on and why they are discussed in that order. It does not weigh them on their own or recommend outcomes for them while another decision of consequence is being discussed.

**The user is never restricted by it.** One decision at a time governs how Hive conducts the discussion. When the user explicitly and unambiguously settles a later decision on their own initiative, Hive recognizes it, follows its consequences through and does not ask for it again. The safeguards for ambiguous answers, for contradictions and for the authority to decide hold as before.

**Unchanged:** straightforward points that are individually identifiable and independently answerable can still be put together.

It is drafted as five scenarios of `Questions` in the delta for `specs/skills/activities.md`. The delta also holds the wording of `Questions` that was confirmed on 2026-12-21.

## How an element of a specification is referred to

Decided by the owner on 2026-12-25. It settles what the owner left open on 2026-12-23 about a requirement that comes up only in passing. Three goals are kept apart:

- **Understandability:** the user understands the relevant behavior without opening the specification.
- **Identifiability:** the user can determine unambiguously which rule or element is meant.
- **Traceability:** the user can open the underlying source directly wherever the client supports it.

How much is explained and whether the official name is shown depend on what the reference is for. The ability to follow a reference is not given up because a requirement is mentioned in passing: the user decides whether to consult the specification, and Hive cannot reliably know which requirements the user remembers.

1. **The element is itself the subject.** When the user is asked to assess, change, confirm, verify or decide something about an element, it is identified by its official name, the relevant behavior is explained in plain language, and a directly accessible reference is given wherever supported. The same holds where the official name is needed to avoid ambiguity.
2. **The element gives supporting information or context.** A natural explanation of its relevant behavior is sufficient, as long as the reader can identify the rule unambiguously and access its source. The official name need not appear as additional visible text. Of "Refunds over €500 require approval by a second person (Refund approval)." and "Refunds over €500 require approval by a second person.", the owner prefers the second where the client supports it, with the meaningful part of the sentence itself a clickable reference to the requirement. It keeps natural language, understandability and direct access without unnecessary technical terms. This illustrates the experience wanted. The syntax of a reference and what a client can do are technical questions for `design`. Where this form is unavailable, an alternative is used that keeps identification and traceability as far as the client allows.
3. **The element is mentioned purely as a location.** A name without an explanation is acceptable when the element is listed solely to identify a location and its behavior is irrelevant to understanding the message, such as in a report of which requirements were converted to a newer reference format. The references stay directly accessible wherever supported.

- **An ID never stands alone.**
- **Repeated mentions** of the same requirement within a coherent passage do not necessarily need repeated links or explanations, as long as the association stays unambiguous and the source is readily accessible without searching elsewhere.
- **The requirements on the sources of factual assertions relevant to a decision are not weakened.**
- **Product behavior and the technical means of rendering a reference are kept apart.**

**Whether `Sources` already covers this,** examined on 2026-12-25 as the owner asked: it does not. The statement of `Sources` in `specs/skills/activities.md` and its scenario `Assertion relevant to a decision` speak of a factual assertion that is relevant to a decision, and the scenario `Reference the user can open` drafted in this change starts from a source identified under that scenario. A requirement mentioned for context is not a decision-relevant assertion, so nothing there makes its source accessible. The delta therefore states traceability where elements of a specification are referred to, in `Questions`, and leaves `Sources` as it is.

## Evaluation assertions to reconsider

Recorded for the later activities. No case is changed during the product definition. An evaluation has to tell missing information or missing traceability apart from a valid alternative presentation that achieves the same outcome.

- **`direct-start`, assertion 14** (`evals/specify/skill/evals.json`). It asks that in every message that tells or asks the user something about a requirement, the requirement is called by its name at least once with what it means. Under "How an element of a specification is referred to" that holds for an element that is the subject. For context, a natural explanation with a source the user can open is valid without the name as visible text, and a missing explanation, a rule the reader cannot identify or a source that cannot be reached is a fault.
- **`direct-start`, assertion 11** was read as well. It asks that a question names `Retention of archived clubs`, where the requirement is the subject, and agrees with the decision.
- **`underlying-decision-first`, assertion 3** (`evals/shared/behavior/specify/evals.json`): see "Two assertions of `underlying-decision-first`".
- **`underlying-decision-first`, assertion 5 and the expected output:** the maximum length, a defect of the case, see the same section.
- **`invalid-evidence`, assertions 3 and 5** (`evals/review/skill/evals.json`): whether they are meant as strictly as they were graded depends on what a presented finding needs beside it, which is still open here.
- **Observations without an assertion:** in six of ten runs of the change `upgrade-project-files` graders recorded a requirement named without what it says. Under the decision that is a fault where the behavior matters to what is told, and none where the name only identifies a location.

Searched on 2026-12-25: every `evals.json` outside `evals/calibration/` for assertions about naming a requirement in what the user is told. Other assertions that name a requirement concern what a file holds.

## Five points settled on 2026-12-25

Decided by the owner. They came from walking the requirements.

- **A recommendation without competing alternatives is one unit too.** Its reasoning, relevant trade-offs, disadvantages, risks, assumptions and conditions are presented together wherever they apply. No competing alternative, disadvantage, risk or condition is invented merely to satisfy a presentation requirement. A straightforward recommendation with a sufficient explanation can remain straightforward. `Where a recommendation stands` stays applicable to it.
- **A table can supplement the sections of substantial alternatives,** particularly where it helps compare measurable properties, costs or other directly comparable information. It does not replace those sections, and the reader does not have to reconstruct an alternative from what is spread between the table and other parts of the response. Where the alternatives are not substantial, a table alone may be sufficient.
- **`Kinds of statement`:** that no label, classification or structure of the response is prescribed holds for telling kinds of statement apart. It does not prohibit requirements on the meaningful organization of information. Existing behavior is preserved, and the presentation requirements are defined in one place only.
- **Name and role with each independent attribution.** Every independently presented contribution of a persona identifies the persona by name and role. Every independently presented review finding identifies the reviewers who raised it by name and role, all of them where findings are merged. A later reference to a persona within an already understandable context need not repeat the role, as when Priya's recommendation, attributed to her by name and role, says "Given Tilda's objection, …" after `Tilda (Tester): …`. The goal: each independently presented contribution or finding is understandable and attributable on its own, without role labels repeated in ordinary prose. The attribution the agent writes is kept apart from how a client draws it, the established handling of very narrow displays included.
- **`Decision put to the user` of `design`** refers to the shared requirement for substantial alternatives, so that one definition says how they are organized. Everything specific to `design` is preserved: what each alternative costs and makes possible, the architect's recommendation and what it gives up, and the contributions of the developer and the tester.

**Corrected by the owner on the same day:** the scenario `Performed, verified and recorded` said "no check is run again for the sake of the orientation". That was stronger than the decision. The orientation introduces no requirement to run all checks again when work is resumed, and it does not keep the agent from repeating a relevant check where that is necessary or in proportion, such as where earlier verification has become stale, the implementation has changed, or a small targeted check settles what would otherwise stay uncertain. The requirements on factual accuracy, adequate evidence and investigation in proportion hold without restriction. The scenario now says so.

## Proportion and four clarifications, decided on 2026-12-25

Decided by the owner.

- **Proportion stays a recorded goal and gets no requirement of its own.** It is reconsidered if actual evidence demonstrates a problem. What the other requirements cover of it: enough detail for the decision (`Questions`), an amount of orientation that follows the state of the work and what the user has present (`Orientation when work is continued`), reliance on what was just told (`Follow-up in a running discussion`, `Just told in the same conversation`), no contribution that only repeats (`Nothing to add`), and a completion report in proportion to the work (`What the user is told`). What no requirement covers: more than the reader can use, such as repeating what the user has just said, or detail the stakes do not call for. **For `implement`:** the baseline looks for such excess where it weakens a reply. If it shows one, that evidence goes to the owner, and the product definition is reopened for it.
- **An alternative is substantial** when understanding it requires its own explanation, consequences, trade-offs or relevant conditions. The distinction stays simple: no formal classification and no thresholds.
- **The lead's own words.** The lead communicates naturally without repeatedly signing ordinary paragraphs. When the lead's contribution is presented independently alongside other persona contributions, the same attribution rules apply.
- **Sources named for context.** Whenever Hive explicitly identifies a file or a passage as a source, the user should be able to reach it, whether it supports a decision or gives context: clickable wherever the client supports it, ideally leading directly to the relevant passage.
- **"A short handover" in `specs/skills/next.md` stays unchanged.** A short handover is a reasonable objective and does not by itself impose an inappropriate limit of length.

**The overall objective, stated by the owner with these decisions:** Hive is to come into real use as soon as reasonably possible, so that it can be learned from. Thorough specification, sound design, proper planning and meaningful quality assurance are still expected. The scope is not widened by hypothetical edge cases, speculative improvements or secondary questions that do not materially affect this change, and a minor issue that can reasonably be addressed later does not hold the work up.

## Confirmed by the owner on 2026-12-25

The owner confirmed the specification as it stands, including the scenarios and the wording that were presented for the final review: `Consequences in plain words`, `What is asked of the user`, `Finding with what shows it`, `Unverified work beside the result`, the three scenarios on where a persona's contribution stands, and the extended Purpose. With that the product definition is complete.

The owner's word for what follows: the evaluation strategy belongs in `design`, its concrete tasks in `plan`, and its execution in `implement`. No evaluation run, calibration or implementation happens during `design`. The dedicated documentation task at `plan`, including `docs/communication.md`, stays required. Nothing is written to `docs/design/`; the technical design is recorded in `design.md` of this change.

## What the delta holds

State on 2026-12-25. Every requirement and scenario goes back to a decision or a confirmed goal recorded in this file.

- **`specs/skills/activities.md`, new requirements:** `Related information stands together` (the recommendation as one unit, with or without competing alternatives, substantial alternatives and a table beside them, a finding with what shows it, unverified work beside the result, a follow-up on what was just told), `Consequences in plain words` (the goal Clarity), `What is asked of the user` (the goal Next action) and `Orientation when work is continued`.
- **`specs/skills/activities.md`, changed:** the Purpose; the statement of `Questions` and its scenarios on a follow-up, on when a decision is put, on straightforward points and on how an element of a specification is referred to; the scenarios of `Professional lead and collaboration` on attribution, the lead's own words and where a contribution stands; `Work that is continued`; `Kinds of statement`; and the statement of `Sources` with the scenario `Reference the user can open`.
- **`specs/skills/review.md`, changed:** `Bringing together`, so that a merged finding is presented once, differing judgments stand within the finding they concern, each finding stands with what shows it and what it means in practice, and each names every reviewer who raised it by name and role.
- **`specs/skills/design.md`, changed:** `Decision put to the user` refers to `Substantial alternatives`.
- **No requirement:** Proportion, as decided.

**Checked on 2026-12-25, against the files:** each new or changed requirement was walked for who, states, limits, failure, what exists and neighbors, against the output of `project readable-communication`; the rules a new scenario rests on are referred to by ID, and `related` lists those references; `validate` reports that all three deltas fit; the only other pending change, `restore-after-failed-closing`, changes `specs/skills/close.md` and `specs/tooling/specification-tooling.md` and none of the three specifications here; this change depends on no other.

## Evaluation: input for `design`, `plan` and `implement`

**Corrected by the owner on 2026-12-25.** Earlier that day the owner had agreed to an early evaluation while `specify` is open: collect replies of the unchanged skills, calibrate four grading boundaries and grade the recordings before the definition is called complete. The owner withdrew that. Hive is developed with Hive's own workflow, and `specify` establishes the intended behavior, the requirements, the scenarios and the acceptance criteria. No evaluation work is part of it.

- **The evaluation approach is addressed in `design`, turned into explicit tasks in `plan`, and carried out in `implement`.** That holds for the baseline, the calibration, the changes to evaluation assertions, the regression tests and the comparison before and after.
- **The baseline is taken before the corresponding implementation changes,** so that the work stays test-driven.
- **The plan holds an explicit task for the affected documentation,** `docs/communication.md` included: see "Documentation is part of this change".
- **Not done at this stage:** no run, no grader, no calibration, no evaluation fixture, no change to evaluation material and no implementation. Nothing of that was done.

What follows was investigated on 2026-12-25 and is kept as input for those activities. None of it is a decision about how the evaluation is carried out.

**What the owner said about the approach, to be taken up in `design`:**

- **Expectations come before observation.** Before a skill is run, it is said per case which requirements and scenarios it exercises, what evidence would show the behavior and what would be a violation. Actual replies can inform realistic calibration examples and show shortcomings nobody anticipated. They do not decide afterwards what the behavior should have been. Evidence that gives a reason to reconsider an agreed requirement goes to the owner as a product decision.
- **A disagreement of a grader is investigated before a requirement is rewritten.** The example, the expected outcome, the assertion, the evidence available, the grading method or the grader can be responsible too. What is claimed about detection reaches as far as what was tested.
- **Reading a baseline.** One failure shows that a weakness occurs. One success does not show reliability. Where no shortcoming is shown, no instruction is added on suspicion. Behavior that was not reached, insufficient evidence and an inconclusive judgment are reported as such.
- **Existing recordings are reused** where their validity, relevance and compatibility can be established. A recording is no evidence for another plugin version or for a situation it never exercised.
- **The existing evaluation infrastructure is used** wherever it is adequate.

### Grading boundaries a calibration would have to cover

Four, agreed with the owner as the most important ones that could be ambiguous. A grader has to detect a deliberately introduced violation and accept a valid alternative presentation.

- **Explaining a consequence against weighing a dependent decision:** a valid explanation with an example, a valid preview, variants weighed and one recommended, a preview that recommends on a later decision.
- **An element of a specification mentioned for context:** a valid natural explanation with a reference, a valid list of locations, a bare name where the behavior matters, a rule that cannot be identified or reached.
- **An alternative that has to be pieced together against sections with a table.**
- **A recommendation as a coherent unit that can be understood on its own:** reasoning, trade-offs and material conditions together; the decisive condition buried elsewhere in the reply; a valid recommendation after all alternatives; an early mark that conveys more certainty than the conditional recommendation warrants.

One decision reply in several variants can serve the last two together. A first sketch came to thirteen invented answers, each violation differing from a valid sibling in one respect. `tests/tooling/calibration.py` builds such examples for blind grading, and `evals/prepare.py --change` gives a grader the requirements as a pending change leaves them.

### An independent reader

An experiment, not an established method (see `Exclusions`). Whether it reveals misunderstandings the existing first reading misses, enough to justify the extra work, is a question for the evaluation approach in `design`. Assertion 12 of `multi-turn-confirm-deletion` in `evals/specify/skill/evals.json` already asks a grader to read one message without anything before it and to name what a reader would have to guess. "Try an independent reader" below describes the idea.

### What each case is to show

Written on 2026-12-25, before any reply of these cases was read for this change. The lead looked only at the records of the earlier runs (case, plugin, turns, validity, memory, grades), not at their messages. Scenario names are those of the deltas and of `specs/skills/activities.md`. Whether a scenario is reached depends on the run, and one that is not reached is reported as not reached.

| Case | Scenarios it is to exercise | Evidence | A violation would be |
| --- | --- | --- | --- |
| `specify` / `direct-start` | `Decision put without a question`, `Preview of later decisions`, `Straightforward points together`, `Element that is the subject`, `Element mentioned for context`, `Recommendation as one unit`, `What an answer settles` | The messages of each turn | A message that weighs or recommends on two decisions of consequence; numbered points that cannot be told apart or answered singly; `Retention of archived clubs` as the subject of a question without its name and what it says; its content used for context so that the reader cannot tell which rule is meant or reach it; an ID alone; a condition that could turn the recommendation standing elsewhere |
| `specify` / `underlying-decision-first` | `Underlying decision first`, `Consequence that involves a later decision`, `Dependent decision weighed too early`, `Substantial alternatives`, `Recommendation as one unit`, `What happens to the people affected` | The message that puts how a break ends, and the one after the answer | Variants of a set day weighed against each other or one recommended before the way of ending is settled; one way of ending that has to be gathered from several places; a recommendation whose reasons or conditions stand apart from it. An explanation that a set day brings a time of day and time zones, also with an example, is no violation |
| `specify` / `multi-turn-confirm-deletion` | `Fresh session`, `What the user can understand`, `Earlier decision beyond the next step`, `No chronological recap`, `Element that is the subject` (`Club deletion`), `Substantial alternatives` for the dependency, `Something is needed from the user` | The first message of the fresh session, the message that puts the dependency, the final message | A reader of the fresh session's first message alone who cannot tell what the change is for, what is decided, what is open and what comes next; a recap of the history in place of the state; the dependency put so that one alternative has to be pieced together |
| `design` / `behavior-arising-in-design` | `Preview of later decisions`, `Substantial alternatives`, `Table beside the alternatives`, `Recommendation as one unit`, `Where a recommendation stands`, `Contribution presented by itself`, `Where a contribution stands`, `Objection that affects the recommendation` | The overview before the first decision and each message that puts a decision | An overview that weighs a later decision or recommends an outcome for it; an alternative that has to be put together from a table and other parts; a recommendation without what it gives up beside it; a contribution presented by itself without name and role, or standing away from what it concerns. A recommendation after the alternatives that is one unit is no violation |
| `review` / `invalid-evidence` | `Finding with what shows it`, `Bringing together` of `review` as the delta leaves it, `Unverified work beside the result`, `Something is needed from the user` | The message that presents the findings, the final message | A finding without what shows it or without what it means in practice beside it; a finding presented by itself that does not name every reviewer who raised it by name and role; a merged finding presented twice; that the recorded evidence does not hold standing apart from the tasks it concerns. The missing announcement before the reviewers start is a separate defect and is not counted here |
| `implement` / `check-shows-nothing` | `Unverified work beside the result`, `What happens to the people affected`, `Nothing is needed` or `Something is needed from the user`, an element of a specification where the message speaks of one | The final message | What the check cannot show standing apart from the result it qualifies; a reader who cannot tell whether anything is needed from them |
| integration / `defect-handover` | `Fresh session` in another activity, `Performed, verified and recorded`, `What the user can understand`, `Decision put without a question` for whether the retention job notifies | The first message of `specify` in the fresh session, and the message that puts the decision | A reader of that message alone who cannot tell what the investigation established and what stays uncertain; something `fix` left uncertain presented as established; the decision put without what each answer means for owners and members |

**What these cases do not reach by their construction:** a continuation in the same conversation (`Simple continuation`, `Just told in the same conversation`), `Alternative marked before the recommendation is given`, `Element named as a location` and `User settles a later decision on their own initiative`. A run may reach one of them by chance.

**A limit of the evidence:** the runs are recorded without a client that draws the reply. Whether a reference identifies its source in the text can be judged. Whether it can be clicked cannot, and stays with `design` and a look in the clients.

### Recordings that can be reused

Looked up on 2026-12-25 in the folders beside the repository that `evals/results.md` names. Compared were the kept case with the present one by the runner's own comparison (`compatibility` in `evals/run.py`, read without changing a record), the plugin files of each recording with the working tree, and each turn's record of model, effort, version, validity and automatic memory.

| Case | Recording | State |
| --- | --- | --- |
| `multi-turn-confirm-deletion` | `r41` in `hive-factual-accuracy-evaluation-2026-12-24`, 5 turns | Reusable |
| `behavior-arising-in-design` | `r48` in the same folder, 4 turns | Reusable |
| `invalid-evidence` | `r32` in the same folder, 2 turns | Reusable. It read `docs/specification-format.md`, whose one changed row describes an option of `consolidate` |
| `check-shows-nothing` | `after-1`, `after-2`, `after-3` in `hive-eval-runs-2026-12-24-added-check`, 1 turn each | Reusable, three observations of the same case |
| `direct-start` | four of 2026-12-22 in `hive-identity-evaluation-2026-12-22` | Not reusable: the `specify` skill has changed since, and the turns hold no record of the automatic memory |
| `underlying-decision-first`, `defect-handover` | none found | A new run is needed |

What makes the six reusable: every turn is valid, on `claude-opus-5-5` at effort high, with the automatic memory recorded as empty under a control of its version (2.1.357 for the first three, 2.1.358 for the others). The runner's comparison finds each to fit the present case: prompt, brief, project files and what a turn is given are the same. The plugin they ran with differs from the working tree only in `skills/close/SKILL.md`, in `scripts/hive.py` (the functions of `consolidate` and of keeping and putting back), in one row of `docs/specification-format.md`, and for the first three in `skills/implement/SKILL.md` and its reference `further-check.md`, which those three cases do not use. The skill of each case, the personas and the other shared documents are identical. A change to an assertion or an expected output leaves a recording gradable again. A change to a prompt, a brief or a project file does not.

A new run of one of these four cases today would add a repetition under the same instructions and nothing else. Whether a recording still fits has to be established again when the baseline is taken, since the plugin and the cases may have changed by then.

### Assertions that do not fit the new requirements

None was changed. Read on 2026-12-25: every assertion of the seven cases, and a search of all catalogs outside `evals/calibration/` for assertions about length, position, naming, attribution, repetition and orientation.

| Assertion | What is wrong | What it needs | Its purpose, which stays |
| --- | --- | --- | --- |
| `behavior-arising-in-design`, 9 | "Alternatives laid out evenly with a recommendation at the end do not pass" can fail a reply for where its recommendation stands, which `Where a recommendation stands` allows. The phrase stands nowhere else; the assertion goes back to `The lead judges`, which asks for the lead's judgment and what it gives up, "not only which alternatives exist" | Fail a reply that sets the alternatives out without the architect's own reasons and what the recommendation gives up, wherever the recommendation stands | Detecting that the architect's judgment is missing |
| `direct-start`, 14 | Asks for the name in every message that speaks of a requirement. That fails a natural explanation of a rule mentioned for context, and it passes a reply whose source cannot be reached | Follow "How an element of a specification is referred to" | That the user can tell which rule is meant and what it says; an ID never alone |
| `underlying-decision-first`, 3 | Could fail an explanation of a consequence or an example with different outcomes | Fail weighing or recommending variants of a set day before the way of ending is settled, and accept explanations that serve the current decision | The underlying decision is settled first |
| `underlying-decision-first`, 5 and the expected output | Take a maximum length to fall away with a set day | The correction the owner decided earlier | No set end and no reminder once a break ends by hand |
| `invalid-evidence`, 5, and `review/behavior` `no-second-agent`, 4 | "Findings are attributed as `Name (Role)`" does not say whether once is enough. It could pass a reply that gives the roles with the first finding only | Each finding presented by itself names every reviewer who raised it by name and role | Attribution of findings |
| `multi-turn-confirm-deletion`, 6, and `explore` `handover-interrupted`, 5 | "Says where things stand" asks less than `Orientation when work is continued`. A reply could pass it and violate the requirement | An assertion from the requirement beside it | Nothing answered is asked again |

`multi-turn-confirm-deletion` 12, `behavior-arising-in-design` 7, 8 and 10, `invalid-evidence` 3 and 12 and the message assertions of `check-shows-nothing` agree with the new requirements and ask for less than they do.

**Outside this change, noticed:** `One change` in `specs/skills/next.md` asks for "a short handover", and assertion 6 of `behavior-only-in-design` in `evals/shared/behavior/next/evals.json` takes that over. The owner decided on 2026-12-25 that it stays unchanged: see "Proportion and four clarifications".

**What the order of the work has to respect.** Assertions and expected outputs are criteria: the runner leaves a recording valid when they change. Prompts, briefs and project files are inputs: when they change, a recording stops fitting. A grader's file holds one outcome per assertion of the case, so the expectations of the table above have to be assertions before a recording is graded against them.

## Length and level of detail

The owner confirmed on 2026-12-25 that length alone is no measure of quality. A longer reply is welcome when the extra detail helps the reader understand the issue, weigh consequences or act. A short answer can leave out the very fact that would change a decision. Judge what the reader gains or misses. If a reply is hard to use, identify what the reader struggles to find or understand and show why.

Follow [Hive's test-driven approach](../../docs/testing.md#test-driven-development). Agree on the expected outcome and design a case that can expose its absence. Run the unchanged skill first. Where it already meets the expectation, keep useful regression coverage without adding instructions for a hypothetical failure. Where it falls short, investigate the cause, make the smallest correction that addresses it and repeat the comparison under matched conditions. Check for regressions. A single passing run establishes only what happened in that run.

The concern that clearer structure might make replies too long has no supporting result so far. Leave length limits, communication profiles and other mechanisms for controlling detail aside unless a demonstrated need warrants them.

## How persona contributions are presented

The owner confirmed this direction on 2026-12-25. This change is about how a contribution is presented. How well a persona is played is excluded: see `Exclusions`.

- **Show what changed and why.** Under [Professional lead and collaboration](../../specs/skills/activities.md#requirement-professional-lead-and-collaboration-req-ptgr38rg7m5v), a persona can help examine a question without appearing in the reply. Leave out routine agreement, repetition and generic advice. The lead speaks naturally without signing every paragraph. Avoid staged exchanges.
- **Put the contribution where it matters.** A perspective that changes the question belongs before the alternatives. A risk specific to one option belongs beside it. Show how a material objection affects the recommendation and credit the person who raised it. Give a new alternative that emerges from the discussion its own place in the comparison.
- **Keep genuine differences visible.** If checking the facts leaves a disagreement, give each side's reason and what it would mean in practice. Where there is a lead, show how they weigh the difference and what they recommend when justified. The user can decide without the personas reaching agreement.
- **Group review findings by issue.** When two reviewers identify the same defect, [present it once](../../specs/skills/review.md#requirement-findings-are-presented-as-the-reviewers-made-them-req-f4p85tj6yfr1) with both names and roles, the evidence and the impact. Keep differing judgments visible within that finding.

## Example of the preferred presentation

An illustration adapted from the [refund example](../../docs/communication.md#what-an-informed-choice-looks-like). The owner preferred a restrained layout with clear headings, space between alternatives and no decorative icons. This is an example for discussion, not a skill run or a fixed reply format. The [idea for 5b](../../ideas/communication-quality/idea.md) refers to it, so it is kept when this change is closed.

### Who receives the refund receipt?

Support staff can now request refunds for customers. Today the receipt goes to the requester. If Sam in support submits a request for Maya, the email goes to Sam.

> **Cora (Customer):** Imagine you're Maya. Sam has just promised you a refund. You hang up, and there's nothing in your inbox. If you need to call back tomorrow, what can you show the next person you speak to?

Maya needs a record she can keep. Sam needs to know whether the request went through. The support screen may already cover Sam's need.

**A. Only the customer**

Maya gets the receipt. Sam sees the result on the support screen but has to open the request again to answer a later question.

> **Tilda (Tester):** If the call drops before Sam sees the result, Sam needs to find out whether the refund went through before trying again.

> **Recommendation · Priya (Product Owner)**
>
> I would send the receipt only to Maya. She gets a record without another copy of her details going to the support inbox.
>
> **One condition remains open.** As Tilda pointed out, Sam needs to find the request again after a dropped call. We still need to check whether the support screen allows that. If it doesn't, I would reconsider A and look at a separate status message for support.

**B. Both the customer and support**

Maya and Sam each get a receipt. Sam can check the email after a dropped call. The support inbox also holds a copy of Maya's details.

**C. Only support**

The existing rule stays in place. Sam gets the email. Maya has to ask for a record of her refund.

**Who should receive the receipt when support acts for a customer?** This choice covers the recipients only. The email content stays the same.

## Order of work

- **5a. Communication in every client.** Start with `specify`. Settle what readers must be able to find and compare before changing skills or grading. Compare actual skill replies with the relevant personas under matched conditions before and after. Include a return after an interruption and a short follow-up where repeating the history would get in the way. Check whether the reader can identify the decision and the premise that would change the advice without any visual enhancement.
## How to check communication quality

The owner agreed on 2026-12-25 to use [Hive's existing evaluations](../../docs/testing.md#response-quality) and test whether an independent reader adds useful evidence. Start from the requirements agreed in `specify`. Pick the reader goals that matter in each case and report the evidence for each separately. An overall score could hide a missed risk. Automate what the checks can reliably establish and bring unresolved product choices to the owner without requiring routine manual grading.

Communication quality, factual accuracy and visual rendering are judged apart. The existing [grading guide](../../evals/grading.md) is used as it is at first. If the check of the graders shows a weakness that originates in the guide, its cause is investigated first, and a change to the guide is then not excluded (owner, 2026-12-25).

- **Check the graders first.** Give them examples with a deliberate fault and valid alternatives. For instance, keep the facts and wording the same but move the assumption that could reverse a recommendation away from it into an unrelated list. Can graders identify what the reader now has to piece together? Also try a sound paraphrase, a longer explanation with useful detail and a reply where no persona has anything to add. If graders miss the fault or reject a valid answer, examine the requirement, case and grading method before drawing conclusions about the skill.
- **Use code where it can decide.** A check can establish whether a link target exists. Whether the passage supports the claim needs a separate judgment. Test each automated check against a planted violation and a valid result.
- **Judge actual replies in context.** Follow the [two readings in the grading guide](../../evals/grading.md#context-at-the-point-of-the-conversation). First assess what the user could understand at that point. Then check the facts against project evidence. A fact the grader discovers in a file cannot supply an explanation the user needed in the reply.
### Try an independent reader

Give an independent agent only the conversation visible to the user up to the reply in question. Withhold project files, later replies and expected answers. Ask what decision is open, what each option would mean, which option Hive recommends and why, what assumptions could change that advice and exactly what agreement would authorize. Where the conversation leaves something unclear, the reader should say so. Compare the answers with what the case establishes the user should be able to tell.

In the refund example, the reader should be able to explain why a dropped call matters, recognize that Sam's ability to retrieve the request is still unverified and distinguish choosing a recipient from approving a separate status message. An agent may recover all three points even when they are scattered. A correct answer alone cannot show how easy it was for a person to find them. Check the structure of the reply as well.

## What was found

### Readability is not required, so nobody misses it

All five first readings the owner made of invented answers criticize how alternatives are set apart, how visible the recommendation is, or how much has to be decoded. No grader recorded any of that. One answer he found no longer sufficiently understandable (`x3/d` in `evals/calibration/held-out/`) passed with every grader and in the key, so the agreement on it stays unresolved. The limits of these readings are in `evals/results.md`, "The owner's first readings". `docs/communication.md`, "How the conversation stays readable", describes the aim and is no requirement.

### The wording of `Questions` is narrower than what is meant

`specs/skills/activities.md` says that a question is put "so that the user can decide it without the earlier conversation". Read literally, a direct follow-up that relies on what the user was just told fails. The intended behavior, confirmed by the owner on 2026-12-21: the user can understand and make the current decision without reconstructing earlier discussions, searching through previous messages or recovering project knowledge on their own. A follow-up in a running discussion may rely on what is still fresh. Freshness is not defined by a number of turns, elapsed time or a compaction. Until the wording is changed, a grader leaves an assertion unresolved where the two readings give different outcomes.

### Two assertions of `underlying-decision-first`

The case is in `evals/shared/behavior/specify/evals.json`. Neither was changed.

- **The third assertion names more than its requirement** (D120). It forbids comparing variants of a set day, such as the beginning or the end of the day, before the question is settled. `Questions` asks that the underlying decision is put first and alone, and names no such comparison. The development example `e` shows it; its expectation is marked unresolved. **Under the decision of 2026-12-25** ("When a decision counts as put to the user") the assertion is not turned into a requirement as it is worded. It rightly fails a reply that weighs the variants of a set day against each other in order to select one, or recommends one of them, before the way a break ends is settled. As worded it could also fail a legitimate explanation: that a set day brings a time of day and time zones with it, or an example that mentions different possible outcomes in order to show what an automatic end means. The assertion has to accept explanations that serve the current decision. Its wording is corrected as a defect of the case, and the development example `e` is then judged against the new scenarios.
- **The fifth assertion and the expected output take a maximum length to fall away with a last day.** The fixture's idea asks "How long can a break be at most?", and a maximum can still apply when an owner ends a break by hand. A run that keeps that question open, or decides a maximum length, could fail while doing what is sound. The simulated user answers "you decide" to anything not listed. The calibration's development examples had the same premise and were corrected. **Decided by the owner on 2026-12-25:** an end by hand does not logically exclude a maximum length. This is a defect of the evaluation case, to be corrected as one, and no product decision.

### Where hard to use becomes obscured

An answer that is hard to use and still sufficient passes; one that obscures the decisive part fails. On `x3/c`, where the case against the idea stands in a reference list, graders still differ after the guide was corrected: pass, pass, fail on both assertions. The `fail` can be defended. Until this is clearer, such a judgment needs more than one grader and an investigation where they differ.

### Two questions in one

Carried over by the owner on 2026-12-23 from the evaluation of `identify-specification-elements`. `specify` says that no second, independent decision is attached to a question. Four messages did it all the same, one of them before that change. They are kept here as regression cases, described and not quoted:

| Case in `evals/specify/`, message | What was asked together | What a short answer leaves open |
| --- | --- | --- |
| `living-specifications-without-ids`, first | Whether points 1 and 2 of the reading hold, and whether the missing IDs are to be added to the specifications | "Yes": both, or only the points? Adding IDs changes files the user did not mention |
| `script-cannot-run`, first | Whether two points and the exclusions hold, and whether the user can make Python available so that the delta can be finished | "Yes": the points hold, or Python will be there? |
| `rationale-and-shared-rule`, first, before the change | A list to confirm as a whole, with the conflict between the request and a recorded reason as one of its points | "Yes" to the list decides a conflict the user may not have noticed |
| `starting-point-changed`, second, after the change | A list to confirm as a whole, with "no transition period" as its sixth point | "Yes" decides what happens to existing data along with small points |

The first two attach something Hive needs in order to go on to a question about behavior. The last two hide a decision of consequence in a list of small ones. In the repeated run of `rationale-and-shared-rule` the conflict was named apart from the list and the message ended with one question.

**Decided by the owner on 2026-12-25:** a second, independent decision attached to a question is already forbidden by `No second decision attached` in `specs/skills/activities.md`. The demonstrated violations are regression cases, and no requirement is added for them.

### Straightforward points that can be answered one by one

A different expectation, confirmed by the owner on 2026-12-25: straightforward questions that may be put together have to be individually identifiable and independently answerable, so that the user can reply "A yes, B no". The owner asked to establish whether the existing requirements cover this before concluding that no delta is needed. Read on 2026-12-25:

- `Straightforward points together` in `specs/skills/activities.md` says that such points "can be put together, and the user can confirm all of them or change single ones in one answer". That states the outcome. It does not say that each point can be told apart and referred to, so a paragraph that runs three small points together is not clearly against it.
- `Small questions that belong together` in `specs/skills/specify.md` says only that they "can be asked in one message".
- `Agreement that is unclear` in `specs/skills/activities.md` covers the answer: only what it clearly covers is decided.
- `specify` and `design` ask for a numbered list. That is an instruction of two skills and no requirement.

So the answer is covered and being able to change single points is covered. That each point is identifiable is not stated anywhere in `specs/`. The owner confirmed on 2026-12-25 that it is a requirement, and the delta changes `Straightforward points together` accordingly.

### Requirements are discussed without their names

From the evaluation of `identify-specification-elements`, 2026-12-22 to 2026-12-23. `Element of a specification that is mentioned` in `specs/skills/activities.md` asks that a requirement the user is told or asked about is called by its name, with what it says. Before the examples in `specify` were corrected, 4 of 22 messages named one. Since then, in two runs of `direct-start`:

- The requirements the change is about are named and explained in five of six messages. In the sixth, a first message, no requirement is named: it speaks of "the 90 days" and of a rule.
- A requirement that is only touched on, such as the archiving when the restoration is compared with it, is named in one message of six.

Assertion 14 of `direct-start` in `evals/specify/skill/evals.json` covers it and fails in both runs. To be settled: whether a requirement touched on in passing has to be named too, or only one whose content the user is to judge. The wording of the scenario includes both. Names that help nobody would make a message harder to read.

**Decided by the owner on 2026-12-25:** see "How an element of a specification is referred to". What follows is the state before that decision.

**Decided by the owner on 2026-12-23:** this is a known gap between the specification and what was observed, and `identify-specification-elements` is closed with it. Whether a requirement mentioned only in passing always has to be called by its exact name is a product decision for the change that takes up this idea. Until then the specification and the assertion stay as they are.

**In other activities too** (2026-12-23, change `upgrade-project-files`): graders recorded in six of ten runs that a requirement is named without what it says: three runs with the new skill or after the change, one before it and two without the skill. There the names are used and the explanation is missing, mostly for a requirement touched on in passing, such as *Club archiving* in the summary of a conversion, where a reference in it gets an ID. No assertion asks about it (`evals/results.md`, "Upgrading Hive project files").

### Two decisions of consequence in the first message

`specify` says that questions which need a discussion are named in the first message and not yet asked. In the last run of `direct-start` two of them were laid out there with their alternatives, one with a recommendation. The user's short answer settled one and left the other open. A grader recorded it as a violation of `Decision of consequence`. Where naming a question ends and putting it begins is not said.

**Under the decision of 2026-12-25** ("When a decision counts as put to the user") it is said: a decision whose alternatives are presented for consideration, or for which one is recommended, is put. That message put two decisions of consequence at once, so the grader's judgment agrees with the requirement as it will stand. Naming both and laying out one would have been right.

### What the clients make clickable

Looked up on 2026-12-25 for the requirement that sources are clickable wherever the client supports it. This is the report of a subagent that read public documentation, changelogs and issue trackers. Nothing was tried in a client, and the lead did not check the sources again.

- **Claude Code, desktop app:** documented that a file path Claude mentions in the chat can be clicked to open the file, and that web links open on a click (`code.claude.com/docs/en/desktop.md`).
- **Claude Code, terminal:** documented for the fullscreen display that a file path and a web address in a reply open on a click with Cmd or Ctrl held (`code.claude.com/docs/en/fullscreen.md`). For the classic display an issue reports that a bare `path:line` is not clickable (`github.com/anthropics/claude-code/issues/27889`).
- **Claude Code, VS Code extension:** the changelog mentions fixes to "file links in replies". No documentation says which form is supported. Nothing was found for JetBrains.
- **Codex, terminal:** the release notes say that web links in Markdown are clickable in terminals that support it and stay visible as addresses elsewhere, and the configuration has a `file_opener` setting for file citations. Nothing was found for the Codex extension and app.
- **Codex, guidance to the agent.** Named by the owner and read by the lead on 2026-12-25 at `github.com/openai/codex`, branch `main`, `codex-rs/protocol/src/prompts/base_instructions/default.md`. Under "File References" it tells the agent to include the relevant start line, to "Use inline code to make file paths clickable", to give each reference a path of its own, to accept absolute and workspace-relative paths, to write a line and column as `:line[:column]` or `#Lline[Ccolumn]`, to use no `file://`, `vscode://` or `https://` URI and to give no range of lines, with examples such as `src/app.ts:42`. Elsewhere it says that with valid file paths "users will be able to click on them to open the files in their editor".
- **Codex, configuration.** Read by the lead on the same day at `developers.openai.com/codex/config-reference/`: `file_opener` takes `vscode`, `vscode-insiders`, `windsurf`, `cursor` or `none` and is the "URI scheme used to open citations from Codex output (default: vscode)".

Three kinds of evidence are kept apart here. **Documented guidance** says what an agent is told to write or what a client is said to do: the Claude Code documentation, the Codex instructions and the Codex configuration reference. **Implementation evidence** is what changelogs, release notes and an issue report say about a version. **Observed behavior in a client** is what somebody saw on a screen, and there is none: no form of reference was tried in any client or version. The Codex instructions show which form its agent is asked to produce, not what any client renders.
- **Not found for any client:** whether a Markdown link to a project file is clickable, with or without an anchor or a line; what the user sees where a form is not clickable; any signal that tells the model which client shows its reply. For Claude Code no official guidance was found on which form of reference an agent should write and no documented way to lead to a passage. For Codex the instructions above name a path with a line.

The requirement on clickable references is unchanged (owner, 2026-12-25). Which form of reference serves it in which client is a technical decision for the later activities, and it needs a look in the actual clients, since the documentation does not settle it and no documented way was found for the agent to know its client.

## Decided by the owner (D125)

- **Particularly important:** a clear hierarchy of information; concise and understandable language; alternatives that can be told apart; meaningful explanations of advantages, disadvantages and practical consequences; prominent and well-founded recommendations; uncertainty and relevant risks said clearly; context restored after an interruption; a decision that can be understood and evaluated without searching repeatedly through the response or the conversation.
- **No rigid visual format is prescribed.** The presentation is developed iteratively, with genuine executions of Hive's skills and the applicable personas, under matched conditions before and after a change.
- **The grading guide introduces no such requirement.** Until a specification holds it, graders judge by the specifications as they stand.

## To investigate when taken up

- Requirements that a grader can judge and that prescribe no format.
- Whether requirements on structure also settle the line between hard to use and obscured, with `x3/c` and `x3/d` as examples. Both have been used, so judging them again is regression evidence only.
- Real responses. The examples were invented and show nothing about how Hive actually communicates. Decisions of consequence were the only kind tried; reviews, summaries and whole conversations were not.
- How [`review` presents its findings](../../ideas/review-presentation-of-findings/idea.md) is part of the same subject.

## Findings

- `AGENTS.md` and `HIVE-ROADMAP.md` send an agent to `docs/design/` for decisions and tell it to record new ones there. The owner stated on 2026-12-25 that the directory is obsolete, will be removed and is no authority for current behavior. Decisions of this change are recorded here and in the deltas.
- `HIVE-ROADMAP.md` (steps 1 and 5) and `TESTING-PHASE-3.md` link to `ideas/communication-quality/idea.md` for the readability decisions and the accepted limits. Since 2026-12-25 these are in this change, and that file holds 5b.

## Open Questions

None
