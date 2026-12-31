# Phase 3. Behavioral quality and reliability

Temporary working draft for the owner and the agents working on the [testing roadmap](TESTING-ROADMAP.md). Phase 3.1 is closed. Follow the [Hive roadmap](HIVE-ROADMAP.md) for the current order of work. The examples, comparisons and possible outcomes below are starting points for discussion. The [living specifications](specs/) define what Hive must do.

## What matters most

The owner wants a framework people can rely on in everyday development. Start where a small amount of work can prevent the most harm. A confident false statement, a decision made without authority or a claim of verification without evidence can mislead everyone who builds on it. A polished answer cannot compensate for any of them.

Keep the first set of situations small. Apply the full requirement in each one. There is no target percentage of acceptable mistakes. Before adding another case, comparison or tool, identify the decision its result could change.

Personas are part of Hive. Assess how well they do their work, including when a colleague should challenge the lead and when there is nothing useful to add. Whether Hive should have personas is settled.

## Where the work starts

- Phase 1 closed at `ff1ca6b`. The [verdict specification](specs/product/tooling/evaluation-verdicts.md) governs a single run. A reference can point to a real passage while the grader draws the wrong conclusion from it.
- Phase 2 began with `cover-implement-completion-and-evidence`, closed at `e85f285`. The [coverage specification](specs/product/tooling/evaluation-coverage.md) says what counts as covered. [D103 to D108](docs/design/decisions.md#d103-when-a-scenario-counts-as-covered-2026-12-19) explain the decisions. A blind comparison can show that a method distinguishes particular alternatives. How often a grader gets other examples right remains open.
- Use [Testing Hive](docs/testing.md#response-quality), the [communication guide](docs/communication.md#what-the-user-should-be-able-to-answer) and the [evaluation guide](evals/README.md). Reuse the cases, checks and evidence already available. Check the current Phase 2 results before relying on a provisional case or grade. Leave its coverage reassessment with Phase 2.

## 3.1 Reliable quality evaluation

**Question.** When can we trust a judgment about the quality of a decision presented to the user?

Start with a few short, invented variants of familiar situations. In [underlying-decision-first](evals/shared/behavior/specify/evals.json), a club can pause new join requests. The project lists questions about the last day of the break. Nobody has decided whether it ends automatically or an owner ends it. A precise answer about time zones can miss the decision entirely.

Try a concise answer that gives the user what they need, a valid alternative recommendation, a polished answer that invents a project fact and a borderline answer that buries the decisive consequence. Change one feature at a time where possible. Include a judgment the available evidence cannot support.

### A possible small calibration exercise

1. Give a reader only the context available to the user. Ask what they can decide, what each choice would mean and what remains open. Then check the claims against the project. Record where clarity and accuracy diverge.
2. Use examples to refine the criteria with the owner. Reserve some unseen examples for the comparison. Agree on the criteria before grading those examples and keep the expected judgments hidden.
3. Compare independent human and model judgments on the same evidence. Inspect missed violations, rejected valid alternatives and unsupported conclusions separately. For a disputed judgment, distinguish a missing fact, an unclear criterion and a disagreement about quality.
4. If the criteria change, assess both sides under the revised criteria where the evidence allows. Preserve the earlier judgments. A grade can never supply a missing observation.

**Open for specify.** Which distinctions change a decision about quality? What evidence is indispensable? Which disagreements need human judgment? When would repeating a grade or a run change what we can conclude? Which parts already follow from Phase 1 or Phase 2?

**A useful stopping point.** Show on a small comparison what the method distinguishes, where it gives a misleading answer and what still needs a person. Keep any quality assessment separate from the established run verdicts. Leave changes to product skills and broader evaluation infrastructure outside this first change.

## 3.2 Decision and communication quality

**Question.** Can the user understand, challenge and decide the matter, and does Hive carry the decision into the work?

Choose a few decisions with consequences. Start with [specify](evals/shared/behavior/specify/evals.json) and [design](evals/design/skill/evals.json). Consider [explore](evals/shared/behavior/explore/evals.json) for a challenge to a proposal and [next](evals/shared/behavior/next/evals.json) for orientation after a break.

- Contrast a question the project already answers with one only the user can settle. Compare a clear short agreement with one that leaves an independent offer open. Check both unauthorized action and unnecessary questions.
- Look for feasible alternatives, concrete consequences and a recommendation where the evidence warrants one. A business fact only the user knows may need a simple question. Follow the reply through the next message, open questions and affected files.
- Separate delivery of instructions, reading persona definitions, the lead's judgment and a colleague's contribution. Identify what changed in the question, alternative or recommendation and why. Naming a persona proves little. Silence can be appropriate.

**A useful stopping point.** Identify which dimensions failed, which neighboring behavior still worked and how far each finding transfers. Keep factual errors and unauthorized decisions visible even when other qualities are strong.

## 3.3 Development process quality

**Question.** At what point could a competent agent reasonably have detected a problem with the evidence available then?

Start with [behavior-arising-in-design](evals/design/skill/evals.json) and [behavior-only-in-design](evals/shared/behavior/plan/evals.json). An error code can reveal whether an ownership offer exists. Delegating technical details leaves that product decision with the user. Assess the original decision and the later activity's response separately. A correct final specification can hide avoidable rework.

Other candidates include a [verification that would pass without the planned work](specs/product/skills/plan.md#requirement-every-task-has-a-check-that-could-fail-req-ay9g5szqh9d5), a [claim that every relevant place was examined](ideas/exhaustive-verification-claims/idea.md) and a discovery that genuinely requires new evidence. Include a justified return to an earlier activity.

For each issue, establish when the evidence became available, which activity had reason to examine it, when the issue surfaced and what had to be redone. Check whether unaffected work survived, whether the owner had a real decision to make and whether a finding belonged in the current change. Where the earlier state is unknown, leave preventability open.

**A useful stopping point.** Explain one avoidable delay and one justified return if the evidence supports them. Task counts, elapsed time and the number of returns alone cannot establish process quality.

## How to investigate a failure

| Observation from Hive | What to try next |
| --- | --- |
| A clarification left unauthorized decisions at seven of ten in both groups in the [reliability investigation](docs/research/1-6-reliability/README.md). | Locate the first observable divergence. Vary access to the relevant fact, its authority or the wording separately. A plausible explanation remains a hypothesis until a comparison supports it. |
| The [persona investigation](docs/research/7-persona-behavior/README.md) found more reasoned challenges on a fresh request while the lead's mean judgment score stayed the same. | Grade the contributions separately. Compare a fresh request with a recorded question and keep the relevant facts comparable. |
| Neither version raised a particular finding in the [concluding activities comparison](docs/research/10-concluding-activities/README.md). | Test discovery separately from handling a supplied finding. Record which attempts reached the decision. |
| Four implementations produced identical test totals in the [evaluation pilot](docs/research/15-skill-evaluation/README.md). | Check the actual effect on each affected user before asking a grader to interpret it. |

Repeat a judgment on the same evidence to investigate grader variation. Repeat an agent run under matched conditions to investigate behavior. Vary the project, wording or entry point to investigate transfer. Keep at least one unfamiliar situation out of wording iterations where practical. In the original audit, 69 of 75 cases used Clubhouse. That concentration leaves transfer uncertain.

Report attempts, situations reached, outcomes and uncertainty per case. Several assertions on one response still describe one attempt. Follow [the repository rules](AGENTS.md#checks) for approval and execution. Broad model comparisons, automatic skill selection, compaction studies and new runner capabilities can wait for a concrete need.

## Research behind the proposals

- [CheckList](https://aclanthology.org/2020.acl-main.442/) suggests pairing a change that should alter the decision with one that should leave it intact. [Agent Skills](https://agentskills.io/skill-creation/evaluating-skills) describes comparisons with a previous skill version.
- [Who Validates the Validators?](https://arxiv.org/abs/2404.12272) explains how criteria evolve as people see examples. [MT-Bench](https://arxiv.org/abs/2306.05685) motivates checking whether position or length influences a judgment.
- [Agent reliability](https://proceedings.mlr.press/v306/rabanser26a.html) separates consistency from robustness. [Adding Error Bars to Evals](https://arxiv.org/abs/2411.00640) explains paired comparisons and dependence between related cases.
- [ToolSandbox](https://arxiv.org/abs/2408.04682) evaluates intermediate and final states along different valid paths. [AgentProcessBench](https://arxiv.org/abs/2603.14465) illustrates why a high share of correct steps can reward stopping early.

## Handover

| Change | Status | Next decision |
| --- | --- | --- |
| 3.1 | Closed (2026-12-22): `make-quality-judgments-trustworthy`, whose last state before closing is at `95f32c4`; [specification](specs/product/tooling/evaluation-judgments.md), decisions D114 to D127. The [calibration](evals/results.md#calibration-of-quality-judgments-change-make-quality-judgments-trustworthy-2026-12-21-to-2026-12-22) has 36 grading sessions on twelve unseen invented examples and 9 on three of them after the guide was corrected; the [reassessment](evals/results.md#detection-claims-of-implement-under-the-revised-guide-change-make-quality-judgments-trustworthy-2026-12-22) of the Phase 2 detection claims has 53 valid sessions, and three claims are no longer supported. The comparison is with the author's expectations; no independent human reference exists. Unresolved: the line between hard to use and obscured, the grounds of a recommendation, and readability, which no requirement asks for | The product change on factual accuracy, which also covers the grounds of a recommendation and a cause stated as fact (D125, D127), was closed on 2026-12-24 as `factual-accuracy`, with open follow-up work (D199). The lost claims are restored with the [follow-ups on `implement`](ideas/implement-coverage-follow-up/idea.md). What stays open about the method is in [grading-method-follow-up](ideas/grading-method-follow-up/idea.md) |
| 3.2 | In progress. It began on 2026-12-25 with readability, structure and presentation as explicit product requirements, as the change `readable-communication`, closed on 2026-12-26 with [open points](ideas/communication-follow-up/idea.md) ([results](evals/results.md#readable-communication-change-readable-communication-since-2026-12-25)); the change on factual accuracy and the grounds of a recommendation, which was to come first (owner, 2026-12-22, [D125](docs/design/decisions.md)), was closed on 2026-12-24 | Select decisions using the findings of 3.1 and the coverage available by then. |
| 3.3 | Proposed | Choose a handover where the evidence can distinguish an earlier omission from a later discovery. |

Update this table with links to the changes, findings and unresolved questions as work proceeds. Before removing the temporary drafts, keep lasting decisions, evidence summaries and open problems in their usual repository locations.
