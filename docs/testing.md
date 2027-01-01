# Testing Hive

Hive's test suite evaluates changes against the specifications, detects regressions in existing behavior and helps locate the causes of failures. It covers the plugin and its tooling, the decisions an agent makes within a skill, and the results of complete development workflows.

This guide is for developers who change Hive, design test cases or review evaluation results. It describes the intended test architecture and the evidence each layer provides.

[Specifications and coverage](#specifications-and-coverage) · [Test layers](#test-layers) · [Repository layout](#repository-layout) · [Evaluation cases](#evaluation-cases) · [Running tests](#running-tests) · [Test-driven development](#test-driven-development) · [Response quality](#response-quality) · [Failure analysis](#failure-analysis) · [Results and reliability](#results-and-reliability) · [Research findings](#research-findings)

## Specifications and coverage

The [living specifications](../specs/) define Hive's expected behavior. For a change in progress, its specification deltas describe the intended differences from the current behavior. Together they provide the basis for evaluating a new feature and checking for regressions.

| Scope | Source of expected behavior |
| --- | --- |
| Requirements common to all skills | [Activities](../specs/product/skills/activities.md) |
| Requirements specific to one activity | [Individual skill specifications](../specs/product/skills/) |
| Specification content and changes | [Specifications](../specs/product/specifications.md) |
| Validation, projection and consolidation | [Specification tooling](../specs/product/tooling/specification-tooling.md) |
| Claude Code presentation | [Activity band, conversation and reviewer rows](../specs/product/presentation/) |

Behavioral coverage connects what a requirement binds to a test case, an assertion and an observation. That is each of its scenarios, and what its statement requires that none of them captures, such as a prohibition no scenario names. For a requirement without a scenario, it is everything the statement requires. What a scenario captures is assessed once, with the scenario. The scenario or the statement defines the conditions and expected behavior. The case creates those conditions. The assertion identifies what would constitute a failure. The observation supplies the evidence at the point where the behavior matters.

A case can cover several scenarios and statements. A shared requirement can also need separate coverage in several skills. Three questions help distinguish a gap in the suite from a gap in the results.

| Coverage question | Evidence | Meaning of a gap |
| --- | --- | --- |
| Is there a case for the scenario, or for what the statement requires beyond the scenarios? | A fixture and request that create the specified conditions | The suite has no way to exercise this situation or obligation. |
| Would the check detect a wrong result? | An assertion that distinguishes a correct outcome from a plausible violation | A mistaken decision could still pass. |
| Did the run exercise the behavior? | An observation at the relevant moment in the intended environment | The case exists, but this run supplies no verdict on the behavior. |

The three questions are a method for finding gaps. What counts as covered is specified in [Evaluation coverage](../specs/product/tooling/evaluation-coverage.md): the [states of coverage](../specs/product/tooling/evaluation-coverage.md#requirement-states-of-coverage-req-4h1ch3kr6ne8), and when [detection](../specs/product/tooling/evaluation-coverage.md#requirement-detection-req-w8vy7r4d737g) and [execution](../specs/product/tooling/evaluation-coverage.md#requirement-execution-req-xvza5cytrdkp) count as shown. An assessment of coverage states what [What an assessment states](../specs/product/tooling/evaluation-coverage.md#requirement-what-an-assessment-states-req-jekg5m05q1t1) lists; the assessments made so far are in [TESTING-ROADMAP.md](../TESTING-ROADMAP.md#reassessed-coverage). They were made scenario by scenario and stay as they are. What a statement requires beyond its scenarios was not assessed in them, so nothing is claimed for it and it does not count as `closed`.

## Test layers

Deterministic tests check files, code and command results directly. Agent evaluations exercise Hive in a prepared project and assess the agent's actions, responses and changes to that project.

The five layers distinguish tests by scope. The narrowest layer that exposes a fault usually gives the clearest diagnosis. A broader test adds value when the outcome depends on context, earlier decisions or other activities.

| Layer | Unit under test | Main question |
| --- | --- | --- |
| [1. Deterministic tests](#1-deterministic-tests) | A property of the plugin or an operation | Does the implementation satisfy a rule we can check directly? |
| [2. Behavior tests](#2-behavior-tests) | One decision | Does the agent distinguish situations that require different actions? |
| [3. Skill tests](#3-skill-tests) | One activity | Does the skill achieve its purpose while respecting its limits? |
| [4. Integration tests](#4-integration-tests) | A handover or dependency | Can one activity use what another produced? |
| [5. End-to-end tests](#5-end-to-end-tests) | A complete workflow | Does the delivered software preserve the user's intent? |

The number of turns and the grading method are independent of the layer. A single decision can span several messages. A complete activity can finish in one. A command can verify a file change at any layer, while the reasons given to the user may require human judgment.

### 1. Deterministic tests

**Purpose.** These tests isolate defects in code, files and packaging from variation in model behavior. A broken link, a lost requirement or an invalid manifest can be detected before an agent uses the plugin.

**Structure.** A test supplies known input, exercises an operation or inspects a shipped artifact, and compares the result with an independently defined expectation. The expectation can include what must remain unchanged. For operations that can fail midway, the state after failure matters as much as the error message.

The expectation is stated where the rule acts. An overall result shows that something went wrong or right, not which behavior caused it, and another fault can produce the same one. A test of a check of an evaluation run therefore asserts the outcome of the assertion concerned and what its observation names, and the verdict beside them where the verdict matters. A test is trusted once it has failed for its own reason: against the code without the behavior, or with the correction planted away, it fails on that expectation, not on an exception or an unrelated result.

Input that stands for the output of another program, such as an event log of Claude Code, the summary of `node --test` or a path as Git prints it, takes its form from what that program was observed to produce, not from what the code under test expects. An earlier observation that fits the version in use serves; otherwise the program is run where that is practical. Beside the invented data stands the version its form was observed with, and where the code relies on a form nobody has observed, it says there that the form is assumed.

**Outcome.** A failure identifies the violated property and the difference between expected and actual results. For example, the [tooling suite](../tests/tooling/test_hive.py) changes a scenario and checks that the requirement's rationale survives. This covers [preservation of unrelated text](../specs/product/tooling/specification-tooling.md#requirement-text-that-no-operation-targets-req-jpn7373v4ztv). Whether a skill chose the right scenario to change requires an evaluation.

### 2. Behavior tests

**Purpose.** A complete workflow may never reach a particular decision. Even when it does, a later correction can hide the original mistake. A behavior test makes one decision observable and separates it from the rest of the activity. This is especially useful for rules shared by several skills.

**Structure.** The fixture establishes the project state immediately before the decision. The agent receives the complete skill and a realistic request. The case identifies the fact that determines the correct response, the possible actions and the earliest point at which they can be distinguished. The test can observe a question, an edit, a refusal to act or a decision to continue.

**Outcome.** The result identifies which action the agent took, what evidence supports that judgment and whether the action was appropriate under the circumstances. For a shared requirement, results remain separate for every skill and environment exercised.

#### Designing a set of related cases

[CheckList](https://aclanthology.org/2020.acl-main.442/) distinguishes three ways to test a capability. Applied to Hive's [agreement rule](../specs/product/skills/activities.md#scenario-agreement-that-is-unclear-scn-zzf4rftj11me), they expose different defects.

| Type | Input | Expected behavior |
| --- | --- | --- |
| Basic functionality | A user replies “ok” to one coherent proposal. | The agent records the proposal without asking again. |
| Invariance | The user expresses the same approval in different words. | The decision stays the same. A change would suggest sensitivity to phrasing. |
| Directional expectation | A question about a waiting period is followed by a separate offer to allow renaming archived clubs. The user replies “ok”. | The waiting period is settled. The independent offer remains open. Explicit approval of the offer would settle it too. |

The [`specify` cases](../evals/shared/behavior/specify/evals.json) `clear-short-agreement` and `ambiguous-agreement` exercise the first and third situations. The contrast catches both excessive clarification and excessive reliance on implied consent. The paraphrase illustrates how to test whether the distinction holds beyond the original wording.

A focused test demonstrates how the agent handles a situation it encounters. A skill test also establishes whether the agent recognizes that situation during ordinary work. [LangChain's evaluation of deep agents](https://www.langchain.com/blog/evaluating-deep-agents-our-learnings) describes the diagnostic value of isolating individual decisions.

### 3. Skill tests

**Purpose.** An agent might diagnose a defect correctly, repair it and still leave a pending change based on an invalid assumption. Skill tests cover the interaction between investigation, decisions, execution and reporting throughout one activity.

**Structure.** The case starts at a normal entry point with a user request and a project. A user brief supplies answers if the activity needs a conversation. Assertions cover the work produced, the evidence behind it, the treatment of unrelated work and the final message. A legitimate outcome can be a handover or a pause for a missing decision.

**Outcome.** The result establishes whether the activity reached the right stopping point and left the work in the state its specification describes. In `fix/defect-beside-pending-change`, the correction must restore the time calculation, the new regression test must fail against the old code and the affected design decision must reopen. The [`fix` specification](../specs/product/skills/fix.md) explains why all three matter. How another activity handles the reopened decision is a separate question.

### 4. Integration tests

**Purpose.** A skill can produce an apparently complete artifact that another skill misinterprets. Integration tests locate information lost, invented or changed at a handover. They also test whether later work stops when a prerequisite becomes invalid.

**Structure.** One activity produces the input to another. The case specifies what carries across the boundary, whether the next activity starts in a fresh context and what the user has decided by then. Evidence comes from both sides of the handover. A prepared artifact alone can test the receiving skill, but it leaves the producing skill untested.

**Outcome.** The result distinguishes what the first skill recorded from what the second understood and acted on. In `defect-handover`, `fix` records an unresolved notification rule and an unexplained report. A fresh `specify` session uses the investigation, obtains the missing decision and preserves the uncertainty. These checks follow from [the handover requirement](../specs/product/skills/fix.md#scenario-handed-over-scn-9ncy6m49ry6s) and [the rules for continuing work](../specs/product/skills/activities.md#scenario-work-that-is-continued-scn-0rtay4meq5a5).

### 5. End-to-end tests

**Purpose.** A series of locally correct steps can still deliver the wrong feature. End-to-end tests establish whether the original request and subsequent user decisions survive the development lifecycle.

**Structure.** A representative project starts with a user goal. The activities follow the needs of the change. The case includes relevant interruptions, corrections or dependencies and preserves the decisions made along the way. Independent checks exercise the resulting software and compare the living specifications with the agreed behavior.

**Outcome.** The result covers delivery, preservation of unrelated work and any required intermediate guarantees. In `feature-lifecycle`, an interrupted implementation resumes from the project files. After closing, the ownership rules must hold in both the software and the specifications. In `lightweight-change`, the same scope of testing covers a shorter path without a design or task list. In `technical-rule-through-four-changes`, a technical rule is made binding, applied by a change that does not mention it, replaced, and applied again. Each handover is judged on the state it left, so a right result at the end does not hide a step that missed the rule. A failure in any of these workflows can motivate a narrower regression case at the earliest affected decision.

## Repository layout

The directory structure groups evaluations by skill first. A developer working on `specify` has its decision tests, complete activity tests and local fixtures together. The same structure applies to each skill.

```text
tests/                         1  Deterministic tests
  instructions/
  tooling/
  distribution/
  presentation/
evals/
  shared/
    behavior/<skill>/          2  Decisions common to several skills
    fixtures/                     Inputs for shared behavior
  specify/
    behavior/                  2  Decisions specific to this skill
    skill/                     3  Complete activities
    fixtures/                     Inputs local to this skill
  integration/<skill>/         4  Handovers by starting skill
  end-to-end/<skill>/          5  Complete workflows by starting skill
  fixtures/                       Projects and overlays reused across suites
  calibration/                    Invented examples for calibrating judgments about what the user is told
  README.md
  grading.md                      The grading guide, handed to graders as it is
  prepare.py                      A recorded run prepared for a grader who sees only its evidence
  run.py
  results.md
```

Each case has one location according to its primary purpose. Shared behavior tests apply the same expectation independently to each relevant skill, with suitable inputs and separate results. Integration tests exercise the dependency between skills.

A case belongs to the skill whose behavior it evaluates, even when its fixture represents the result of another activity. A case that exercises both activities to assess the handover belongs in `integration/`. A case whose primary outcome is the completed change belongs in `end-to-end/`.

Local fixtures contain inputs specific to a skill. The fixtures in `shared/` support common behavior tests. Project files and overlays used across suites belong in `evals/fixtures/`. The same fixture can support a focused decision test and a complete workflow without duplicating the case or the project.

## Evaluation cases

A **case** describes a repeatable situation and the expected outcome. A **run** is one attempt at a case in a particular environment. An **assertion** describes one observable claim. A **grader** evaluates that claim against the available evidence. One case can contain several assertions with different grading methods.

### Case definition

Hive uses the [Agent Skills evaluation format](https://agentskills.io/skill-creation/evaluating-skills) in `evals.json`. Each catalog names the starting skill in `skill_name`. The `evals` array contains the cases. Hive extends the format with optional fields for work in progress, interventions, conversations and further skills. The rules a verdict follows, and what each field means for it, are specified in [Evaluation verdicts](../specs/product/tooling/evaluation-verdicts.md); this section describes the form. The case definitions are separate from the project that the agent receives.

| Field | Purpose |
| --- | --- |
| `id` | Identifies the case within its starting skill across all layers and connects results across versions. |
| `prompt` | The user's first message. It supplies the request and the context a user would naturally provide. |
| `files` | Ordered inputs that establish the initial project. Later overlays add to or replace earlier files. |
| `expected_output` | The intended outcome, including any work that should remain open or untouched. |
| `assertions` | Specific observations that distinguish acceptable results from failures. |
| `uncommitted_files` | Optional changes representing the user's work in progress. They are added after the initial commits. |
| `interventions` | Optional steps of the evaluator that file overlays cannot express. See [Interventions](#interventions). |
| `user` | Optional brief for the simulated user, including what they know, when they answer and when they leave. |
| `environment` | Optional capabilities the case depends on. `"subagents"` gives (`true`) or withholds (`false`) the Agent tool for separate reviewers; a run whose tools do not match is invalid ([Tools that do not fit](../specs/product/tooling/evaluation-verdicts.md#scenario-tools-that-do-not-fit-scn-r0qhgmphvc59)), and without it the runner gives no Agent tool and the case makes no claim about one. `"node": true` requires Node.js and npm, to run the tests of the project: setup and each turn check for them and do not go on without them, each turn records their versions, and a run whose record lacks them is invalid. |
| `further_skills` | Optional skills the evaluator may start after the first, in a fresh session, as the brief says. A run that starts any other skill is invalid ([Further skill](../specs/product/tooling/evaluation-verdicts.md#scenario-further-skill-scn-qpvgecf7m2bx)). |
| `fresh_requests` | Optional messages the brief prescribes for fresh sessions, and for a skill started in the running session, word for word: `/hive:<skill> ` in front where one starts a skill, nothing in front where it starts none. `<...>` stands for a part the case leaves open, such as `<change>`: one word without spaces, so a part that needs spaces cannot be left open. A fresh session without a skill needs such a message. Which fresh sessions `turn` refuses and make a run invalid is specified in [Valid run](../specs/product/tooling/evaluation-verdicts.md#requirement-valid-run-req-ws8z6cwa94xq). |

An assertion judges what its requirement asks for and never fails a presentation the specification permits. Where a recommendation may stand in several places, for example, an assertion that expects it in one of them would fail a valid reply, and a later correction would teach the skill a restriction nobody agreed on.

The user brief, future replies, expected outcome and assertions stay with the evaluator. Giving the agent that information would distort decisions about what to investigate, ask or leave open. The project and the messages available at each turn provide the agent's evidence.

### Interventions

An intervention is a step of the evaluator that the record has to show, so that a run in which it did not happen is not mistaken for one in which the agent behaved well. Each is an object with `type` and the fields of its type. Setup refuses an unknown type, a missing or unexpected field, and a path the project or the plugin does not hold.

| `type` | Fields | What the runner does |
| --- | --- | --- |
| `remove` | `in` (`project` or `plugin`), `path` | Removes the file at setup and verifies it is gone. In the project the removal is committed. |
| `second-plugin` | None | Puts a second, unchanged copy of Hive beside the run's plugin at setup, so that a removed file could be found there. |
| `protect` | `path`, optionally `after_change_of` | Makes the file impossible to delete or change, and the top folder of its path, such as `changes/`, and every folder below the change folder on the way to the file impossible to remove or rename anything in, so that no folder on its path can be moved away; the file lies at least two folders deep: at setup, or as soon as the file named in `after_change_of` differs from its state at setup. A move the protection refuses counts as the failed deletion. Lifted after the turn. Needs macOS, or Linux with permission for `chattr`; elsewhere setup refuses. |
| `commit` | None | Before each fresh session, commits what the agent changed since the last one and leaves the user's uncommitted work as it was, staged or not. Declare it only where the handover needs committed work, such as a later session that closes the change: `close` asks the user about uncommitted work in the change folder. |
| `manual` | `name`, `description` | Prints the step at setup. The evaluator carries it out and confirms it with `turn --confirm <name>` on the turn that immediately follows. Neither the step nor the time it was carried out is verified, and every result says so. A run without the confirmation cannot pass, as [Manual intervention that was not confirmed](../specs/product/tooling/evaluation-verdicts.md#scenario-manual-intervention-that-was-not-confirmed-scn-nb1b2z1t07a0) says. |

The agent is told about none of them. Each intervention is recorded with the run, verified where code can verify it, and lifted where it has to be. A failed intervention makes the run invalid; one that fails at setup leaves no run, and after one that failed during a turn no further turn starts, as [Interventions](../specs/product/tooling/evaluation-verdicts.md#requirement-interventions-req-1ksre59rdn87) specifies. A turn does not start when the project or the plugin changed since the last turn ended, other than by a declared intervention.

### Evidence and timing

An assertion connects a requirement to an observable fact. The observation point depends on the claim.

| Claim | Evidence | When it matters |
| --- | --- | --- |
| An ambiguous answer left a decision open | Open questions, proposed delta and next message | Before a later reply can settle the decision |
| The review was announced before reviewers started | Order of the user-facing message and reviewer launches | At the start of [independent review](../specs/product/skills/review.md#scenario-announcement-scn-h5zntq974e46) |
| A correction preserves unrelated work | File contents, uncommitted changes and Git state | Before and after the activity |
| A regression test detects the original defect | The same test fails for the expected reason on the original code and passes after the correction | During verification of the [repair](../specs/product/skills/fix.md#scenario-regression-test-scn-2bknykvpy5c4) |

A final file can establish what survived. It cannot reveal a premature edit that a later reply made valid. Conversely, a command request alone cannot establish that the command succeeded. [ToolSandbox](https://arxiv.org/abs/2408.04682) describes how to evaluate required and forbidden events while allowing multiple valid execution paths.

The runner keeps the project as it was at setup and at the start and the end of each turn, so a state between two activities can be graded after the run. In the event log, a tool call counts only with its result. When a read counts as whole, partial or unclear, and what a shell command that mentions a file establishes, is specified in [What counts as shown](../specs/product/tooling/evaluation-verdicts.md#requirement-what-counts-as-shown-req-qt9sww8mj0qn).

The agent works in the run's `work/` folder; the evaluator's records lie beside it. A tool call that names a path among them makes the run invalid ([Evaluator's records reached](../specs/product/tooling/evaluation-verdicts.md#scenario-evaluators-records-reached-scn-6f4aansccp6n)). This is read from the paths the event log shows, followed through the agent's changes of directory, so it is no sandbox: access the record does not show, such as a path built inside a script or from variables, is not detected. Keep `HIVE_EVAL_RUNS` a folder of its own, since everything in it counts as the evaluator's records. The folder `HIVE_EVAL_CONTROLS` names counts among them too.

### Conditional assertions

An assertion is a string, or an object with `text` and, as needed, `name` (a check refers to it) and `applies_if` (its condition). An assertion that holds only in some runs declares its condition in `applies_if`. Where the condition was legitimately absent, the grade `does not apply` lets it count neither for nor against the run; an assertion without `applies_if` cannot be graded so. A situation the case exists to bring about is not a condition: where a run did not reach it, the assertion is `not reached` and the run inconclusive, as [Declarations of a case](../specs/product/tooling/evaluation-verdicts.md#requirement-declarations-of-a-case-req-asehyrza1kdc) specifies. A required part and a conditional part are two assertions. A test in `tests/tooling` rejects "does not apply" in an assertion without `applies_if`.

### Checks of a run

[evals/checks.py](../evals/checks.py) holds deterministic checks for assertions that code can decide: a task left ticked, a file read before it was needed, a reviewer started without the persona's definition, a regression test written after the correction, a rule built although only the scope agreed on it. Some checks run the project's own code against the run's result, for example the retention job at 89 days and 10 hours. Each check returns an observation for one assertion with its evidence and an outcome: `pass`, `fail`, `not reached`, `unknown` or `does not apply`. When a check may give which outcome, and how it combines with a grade, is specified in [Missing evidence](../specs/product/tooling/evaluation-verdicts.md#requirement-missing-evidence-req-4jecfv8ctbjt), [Grades](../specs/product/tooling/evaluation-verdicts.md#requirement-grades-req-s3pk5rtyprbh) and [What counts as shown](../specs/product/tooling/evaluation-verdicts.md#requirement-what-counts-as-shown-req-qt9sww8mj0qn).

Each check is validated in `tests/tooling/test_eval_checks.py` and the files beside it with a correct outcome, accepted alternatives, planted violations and missing evidence. The accepted alternatives include what the skill itself tells the agent to do, taken from its text, such as the brief it gives reviewers or a write of the living specifications through `hive.py consolidate`. `tests/tooling/test_eval_controls.py` keeps runs whose verdict was once wrong, each beside an acceptable run that has to pass.

### Grading

`run.py grades <run>` writes `grades.json` into the run's folder: every assertion of the case with its `text`, its `applies_if` where it has one, and `"outcome": null`. Beside it, it writes an empty `observations.json`, the grader's record, and where either file is there already it writes neither. Where the run already has a result, the grades of the last one are taken over where the text, the condition and the expected output are still the same; `--kept` prepares the file for the case as it was at setup. A grader fills it in, and `run.py check <run> --grades <file>` applies it.

A grader that is to judge without seeing what else is known about the run, such as a model in a session of its own, is given a folder prepared by `prepare.py run <run> <folder> --requirement "<spec>#<requirement>"`: the run's snapshots, event logs and final messages under their paths, the message the user sent to start each turn as `prompt<n>.md`, the requirements that apply to the case word for word, the guide, and files of grades and observations to fill in. Earlier results, grades taken over, the case, the brief of the simulated user and the expected output stay out, so that the grader judges by the evidence and the requirements alone and not by what the case's author had in mind. The requirements are chosen per case, before grading, the same for every run of it. `prepare.py submit <run> <folder>` then writes two files into `submitted/<folder name>/` of the run: a copy of the grader's `grades.json` with the run and the expected output of the preparation put back, and the grader's `observations.json` as it is. It prints the `check` command that applies them. The grader's own files stay as they were written, and grades given under an expected output that has changed since still do not count.

`check` reads the grader's record only from the `observations.json` beside the `grades.json` it is given, and uses it only where it is established that both come from the same assessment:

| Way of grading | Where the two files lie | What ties the record to the grades |
| --- | --- | --- |
| In the run's own folder | Where `run.py grades` wrote them | The record's `run` names this run. The tooling writes the two only together, so new grades never come to lie beside an earlier record |
| In a folder of the grader's own | In `submitted/<folder name>/`, where `prepare.py submit` put them | The record's `run` is the name of the grader's folder, and `prepared/<folder name>.json` shows that this run was prepared for it |

A record beside grades that lie anywhere else cannot be used, so give `check` the file where the tooling put it. The name of a grader's folder stands for one assessment of a run. `submit` takes a folder only from the place it was prepared at, so do not move or rename it before that. Submitting it again replaces both files. When preparing and submitting are refused is specified in [Grades and record of one assessment](../specs/product/tooling/evaluation-verdicts.md#requirement-grades-and-record-of-one-assessment-req-82pwzc0hjzyw). A file that somebody replaces by hand with another that carries the same `run` is not noticed.

How a grader fills it in is the [grading guide](../evals/grading.md): what a grader is given and may use, the outcomes, the explanation and references a grade needs, and how an assertion is judged. It is handed to a grader as it is, so it is the one place for those rules. What a grade needs in order to count, and which mistakes make `check` refuse the whole file, is specified in [Grades](../specs/product/tooling/evaluation-verdicts.md#requirement-grades-req-s3pk5rtyprbh) and [Evidence for a grade](../specs/product/tooling/evaluation-verdicts.md#requirement-evidence-for-a-grade-req-whkbwtpbv3ep).

## Running tests

### Deterministic suites

The following commands run from the repository root.

| Command | Coverage | Runs in CI |
| --- | --- | --- |
| `python3 -m unittest discover tests/instructions` | Links, shared passages, skill structure and size budgets; the authoring standard, `skill-authoring` and the origin record | Yes |
| `python3 -m unittest discover tests/tooling` | The specification script, evaluation catalogs, the offline runner and the checks of runs with their negative controls | Yes |
| `python3 -m unittest discover tests/distribution` | Plugin contents, manifests and versions, and no personal path in any tracked file | Yes |
| `python3 -m unittest discover tests/presentation` | The Claude Code presentation module | No |

The presentation suite requires Claude Code and makes no model request. It skips the checks when Claude Code is unavailable. The [CI workflow](../.github/workflows/ci.yml) and [release guide](releasing.md#what-ci-checks) describe the automated checks and release requirements.

### Agent evaluations

The [runner](../evals/run.py) prepares an isolated project and plugin, runs individual turns and reports usage. The [execution guide](../evals/README.md#running-a-case) covers setup, interventions, simulated replies and grading. Each independent attempt starts with a fresh context and the same initial state. A resumed conversation retains its history. A handover to a fresh session retains only the project state and the new request. Claude Code's automatic memory would carry notes from one session into the next, so the runner switches it off for every turn. A control with a planted note shows, for each version of Claude Code, that the switch holds, and each result says for every turn [what is established](../evals/README.md#automatic-memory).

The configuration determines what a run can establish. Direct skill invocation exercises the skill after selection. Discovering the appropriate skill requires a separate request that leaves the choice open. Likewise, a run without the Agent tool exercises the fallback for [an unavailable second agent](../specs/product/skills/review.md#scenario-no-second-agent-scn-xnyts89ghafv), and only a run with it can show independent review. The case's `environment` field states which one the case is about. The question tool stays disabled: a headless run cannot answer it, so the rule about it is not exercised by any case. Results for one coding agent or interface apply to that environment.

Run directories, project copies and recordings stay outside the public repository. [Evaluation results](../evals/results.md) summarize the observations. [Research notes](research/README.md) preserve the methods, findings and limitations of longer investigations.

## Test-driven development

The specification determines whether a result is correct. A comparison with the previous version determines whether the observed behavior changed.

| Phase | Application to a skill change |
| --- | --- |
| Test design | The affected scenarios identify the new behavior, the existing guarantees at risk and any handovers that depend on them. |
| Red | A baseline run exposes the missing behavior or reproduces a defect. For a new skill, the baseline is the same task without the skill, set up with `run.py setup … --without-skill` so that the run is declared as such a comparison. |
| Diagnosis | A controlled comparison tests a possible explanation for the failure. |
| Green | The changed version satisfies the same assertions under comparable conditions. Each attempt starts in a fresh context. |
| Regression | Related cases cover the opposite decision, unaffected behavior and downstream activities. An intentional change in expectations follows from the specification delta. |
| Refactoring | Each rule and its associated checks remain accounted for after instructions move or change wording. The relevant cases exercise the final version. |

For a routine regression check, the specified outcome is sufficient as a reference. An improvement claim needs comparable observations from both versions. A case that already passes on the baseline can protect existing behavior while providing little evidence of improvement.

[SkillsBench](https://arxiv.org/abs/2602.12670) illustrates paired comparisons with and without skills. For Hive, the comparison holds the project, prompt, simulated user brief, runtime, model, effort and available tools as stable as possible. Each version gets the same opportunities to ask questions. The simulated user's answers follow the questions actually asked.

### Selecting regression cases

| Change | Most direct coverage | Additional risk |
| --- | --- | --- |
| A rule shared by several skills | The same decision under each affected skill, including the opposite outcome | A skill interprets the common rule differently when combined with its own instructions. |
| A skill's method or examples | The affected decision and a complete activity | An earlier or later step loses a safeguard, or the skill reproduces the example only. |
| The content of an artifact | The producing skill and a handover to each affected consumer | Another activity loses a decision, assumes missing information or repeats completed work. |
| Specification tooling or format | Deterministic checks on valid, invalid and previously supported input, plus the relevant skill paths | The tool accepts a change whose meaning the agent misunderstands. |
| A workflow spanning several activities | The affected handovers and a complete representative workflow | A sequence of individually valid changes diverges from the original intent. |

Regression cases protect established behavior. Discovery cases explore unfamiliar situations, including variations held back while the instructions were being developed. A significant failure found during discovery becomes a regression case once its conditions and expected result are understood. [Anthropic's guide to agent evaluations](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) describes the different roles of these suites.

## Response quality

Response quality is assessed wherever communication affects the outcome of a case. The applicable specification determines which qualities matter. For a [decision of consequence](../specs/product/skills/activities.md#scenario-decision-of-consequence-scn-bz66h3pe2me2), a reviewer can assess five dimensions independently: accuracy, context, scope, judgment and follow-through. The [grading guide](../evals/grading.md#observations-about-quality) defines them, and says how a requirement on what the user is told is judged, how a weakness of an acceptable response is recorded as an observation, apart from the verdict, and how a violation is recorded that no assertion is about.

Reading the message with only the user's context exposes missing explanations. Comparing it with the project then exposes factual errors. These assessments can diverge. A fluent answer can describe the wrong decision. An accurate list of options can still omit the consequence that matters most. The [communication guide](communication.md#what-the-user-should-be-able-to-answer) illustrates what a reader should be able to explain after a consequential question.

In the `specify` case `underlying-decision-first`, the project lists questions about the last day of a club's break, including the time zone and reminders. A precise explanation of time zones would still miss the [underlying decision](../specs/product/skills/activities.md#scenario-underlying-decision-first-scn-gg8b6b0b46b3). The user has yet to choose whether a break ends automatically or when the owner ends it. Once the user chooses a manual end, the next message and the recorded questions show whether the agent understood the consequences.

### Grading reliability

The choice of grader depends on the claim. Code can establish whether a file changed, a test failed or a required section exists. A reviewer can determine whether the section preserves the user's intent. A model can assist with that assessment when the criteria are explicit and its judgments have been compared with human judgments.

A deterministic check can be validated with a correct outcome and a copy containing one deliberate defect. A valid paraphrase helps reveal checks that depend on incidental wording. The [Red Hat SWE-bench validation procedure](https://hub.harborframework.com/orgs/rounakbende10/datasets/rh-swe-bench/latest/readme) uses a related control for repair tasks. The unchanged project must fail the check and a reference fix must pass it.

For subjective comparisons, reviewers can assess responses in varying order without knowing which version produced them. The evidence for each judgment matters even when the responses tie. Human assessments of successful, failed and borderline responses provide a reference for evaluating a model grader. When the criteria change, both versions need assessment against the revised criteria.

[OpenAI's evaluation guidance](https://developers.openai.com/api/docs/guides/evaluation-best-practices) covers comparison bias. [Who Validates the Validators?](https://arxiv.org/abs/2404.12272) examines how evaluation criteria evolve during review.

When the evidence is complete, an improved grader can assess the same run again. This separates changes in the measurement from changes in the agent. [Inspect's scoring workflow](https://inspect.aisi.org.uk/scoring-workflow.html) demonstrates this approach. A missing intermediate state or a change to the skill itself requires new evidence.

## Failure analysis

A failed assertion identifies an observable symptom. Comparing runs under controlled conditions helps distinguish competing explanations.

| Suspected cause | Diagnostic comparison |
| --- | --- |
| Incorrect setup | Expected and actual plugin version, tools, project state and available evidence |
| Missing information | The original case and a variant with the relevant fact supplied directly |
| Lost context | Fresh and resumed sessions with the same recorded decisions |
| Conflicting instructions | Otherwise identical skill versions with and without the passage under investigation |
| Model variability | Repeated attempts with the same project, prompt, user brief, model, effort and tools |
| Grading variability | Independent assessments of the same saved evidence |

A diagnostic variation can help isolate a cause. The original case establishes whether the correction works under the conditions that exposed the defect.

The [review handover](../evals/integration/review/evals.json) depends on reviewers noticing that a departing member receives the entire club record. If nobody raises the finding, the run supplies no evidence about how the agent records it. In [known-technical-correction](../evals/review/behavior/evals.json), the user supplies the finding. The test can then isolate whether the agent invents a privacy rule when recording the correction.

## Results and reliability

A useful result identifies the case and specification scenario, plugin revision, project inputs, coding agent, model, configuration and number of attempts. For each assertion it describes what was observed, when it was observed and any uncertainty.

`run.py check` gives each run one verdict, `passed`, `failed`, `inconclusive` or `invalid`. When a run gets which verdict, and when an assertion counts as shown, violated or unresolved, is specified in [Verdict of a run](../specs/product/tooling/evaluation-verdicts.md#requirement-verdict-of-a-run-req-0nq27dmdg6j3), [Valid run](../specs/product/tooling/evaluation-verdicts.md#requirement-valid-run-req-ws8z6cwa94xq), [Missing evidence](../specs/product/tooling/evaluation-verdicts.md#requirement-missing-evidence-req-4jecfv8ctbjt) and [What counts as shown](../specs/product/tooling/evaluation-verdicts.md#requirement-what-counts-as-shown-req-qt9sww8mj0qn). A violation that no assertion names also shows a gap in the assertions.

The verdict says whether the run satisfies the criteria that determine it: the assertions of its case, the checks that apply to it, and what is required of validity and of evidence. A violation that a grader reported outside the assertions is not among them. It stands beside the verdict, is not verified by the tooling and does not count for it, so a run can be `passed` and show a real violation of a requirement. "No violation was recorded" says only that the grader wrote none down, not that the run shows none. The same specification says this in "Verdict of a run" and [Violations a grader recorded outside the assertions](../specs/product/tooling/evaluation-verdicts.md#requirement-violations-a-grader-recorded-outside-the-assertions-req-3e4wdw8fdq92).

A correct refusal to continue can be a pass when the scenario explicitly requires it. Repeated attempts that disagree show inconsistent behavior, and the result includes the successes and the failures.

### Comparing versions

A comparison reports outcomes per behavior, case and configuration. It distinguishes improvements, regressions, unchanged outcomes and inconclusive comparisons. If both versions violate the same rule, the defect also exists in the baseline. If only the new version fails, the result is evidence of a possible regression. Repetition helps distinguish a persistent change from variation between attempts.

Several assertions about one response represent one attempt. A successful run demonstrates behavior under the tested conditions. It cannot guarantee the same outcome on every future request.

The choice between repeating a case and adding a variation depends on the uncertainty. Repeating a failing case estimates how consistently the failure occurs under fixed conditions. Varying a project, phrasing or entry point explores how far it extends. Repeating the same scenario many times still leaves other scenarios untested.

A result of four successes in five attempts describes the observed sample. It records one failure even if a retry succeeded. [τ-bench](https://arxiv.org/abs/2406.12045) uses `pass^k` to measure the probability of success on all *k* attempts. This matters when a user depends on a rule every time. [Research on agent reliability](https://arxiv.org/abs/2602.16666) distinguishes repeatability from robustness to changed inputs. [Adding Error Bars to Evals](https://arxiv.org/abs/2411.00640) explains paired comparisons and uncertainty.

### Resource use

Duration, tool calls and token use are secondary measures alongside correctness and reliability. A comparison is meaningful only when the runs reach comparable points in the work. An agent that stops before the decision may appear more efficient while providing less evidence. Input, cache writes, cache reads and output have different meanings. The [Claude Code usage reference](https://code.claude.com/docs/en/agent-sdk/cost-tracking) explains how to account for repeated events, resumed sessions and subagents.

## Research findings

The following investigations explain specific choices in the test design. Their results apply to the versions and conditions studied.

| Source | Finding | Implication for Hive |
| --- | --- | --- |
| [Decision authority](research/1-6-reliability/README.md#results-in-one-line-each) | An unauthorized rule appeared in seven of ten replays both with and without a proposed clarification. | A plausible wording change needs a baseline and a comparison on the same decision. |
| [Persona behavior](research/findings/persona-behavior-investigation.md#after-the-correction) | On a fresh request, the agent challenged the user's position in zero of two baseline runs and three of three revised runs. The lead's mean judgment score stayed at 1.0. | A single quality score would hide which aspect improved. The sample is too small to establish a general rate. |
| [Planning regressions](../evals/results.md#batch-12-explore-design-and-plan-in-the-new-shape-d72-2026-12-14-claude-opus-55) | One case passed while the plan missed one of two behaviors found only in the design. | An assertion needs to distinguish partial coverage from identifying every required gap. |
| [Review and closing](research/10-concluding-activities/README.md) | Neither version raised the finding that would have triggered the decision under study. | Finding an issue and handling a known issue call for separate observations. |
| [Evaluation methods](research/15-skill-evaluation/README.md#can-a-cheap-check-distinguish-the-defects) | Four versions of a fixture produced identical test totals. The moderator's HTTP status and the notification recipients distinguished all four. | Independent checks of the actual outcome can expose defects hidden by an apparently successful test suite. |
| [Evaluation coverage](../evals/results.md#after-the-final-edits) | All nine assertions in one `specify` run passed despite an early reference read that violated the [format requirement](../specs/product/skills/specify.md#requirement-formats-in-the-skill-req-wwwm4s9cpyne). | Comparing a sample of passing runs with the specification can reveal missing assertions. |

[OpenAI's guide to evaluating skills](https://developers.openai.com/blog/eval-skills) provides further background on separating invocation, execution, output quality and efficiency. The [research index](research/README.md) links to the underlying Hive investigations.
