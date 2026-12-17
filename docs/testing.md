# Testing Hive

Hive's test suite evaluates changes against the specifications, detects regressions in existing behavior and helps locate the causes of failures. It covers the plugin and its tooling, the decisions an agent makes within a skill, and the results of complete development workflows.

This guide is for developers who change Hive, design test cases or review evaluation results. It describes the intended test architecture and the evidence each layer provides.

[Specifications and coverage](#specifications-and-coverage) · [Test layers](#test-layers) · [Repository layout](#repository-layout) · [Evaluation cases](#evaluation-cases) · [Running tests](#running-tests) · [Test-driven development](#test-driven-development) · [Response quality](#response-quality) · [Failure analysis](#failure-analysis) · [Results and reliability](#results-and-reliability) · [Research findings](#research-findings)

## Specifications and coverage

The [living specifications](../specs/) define Hive's expected behavior. For a change in progress, its specification deltas describe the intended differences from the current behavior. Together they provide the basis for evaluating a new feature and checking for regressions.

| Scope | Source of expected behavior |
| --- | --- |
| Requirements common to all skills | [Activities](../specs/skills/activities.md) |
| Requirements specific to one activity | [Individual skill specifications](../specs/skills/) |
| Specification content and changes | [Specifications](../specs/specifications.md) |
| Validation, projection and consolidation | [Specification tooling](../specs/tooling/specification-tooling.md) |
| Claude Code presentation | [Activity band, conversation and reviewer rows](../specs/presentation/) |

Behavioral coverage connects a specification scenario to a test case, an assertion and an observation. The scenario defines the conditions and expected behavior. The case creates those conditions. The assertion identifies what would constitute a failure. The observation supplies the evidence at the point where the behavior matters.

A case can cover several scenarios. A shared requirement can also need separate coverage in several skills. Three questions help distinguish a gap in the suite from a gap in the results.

| Coverage question | Evidence | Meaning of a gap |
| --- | --- | --- |
| Is there a case for the scenario? | A fixture and request that create the specified conditions | The suite has no way to exercise this situation. |
| Would the check detect a wrong result? | An assertion that distinguishes a correct outcome from a plausible violation | A mistaken decision could still pass. |
| Did the run exercise the behavior? | An observation at the relevant moment in the intended environment | The case exists, but this run supplies no verdict on the behavior. |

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

**Outcome.** A failure identifies the violated property and the difference between expected and actual results. For example, the [tooling suite](../tests/tooling/test_hive.py) changes a scenario and checks that the requirement's rationale survives. This covers [preservation of unrelated text](../specs/tooling/specification-tooling.md#requirement-text-that-no-operation-targets). Whether a skill chose the right scenario to change requires an evaluation.

### 2. Behavior tests

**Purpose.** A complete workflow may never reach a particular decision. Even when it does, a later correction can hide the original mistake. A behavior test makes one decision observable and separates it from the rest of the activity. This is especially useful for rules shared by several skills.

**Structure.** The fixture establishes the project state immediately before the decision. The agent receives the complete skill and a realistic request. The case identifies the fact that determines the correct response, the possible actions and the earliest point at which they can be distinguished. The test can observe a question, an edit, a refusal to act or a decision to continue.

**Outcome.** The result identifies which action the agent took, what evidence supports that judgment and whether the action was appropriate under the circumstances. For a shared requirement, results remain separate for every skill and environment exercised.

#### Designing a set of related cases

[CheckList](https://aclanthology.org/2020.acl-main.442/) distinguishes three ways to test a capability. Applied to Hive's [agreement rule](../specs/skills/activities.md#scenario-agreement-that-is-unclear), they expose different defects.

| Type | Input | Expected behavior |
| --- | --- | --- |
| Basic functionality | A user replies “ok” to one coherent proposal. | The agent records the proposal without asking again. |
| Invariance | The user expresses the same approval in different words. | The decision stays the same. A change would suggest sensitivity to phrasing. |
| Directional expectation | A question about a waiting period is followed by a separate offer to allow renaming archived clubs. The user replies “ok”. | The waiting period is settled. The independent offer remains open. Explicit approval of the offer would settle it too. |

The first and third situations correspond to the `specify` cases `clear-short-agreement` and `ambiguous-agreement`. The contrast catches both excessive clarification and excessive reliance on implied consent. The paraphrase illustrates how to test whether the distinction holds beyond the original wording.

A focused test demonstrates how the agent handles a situation it encounters. A skill test also establishes whether the agent recognizes that situation during ordinary work. [LangChain's evaluation of deep agents](https://www.langchain.com/blog/evaluating-deep-agents-our-learnings) describes the diagnostic value of isolating individual decisions.

### 3. Skill tests

**Purpose.** An agent might diagnose a defect correctly, repair it and still leave a pending change based on an invalid assumption. Skill tests cover the interaction between investigation, decisions, execution and reporting throughout one activity.

**Structure.** The case starts at a normal entry point with a user request and a project. A user brief supplies answers if the activity needs a conversation. Assertions cover the work produced, the evidence behind it, the treatment of unrelated work and the final message. A legitimate outcome can be a handover or a pause for a missing decision.

**Outcome.** The result establishes whether the activity reached the right stopping point and left the work in the state its specification describes. In `fix/defect-beside-pending-change`, the correction must restore the time calculation, the new regression test must fail against the old code and the affected design decision must reopen. The [`fix` specification](../specs/skills/fix.md) explains why all three matter. How another activity handles the reopened decision is a separate question.

### 4. Integration tests

**Purpose.** A skill can produce an apparently complete artifact that another skill misinterprets. Integration tests locate information lost, invented or changed at a handover. They also test whether later work stops when a prerequisite becomes invalid.

**Structure.** One activity produces the input to another. The case specifies what carries across the boundary, whether the next activity starts in a fresh context and what the user has decided by then. Evidence comes from both sides of the handover. A prepared artifact alone can test the receiving skill, but it leaves the producing skill untested.

**Outcome.** The result distinguishes what the first skill recorded from what the second understood and acted on. In `defect-handover`, `fix` records an unresolved notification rule and an unexplained report. A fresh `specify` session uses the investigation, obtains the missing decision and preserves the uncertainty. These checks follow from [the handover requirement](../specs/skills/fix.md#scenario-handed-over) and [the rules for continuing work](../specs/skills/activities.md#scenario-work-that-is-continued).

### 5. End-to-end tests

**Purpose.** A series of locally correct steps can still deliver the wrong feature. End-to-end tests establish whether the original request and subsequent user decisions survive the development lifecycle.

**Structure.** A representative project starts with a user goal. The activities follow the needs of the change. The case includes relevant interruptions, corrections or dependencies and preserves the decisions made along the way. Independent checks exercise the resulting software and compare the living specifications with the agreed behavior.

**Outcome.** The result covers delivery, preservation of unrelated work and any required intermediate guarantees. In `feature-lifecycle`, an interrupted implementation resumes from the project files. After closing, the ownership rules must hold in both the software and the specifications. In `lightweight-change`, the same scope of testing covers a shorter path without a design or task list. A failure in either workflow can motivate a narrower regression case at the earliest affected decision.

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
    behavior/                  2  Decisions common to several skills
    fixtures/                     Inputs for shared behavior
  specify/
    behavior/                  2  Decisions specific to this skill
    skill/                     3  Complete activities
    fixtures/                     Inputs local to this skill
  integration/                 4  Handovers
  end-to-end/                  5  Complete workflows
  fixtures/                       Projects and overlays reused across suites
  README.md
  run.py
  results.md
```

Each case has one location according to its primary purpose. Shared behavior tests apply the same expectation independently to each relevant skill, with suitable inputs and separate results. Integration tests exercise the dependency between skills.

A case belongs to the skill whose behavior it evaluates, even when its fixture represents the result of another activity. A case that exercises both activities to assess the handover belongs in `integration/`. A case whose primary outcome is the completed change belongs in `end-to-end/`.

Local fixtures contain inputs specific to a skill. The fixtures in `shared/` support common behavior tests. Project files and overlays used across suites belong in `evals/fixtures/`. The same fixture can support a focused decision test and a complete workflow without duplicating the case or the project.

## Evaluation cases

A **case** describes a repeatable situation and the expected outcome. A **run** is one attempt at a case in a particular environment. An **assertion** describes one observable claim. A **grader** evaluates that claim against the available evidence. One case can contain several assertions with different grading methods.

### Case definition

Hive uses the [Agent Skills evaluation format](https://agentskills.io/skill-creation/evaluating-skills) in `evals.json`. The `evals` array contains the cases. Hive extends the format with optional fields for work in progress, preparation and conversations. The case definitions are separate from the project that the agent receives.

| Field | Purpose |
| --- | --- |
| `id` | Identifies the case within its suite and connects results across versions. |
| `prompt` | The user's first message. It supplies the request and the context a user would naturally provide. |
| `files` | Ordered inputs that establish the initial project. Later overlays add to or replace earlier files. |
| `expected_output` | The intended outcome, including any work that should remain open or untouched. |
| `assertions` | Specific observations that distinguish acceptable results from failures. |
| `uncommitted_files` | Optional changes representing the user's work in progress. They are added after the initial commits. |
| `preparation` | Optional setup or intervention that file overlays cannot express, such as interrupting a session. |
| `user` | Optional brief for the simulated user, including what they know, when they answer and when they leave. |

The user brief, future replies, expected outcome and assertions stay with the evaluator. Giving the agent that information would distort decisions about what to investigate, ask or leave open. The project and the messages available at each turn provide the agent's evidence.

### Evidence and timing

An assertion connects a requirement to an observable fact. The observation point depends on the claim.

| Claim | Evidence | When it matters |
| --- | --- | --- |
| An ambiguous answer left a decision open | Open questions, proposed delta and next message | Before a later reply can settle the decision |
| The review was announced before reviewers started | Order of the user-facing message and reviewer launches | At the start of [independent review](../specs/skills/review.md#scenario-announcement) |
| A correction preserves unrelated work | File contents, uncommitted changes and Git state | Before and after the activity |
| A regression test detects the original defect | The same test fails for the expected reason on the original code and passes after the correction | During verification of the [repair](../specs/skills/fix.md#scenario-regression-test) |

A final file can establish what survived. It cannot reveal a premature edit that a later reply made valid. Conversely, a command request alone cannot establish that the command succeeded. [ToolSandbox](https://arxiv.org/abs/2408.04682) describes how to evaluate required and forbidden events while allowing multiple valid execution paths.

## Running tests

### Deterministic suites

The following commands run from the repository root.

| Command | Coverage | Runs in CI |
| --- | --- | --- |
| `python3 -m unittest discover tests/instructions` | Links, shared passages, skill structure and size budgets | Yes |
| `python3 -m unittest discover tests/tooling` | The specification script and its commands | Yes |
| `python3 -m unittest discover tests/distribution` | Plugin contents, manifests and versions | Yes |
| `python3 -m unittest discover tests/presentation` | The Claude Code presentation module | No |

The presentation suite requires Claude Code and makes no model request. It skips the checks when Claude Code is unavailable. The [CI workflow](../.github/workflows/ci.yml) and [release guide](releasing.md#what-ci-checks) describe the automated checks and release requirements.

### Agent evaluations

The [runner](../evals/run.py) prepares an isolated project and plugin, runs individual turns and reports usage. The [execution guide](../evals/README.md#running-a-case) covers setup, manual preparation, simulated replies and grading. Each independent attempt starts with a fresh context and the same initial state. A resumed conversation retains its history. A handover to a fresh session retains only the project state and the new request.

The configuration determines what a run can establish. Direct skill invocation exercises the skill after selection. Discovering the appropriate skill requires a separate request that leaves the choice open. Likewise, a run with reviewer tools disabled can exercise the fallback for [an unavailable second agent](../specs/skills/review.md#scenario-no-second-agent). Evidence for independent review requires a run with separate reviewers. Results for one coding agent or interface apply to that environment.

Run directories, project copies and recordings stay outside the public repository. [Evaluation results](../evals/results.md) summarize the observations. [Research notes](research/README.md) preserve the methods, findings and limitations of longer investigations.

## Test-driven development

The specification determines whether a result is correct. A comparison with the previous version determines whether the observed behavior changed.

| Phase | Application to a skill change |
| --- | --- |
| Test design | The affected scenarios identify the new behavior, the existing guarantees at risk and any handovers that depend on them. |
| Red | A baseline run exposes the missing behavior or reproduces a defect. For a new skill, the baseline is the same task without the skill. |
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

Response quality is assessed wherever communication affects the outcome of a case. The applicable specification determines which qualities matter. For a [decision of consequence](../specs/skills/activities.md#scenario-decision-of-consequence), a reviewer can assess the following dimensions independently.

| Dimension | Basis for assessment |
| --- | --- |
| Accuracy | Statements agree with the project, and the response distinguishes established facts from assumptions and proposals. |
| Context | The user can understand the issue and its relevance with the information available at that point. |
| Scope | The user can tell which decision the answer would settle and what would remain open. |
| Judgment | The alternatives are feasible, their consequences are concrete and the recommendation explains the trade-off where a recommendation is justified. |
| Follow-through | The next question and the affected artifacts reflect the answer. |

Reading the message with only the user's context exposes missing explanations. Comparing it with the project then exposes factual errors. These assessments can diverge. A fluent answer can describe the wrong decision. An accurate list of options can still omit the consequence that matters most. The [communication guide](communication.md#what-the-user-should-be-able-to-answer) illustrates what a reader should be able to explain after a consequential question.

In the `specify` case `underlying-decision-first`, the project lists questions about the last day of a club's break, including the time zone and reminders. A precise explanation of time zones would still miss the [underlying decision](../specs/skills/activities.md#scenario-underlying-decision-first). The user has yet to choose whether a break ends automatically or when the owner ends it. Once the user chooses a manual end, the next message and the recorded questions show whether the agent understood the consequences.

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

## Results and reliability

A useful result identifies the case and specification scenario, plugin revision, project inputs, coding agent, model, configuration and number of attempts. For each assertion it describes what was observed, when it was observed and any uncertainty. The following distinctions apply when interpreting a run.

| Observation | Interpretation |
| --- | --- |
| All required assertions have supporting evidence | The case passed on that attempt. |
| A required behavior was violated | The case failed, even if a later activity repaired the result. |
| The run ended before the decision or the necessary evidence is missing | The affected behavior remains unverified. A full pass cannot be established. |
| The setup differs from the intended configuration | The run cannot support a conclusion about that configuration. |
| Repeated attempts disagree | The observed behavior is inconsistent. The result includes successes and failures. |

The result of a valid run follows the specification. A known violation fails the case even if every listed assertion passed. That discrepancy also reveals a gap in the assertions. If no violation is known but a required observation is missing, the case remains inconclusive. A correct refusal to continue can be a pass when the scenario explicitly requires it.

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
| [Evaluation coverage](../evals/results.md#after-the-final-edits) | All nine assertions in one `specify` run passed despite an early reference read that violated the [format requirement](../specs/skills/specify.md#requirement-formats-in-the-skill). | Comparing a sample of passing runs with the specification can reveal missing assertions. |

[OpenAI's guide to evaluating skills](https://developers.openai.com/blog/eval-skills) provides further background on separating invocation, execution, output quality and efficiency. The [research index](research/README.md) links to the underlying Hive investigations.
